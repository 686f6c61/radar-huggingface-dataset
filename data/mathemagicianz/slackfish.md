# mathemagicianz/Slackfish

## Resumen

SlackFish es un conjunto de evaluadores de posiciones de ajedrez basados en transformers pequeños, desarrollados por el usuario mathemagicianz para el motor de ajedrez ligero [SlackFish](https://github.com/leungt30/slackfish). En lugar de generar texto, estos modelos leen un tablero codificado como una secuencia de tokens (64 tokens de casilla más tokens de enroque y turno, o 64 tokens en la variante T3 que pliega esos dos en las casillas) y predicen la evaluación de Stockfish desde la perspectiva de las blancas. El motor utiliza esas puntuaciones dentro de una búsqueda alpha-beta con búsqueda de quietud.

El repositorio agrupa catorce variantes con tamaños que van de 3,25M a 16,0M de parámetros, todas ellas transformers con arquitecturas `ChessTransformerV2`/`V3` y sesgos de atención estáticos o de tipo smolgen (inspirados en Lc0). La variante más potente y predeterminada es `SlackFishV-T3-SG64-Muon-LichessGames3M-16.0M`, entrenada con 1,73B de posiciones de partidas de Lichess analizadas entre julio y septiembre de 2026 más la base de datos de evaluaciones.

Su relevancia radica en que demuestra que un evaluador neuronal de ajedrez competitivo (en torno a 2300 Elo en el pool de bots de Lichess en blitz y bullet) cabe en menos de 0,5 GB de pesos y puede ejecutarse en GPU de consumo, integrándose en un motor de búsqueda clásico sin necesidad de grandes modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`ChessTransformerV2` / `ChessTransformerV3`), con sesgo de atención estático y, en variantes SG, sesgo smolgen dependiente de la posición |
| Parametros totales | Entre 3,25M y 16,0M según variante (16,0M en la predeterminada `T3-SG64-Muon-LichessGames3M`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 o 66 tokens de tablero (64 casillas + enroque + turno; T3 pliega enroque y turno en los tokens de casilla) |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de evaluación de ajedrez, no de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (solo pesos) + `config.json` con clase de modelo, tamaño, escala de puntuación y resumen de entrenamiento |

## Arquitectura y entrenamiento

Los modelos son transformers pequeños que procesan una secuencia de 64 o 66 tokens que representa el estado del tablero. La variante T2 usa 66 tokens (64 casillas más enroque y turno), mientras que la T3 pliega esos dos tokens adicionales dentro de los tokens de casilla, quedando en 64. Las configuraciones documentadas incluyen anchos de 384 con 8 cabezas de 48 (`T3-SG64-Muon`), 8 cabezas de 32 (`T2-H8`) o 16 cabezas de 16 (`T2-SB`). Algunas variantes incorporan un sesgo de atención estático y las etiquetadas como SG añaden un sesgo smolgen dependiente de la posición, estilo Lc0, con un coste de 1,9M de parámetros adicionales y una ralentización del 23% tanto en entrenamiento como en búsqueda con el evaluador CUDA-graph.

El entrenamiento usa datos de la base de datos de evaluaciones de Lichess (profundidad >= 20) y posiciones de partidas de Lichess analizadas, con volúmenes que van de 2M a 1,73B de posiciones según la variante. La variante principal se entrenó con el optimizador Muon y un calendario warmup-stable-decay (WSD), sin aumento por intercambio de colores porque el diseño es simétrico por construcción. La variante `T2-SB-WSD-Lichess` se entrenó con 4x RTX 4090, batch 2048, learning rate 1.2e-3 y 1 época. El objetivo de regresión es la evaluación en centipeones de Stockfish desde el punto de vista de las blancas.

## Capacidades

- Evaluación de posiciones de ajedrez: predice la puntuación de Stockfish en centipeones a partir del estado del tablero.
- Simetría de color: el diseño T3 es simétrico por construcción, lo que evita sesgos de color.
- Integración con búsqueda: las puntuaciones se usan dentro de una búsqueda alpha-beta con búsqueda de quietud en el motor SlackFish.
- Sesgo de atención posicional: variantes SG incorporan smolgen dependiente de la posición para mejorar la evaluación.
- Soporte de descarga automática: los bots de SlackFish descargan el modelo desde este repositorio en el primer uso (configurable mediante `SLACKFISH_HF_REPO`).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo: es un evaluador numérico especializado.

## Casos de uso

- Motor de ajedrez para bots en Lichess: el modelo `t2-sb-wsd-lichessgames-6.97m` alcanzó unos 2300 Elo en el pool de bots en blitz (3+2) y bullet (1+1), con búsqueda alpha-beta a profundidad 4-5, pondering, libro de aperturas y tablebases de 7 piezas; es adecuado por su bajo coste computacional y su integración directa con el motor.
- Análisis de partidas offline: evaluar posiciones extraídas de ficheros PGN para estimar quién está mejor en cada jugada, usando el modelo como evaluador estático con una ventana de 64-66 tokens.
- Entrenamiento de jugadores y estudio de errores: comparar la evaluación del modelo con la de Stockfish para identificar jugadas donde el jugador humano se desvía de la línea óptima.
- Investigación en evaluación neuronal de juegos: el repositorio documenta ablaciones controladas (smolgen, número de cabezas, número de tokens) con partidas de 256 juegos, útil como banco de pruebas reproducible para estudiar arquitecturas transformer en dominios discretos.
- Despliegue en hardware de consumo: modelos de 3,25M a 16,0M de parámetros caben en cualquier GPU moderna e incluso en CPU, lo que permite ejecutar el motor en portátiles o sistemas embebidos.
- Generación de datos sintéticos de evaluación: usar el modelo para etiquetar posiciones de forma rápida y barata en pipelines de entrenamiento de otros motores o de modelos de ajedrez.
- Comparación de variantes en producción: el repositorio incluye variantes con distintos compromisos de precisión y velocidad (por ejemplo, `t2-sg-wsd` es un 23% más lento pero gana unos 96 Elo a profundidad 2), lo que permite elegir según el presupuesto de cómputo.

## Benchmarks y rendimiento

| Modelo | Parametros | Val MAE (evaluacion-db, cp) | Val MAE (partidas, cp) | Notas |
|---|---|---|---|---|
| `T3-SG64-Muon-LichessGames3M-16.0M` | 16,0M | 83,0 | 74,5 | Predeterminado y más fuerte |
| `T3-SG64-Muon-LichessGames-16.0M` | 16,0M | 81,8 | 84,9 | Predeterminado anterior |
| `T2-SG-WSD-LichessGames-8.87M` | 8,87M | 87,5 | 88,9 | Con smolgen |
| `T2-H8-WSD-LichessGames-6.69M` | 6,69M | 95,3 | 94,7 | 8 cabezas de 32 |
| `T2-SB-WSD-LichessGames-6.97M` | 6,97M | 95,0 | 94,6 | 828M posiciones |
| `T2-SB-WSD-Lichess-6.97M` | 6,97M | 96,6 | no disponible | Solo base de evaluación |
| `T2-SB-W-Lichess-6.97M` | 6,97M | 113 / 152 / 280 (juegos / aleatorio / táctica) | no disponible | Sesgo por cabeza 66x66 |
| `T2-W-Lichess-6.41M` | 6,41M | 114 / 155 / 293 | no disponible | 409,8M posiciones |
| `T3-W-Lichess-14.4M` | 14,4M | 114 / 156 / 288 | no disponible | Más débil que T2 según el autor |
| `T2-W-All-6.41M` | 6,41M | 142 / 171 / 356 | no disponible | 16,3M posiciones con tácticas |
| `T2-W-6.41M` | 6,41M | 128 / 167 / 630 | no disponible | 13,7M posiciones |

Resultados de enfrentamientos directos documentados:

- `t2-w-lichess-6.41m` frente a `t2-w-6.41m` (profundidad 2): 126/128; unos 2255 ± 80 Elo en la escala `UCI_Elo` de Stockfish 19 a profundidad 3 con 1 s por jugada.
- `t2-sb-w-lichess-6.97m` frente a `t2-w-lichess-6.41m` (profundidad 2): 68/128 (+22 Elo).
- `t2-sb-wsd-lichessgames-6.97m` frente a `t2-sb-w-lichess-6.97m` (profundidad 2): 218/256 (unos +303 Elo).
- `t2-sb-wsd-lichessgames-6.97m` frente a `t2-sb-wsd-lichess-6.97m` (profundidad 2): 191/256 (+187 Elo).
- Ablación smolgen (`t2-sg-wsd-lichessgames-8.87m` frente a `t2-sb-wsd-lichessgames-6.97m`): 162,5/256 a profundidad 2 (+96 Elo) y 160,5/256 a tiempo igual de 0,5 s por jugada (+90 Elo); mejora el MAE de validación de 94,75 a 88,2 cp.
- Ablación 64 tokens frente a 66: 137,5/256 (+26 Elo) a profundidad 2 y 146,5/256 (+51 Elo) a tiempo igual.
- Ablación 8 cabezas frente a 16: 138/256 (+27 Elo) a profundidad 2.

En Lichess, como `slackfish-bot`, `t2-sb-wsd-lichessgames-6.97m` alcanzó 2302 en blitz y 2301 en bullet en su máximo (2302 blitz / 2296 bullet a fecha de 2026-10-16, tras 134 partidas blitz y 165 bullet), jugando contra bots de 1850-2400. Son ratings del pool de bots y no se traducen directamente a ratings humanos.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,5 GB; un modelo individual de 3,25M a 16,0M de parámetros en `safetensors` ocupa del orden de decenas de MB, por lo que cabe en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna; las variantes se entrenaron con 4x RTX 4090, pero la inferencia funciona en GPU de gama baja o incluso en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU convencionales (RTX 30/40, GTX 16xx, etc.), y también en CPU.
- Opciones de despliegue: el repositorio está pensado para usarse desde el motor SlackFish (que descarga el modelo automáticamente vía `SLACKFISH_HF_REPO`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no se publican cifras absolutas; se indica que el sesgo smolgen ralentiza la búsqueda y el entrenamiento un 23% con el evaluador CUDA-graph de SlackFish.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlackFish (`T3-SG64-Muon-LichessGames3M`) | 16,0M | 64 tokens de tablero | Val MAE 83,0 cp (evaluación-db), 74,5 cp (partidas) | No disponible | Hugging Face (mathemagicianz/Slackfish) |
| SlackFish (`T2-SB-WSD-LichessGames`) | 6,97M | 66 tokens de tablero | Val MAE 95,0 cp; ~2300 Elo en pool de bots de Lichess | No disponible | Hugging Face (mismo repo) |
| Lc0 (Leela Chess Zero) | Redes de millones de parámetros (no disponible el dato exacto en la información) | Entrada de tablero con planos | No disponible en la información | GPL (según proyecto Lc0; no confirmado en la información) | Disponible públicamente |
| Stockfish (referencia clásica) | No aplica (motor alpha-beta) | No aplica | Escala `UCI_Elo` usada como referencia | GPLv3 (según proyecto Stockfish; no confirmado en la información) | Disponible públicamente |

No se dispone de datos comparativos directos entre SlackFish y Lc0 o Stockfish en la información proporcionada, salvo la calibración de Elo frente a la escala `UCI_Elo` de Stockfish 19.

## Limitaciones y advertencias

- Licencia no especificada: el repositorio no indica licencia, por lo que el uso comercial queda sin garantías legales hasta que el autor la defina.
- Sesgo de datos: los modelos se entrenan con evaluaciones de Stockfish y partidas de Lichess, lo que puede introducir sesgos hacia el estilo de juego y el nivel de esos datos.
- Riesgo de error en posiciones fuera de distribución: el MAE de validación varía entre 74,5 y 142 cp según la variante y el conjunto (juegos, aleatorio, táctica), con errores mayores en posiciones tácticas.
- Limitación de contexto: la entrada está fija en 64 o 66 tokens de tablero; no hay información sobre el historial de la partida ni sobre reglas como repetición o 50 movimientos, que deben gestionarse en el motor.
- Ratings de bots: los ~2300 Elo en Lichess corresponden al pool de bots y no son comparables con ratings humanos.
- Rendimiento dependiente de la búsqueda: el modelo es un evaluador estático; su fuerza real depende de la búsqueda alpha-beta, la búsqueda de quietud, el libro de aperturas y las tablebases del motor.
- Coste de smolgen: las variantes SG son un 23% más lentas en búsqueda y entrenamiento con el evaluador CUDA-graph.
- Variante T3-W más débil: el propio autor indica que `t3-w-lichess-14.4m` es más débil que la variante T2 equivalente pese a tener más parámetros.
- Sin cuantizaciones documentadas: no se ofrecen versiones cuantizadas ni formatos alternativos a `safetensors`.

## Enlaces

- Hugging Face: https://huggingface.co/mathemagicianz/Slackfish
- Repositorio del motor SlackFish: https://github.com/leungt30/slackfish
- Bot en Lichess: https://lichess.org/@/slackfish-bot
