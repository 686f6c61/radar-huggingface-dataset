# Chris4K/connect-four-gf256

## Resumen

connect-four-gf256 es un modelo neuronal experimental desarrollado por Christof Ckal (usuario Chris4K en Hugging Face) que aprende a jugar a las cuatro en raya (Connect Four) mediante aprendizaje supervisado. Su particularidad es que el tronco principal de la red es un programa entero sobre el cuerpo de Galois GF(2⁸): usa XOR, búsquedas en tablas S-box aprendidas y sumas enteras en lugar de multiplicaciones-acumulaciones en coma flotante. El modelo imita a un profesor de búsqueda negamax alpha-beta y se publica junto con un corpus sintético de 320.000 partidas y un conjunto de validación disjunto por tablero.

El proyecto destaca por su honestidad metodológica: no solo publica el modelo, sino también una medición rigurosa de su fuerza real de juego. El modelo gana al jugador aleatorio el 85,2 % de las partidas y a una política de columna central el 90,5 %, pero pierde contra una heurística de 1 ply (37,2 % de victorias), contra un lookahead de 2 ply (24,3 %) y contra minimax (41,8 %). El autor subraya que la concordancia con el profesor (59,6 % en entrenamiento, 41,0 % en validación) y la fuerza de juego son cosas distintas.

