# Arisp/chess-pgn-1000-1300-rl

## Resumen

`Arisp/chess-pgn-1000-1300-rl` (ahora denominado en su model card como `chess-pgn-weak-rl`) es un transformer a nivel de caracter que juega al ajedrez leyendo la partida en formato PGN como texto plano, un caracter cada vez. Lo desarrolla el usuario Arisp y deriva por fine-tuning de `Arisp/chess-pgn-weak`, un modelo entrenado exclusivamente con partidas de Lichess de jugadores con Elo entre 1000 y 1300.

El problema que aborda es el de generar movimientos plausibles y humanos dentro de una banda de nivel concreta, en lugar de aspirar a fuerza de motor. Para ello aplica imitación ponderada por resultado sobre 8.026.368 partidas humanas de esa banda: en cada partida decisiva el modelo se sitúa en el lado ganador y solo recibe pérdida sobre los movimientos del ganador, con una penalización KL de 0,01 frente al modelo base para no alejarse de la distribución humana original.

Es relevante ahora porque ejemplifica una línea de trabajo de "behavior cloning con recompensa de resultado sin self-play ni motor", útil para estudiar modelado de estilo humano, generación de partidas realistas y evaluación de modelos de lenguaje sobre dominios estructurados. Arquitectura transformer, 50.997.248 parámetros totales, contexto de 1.024 caracteres, licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de caracter (character-level PGN) |
| Parametros totales | 50.997.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (dominio restringido a notacion PGN de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) con `config.json` |

## Arquitectura y entrenamiento

Transformer a nivel de carácter que procesa la secuencia PGN completa de la partida como texto (numeración de jugadas y notación algebraica abreviada) y predice el siguiente carácter del movimiento. Los pesos ocupan 50.997.248 parámetros, el repositorio pesa 0,4 GB y el modelo base es `Arisp/chess-pgn-weak`, del que hereda arquitectura, ficheros y modo de uso; solo cambian los pesos.

El fine-tuning es offline y sin self-play, sin motor y sin rollouts. Se usa un único pase sobre 8.026.368 partidas de la banda 1000-1300 que terminaron de forma normal (excluyendo tiempos agotados, abandonos y violaciones de reglas). En cada partida decisiva el modelo asume el papel del ganador y se aplica entropía cruzada de siguiente carácter únicamente sobre los movimientos del ganador; los movimientos del perdedor y la numeración actúan como contexto. En partidas tablas el modelo toma un bando aleatorio con peso 0,5. Se añade 0,01 × KL(policy || modelo de partida) sobre los mismos caracteres para mantenerse cerca de la distribución humana. Optimizador AdamW, learning rate 1e-05, 256 partidas por paso. Al desplazar masa de probabilidad únicamente hacia movimientos jugados por humanos, el modelo no puede aprender jugadas que ningún humano haría dentro de esa banda.

## Capacidades

- Generacion de movimientos legales en notacion algebraica abreviada (SAN) a partir del historial PGN de la partida; la salida puede ser `None` si los 5 intentos de generacion resultan ilegales.
- Modelado de estilo humano de la banda 1000-1300, con errores y despistes propios de ese nivel.
- Seleccion de movimientos por top-k y control de temperatura de muestreo (0.001, 0.01, 0.1, 1 en la evaluacion publicada).
- Contexto de 1.024 caracteres, suficiente para partidas de aproximadamente 80-100 jugadas.
- Sin vision de tablero ni estado posicional estructurado: la posicion se infiere solo del historial de movimientos.
- No dispone de tool calling, function calling, modo de razonamiento explícito ni capacidades de agente multi-paso.
- Capacidades multilingues no disponibles: el dominio es exclusivamente notacion PGN.

## Casos de uso

