# Convergent-ch/Arkonium-0.9

## Resumen

Arkonium 0.9 es un motor de ajedrez neuronal desarrollado por Convergent que combina una red ResNet con atención squeeze-and-excitation y una búsqueda de árbol Monte Carlo (MCTS) con PUCT, al estilo de AlphaZero y Leela Chess Zero. No es un modelo de lenguaje: es un motor especializado en ajedrez que evalúa posiciones y propone jugadas, entrenado desde inicialización aleatoria (no es un fine-tune de otro modelo) sobre 55,5 millones de posiciones de la base de datos de evaluaciones de Lichess.

El modelo pertenece a la línea Arkon (de Arkon 0.1 a Arkon-AoM 1.0 Maximum) pero introduce arquitectura, datos y búsqueda nuevos. Con 25.234.441 parámetros y un peso de 101 MB en safetensors, es lo suficientemente ligero como para ejecutarse en una GPU de consumo (RTX 3060 Ti), alcanzando unas 1.800-2.200 visitas por segundo. Su relevancia radica en que, con un entrenamiento de apenas 6,5 horas en una sola GPU de consumo, logra una estimación de 2910 en la escala `UCI_Elo` de Stockfish, muy por encima de los motores anteriores de la misma línea (1574 y 1941).

La licencia Apache 2.0 y el formato de pesos abierto lo hacen adecuado para integración en herramientas de análisis, GUIs de ajedrez y pipelines de investigación sobre RL y MCTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con squeeze-and-excitation, 20 bloques x 256 canales; cabezas de política y valor; búsqueda PUCT MCTS |
| Parametros totales | 25.234.441 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada = posición de ajedrez) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp32/bf16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`arkonium-0.9.safetensors`, 101 MB) + `config.json` |
| Cabecera de política | Atención from-square x to-square (4.096 jugadas) + 72 subpromociones |
| Cabecera de valor | Puntuación esperada para el bando que mueve |
| Librería | PyTorch |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

La red es un ResNet de 20 bloques con 256 canales y módulos de squeeze-and-excitation, con dos cabezas: una de política que modela la distribución sobre 4.096 movimientos (más 72 subpromociones) mediante atención from-square x to-square, y una de valor que predice la puntuación esperada del bando que mueve. La inferencia se integra en un MCTS con PUCT, con evaluación por lotes en GPU (32 posiciones, CUDA graphs), lo que permite alcanzar unas 1.800-2.200 visitas por segundo en una RTX 3060 Ti y unas 130 por segundo en CPU.

El entrenamiento usó 55.559.925 posiciones extraídas de tres de los veinte ficheros (0, 6 y 13) de la base de datos `Lichess/chess-position-evaluations` (CC0), evaluadas por usuarios de Lichess con Stockfish, a menudo a profundidad 40 o más. Para cada posición se toma la evaluación más profunda con hasta cinco variantes principales: el objetivo de política son los primeros movimientos de esas variantes ponderados por su diferencia en centipeones (softmax con temperatura de 60 cp), y el objetivo de valor es la puntuación esperada de la mejor línea usando la fórmula de probabilidad de victoria de Lichess (mate = 1). Se realizó una sola pasada sobre los datos (54.062 pasos de 1.024 posiciones) con AdamW, learning rate 2e-3 y schedule warm-up/stable/decay, en bf16 sobre una RTX 3060 Ti durante unas 6,5 horas. En 200.000 posiciones retenidas, la primera elección de la red coincide con la mejor jugada de Stockfish en el 51,8 % de los casos, con un error cuadrático medio de valor de 0,0387 en la escala [-1, 1]. El modelo no aprendió por self-play: aprende de evaluaciones de Stockfish.

## Capacidades