Con 8.422.496 parámetros y 32,3 MB, es un modelo pequeño de inferencia exclusiva en CPU. No es un modelo de lenguaje: es una pieza de investigación sobre aritmética entera en redes neuronales aplicada a un dominio de juego resuelto, y su relevancia actual reside en demostrar empíricamente los límites de la imitación de un profesor de búsqueda acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red con tronco GF(2⁸) entero (XOR + S-box) y read-out float32; 3 capas, dimensión 32, lags [0,1,2,3,4,5,6,7,8,9,10,20] |
| Parametros totales | 8.422.496 (32,3 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 |
| Tipos de cuantizacion | no disponible (inferencia en CPU, sin cuantización publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,0 GB; librería PyTorch) |

## Arquitectura y entrenamiento

El tronco del modelo es un programa entero sobre GF(2⁸): el tablero se serializa en un transcript de bytes (formato v2, 10 bytes por jugada), que atraviesa tres capas de XOR, búsquedas en tablas S-box aprendidas y sumas enteras. La salida pasa por un read-out en float32 que produce logits para las 7 columnas. El desglose de parámetros es: embeddings 8.192, coeficientes 288, S-box 24.576, cableado 576, read-out 8.388.608 y sesgos 256. El autor aclara que el read-out concentra el 99,6 % de los parámetros, por lo que el modelo completo no es un programa de cero FLOPs, aunque el tronco no tenga multiplicaciones-acumulaciones en coma flotante.

El entrenamiento es supervisado sobre 320.000 partidas sintéticas generadas por un profesor de búsqueda negamax alpha-beta que juega contra sí mismo. El 99,0 % de las etiquetas (4.516.452 posiciones) provienen de este profesor con objetivos one-hot; el 1,0 % restante (47.209 posiciones) provienen de un solver exacto acotado (max_empty=7) que devuelve el conjunto completo de jugadas empatadas, y el 65,6 % de esas etiquetas reparten masa entre varias jugadas igualmente óptimas. El corpus publicado es el reparado: una versión anterior tenía un campo final corrupto en 126.537 de 320.000 filas (39,5 %) y el entrenador ahora rechaza ese tipo de corpus. La validación es disjunta por tablero (4.000 partidas).

## Capacidades

- Juego de cuatro en raya: selecciona una columna entre 7 posibles dado un tablero.
- Lectura del tablero: sus elecciones se distribuyen por las siete columnas (recall no nulo en todas ellas en el holdout: [39, 55, 94, 175, 78, 48, 23]), sin colapsar en una política constante.
- Imitación de un profesor de búsqueda: concuerda con el profesor en el 59,6 % de las posiciones de entrenamiento y el 41,0 % del holdout.
- Inferencia en CPU sin GPU: todo el tronco es aritmética entera.
- No soporta tool calling, function calling, agentes, multilingüismo, visión, audio ni modo de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Investigación sobre aritmética entera en redes neuronales: sirve como banco de pruebas reproducible para estudiar si un tronco GF(2⁸) puede sustituir a las multiplicaciones-acumulaciones en coma flotante en tareas de decisión, con código, corpus y métricas publicados.
- Enseñanza de evaluación de modelos: el repositorio separa explícitamente concordancia con el profesor y fuerza de juego, lo que lo convierte en un caso de estudio para cursos de machine learning sobre por qué la precisión de imitación no equivale a rendimiento en la tarea.
- Demostración web interactiva: el modelo se despliega en CPU en https://c4.tensorgarten.de con sesiones aisladas por visitante, útil para mostrar inferencia en producción sin GPU.
- Referencia para el análisis de profesores de búsqueda: permite estudiar cómo un profesor alpha-beta acotado transfiere (o no) conocimiento a un alumno pequeño, comparando el 37,2 % frente a la heurística de 1 ply con el 59,6 % de concordancia en entrenamiento.
- Reproducción de experimentos de destilación: el corpus de 320.000 partidas con objetivos por jugada (N, 19, 7) permite reentrenar variantes y comparar curvas de convergencia con las publicadas.
- Pruebas de robustez de datos: el caso del corpus corrupto reparado (39,5 % de filas afectadas) sirve como ejemplo de validación de integridad de datasets con SHA256SUMS en pipelines de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor con el checkpoint liberado, 600 partidas por brazo:

| Oponente | Tasa de victoria del modelo | Veredicto |
|---|---:|---|
| Jugador aleatorio | 85,2 % | le gana |
| Política de columna central | 90,5 % | le gana cara a cara |
| Heurística de 1 ply | 37,2 % | pierde |
| Lookahead de 2 ply | 24,3 % | pierde |
| Minimax | 41,8 % | pierde |

Concordancia con el profesor: 59,6 % en entrenamiento y 41,0 % en holdout disjunto por tablero.

Curva de convergencia seleccionada (paso, concordancia train, holdout, frente a heurística 1 ply, frente a aleatorio):

| Paso | Concordancia train | Holdout | vs 1-ply | vs aleatorio |
|---:|---:|---:|---:|---:|
| 0 | 16,3 % | 11,9 % | 9-39 | 36-12 |
| 6000 | 50,9 % | 36,7 % | 15-33 | 38-10 |
| 14000 | 57,5 % | 38,1 % | 23-25 | 44-4 |
| 18000 | 59,6 % | 41,0 % | 16-32 | 41-7 |
| 30000 | 59,4 % | 42,0 % | 18-30 | 38-10 |
| 34000 | 58,5 % | 41,8 % | 14-34 | 43-5 |

## Requisitos de hardware

- VRAM estimada: 0 GB; inferencia exclusiva en CPU.
- GPU recomendadas: ninguna necesaria; el modelo está pensado para CPU.
- Cabe en cualquier equipo consumer: 32,3 MB de pesos y 8,4 millones de parámetros.
- Opciones de despliegue: PyTorch en CPU; el autor mantiene un servidor desplegado en CPU en https://c4.tensorgarten.de con aislamiento de sesión verificado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuerza de juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connect-four-gf256 | 8.422.496 | 192 | Pierde contra heurística 1-ply (37,2 %), 2-ply (24,3 %) y minimax (41,8 %); gana a aleatorio (85,2 %) | MIT | Pesos en Hugging Face, dataset separado, demo web |
| Profesor negamax alpha-beta (referencia interna) | no disponible | no disponible | Etiqueta el 99,0 % del corpus; referencia de imitación | no disponible | Código en el repo del proyecto |
| Solver exacto acotado (max_empty=7) | no disponible | no disponible | Etiqueta el 1,0 % del corpus con conjuntos de empates | no disponible | src/c4/exact_solver.py |
| Heurística de 1 ply (referencia de evaluación) | 0 | no aplica | Gana al modelo (62,8 % de las partidas) | no disponible | Definida en la evaluación del repo |

No se dispone de otros modelos públicos de cuatro en raya con tronco GF(2⁸) para comparar directamente en la información proporcionada.

## Limitaciones y advertencias

- Fuerza de juego limitada: pierde contra heurísticas triviales de 1 y 2 ply y contra minimax; no debe presentarse como un jugador fuerte.
- El profesor es una política de búsqueda acotada, no una prueba de optimalidad; ninguna etiqueta del dataset representa el conjunto de jugadas óptimas del juego resuelto.
- La concordancia con el profesor (59,6 % train, 41,0 % holdout) no predice la fuerza de juego, como demuestra la comparación con la heurística de 1 ply.
- Sesgos conocidos: no disponibles más allá de la distribución de elecciones por columna publicada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero el modelo puede elegir jugadas perdedoras con alta confianza al imitar un profesor imperfecto.
- Limitaciones de idioma y contexto: no es un modelo de lenguaje; el contexto de 192 se refiere a la ventana de transcript del tablero.
- Licencia MIT: permite uso comercial, pero el modelo es una pieza de investigación sin garantías de rendimiento en producción.
- El corpus original tenía un 39,5 % de filas corruptas; solo debe usarse el corpus reparado con SHA256SUMS verificados.
- Inferencia solo en CPU: no hay soporte GPU ni formatos GGUF publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chris4K/connect-four-gf256
- Dataset: https://huggingface.co/datasets/Chris4K/connect-four-gf256
- Demo interactiva: https://c4.tensorgarten.de
- Space de Hugging Face: https://huggingface.co/spaces/Chris4K/connect-four-gf256