- Generacion de partidas de entrenamiento para bots de nivel intermedio: el modelo produce secuencias de jugadas humanas plausibles en la banda 1000-1300, útiles para poblar datasets de comportamiento antes de entrenar agentes.
- Simulacion de jugadores humanos en estudios de estilo: dado que el entrenamiento pondera hacia movimientos ganadores dentro de las líneas humanas, sirve para analizar cómo cambia el estilo sin salir del repertorio humano.
- Aplicaciones educativas de ajedrez: generar variantes comentadas a partir de un PGN real para ilustrar decisiones típicas de jugadores de club (1000-1300 Elo), en un contexto de 1.024 caracteres.
- Evaluacion y benchmarking de modelos de lenguaje sobre dominios estructurados: la tarea de completar PGN es un test reproducible de modelado de secuencias largas con validez formal, y el repositorio incluye `eval.py` para replicarlo.
- Investigacion sobre imitacion ponderada por resultado sin motor: es un caso de estudio mínimo (50,9 M de parámetros, licencia MIT) para comparar behavior cloning puro frente a weighted imitation con regularizacion KL.
- Prototipado de analizadores de partidas: el modelo puede usarse para generar continuaciones de partidas de club y medir la desviación respecto a un motor, lo que permite calibrar heurísticas de deteccion de errores.
- Integracion en pipelines de generacion de datos sinteticos: la inferencia por CPU con `generate_moves` y `temperature=0.0` permite loteado de partidas para data augmentation documental, aunque con el límite de contexto de 1.024 caracteres.

## Benchmarks y rendimiento

Evaluacion con `eval.py` (rama `archive` del repositorio AriSpiesberger/Memorize). Partidas contra los niveles 1, 3, 5, 7 y 8 de Stockfish de Lichess (Fairy-Stockfish), 100 partidas por nivel desde 50 aperturas; Glicko-2 calibrado sobre los niveles 1, 3 y 5 (intervalo de confianza del 95%: aproximadamente ±74).

| Temperatura | chess-pgn-weak | Este modelo | Cambio |
|---|---|---|---|
| 0.001 | 1489 | 1619 | +130 |
| 0.01 | 1493 | 1584 | +91 |
| 0.1 | 1405 | 1532 | +127 |
| 1 | 996 | 1179 | +182 |

Puzzles de Lichess con su historial de partida, 2.000 por cada nivel de rating (1050, 2400, 2600, 2800); rating de puzzles:

| Temperatura | chess-pgn-weak | Este modelo |
|---|---|---|
| 0.001 | 1212 | 1291 |
| 0.01 | 1209 | 1291 |
| 0.1 | 1213 | 1289 |
| 1 | 1024 | 1098 |

Similitud humana: posiciones held-out de partidas de esta banda, temperatura 0.001; frecuencia con la que el movimiento humano aparece en top-1, top-3 y top-5, y puntuación esperada perdida frente al mejor movimiento de Stockfish (profundidad 12):

