from circleshape import CircleShape
from constants import *
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white",self.position,self.radius,LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            base_velocity = self.velocity              # original arrow

            angle = random.uniform(20, 50)

            vel1 = base_velocity.rotate(angle)         # first new arrow
            vel2 = base_velocity.rotate(-angle) 
            
            radius = self.radius -  ASTEROID_MIN_RADIUS
            
            asteroid_1 = Asteroid(self.position[0], self.position[1],radius)
            asteroid_1.velocity = vel1 * 1.2  

            asteroid_2 = Asteroid(self.position[0], self.position[1],radius)
            asteroid_2.velocity = vel2

