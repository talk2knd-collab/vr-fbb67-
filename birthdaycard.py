import pygame
import time

pygame.init()

WIDTH=600
HEIGHT=600

screen=pygame.display.set_mode((WIDTH,HEIGHT))

pygame.display.set_caption("Birthday Card Animation")




while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

        image=pygame.image.load("back.jpg")
        image=pygame.transform.scale(image,(WIDTH,HEIGHT))

        screen.blit(image,(0,0))
        

        font=pygame.font.SysFont("Times New Roman",72)
        text1=font.render("Happy", True, ("Black"))
        text2=font.render("Birthday", True, ("Black"))
        screen.blit(text1,(200,200))
        screen.blit(text2,(180,280))
        pygame.display.update()
        time.sleep(8)

        image2=pygame.image.load("background2.jpg")
        screen.blit(image,(0,0))
        pygame.display.update()
        
    






