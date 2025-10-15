import pygame
import pygame.draw_py
import pymunk

import pymunk.pygame_util

pygame.init()

font=pygame.font.SysFont("Calibri",45)

winSound=pygame.mixer.Sound("Sounds/win.mp3")
hitSound=pygame.mixer.Sound("Sounds/hit.mp3")
launchSound=pygame.mixer.Sound("Sounds/launch.mp3")
loseSound=pygame.mixer.Sound("Sounds/lose.mp3")

score=0
attempts=3
gameOver=False

screen=pygame.display.set_mode((1000,800))
pygame.display.set_caption("Angry Birds")

space=pymunk.Space()
space.gravity=(0,981)
draw_options=pymunk.pygame_util.DrawOptions(screen)

clock=pygame.time.Clock()
FPS=60
gameLoop=True

backgroundImage=pygame.image.load("images/background.jpg")
backgroundImage=pygame.transform.scale(backgroundImage, (1000,800))

birdImage=pygame.image.load("images/bird.png")
birdImage=pygame.transform.scale(birdImage,(45,45))

blockImage=pygame.image.load("images/wood1.png")
blockImage=pygame.transform.scale(blockImage, (60,60))

pigImage=pygame.image.load("images/pig.png")
pigImage=pygame.transform.scale(pigImage, (40,40))

ground_body=pymunk.Body(body_type=pymunk.Body.STATIC)
ground_shape=pymunk.Segment(ground_body, (0,700), (1000,700), 5)
ground_shape.friction=0.5
space.add(ground_body, ground_shape)

def createBird(x,y):
    #1=mass,pymunk.moment_for_circle(mass,inner_radius=some value=hollow/0=solid,20)
    global attempts
    body=pymunk.Body(1,pymunk.moment_for_circle(1,0,20))
    body.position=(x,y)
    shape=pymunk.Circle(body, 20)
    shape.elasticity=0.8
    shape.friction=0.3
    shape.color=(156,156,255,1)
    space.add(body,shape)
    

    return body, shape

bird_body, bird_shape = createBird(50, 500)

def create_block(x,y):
    block_body=pymunk.Body(1, pymunk.moment_for_box(1, (60,60)))
    block_body.position=(x,y)
    block_shape=pymunk.Poly.create_box(block_body,(60,60))
    block_shape.elasticity=0.4
    block_shape.friction=0.6
    space.add(block_body,block_shape)
    return block_body, block_shape

def create_pig(x,y):
    pig_body=pymunk.Body(1, pymunk.moment_for_box(1, (40,40)))
    pig_body.position=(x,y)
    pig_shape=pymunk.Poly.create_box(pig_body,(40,40))
    pig_shape.elasticity=0.4
    pig_shape.friction=0.6
    space.add(pig_body,pig_shape)
    return pig_body, pig_shape


blocks=[create_block(600,600),create_block(700,600), create_block(800,600),
        create_block(600,500),create_block(700,500), create_block(800,500), 
         create_block(600,400),create_block(660,400), create_block(720,400),  ]

pigs=[create_pig(610,600),
        create_pig(650,500), create_pig(750,500), 
         create_pig(650,400), create_pig(750,400),  ]

def draw_objects():
    font=pygame.font.SysFont("Calibri",45)

    screen.blit(backgroundImage, (0,0))

    bird_pos=bird_body.position
    screen.blit(birdImage, (bird_pos.x-20, bird_pos.y-20))

    for body, shape in blocks:
        block_pos=body.position
        angle=body.angle*(180/3.14)
        rotated_brick=pygame.transform.rotate(blockImage, angle)
        rect=rotated_brick.get_rect(center=(block_pos.x, block_pos.y))
        screen.blit(rotated_brick,rect.topleft)
        
        #screen.blit(blockImage, (block_pos.x, block_pos.y))

    for body, shape in pigs:
        global score
        pig_pos=body.position
        if pig_pos.x>800:
            pigs.remove((body, shape))
            space.remove(body, shape)
            score +=1
            score_text=font.render("Score: " +str(score), True, "black", "white")
            screen.blit(score_text, (50,50))
            pygame.display.update()
            hitSound.play()
            

        else:
            screen.blit(pigImage, (pig_pos.x, pig_pos.y))

    score_text=font.render("Score: " +str(score), True, "black", "white")
    #score_rect=score_text.get_rect()
    screen.blit(score_text, (50,50))

    attempts_text=font.render("Attempts: "+ str(attempts), True, "black", "cyan")
    screen.blit(attempts_text, (500,50))

    

    
    
    # for body, shape in pigs:
    #         if body.position.x>800:
    #             #pigs.remove(body)
    #             space.remove(body, shape)
    #             print(len(pigs))


while gameLoop:
    #screen.fill("black")
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            gameLoop=False
        elif event.type==pygame.MOUSEBUTTONDOWN and attempts>0 and not gameOver:
            mouse_pos=pygame.mouse.get_pos()
            bird_body.position=(150,500)
            x=(mouse_pos[0]-150)*4
            y=(mouse_pos[1]-500)*4
            bird_body.velocity=(x,y)
            launchSound.play()
            attempts -= 1
            pygame.display.update()
            if (attempts==0  and len(pigs)>0):
                gameOver=True

    if len(pigs)==0:
        win_text=font.render("You Win", True, "brown" )
        screen.blit(win_text, (400,300))
        winSound.play()
        pygame.display.update()
        pygame.time.delay(5000)
        pygame.quit()

    if gameOver:
        lose_text=font.render("You Lose", True, "red" )
        screen.blit(lose_text, (400,300))
        loseSound.play()
        pygame.display.update()
        pygame.time.delay(5000)
        pygame.quit()

            
            
            
        
        

    space.step(1/60)
    #space.debug_draw(draw_options)
    draw_objects()
    
    clock.tick(FPS)
    pygame.display.flip()
    
pygame.quit()

