from time import sleep
from random import randint

Longueur = 50
Hauteur = 30

CaseVide = '-'
CasePleine = '+'

def CreeGrille(longueur,hauteur):
    grille = []
    for _ in range(hauteur):
        ligne = []
        for _ in range(longueur):
            ligne.append(CaseVide)
        grille.append(ligne)
    return grille

def PlacerPoint(CoorY,CoorX,grille):
    grille[CoorY][CoorX] = CasePleine

def AfficherGrille(grille):
    for i in range(len(grille)):
        ligne ='|'
        for val in grille[i]:
            ligne += str(val)
        ligne += '|'
        print(ligne)
    print('_______')

def Gravite(grille):
    for i in range(1,len(grille)+1):
        for j in range(len(grille[-i])):
            if grille[-i][j] == CasePleine:
                if i > 1:
                    if grille[-(i-1)][j] != CasePleine:
                        print('a')
                        grille[-i][j],grille[-(i-1)][j] = grille[-(i-1)][j],grille[-i][j]

def GrilleVide(grille):
    for ligne in grille:
        for val in ligne:
            if val == CasePleine:
                return False
    return True

def RandomPlacement(grille,rate):
    for _ in range(rate):
        RandomX = randint(0,len(grille[0])-1)
        ToMuch = len(grille[0])*2
        while grille[0][RandomX] == CasePleine and ToMuch >= 1:
            RandomX = randint(0,len(grille[0])-1)
            ToMuch -= 1
        PlacerPoint(0,randint(0,len(grille[0])-1),grille)

def Run(grille, duration = 0, MaxSpawnRate = 4):
    WaitTime = 1
    Cooldown = 1
    SpawnRate = randint(1,MaxSpawnRate)
    AfficherGrille(grille)
    if duration==0:
        while GrilleVide(grille) == False:
            SpawnRate = randint(1,MaxSpawnRate)
            sleep(WaitTime)
            Gravite(grille)
            if Cooldown > 0:
                Cooldown -= 1
            else:
                RandomPlacement(grille,SpawnRate)
                Cooldown = SpawnRate
            AfficherGrille(grille)
    else:
        for _ in range(duration):
            SpawnRate = randint(1,MaxSpawnRate)
            sleep(WaitTime)
            Gravite(grille)
            AfficherGrille(grille)
            if Cooldown> 0:
                Cooldown -= 1
            else:
                RandomPlacement(grille)
                Cooldown = SpawnRate
            RandomPlacement(grille)


test = CreeGrille(Longueur,Hauteur)
PlacerPoint(0,0,test)
PlacerPoint(0,1,test)

PlacerPoint(5,0,test)
PlacerPoint(4,0,test)
Run(test,0)