import random

def generar_palabra():
    palab = ""
    for _ in range(4):
        letra = chr(random.randint(97, 122))  
        palab += letra
    return palab

def crear_matriz(n):
    matriz = []
    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(generar_palabra())
        matriz.append(fila)
    return matriz

def mostrar_matriz(matriz):
    print("Matriz de palabras:")
    for fila in matriz:
        for palabra in fila:
            print(f"{palabra:6}", end="")
        print()

def tiene_vocal(palabra):
    vocales = "aeiou"
    for letra in palabra:
        if letra in vocales:
            return True
    return False

def contar_vocales_dv(matriz):
    n = len(matriz)
    
    if n == 1:
        if tiene_vocal(matriz[0][0]):
            return 1
        else:
            return 0
    
    mid = n // 2
    
    sup_izq = [fila[:mid] for fila in matriz[:mid]]
    sup_der = [fila[mid:] for fila in matriz[:mid]]
    inf_izq = [fila[:mid] for fila in matriz[mid:]]
    inf_der = [fila[mid:] for fila in matriz[mid:]]
    
    return (contar_vocales_dv(sup_izq) + 
            contar_vocales_dv(sup_der) + 
            contar_vocales_dv(inf_izq) + 
            contar_vocales_dv(inf_der))
n = int(input("Ingrese el tamaño de la matriz cuadrada: "))
matriz = crear_matriz(n)
mostrar_matriz(matriz)
total = contar_vocales_dv(matriz)
print(f"\nTotal  palabras con al menos una vocal: {total}")
print(f"Total  palabras  matriz: {n * n}")