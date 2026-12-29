# justanurag/ashLM-chess

## Resumen

ashLM-chess es un modelo de lenguaje de 1.680 millones de parametros entrenado desde cero por Anurag (@oganuragmaurya) y afinado para una unica tarea: elegir jugadas de ajedrez a partir de una posicion descrita en formato FEN. Recibe la posicion como texto (cuatro campos FEN) y responde con una jugada en notacion UCI, como `f1b5`, sin busqueda ni arbol de variantes: la jugada sale directamente de la red neuronal.

Es un finetune de ashLM-base, un modelo de lenguaje base del mismo autor que, antes de este entrenamiento, generaba 0 jugadas legales en 40 posiciones. El modelo se entrena en tres fases: dos fases supervisadas con jugadas de Stockfish extraidas de Lichess (5M posiciones y luego 4,4M, la mitad de ellas puzzles) y una fase final de aprendizaje por refuerzo con GRPO simplificado. Todo el pipeline (3 horas aproximadamente) se ejecuto en una sola GPU H100.

Su relevancia es doble: es un ejemplo reproducible y de bajo coste de como un modelo fundacional pequeno adquiere una habilidad de dominio muy concreta mediante RL con recompensas verificables, y sirve como referencia metodologica para experimentos de RL sobre modelos from-scratch. En su benchmark de 200 posiciones held-out obtiene una puntuacion de habilidad de 68, por debajo de GPT-6.3 Astra y Claude Opus 5.6 (87 cada uno) pero cerca de un Stockfish limitado a 1320 Elo (78).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio de ashLM (no cargable con `transformers`) |
| Parametros totales | 1.681.786.938 (aprox. 1,68B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 72 tokens exactos (4 campos FEN + token de inicio de asistente, con padding a la izquierda con el token bos) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (prompt FEN + jugada UCI); no se ha probado con texto ordinario |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,2 GB |
| Modelo base | justanurag/ashLM-base (finetune) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

ashLM-chess utiliza la arquitectura propia de ashLM, un transformer definido en el repositorio `justanuragmaurya/ashLM`, con implementacion distinta de la de `transformers` (el propio autor indica que `transformers` no puede cargarlo). El prompt es estricto: exactamente 72 tokens correspondientes a los cuatro primeros campos FEN (tablero, lado a mover, enroque, al paso), seguidos de `<|assistant_start|>` con padding a la izquierda mediante el token bos; el modelo responde con la jugada en UCI y `<|assistant_end|>`. No se entreno con ningun otro formato.

El entrenamiento consta de tres etapas. La primera, supervisada, usa 5 millones de posiciones con la mejor jugada de Stockfish extraidas de las evaluaciones de Lichess. La segunda anade 4,4 millones de posiciones, 2,2 millones de ellas procedentes de puzzles de Lichess y otras 2,2 millones ordinarias. La tercera aplica una variante simplificada de GRPO durante 1.100 pasos de 256 posiciones: se prueban 8 jugadas por posicion y cada una recibe como recompensa su puntuacion de Stockfish relativa a la media del propio modelo; las jugadas ilegales penalizan con -0,5. El optimizador fue Muon para matrices y AdamW para embeddings en las fases supervisadas, y el RL solo actualiza los bloques del transformer. Se eliminaron del conjunto de entrenamiento las posiciones del benchmark, sus imagenes especulares y posiciones posteriores de las mismas partidas.

## Capacidades

- Eleccion de jugadas de ajedrez a partir de una posicion en FEN, devolviendo una jugada en notacion UCI.
- Salida de una sola jugada por posicion, sin razonamiento intermedio ni busqueda.
- Generacion de jugadas legales con ayuda externa: el script `chess_move.py --legal` filtra la salida y permite solo jugadas legales (recomendado para partidas).
- Optimizacion de inferencia en GPU NVIDIA, GPU de Apple o CPU.
- Sin capacidades de vision, audio, tool calling ni agentes.
- No se ha probado en texto ordinario ni en formato de prompt distinto al especificado.

## Casos de uso

- Clasificacion de posiciones en bases de datos de ajedrez: dado un FEN de Lichess, obtener una jugada candidata sin invocar un motor de busqueda. Adecuado para extraer jugadas plausibles de un historico de partidas a bajo coste.
- Generacion de datos sinteticos etiquetados para entrenar heuristicas o modelos de ajedrez: el modelo produce una jugada de referencia por posicion, susceptible de compararse con Stockfish para filtrar calidad.
- Evaluacion de calidad de posiciones de puzzles: comparar la jugada propuesta por ashLM-chess con la solucion del puzzle para construir un benchmark propio.
- Asistente de analisis superficial para principiantes: el script con `--legal` puede integrarse en una interfaz que sugiera una jugada, con la advertencia de que no piensa ni busca.
- Experimentos de investigacion sobre aprendizaje por refuerzo con recompensas verificables: usar el pipeline del repositorio para reproducir GRPO sobre un dominio concreto sin disponer de infraestructura de gran escala (3 horas en una H100).
- Juego automatico offline (bot basico): combinando `chess_move.py --legal` con la libreria `python-chess` para partidas de bajo nivel, dado que el modelo acaba de 100% legal en el benchmark cuando se le asiste.

## Benchmarks y rendimiento

Resultados en 200 posiciones held-out de partidas reales de Lichess (50 de apertura, 50 de mediojuego, 50 tacticas, 50 finales). Escala de habilidad: 100 corresponde a la eleccion de Stockfish en todas las posiciones; 0 a jugadas legales aleatorias. Una jugada ilegal pierde la puntuacion de la posicion. Ningun modelo recibio la lista de jugadas legales.

| Modelo | Habilidad (rango 95%) | Apertura | Mediojuego | Tactica | Final | Legales |
|---|---|---|---|---|---|---|
| GPT-6.3 Astra, esfuerzo medio | 87 (81 a 92) | 85 | 69 | 97 | 86 | 99% |
| Claude Opus 5.6, esfuerzo medio | 87 (81 a 92) | 91 | 70 | 91 | 91 | 98% |
| Stockfish limitado a Elo 1320 | 78 (73 a 83) | 81 | 79 | 73 | 88 | 100% |
| ashLM-chess | 68 (60 a 75) | 77 | 58 | 66 | 75 | 100% |

Contribucion de cada etapa (posiciones de validacion independientes: 2.950 ordinarias y 1.992 de puzzles):

| Etapa | Ordinarias | Tacticas | Benchmark |
|---|---|---|---|
| Supervisado, 5M posiciones | 57,9 | no medido | 55 |
| + supervisado, 4,4M posiciones (mitad puzzles) | 60,5 | 69,8 | 66 |
| + RL (este modelo) | 65,5 | 69,5 | 68 |

El autor advierte que las cifras de validacion estan ligeramente optimistas porque la seleccion del checkpoint final se hizo con esas mismas posiciones, y que los resultados por categoria son aproximados al tener solo 50 posiciones por grupo. No se han publicado resultados de benchmarks tipicos de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,4 GB para pesos de 1,68B, mas overhead de activaciones (el contexto es de 72 tokens, por lo que el overhead es minimo).
- Una sola GPU H100 fue suficiente para 3 horas de entrenamiento (fases supervisadas + RL) segun el autor.
- Modelo perfectamente ejecutable en GPU de consumo: RTX 4090, RTX 3090, tarjetas con 8 GB o mas en fp16 y menos de 4 GB en cuantizacion de 8 bits. En GPU de Apple se ejecuta con el backend del repo; en CPU tambien es viable por su tamano.
- Opciones de despliegue: el repositorio oficial `justanuragmaurya/ashLM` (script `chess_move.py`, con `uv`), `transformers` no puede cargarlo, y no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Habilidad en benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ashLM-chess | 1,68B | 72 tokens (formato FEN estricto) | 68 (60 a 75) | Apache 2.0 | Hugging Face, repo propio de codigo |
| GPT-6.3 Astra (esfuerzo medio) | No disponible | No disponible | 87 (81 a 92) | Propietaria | API/servicio cerrado |
| Claude Opus 5.6 (esfuerzo medio) | No disponible | No disponible | 87 (81 a 92) | Propietaria | API/servicio cerrado |
| Stockfish limitado a Elo 1320 | No disponible | No aplica | 78 (73 a 83) | GPL-3.0 (Stockfish) | Motor open source |

Comparativa con otros modelos de ajedrez open source del mismo rango de parametros: no disponible en la informacion proporcionada. A diferencia de los modelos frontier, ashLM-chess consume mucho menos presupuesto y es ejecutable en local, pero no puede razonar antes de responder.

## Limitaciones y advertencias

- Aproximadamente 1 de cada 50 respuestas es una jugada ilegal (98,2% legales en 2.000 posiciones de validacion); la tasa sube a 1 de cada 9 cuando el rey esta en jaque.
- Comete errores graves: perdio 20 o mas puntos de probabilidad de victoria en 35 de las 200 posiciones del benchmark.
- Solo ve la posicion actual; no puede evitar tablas por repeticion ni considerar el historial de la partida.
- No se ha evaluado en partidas completas, solo en posiciones individuales.
- Entrenado solo para el formato de prompt de 72 tokens descrito; cualquier otro formato dara resultados impredecibles.
- Solo ajedrez: no se ha probado en texto ordinario pese a ser un modelo de lenguaje; su uso fuera del dominio para el que fue afinado no esta justificado.
- Requiere `--legal` en modo juego para filtrar salidas ilegales.
- Benchmarks por categoria con 50 posiciones por grupo y una seleccion de checkpoint que introduce sesgo optimista en la validacion.
- Licencia Apache 2.0 permisiva para uso comercial; los datos de entrenamiento de Lichess son CC0, por lo que no hay restriccion de datos derivada.
- El autor y el modelo tienen 0 descargas y 0 likes en el Hub: ausencia total de validacion por la comunidad y de feedback de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justanurag/ashLM-chess
- Modelo base: https://huggingface.co/justanurag/ashLM-base
- Codigo de entrenamiento y benchmark: https://github.com/justanuragmaurya/chess-bench
- Codigo del modelo: https://github.com/justanuragmaurya/ashLM
- Evaluaciones de Lichess: https://database.lichess.org/#evals
- Puzzles de Lichess: https://database.lichess.org/#puzzles
- Perfil del autor en X: https://x.com/oganuragmaurya
