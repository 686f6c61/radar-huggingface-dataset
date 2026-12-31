# Arisp/chess-pgn-strong

## Resumen

chess-pgn-strong es un transformer decoder-only de 51 millones de parametros, a nivel de caracter, desarrollado por Arisp, que juega al ajedrez escribiendo el texto PGN de la partida. El modelo lee el historial de jugadas como una cadena de caracteres (`;1.e4 e5 2.Nf3 ...`) y genera la siguiente jugada en notacion algebraica estandar (SAN), sin recibir nunca un tablero ni las reglas del juego.

Su entrenamiento se realizo exclusivamente con partidas de Lichess en las que ambos jugadores tenian una puntuacion de 2400 o superior: 10 millones de partidas (4,82 mil millones de caracteres) y 5.000 partidas de validacion. Sigue la formulacion del articulo *Transcendence: Generative Models Can Outperform The Experts That Train Them* (Zhang et al., NeurIPS 2024).

Es relevante como ejemplo empirico de que un modelo generativo caracter a caracter puede aproximar el nivel de expertos humanos en un dominio de reglas estrictas sin supervision explicita de esas reglas, y como pieza para experimentos de imitacion de estilo, modelado de secuencias simbolicas y evaluacion de alucinacion estructural en dominios formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, a nivel de caracter |
| Parametros totales | 50.997.248 (aproximadamente 51 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 caracteres |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el dominio es PGN/SAN; vocabulario de 33 caracteres) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

Detalles de configuracion: 16 capas, dimension de modelo d=512, 8 cabezas de atencion, MLP con activacion ReLU, embeddings posicionales aprendidos. Tamano del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con d=512 y 8 cabezas, MLP de ReLU y embeddings posicionales aprendidos, con una ventana de 1.024 caracteres. El entrenamiento usa entropia cruzada de siguiente caracter sobre ventanas de 1.024 caracteres que siempre comienzan al inicio de una partida, con 128 ventanas (131.072 caracteres) por paso.

Los datos son partidas estandar con rating de Lichess entre marzo de 2023 y junio de 2025 (28 meses), ordenadas de mas reciente a mas antigua, con ambos jugadores por encima de 2400 y reloj inicial de al menos 180 segundos: 10.000.000 partidas de entrenamiento y 5.000 de validacion. Las tablas se conservan y se excluyeron 22 partidas que son origen de problemas de Lichess en los conjuntos de evaluacion. El formato es una partida por linea: `;` + movetext SAN + resultado.

Optimizacion con AdamW (betas 0,9/0,95, weight decay 0,1), learning rate inicial 2e-4 tras 2.000 pasos de warmup, decaimiento coseno hasta 2e-5 en 200.000 pasos, precision bf16 y una unica GPU NVIDIA B200. Tras completar los 200.000 pasos del programa original se aplicaron tres etapas de fine-tuning con optimizer nuevo y parada temprana: picos de 5e-5 (mejor a los 500 pasos), 2e-5 (mejor a los 1.000) y 1e-5 con 20.000 pasos de warmup (mejor a los 18.500). En total, 220.000 pasos de optimizacion en la ruta al checkpoint publicado (246.500 ejecutados), aproximadamente 6,0 pasadas sobre los caracteres de entrenamiento. La perdida en validacion se midio cada 500 pasos con parada temprana tras 16 evaluaciones sin mejora, contadas a partir de la primera epoca.

## Capacidades

- Generacion de jugadas de ajedrez en formato PGN/SAN, caracter a caracter, condicionada por el historial completo de la partida.
- Modelado de secuencias simbolicas de dominio formal sin conocimiento explicito de las reglas.
- Capacidad de imitacion de estilo y nivel de juego de jugadores con rating 2400+ (incluidos sus errores).
- Generacion controlada por temperatura: a temperatura 0 (greedy) la jugada top coincide con la jugada real en el 53,3% de las posiciones de partidas 2400+; con muestreo se obtiene diversidad.
- Limitaciones de tool calling, function calling, agentes, vision, audio y capacidades multilingues: no disponibles (el modelo esta restringido al vocabulario PGN de 33 caracteres).
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Aprendizaje de estilo por rating: dado un prefijo de partida de un jugador concreto, el modelo predice la siguiente jugada de forma coherente con su nivel, util para analizar preferencias de apertura o repertorios.
- Generacion de partidas sinteticas de alto nivel: muestrear partidas completas condicionadas por una apertura para construir datasets aumentados o generar material de entrenamiento para modelos auxiliares.
- Investigacion sobre generalizacion sin reglas: usar el modelo como banco de pruebas para estudiar si un transformer a nivel de caracter aprende la legalidad del ajedrez solo a partir de texto.
- Evaluacion de alucinacion en dominios formales: medir la tasa de jugadas ilegales (0,30% en posiciones 2400+ con decoding greedy, 1,03% con muestreo T=1) como metrica de consistencia estructural.
- Clasificacion y puntuacion de sorpresa: calcular la sorpresa media de cada jugada (1,40 nats en partidas 2400+, 1,99 nats en partidas 1000-1300) para detectar errores o anomalias en partidas enviadas a analisis.
- Autocompletado de PGN en herramientas de estudio ajedrecistico: sugerir la siguiente jugada en notacion SAN dentro de editores o cuadernos de estudio, con reintento por muestreo cuando la jugada sugerida es ilegal.
- Investigacion comparativa de arquitecturas: contrastar el modelo de caracteres con su gemelo que lee una jugada a la vez (chess-pgn-strong-twin) y con la variante debil (chess-pgn-weak) para medir el efecto de la representacion y del nivel de los datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida en validacion | 0,3622 bits por caracter (5.000 partidas reservadas) |
| Coincidencia top-1 (greedy) con la jugada jugada, partidas 1000-1300 | 42,6% |
| Coincidencia top-1 (greedy) con la jugada jugada, partidas 2400+ | 53,3% |
| Sorpresa media de la jugada jugada (partidas 1000-1300) | 1,99 nats |
| Sorpresa media de la jugada jugada (partidas 2400+) | 1,40 nats |
| Jugadas ilegales, top-1 greedy (1000-1300) | 0,87% |
| Jugadas ilegales, top-1 greedy (2400+) | 0,30% |
| Jugadas ilegales, muestreo T=1 (1000-1300) | 2,03% |
| Jugadas ilegales, muestreo T=1 (2400+) | 1,03% |