| | top-1 | top-3 | top-5 | perdida vs mejor |
|---|---|---|---|---|
| chess-pgn-weak | 52,1% | 75,7% | 85,5% | 5,57% |
| Este modelo | 51,6% | 76,1% | 85,8% | 5,22% |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de los pesos publicados: no disponible; el repositorio pesa 0,4 GB y el modelo tiene 50,997 M de parámetros, por lo que cabe ampliamente en memoria de GPU consumer (en FP32 supone unos 204 MB de pesos, más el estado del autómata de caracteres y caché de contexto).
- GPU recomendadas: no se requiere GPU; la model card muestra el ejemplo en `dev="cpu"` y el tamaño del modelo hace que cualquier GPU consumer (RTX 3060 o superior, incluso gamas integradas) sea sobrada.
- Cabe en GPU consumer: sí, con una estimación de menos de 1 GB de VRAM en inferencia por FP32 o BF16 a partir del tamaño de pesos.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y el código `pgn_model.py` del propio repositorio (`snapshot_download` de `huggingface_hub`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada en el Hub es `pytorch`.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Arisp/chess-pgn-1000-1300-rl` (este) | 50,997 M | 1.024 caracteres | PGN a nivel de caracter, fine-tuning ponderado por resultado | MIT | Hugging Face |
| `Arisp/chess-pgn-weak` | misma arquitectura (pesos distintos) | 1.024 caracteres | PGN a nivel de caracter entrenado imitación pura sobre 1000-1300 | MIT | Hugging Face |
| `Arisp/chess-pgn-strong` | no disponible | no disponible | PGN a nivel de caracter sobre jugadores 2400+ | no disponible | Hugging Face |
| `Arisp/chess-board-weak` | no disponible | no disponible | Variante que ve la posición actual en tablero | no disponible | Hugging Face |
| `Arisp/chess-board-weak-rl` | no disponible | no disponible | Variante de tablero tras self-play | no disponible | Hugging Face |

La comparativa directa publicada es contra `chess-pgn-weak` (tablas de seccion de benchmarks): este modelo gana entre 91 y 182 puntos de Glicko según temperatura y 74-79 puntos de rating en puzzles, manteniendo la similitud humana (top-1 51,6% frente a 52,1%) y reduciendo la pérdida frente al mejor movimiento de Stockfish de 5,57% a 5,22.

## Limitaciones y advertencias

- Alucinacion de formalidad: el modelo infiere la posicion solo del historial de movimientos y ocasionalmente produce jugadas ilegales; el helper `generate_moves` devuelve `None` si los 5 intentos resultan ilegales.
- Contrato de contexto: a partir de las 80-100 jugadas la partida deja de caber en los 1.024 caracteres de ventana.
- Fuerza acotada: juega como un jugador fuerte de su banda, con despistes incluidos; no es un motor de ajedrez ni debe usarse como oraculo de mejor jugada.
- Sesgo de entrenamiento: la recompensa es el resultado de la partida y el modelo solo recibe pérdida sobre los movimientos del ganador, por lo que las líneas que el modelo considera preferentes están sesgadas hacia partidas humanas 1000-1300 que terminaron en victoria; el repertorio de aperturas y variantes fuera de ese corpus no está cubierto.
- Concentración de masa en el bando ganador con regularización KL de 0,01: se desconoce el efecto sobre posiciones defensivas y finales, y no hay evaluación publicada de estabilidad a temperaturas bajas con prompts atípicos.
- Licencia MIT, sin restricciones conocidas de uso comercial, pero sin garantía de exactitud ajedrecística ni de adecuación a producción crítica.
- Datos de idiomas y de pipeline no disponibles en el Hub; no se debe asumir soporte fuera de notación PGN.
- Reputación limitada: 39 descargas y 0 likes en el momento de la consulta, con un único autor manteniendo el ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-1000-1300-rl
- Modelo base `chess-pgn-weak`: https://huggingface.co/Arisp/chess-pgn-weak
- Script de evaluacion `eval.py`: https://github.com/AriSpiesberger/Memorize/blob/archive/chess_beyond/transcend/pgn/eval.py
- Script de entrenamiento `rl_pgn_games.py`: https://github.com/AriSpiesberger/Memorize/blob/archive/chess_beyond/transcend/pgn/rl_pgn_games.py
- Repositorio AriSpiesberger/Memorize: https://github.com/AriSpiesberger/Memorize
- `chess-board-strong`: https://huggingface.co/Arisp/chess-board-strong
- `chess-board-weak`: https://huggingface.co/Arisp/chess-board-weak
- `chess-board-strong-twin`: https://huggingface.co/Arisp/chess-board-strong-twin
- `chess-board-strong-rl`: https://huggingface.co/Arisp/chess-board-strong-rl
- `chess-board-weak-rl`: https://huggingface.co/Arisp/chess-board-weak-rl
- `chess-board-strong-5ep`: https://huggingface.co/Arisp/chess-board-strong-5ep
- `chess-board-strong-5ep-reply`: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- `chess-pgn-strong`: https://huggingface.co/Arisp/chess-pgn-strong
- `chess-pgn-strong-twin`: https://huggingface.co/Arisp/chess-pgn-strong-twin
- `chess-pgn-weak-twin`: https://huggingface.co/Arisp/chess-pgn-weak-twin
- `chess-pgn-strong-seed1`: https://huggingface.co/Arisp/chess-pgn-strong-seed1 (enlace truncado en la model card)
