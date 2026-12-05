def clasificar_compromiso(duracion: int, clics: int) -> str:
    """Calcula el nivel de compromiso según duración (segundos) y clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    if duracion < 60 or clics < 3:
        return "Bajo"
    return "Medio"


def procesar_sesiones(matriz_sesiones: list[list]) -> list[tuple[str, str]]:
    """Procesa cada fila de la matriz y devuelve pares (id_cliente, clasificacion)."""
    resultados: list[tuple[str, str]] = []

    for fila in matriz_sesiones:
        if len(fila) < 3:
            print(f"Advertencia: fila incompleta omitida -> {fila}")
            continue

        id_cliente = str(fila[0])
        try:
            duracion = int(fila[1])
            clics = int(fila[2])
        except (ValueError, TypeError):
            print(f"Advertencia: datos no numéricos en {id_cliente}; fila omitida.")
            continue

        nivel = clasificar_compromiso(duracion, clics)
        resultados.append((id_cliente, nivel))

    return resultados


def mostrar_informe(resultados: list[tuple[str, str]]) -> None:
    """Imprime el informe final por cliente y un resumen por nivel."""
    print("\n=== INFORME DE COMPROMISO DE SESIONES ===")
    print(f"{'ID Cliente':<15} | {'Clasificación'}")
    print("-" * 32)

    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}
    for id_cliente, nivel in resultados:
        print(f"{id_cliente:<15} | {nivel}")
        conteo[nivel] += 1

    print("-" * 32)
    print(f"Resumen -> Alto: {conteo['Alto']} | Medio: {conteo['Medio']} | Bajo: {conteo['Bajo']}")


def main() -> None:
    # Matriz inicial: [ID del Cliente, Duración en segundos, Número de clics]
    sesiones = [
        ["C01", 210, 10],
        ["C02", 40, 9],
        ["C03", 150, 2],
        ["C04", 180, 9],
        ["C05", 60, 3],
        ["C06", 300, 15],
    ]

    resultados = procesar_sesiones(sesiones)
    mostrar_informe(resultados)


if __name__ == "__main__":
    main()