Las metricas de coincidencia y sorpresa se calcularon sobre 20.000 posiciones reservadas (10.000 de cada banda de rating); las de jugadas ilegales, sobre 3.000 posiciones por banda. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, Elo) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: viable; el modelo tiene 51 M de parametros y 0,4 GB de pesos en safetensors, y la generacion se hace caracter a caracter sobre ventanas de hasta 1.024 tokens. La model card muestra un ejemplo de uso con `dev="cpu"`.
- VRAM estimada en GPU: por debajo de 1 GB en fp32 en configuracion de inferencia sin estados adicionales, dado el tamano del modelo.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo RTX 3060, RTX 4090) sobra para la ventana de 1.024 caracteres; el entrenamiento original se ejecuto en una NVIDIA B200.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: el modelo se distribuye con codigo propio (`pgn_model.PGNTransformer` y `generate_moves`) y pesos safetensors cargados con la libreria de PyTorch; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota operativa: `generate_moves` escribe caracteres hasta un espacio y los analiza como SAN; a temperatura 0 el reintento repite los mismos caracteres, por lo que en renuncias por jugada ilegal conviene muestrear con temperatura mayor que 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Representacion | Datos de entrenamiento | Licencia | Coincidencia top-1 (2400+) |
|---|---|---|---|---|---|---|
| chess-pgn-strong (este) | 51 M | 1.024 caracteres | PGN caracter a caracter | Partidas 2400+ | MIT | 53,3% |
| chess-pgn-strong-twin | 51 M (misma configuracion) | No disponible | PGN una jugada a la vez | Las mismas partidas 2400+ | MIT | No disponible |
| chess-pgn-weak | No disponible | No disponible | PGN caracter a caracter | Partidas 1000-1300 | MIT | No disponible |
| chess-board-strong | No disponible | No disponible | Tablero (posicion actual) | Partidas 2400+ | MIT | No disponible |

La galeria del autor incluye ademas variantes de tablero entrenadas con self-play (chess-board-strong-rl, chess-board-weak-rl), una segunda semilla de tablero (chess-board-strong-twin) y modelos de 5 epocas. No se dispone de comparaciones con motores de ajedrez clasicos ni con modelos de lenguaje de proposito general en la informacion proporcionada.

## Limitaciones y advertencias

- Genera jugadas ilegales: no dispone de representacion del tablero y solo infiere la posicion del historial de jugadas; la tasa de ilegalidad es del 0,30% con decoding greedy y del 1,03% con muestreo T=1 en posiciones 2400+.
- Ventana de contexto de 1.024 caracteres: a partir aproximadamente de la jugada 80-100 el inicio de la partida deja de caber, el modelo pierde la posicion y la coincidencia de jugadas cae a la mitad. El entrenamiento nunca mostro caracteres mas alla de los primeros 1.024 de cada partida.
- No es un motor de ajedrez: imita a jugadores de una banda de rating concreta, incluidos sus errores.
- Sesgos de dominio: aprende la distribucion de aperturas, tiempos y estilos de Lichess 2400+ filtrados por reloj inicial de al menos 180 segundos, por lo que puede no generalizar a otros formatos temporales o plataformas.
- La licencia MIT permite uso comercial, pero el modelo no ofrece garantias de correccion en partidas reales; cualquier uso que dependa de la legalidad de la jugada debe validar la salida con una libreria como python-chess.
- Idiomas y aplicaciones fuera del PGN no estan soportados (vocabulario de 33 caracteres).
- No se han publicado evaluaciones de sesgo, seguridad ni de rendimiento en Elo contra motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-strong
- Gemelo que lee una jugada a la vez: https://huggingface.co/Arisp/chess-pgn-strong-twin
- Variante entrenada con jugadores 1000-1300: https://huggingface.co/Arisp/chess-pgn-weak
- Variante de tablero (strong): https://huggingface.co/Arisp/chess-board-strong
- Variante de tablero (weak): https://huggingface.co/Arisp/chess-board-weak
- Variante de tablero, segunda semilla: https://huggingface.co/Arisp/chess-board-strong-twin
- Variante de tablero con self-play (strong): https://huggingface.co/Arisp/chess-board-strong-rl
- Variante de tablero con self-play (weak): https://huggingface.co/Arisp/chess-board-weak-rl
- Modelo de tablero de 5 epocas: https://huggingface.co/Arisp/chess-board-strong-5ep
- Modelo de tablero de 5 epocas que predice la replica: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- Articulo de referencia: *Transcendence: Generative Models Can Outperform The Experts That Train Them* (Zhang et al., NeurIPS 2024); enlace no disponible en la informacion proporcionada.