- Evaluación de posiciones de ajedrez y predicción de la puntuación esperada del bando que mueve.
- Generación de jugadas mediante política con atención from-square x to-square sobre 4.096 movimientos más 72 subpromociones.
- Búsqueda MCTS con PUCT y evaluación por lotes en GPU (32 posiciones, CUDA graphs).
- Integración como motor UCI en GUIs de ajedrez (Cute Chess, Arena, BanksiaGUI) mediante `python uci.py` o `Arkonium-0.9-UCI.cmd`.
- Juego interactivo en terminal con `play.py` (blancas o negras, tiempo por jugada configurable).
- Resolución de puzzles de Lichess (90,4 % con 1.600 visitas por jugada en el set de prueba).
- No soporta tool calling, agentes, multilingüismo ni modalidades de texto, visión o audio: es un motor de ajedrez especializado.

## Casos de uso

- Análisis de partidas en GUI de ajedrez: se integra como motor UCI en Cute Chess, Arena o BanksiaGUI con `python uci.py`, permitiendo analizar posiciones con la búsqueda MCTS y obtener evaluaciones y mejores jugadas.
- Entrenamiento de jugadores: el modo `play.py` permite jugar contra el motor en terminal con tiempo por jugada configurable, útil para practicar y recibir respuestas de nivel de club fuerte.
- Investigación en RL y MCTS: el código y los pesos abiertos permiten reproducir el pipeline de entrenamiento (55,5 M posiciones, 6,5 h en RTX 3060 Ti) y experimentar con variantes de búsqueda o arquitectura.
- Resolución automática de puzzles: con 1.600 visitas por jugada resuelve el 90,4 % de un set de 1.050 puzzles de Lichess, adecuado para herramientas de entrenamiento táctico.
- Benchmarking de motores: su estimación de 2910 en la escala `UCI_Elo` de Stockfish lo convierte en referencia para comparar motores ligeros en GPU de consumo.
- Docencia y divulgación: al ser ligero (101 MB) y entrenarse en una sola GPU de consumo, sirve para explicar AlphaZero-style RL y MCTS en cursos y talleres.
- Desarrollo de bots de ajedrez para plataformas online: el motor UCI puede conectarse a servidores de ajedrez para partidas automatizadas con tiempos cortos (0,1-0,5 s por jugada).

## Benchmarks y rendimiento

Contra Stockfish 18 con `UCI_LimitStrength` (Threads 1, Hash 16 MB, 0,5 s por jugada, aperturas pareadas, máximo 200 ply tras la apertura, 96 partidas, 3 no terminadas):

| Ajuste Stockfish | Victorias | Tablas | Derrotas | Sin terminar |
|---:|---:|---:|---:|---:|
| 1800 | 12 | 0 | 0 | 0 |
| 2000 | 12 | 0 | 0 | 0 |
| 2200 | 11 | 0 | 1 | 0 |
| 2400 | 8 | 3 | 1 | 0 |
| 2600 | 9 | 3 | 0 | 0 |
| 2800 | 7 | 3 | 0 | 2 |
| 3000 | 3 | 2 | 6 | 1 |
| 3190 (máximo) | 0 | 5 | 7 | 0 |

Estimación: 2910 en la escala `UCI_Elo` de Stockfish (intervalo del 95 %: 2827-2990). Comparativa con motores anteriores de la línea, mismo protocolo:

| Motor | Estimación |
|---|---:|
| Arkon 1.0 Maximum | 1574 |
| Arkon-AoM 1.0 Maximum | 1941 |
| Arkonium 0.9 | 2910 |

Enfrentamiento directo contra Arkon-AoM 1.0 Maximum (20 partidas, 0,1 s por jugada, 10 aperturas pareadas, misma RTX 3060 Ti, cinco partidas en paralelo): Arkonium 0.9 ganó 16, empató 4 y perdió 0 (18:2). Las 16 victorias terminaron en mate; tiempo medio de pensamiento de 97 ms por jugada para Arkonium y 89 ms para Arkon-AoM; la jugada más larga de Arkonium duró 229 ms bajo carga.

Puzzles de Lichess (1.050 puzzles, 150 por banda de 400 puntos, popularidad ≥ 80 y ≥ 500 partidas):

