import pygame

pygame.init()

WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My first game screen")

GREY = (58, 58, 58)

original_image = pygame.image.load("project.jpg")
display_image = pygame.transform.scale(original_image, (300, 300))
image_rect = display_image.get_rect(center=(WIDTH // 2, HEIGHT // 2))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(GREY)
    screen.blit(display_image, image_rect)
    pygame.display.flip()

pygame.quit()