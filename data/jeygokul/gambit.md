# jeygokul/gambit

## Resumen
gambit (también identificado como gambit-g18) es una red neuronal de evaluación de posiciones de ajedrez desarrollada por el autor jeygokul, diseñada para integrarse en el motor de ajedrez homónimo "gambit". Se trata de una red de estilo NNUE (efficiently updatable neural network) de doble perspectiva, con 1 bucket de rey, 512 unidades ocultas por lado y 1 bucket de salida, que suma un total de 427.617 parámetros. Su función es puntuar una posición de ajedrez para el bando que tiene el turno de mover.

El modelo está pensado para ejecutarse junto con búsqueda alfa-beta en CPU, en navegador mediante WebAssembly o en cualquier otro entorno ligero. Forma parte de la aplicación web pawnstorm, donde actúa como motor integrado. La relevancia de este modelo reside en su extrema ligereza (menos de medio millón de parámetros), su licencia MIT y su capacidad de ejecutarse íntegramente en el navegador sin GPU, lo que lo hace útil para aplicaciones de ajedrez educativas, demos interactivas y motores embebidos.

La versión publicada corresponde al lanzamiento 2026.12.16 y se distribuye en formato safetensors y en un formato binario propio del motor (`gambit-g18.bin`), acompañado de un lector de referencia en Python con NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal NNUE de doble perspectiva (1 bucket de rey, 512 unidades ocultas por lado, 1 bucket de salida) |
| Parametros totales | 427.617 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de evaluación de posiciones de ajedrez, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante; el formato binario propio del motor se describe en NETWORK_FORMAT.md) |
| Idiomas soportados | No aplica (modelo de ajedrez, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y formato binario propio del motor (`gambit-g18.bin`) |

## Arquitectura y entrenamiento
La red sigue un esquema NNUE de doble perspectiva: a partir de una posición se construyen las entradas de ambas perspectivas, se suman las filas de la primera capa en un acumulador por bando, se ejecuta una cabeza pequeña y se obtiene un logit. La función `sigmoid(logit)` representa la probabilidad predicha de que el bando con el turno de mover obtenga una buena puntuación, y `400 * logit` se interpreta como centipeones. Los tensores nombrados son `w1`, `b1`, `w2`, `b2`, `w3`, `b3`, `w4`, `b4` y `king_table`. El motor actualiza los acumuladores de forma incremental a medida que se realizan movimientos, lo que permite búsquedas profundas con coste reducido.

El entrenamiento se realizó desde cero durante 8 épocas, con tamaño de lote 8.192, tasa de aprendizaje one-cycle con pico en 0,002, 4 hilos de CPU y aproximadamente 13 horas en una CPU en la nube de 4 núcleos, sin GPU. Los datos provienen de los veinte archivos del conjunto `Lichess/chess-position-evaluations` (CC0, revisión 8c52852), con posiciones de la base de datos abierta de Lichess y evaluaciones de Stockfish a profundidad 16 o superior. Tras eliminar duplicados por FEN y las posiciones de validación y de los puzzles de benchmark, quedaron 412.356.941 posiciones. El objetivo de entrenamiento es la puntuación de Stockfish convertida en probabilidad de victoria mediante `sigmoid(cp / 400)`, con pérdida de entropía cruzada binaria. No se empleó self-play. El error absoluto medio de la probabilidad de victoria predicha en el conjunto de validación fue de 0,0674 (frente a 0,0709 de la red de 256 unidades entrenada con los mismos datos).

## Capacidades
- Evaluación de posiciones de ajedrez: devuelve una puntuación en centipeones para el bando que tiene el turno de mover.
- Integración con búsqueda alfa-beta: al combinarse con un motor de búsqueda, selecciona movimientos; el ejemplo de la model card muestra una búsqueda mínima de dos jugadas.
- Actualización incremental de acumuladores: el diseño NNUE permite actualizar el estado de la red tras cada movimiento sin recalcular toda la evaluación.
- Ejecución en CPU y en navegador: pensada para correr en CPU y compilarse a WebAssembly con SIMD.
- Uso desde Python: incluye `n4_reader.py`, una implementación de referencia con NumPy que permite cargar el binario y evaluar posiciones a partir de un FEN.
- Verificación de implementaciones: `golden.json` contiene posiciones con los logits del código de entrenamiento, de modo que una implementación se considera correcta si los reproduce.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multilingüe, al no ser un modelo de lenguaje.

## Casos de uso
- Motor de ajedrez integrado en aplicación web: el modelo se carga como `gambit-g18.bin` en pawnstorm y se ejecuta en el navegador con WebAssembly SIMD, ofreciendo niveles de dificultad fácil, medio, fuerte y máximo sin instalación ni servidor.
- Aplicaciones de ajedrez offline en el navegador: al ser un archivo pequeño y ejecutarse en CPU, la aplicación funciona sin conexión tras la primera visita, lo que resulta adecuado para demos educativas o entornos con conectividad limitada.
- Entrenamiento y análisis de jugadores: combinado con la búsqueda del motor, permite evaluar posiciones y sugerir movimientos en herramientas de coaching dentro de pawnstorm.
- Torneos y partidas entre motores: la aplicación puede enfrentar a gambit contra otros motores o modelos de lenguaje pequeños, y la línea de comandos `npm run arena` permite disputar partidas desde un clon del repositorio.
- Integración en motores propios: un desarrollador puede implementar su propio motor en C, Rust o TypeScript siguiendo `NETWORK_FORMAT.md` y validar su corrección contra `golden.json` y `n4_reader.py`.
- Investigación sobre redes NNUE ligeras: el modelo sirve como referencia reproducible para estudiar el equilibrio entre tamaño de red (256 frente a 512 unidades), volumen de datos y precisión de evaluación, con una receta de entrenamiento documentada y ejecutable en CPU.
- Prototipado rápido en Python: `n4_reader.py` permite evaluar posiciones desde scripts con solo NumPy y python-chess, útil para experimentos de búsqueda o para comparar evaluaciones con otros motores.

## Benchmarks y rendimiento
La model card proporciona resultados de partidas del motor con esta red y su búsqueda recomendada, a 200 ms por movimiento, un hilo, con un conjunto de aperturas de 200 posiciones equilibradas de Lichess jugadas con ambos colores. Las diferencias de Elo son entre motores, con intervalos de confianza del 95 %, y no corresponden a ratings FIDE, Lichess ni humanos.

| Oponente | Partidas | Ganadas-tablas-perdidas | Puntuación | Diferencia de Elo (95 %) |
|---|---|---|---|---|
| Versión anterior (256 unidades, 189M posiciones), grado CI independiente | 400 | 174-139-87 | 243,5 | +77 (+49 a +105) |
| Versión anterior, partida local | 400 | 175-132-93 | 241,0 | +72 (+44 a +101) |
| Mismos datos, 256 unidades (la mitad de ancho) | 400 | 141-148-111 | 215,0 | +26 (-1 a +53) |

Además, el error absoluto medio de la probabilidad de victoria en validación es de 0,0674 para esta red de 512 unidades, frente a 0,0709 para la de 256 unidades con los mismos datos.

## Requisitos de hardware
- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse en CPU. Con 427.617 parámetros, el espacio en memoria es de unos pocos megabytes.
- GPU recomendadas: no aplica; el entrenamiento se realizó en una CPU de 4 núcleos en la nube y la inferencia está pensada para CPU.
- GPU de consumo: no es necesario; el modelo cabe sobradamente en cualquier equipo, incluido un navegador.
- Opciones de despliegue: motor propio en TypeScript con WebAssembly SIMD (código en `src/players/gambit/` del repositorio de pawnstorm), aplicación web pawnstorm, scripts en Python con `n4_reader.py` y NumPy, y cualquier implementación que siga `NETWORK_FORMAT.md`.
- Latencia y throughput: no se han publicado cifras de latencia ni de nodos por segundo; la model card indica que las partidas de benchmark se jugaron a 200 ms por movimiento con un hilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gambit-g18 (este modelo) | 427.617 | No aplica | +77 Elo frente a la versión anterior de 256 unidades; MAE de validación 0,0674 | MIT | Hugging Face y pawnstorm |
| Versión anterior de gambit (256 unidades) | No disponible (la mitad de ancho que la actual) | No aplica | Inferior en +77 Elo según los benchmarks | MIT (según el repositorio del proyecto) | No disponible como modelo independiente en la información proporcionada |
| Red de 256 unidades entrenada con los mismos datos | No disponible (la mitad de ancho) | No aplica | +26 Elo por debajo de gambit-g18; MAE 0,0709 | No disponible | No disponible |

No se dispone de información sobre otros modelos NNUE comparables en la documentación proporcionada.

## Limitaciones y advertencias
- Es un modelo de evaluación de posiciones, no un motor completo: por sí solo no elige movimientos; necesita una búsqueda alfa-beta para jugar.
- El ejemplo de Python de la model card busca solo dos jugadas y se presenta explícitamente como una prueba de la red, no como un motor competitivo.
- Los resultados de Elo son entre motores y no deben interpretarse como ratings FIDE, Lichess o humanos.
- La red se entrenó exclusivamente con evaluaciones de Stockfish a profundidad 16 o superior del conjunto de Lichess; su comportamiento fuera de esa distribución (por ejemplo, posiciones muy poco frecuentes o de finales atípicos) no está documentado.
- No se ha publicado información sobre sesgos ni sobre el rendimiento en variantes del ajedrez distintas de la estándar.
- La licencia MIT permite uso comercial y modificación, pero conviene conservar el aviso de copyright y la atribución correspondiente.
- El código del motor en TypeScript con WebAssembly SIMD está en el repositorio de pawnstorm bajo licencia MIT; la model card indica que el código fuente del motor no es público todavía, por lo que conviene verificar el estado actual del repositorio antes de integrarlo.
- No se han publicado cifras de latencia, throughput ni consumo de memoria en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jeygokul/gambit
- Aplicación pawnstorm: https://gokuljeyapaul.github.io/pawnstorm/
- Jugar contra el motor: https://gokuljeyapaul.github.io/pawnstorm/#/play?opponent=engine:gambit
- Repositorio de pawnstorm: https://github.com/gokuljeyapaul/pawnstorm
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- Documentación del formato de red: NETWORK_FORMAT.md (incluido en el repositorio del modelo en Hugging Face)
