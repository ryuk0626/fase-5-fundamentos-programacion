# Fase 5 - Evaluacion Final POA
# Problema 1 - Clasificacion del nivel de compromiso

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


sesiones = [
    [101, 240, 12],
    [102, 45, 6],
    [103, 150, 5],
    [104, 300, 10],
    [105, 90, 2]
]


print("INFORME DE COMPROMISO DE CLIENTES")
print("--------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente, "- Clasificacion:", clasificacion)
    