| Rating del puzzle | Solo red (sin búsqueda) | Búsqueda, 400 visitas | Búsqueda, 1.600 visitas |
|---|---:|---:|---:|
| 400-799 | 147/150 | 150/150 | 150/150 |
| 800-1199 | 133/150 | 149/150 | 150/150 |
| 1200-1599 | 116/150 | 147/150 | 148/150 |
| 1600-1999 | 96/150 | 147/150 | 148/150 |
| 2000-2399 | 58/150 | 129/150 | 138/150 |
| 2400-2799 | 28/150 | 104/150 | 125/150 |
| 2800+ | 5/150 | 48/150 | 90/150 |
| **Total** | **583/1050 (55,5 %)** | **874/1050 (83,2 %)** | **949/1050 (90,4 %)** |

Excluyendo 11 posiciones iniciales presentes también en entrenamiento: 577/1039 (55,5 %) sin búsqueda, 866/1039 (83,3 %) con 400 visitas y 940/1039 (90,5 %) con 1.600 visitas.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso safetensors ocupa 101 MB; con evaluación por lotes de 32 posiciones y CUDA graphs, el consumo es modesto, aunque la model card no especifica una cifra exacta de VRAM.
- GPU recomendadas: RTX 3060 Ti (usada en el entrenamiento y en los benchmarks, ~1.800-2.200 visitas/s); cualquier GPU CUDA moderna debería funcionar.
- Cabe en GPU de consumo: sí, se entrenó y evaluó en una RTX 3060 Ti.
- En CPU funciona pero es mucho más débil (~130 visitas/s).
- Opciones de despliegue: script `uci.py` como motor UCI, `play.py` para terminal, y `Arkonium-0.9-UCI.cmd`; requiere Python 3.10+ y PyTorch con CUDA.
- Latencia: ~97 ms de media por jugada en el duelo a 0,1 s por jugada; jugada más larga de 229 ms bajo carga paralela.

## Comparativa con modelos similares

| Modelo | Parámetros | Búsqueda | Estimación UCI_Elo | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Arkonium 0.9 | 25,2 M | MCTS PUCT, GPU | 2910 | Apache 2.0 | Hugging Face |
| Arkon-AoM 1.0 Maximum | No disponible | No disponible | 1941 | No disponible | Línea Arkon |
| Arkon 1.0 Maximum | No disponible | No disponible | 1574 | No disponible | Línea Arkon |
| Leela Chess Zero | No disponible | MCTS (estilo AlphaZero) | No disponible en la información | No disponible | Proyecto abierto |

## Limitaciones y advertencias

- Las estimaciones de `UCI_Elo` no son ratings FIDE ni de Lichess: Stockfish calibra `UCI_Elo` contra listas de motores a controles de tiempo más largos, mientras que aquí ambos bandos juegan a 0,5 s por jugada.
- La muestra de 12 partidas por ajuste de Stockfish es pequeña; el intervalo del 95 % (2827-2990) refleja esa incertidumbre.
- Las comparaciones con Arkon 1.0 se hicieron con los motores Arkon en CPU y Arkonium en GPU, lo que introduce una diferencia de hardware.
- Aprende de evaluaciones de Stockfish, no por self-play: puede heredar sesgos o limitaciones de las evaluaciones de Lichess/Stockfish.
- En CPU el motor es mucho más débil; se recomienda encarecidamente una GPU CUDA.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni multilingüismo.
- La model card no documenta sesgos específicos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El repositorio tiene solo 49 descargas y 0 likes, por lo que la validación por parte de la comunidad es aún escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-0.9
- Dataset: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- Pesos: `arkonium-0.9.safetensors` (101 MB) + `config.json` en el repositorio
- Resultados del duelo: `results/duel-arkon-aom.json` en el repositorio
- Scripts de uso: `play.py`, `uci.py`, `Arkonium-0.9-UCI.cmd`, `requirements.txt`
