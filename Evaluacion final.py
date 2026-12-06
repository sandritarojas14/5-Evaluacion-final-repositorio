# ****DROGUERIA FARMA MIA****
#***SANDRA XIMENA ROJAS DIAZ***

inventario =[
    [1001, "Acetaminofen", 50, 1],
    [1002, "Ibuprofeno", 3, 5],
    [1003, "Amoxicilina", 2, 10],
    [1004, "Omeprazol", 15, 7],
    [1005, "Loratadina", 25, 3]
]

def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
print("Articulo | Cantidad a solicitar")

for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo
    cantidad = cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre} | {cantidad}") 

