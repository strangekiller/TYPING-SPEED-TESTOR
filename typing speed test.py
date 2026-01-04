import pygame
import sys
import time
import random
from pygame.locals import *

pygame.init()

# ---------------- Utils ----------------
def draw_vertical_gradient(surface, top_color, bottom_color):
    h = surface.get_height()
    for y in range(h):
        ratio = y / h
        r = top_color[0] * (1 - ratio) + bottom_color[0] * ratio
        g = top_color[1] * (1 - ratio) + bottom_color[1] * ratio
        b = top_color[2] * (1 - ratio) + bottom_color[2] * ratio
        pygame.draw.line(surface, (int(r), int(g), int(b)), (0, y), (750, y))

# ---------------- Typing Test ----------------
class TypingTest:
    def __init__(self):
        self.w, self.h = 750, 500
        self.screen = pygame.display.set_mode((self.w, self.h))
        pygame.display.set_caption("Typing Speed Test")

        # Fonts
        self.font_title = pygame.font.Font(None, 64)
        self.font_text = pygame.font.Font(None, 28)
        self.font_input = pygame.font.Font(None, 30)
        self.font_result = pygame.font.Font(None, 26)

        # Colors
        self.white = (240, 240, 240)
        self.soft = (180, 180, 180)
        self.yellow = (255, 200, 70)
        self.red = (255, 90, 90)
        self.box = (35, 35, 35)

        # Sentences
        self.sentences = [
            "The quick brown fox jumps over the lazy dog.",
            "Python is powerful and easy to learn.",
            "Practice daily to improve typing speed.",
            "Consistency leads to success.",
            "Never stop learning new skills.",
            "Hard work always pays off.",
            "Focus on accuracy before speed."
        ]

        self.reset_game()

    # ---------------- Reset Game ----------------
    def reset_game(self):
        self.word = random.choice(self.sentences)
        self.input_text = ""
        self.start_time = time.time()
        self.end = False
        self.cursor_visible = True
        self.cursor_timer = 0
        pygame.event.clear()  # clear old events

    # ---------------- Draw Center ----------------
    def draw_center(self, text, y, font, color):
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=(self.w // 2, y))
        self.screen.blit(surf, rect)

    # ---------------- Show Results ----------------
    def show_results(self):
        total_time = max(time.time() - self.start_time, 1)
        correct = sum(
            1 for i, c in enumerate(self.word)
            if i < len(self.input_text) and self.input_text[i] == c
        )
        acc = int((correct / len(self.word)) * 100)
        wpm = int((len(self.input_text) * 60) / (5 * total_time))

        self.result_text = f"Time: {int(total_time)}s   Accuracy: {acc}%   WPM: {wpm}"
        self.end = True

    # ---------------- Main Loop ----------------
    def run(self):
        clock = pygame.time.Clock()

        while True:
            # Gradient background
            draw_vertical_gradient(self.screen, (20, 20, 30), (10, 10, 10))

            # Title
            self.draw_center("Typing Speed Test", 60, self.font_title, self.yellow)

            if not self.end:
                # ---------------- Typing Mode ----------------
                # Sentence
                self.draw_center(self.word, 160, self.font_text, self.soft)

                # Input box
                box_rect = pygame.Rect(75, 230, 600, 55)
                pygame.draw.rect(self.screen, self.box, box_rect, border_radius=12)
                pygame.draw.rect(self.screen, self.yellow, box_rect, 2, border_radius=12)

                # Cursor blink
                self.cursor_timer += 1
                if self.cursor_timer % 30 == 0:
                    self.cursor_visible = not self.cursor_visible

                display_text = self.input_text
                if self.cursor_visible:
                    display_text += "|"

                input_surf = self.font_input.render(display_text, True, self.white)
                self.screen.blit(input_surf, (box_rect.x + 12, box_rect.y + 15))

                self.draw_center("Press ENTER when done", 310, self.font_result, self.soft)

            else:
                # ---------------- Result Mode ----------------
                self.draw_center(self.word, 160, self.font_text, self.soft)
                box_rect = pygame.Rect(75, 230, 600, 55)
                pygame.draw.rect(self.screen, self.box, box_rect, border_radius=12)
                pygame.draw.rect(self.screen, self.yellow, box_rect, 2, border_radius=12)

                # freeze input display
                input_surf = self.font_input.render(self.input_text, True, self.white)
                self.screen.blit(input_surf, (box_rect.x + 12, box_rect.y + 15))

                # show result
                self.draw_center(self.result_text, 380, self.font_result, self.red)
                self.draw_center("Press ENTER to restart", 420, self.font_result, self.soft)

            # ---------------- Event Handling ----------------
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == KEYDOWN and pygame.key.get_focused():
                    if not self.end:
                        if event.key == K_BACKSPACE:
                            self.input_text = self.input_text[:-1]
                        elif event.key == K_RETURN:
                            self.show_results()
                        else:
                            self.input_text += event.unicode
                    else:
                        if event.key == K_RETURN:
                            self.reset_game()

            pygame.display.update()
            clock.tick(60)

# ---------------- Run ----------------
if __name__ == "__main__":
    TypingTest().run()
