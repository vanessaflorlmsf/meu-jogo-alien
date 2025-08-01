import pgzrun
from pygame import Rect
import random
import math

WIDTH = 800
HEIGHT = 600

# Estado do jogo
game_state = "menu"
music_on = True
game_over = False

# Botões do menu
start_button = Rect(300, 200, 200, 50)
sound_button = Rect(300, 270, 200, 50)
exit_button = Rect(300, 340, 200, 50)

# Ator principal
player = Actor("alienblue")
player.pos = (100, 500)
player.vx = 0
player.vy = 0
player.on_ground = False

# Plataforma do chão
platform = Rect((0, 550), (WIDTH, 50))

# Inimigo
enemy = Actor("ufogreen", (600, 500))
enemy.direction = -1

# Item coletável
item = Actor("star", (random.randint(100, 700), 450))

# Pontuação
score = 0

# Função para desenhar botão
def draw_button(rect, text):
    screen.draw.filled_rect(rect, "pink")
    screen.draw.text(text, center=rect.center, fontsize=32, color="black")

def draw():
    screen.clear()

    if game_state == "menu":
        screen.draw.text("ALIENS", center=(WIDTH // 2, 100), fontsize=60, color="yellow")
        draw_button(start_button, "Início")
        draw_button(sound_button, f"Música: {'On' if music_on else 'Off'}")
        draw_button(exit_button, "Sair")

        if game_over:
            screen.draw.text("Game Over! Tente novamente.", center=(WIDTH // 2, 160), fontsize=40, color="red")

    elif game_state == "playing":
        screen.draw.filled_rect(platform, "darkgreen")
        player.draw()
        enemy.draw()
        item.draw()
        screen.draw.text(f"Pontos: {score}", (10, 10), fontsize=30, color="white")

    elif game_state == "exit":
        screen.draw.text("Obrigado por jogar!", center=(WIDTH // 2, HEIGHT // 2), fontsize=50, color="white")
        music.stop()

def on_mouse_down(pos):
    global game_state, music_on, score, game_over

    if game_state == "menu":
        if start_button.collidepoint(pos):
            game_state = "playing"
            score = 0
            game_over = False
            player.pos = (100, 500)
            player.vx = 0
            player.vy = 0
            enemy.pos = (600, 500)
            enemy.direction = -1
            item.pos = (random.randint(100, 700), 450)
            if music_on and hasattr(music, "theme"):
                music.play("theme")
        elif sound_button.collidepoint(pos):
            music_on = not music_on
            if music_on and hasattr(music, "theme"):
                music.play("theme")
            else:
                music.stop()
        elif exit_button.collidepoint(pos):
            game_state = "exit"

def update():
    global score, game_state, game_over

    if game_state == "playing":
        # Gravidade
        player.vy += 0.5
        player.y += player.vy
        player.x += player.vx

        # Limites horizontais
        player.x = max(0, min(WIDTH, player.x))

        # Colisão com o chão
        if player.colliderect(platform) and player.vy >= 0:
            player.vy = 0
            player.y = platform.top - player.height / 2
            player.on_ground = True
        else:
            player.on_ground = False

        # Se cair da tela
        if player.top > HEIGHT:
            game_over = True
            game_state = "menu"
            if hasattr(sounds, "game_over"):
                sounds.game_over.play()
            music.stop()

        # Movimento do inimigo
        enemy.x += enemy.direction * 2
        if enemy.left < 0 or enemy.right > WIDTH:
            enemy.direction *= -1

        # Colisão com item
        if player.colliderect(item):
            score += 1
            if hasattr(sounds, "collect"):
                sounds.collect.play()
            item.pos = (random.randint(100, 700), 450)

        # Colisão com inimigo = morte
        if player.colliderect(enemy):
            if hasattr(sounds, "game_over"):
                sounds.game_over.play()
            game_over = True
            game_state = "menu"
            music.stop()

def on_key_down(key):
    if game_state == "playing":
        if key == keys.LEFT:
            player.vx = -7
        elif key == keys.RIGHT:
            player.vx = 7
        elif key == keys.UP and player.on_ground:
            player.vy = -20

def on_key_up(key):
    if key in [keys.LEFT, keys.RIGHT]:
        player.vx = 0

pgzrun.go()
