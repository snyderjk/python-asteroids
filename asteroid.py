import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        split_angle = random.uniform(20.0, 50.0)
        angle1 = self.velocity.rotate(split_angle)
        angle2 = self.velocity.rotate(split_angle * -1)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position[0], self.position[1], new_radius)
        a1.velocity = angle1 * 1.2
        a2 = Asteroid(self.position[0], self.position[1], new_radius)
        a2.velocity = angle2 * 1.2

    def draw(self, screen):
        pygame.draw.circle(screen, "white",  self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt