# Arisp/chess-pgn-strong-twin

## Resumen

chess-pgn-strong-twin es un transformer decoder-only de 52,6 millones de parametros desarrollado por Arisp que modela partidas de ajedrez directamente a nivel de jugada: recibe la secuencia de movimientos en notacion UCI y predice el siguiente movimiento de la partida. Es el gemelo del modelo de caracteres chess-pgn-strong: misma arquitectura, mismos datos y misma receta de entrenamiento, pero con tokenizacion de una jugada por token en lugar de un caracter por token.

El modelo se entreno exclusivamente con partidas de Lichess en las que ambos jugadores tenian una puntuacion superior a 2400, sin mostrar nunca un tablero ni las reglas del juego. El espacio de vocabulario cubre 1.972 tokens: los pares origen-destino legales para dama y caballo, 176 promociones, el token de inicio de partida y los tres resultados posibles (1-0, 0-1, 1/2-1/2). La legalidad de los movimientos se aprende de forma implicita a partir de las partidas.

Su relevancia reside en que permite estudiar el modelado de lenguajes hacia adelante sobre un dominio cerrado y con reglas rigidas (el ajedrez), comparando representaciones alternativas (caracteres frente a jugadas) con un control experimental casi perfecto. Con 10 millones de partidas de entrenamiento y una perdida en held-out de 1,3682 nats por token, es un banco de pruebas reproducible para tecnicas de tokenizacion, scaling y evaluacion de modelos autoregresivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: 16 capas, d=512, 8 cabezas, MLP con ReLU, posiciones aprendidas |
| Parametros totales | 52.552.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 184 jugadas |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16/fp32; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica / no disponible (dominio de jugadas UCI y resultados de partida) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, repo de 0,2 GB) y configuracion JSON (`config.json`) |

## Arquitectura y entrenamiento

Transformer decoder-only con 16 capas, dimension de modelo 512, 8 cabezas de atencion, MLPs con activacion ReLU y embeddings posicionales aprendidos. La ventana de contexto es de 184 jugadas, seleccionada para que contenga aproximadamente el mismo numero de partidas (~270) que la ventana de 1.024 caracteres del modelo de caracteres. El vocabulario de 1.972 tokens comprende 1.792 pares origen-destino alcanzables por dama o caballo (incluido el enroque como e1g1), 176 promociones, el token `;` de inicio de partida y los resultados `1-0`, `0-1` y `1/2-1/2`. No hay enmascaramiento de tokens: el modelo predice sobre los 1.972 y aprende la legalidad de las jugadas a partir de los datos.

El entrenamiento usa exactamente las mismas partidas y en el mismo orden que el modelo de caracteres: 10.000.000 de partidas de entrenamiento y 5.000 reservadas (Lichess, marzo de 2023 a junio de 2025, ambos jugadores con rating 2400+, tiempo base >= 180 s, tablas incluidas), con una media de 88,4 jugadas por partida. Se optimiza entropia cruzada de siguiente token sobre ventanas que comienzan al inicio de cada partida, 128 ventanas por paso. Optimizador AdamW (betas 0,9/0,95, weight decay 0,1), learning rate 2e-4 tras 2.000 pasos de calentamiento y decaimiento coseno hasta 2e-5 en 200.000 pasos, en bf16 sobre una H100. Posteriormente se aplican tres etapas de ajuste fino con optimizador nuevo y parada temprana (picos de learning rate de 5e-5, 2e-5 y 1e-5, esta ultima tras 20.000 pasos de calentamiento). El checkpoint publicado corresponde a la ultima etapa, tras 213.500 pasos de optimizador.

Perdida en held-out (nats por token) por etapa:

| Etapa | Mejor tras (pasos) | Perdida held-out |
|---|---|---|
| base | 199.500 | 1,3801 |
| ft1 | 500 | 1,3767 |
| ft2 | 1.000 | 1,3749 |
| ft3 | 12.500 | 1,3682 |

## Capacidades

- Generacion autoregresiva de partidas de ajedrez de nivel humano fuerte (rango 2400+): el modelo continua una partida dada su historia de jugadas y predice el siguiente movimiento.
- Prediccion de la jugada siguiente en notacion UCI, con soporte para los 1.792 pares origen-destino alcanzables por dama o caballo y 176 promociones.
- Prediccion del resultado final de la partida mediante los tokens `1-0`, `0-1` y `1/2-1/2`.
- Generacion condicionada por temperatura (`temperature=0.0` para decodificacion greedy en el ejemplo de uso).
- Aprendizaje implicito de las reglas del ajedrez sin tablero ni reglas explicitas; el script `generate_moves` re-muestrea hasta 5 intentos cuando la jugada predicha es ilegal.
- No dispone de tool calling, function calling, capacidades de agentes, vision, audio ni soporte multilingue mas alla del vocabulario de jugadas y resultados.

## Casos de uso

- Estudio de tokenizacion en lenguajes con reglas: comparar el modelado por jugadas con el modelado por caracteres del gemelo chess-pgn-strong, usando exactamente las mismas partidas, para medir el coste en bits por partida (171,7 frente a 173,0) y aislar el efecto de la granularidad de los tokens.
- Analisis de sorpresa y calidad de jugadas: calcular la sorpresa (nats) de cada jugada de una partida para detectar errores, jugadas brillantes o desviaciones respecto a la distribucion típica de jugadores de 2400+, util en investigacion de estilo de juego y en analisis automatico de partidas.
- Generacion sintetica de partidas de nivel 2400+: usar el modelo para producir partidas completas o continuaciones plausibles desde una posicion dada por su historia, por ejemplo para aumentar datasets de entrenamiento de otros sistemas de ajedrez en un regimen de datos escaso.
- Prediccion de resultados de partida a partir de la secuencia de jugadas: emplear la probabilidad del token de resultado para estimar la probabilidad de victoria, tablas o derrota a lo largo de la partida, como linea base en evaluacion de posiciones.
- Evaluacion de tecnicas de decodificacion restringida: al re-muestrear hasta 5 intentos sobre jugadas ilegales, sirve como caso de estudio de generacion con filtros de validez en dominios de reglas estrictas.
- Reproduccion y ajuste fino controlado: con licencia MIT y un script de carga de ~15 lineas, sirve de base para reentrenar o hacer ajuste fino con partidas propias y comparar directamente contra el checkpoint publicado (`compare_twin.py`).
- Investigacion sobre contexto largo en secuencias estructuradas: la ventana de 184 jugadas (~2 % de partidas no caben) permite estudiar el rendimiento de la atencion cuando las dependencias relevantes son movimientos concretos de la apertura y del medio juego.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks estandar (MMLU, HumanEval, etc.), sino metricas de modelado de lenguaje en held-out y una comparativa directa con el modelo gemelo de caracteres sobre 4.875 partidas reservadas (417.045 jugadas), evaluadas completas:

| Metrica | chess-pgn-strong (caracteres) | chess-pgn-strong-twin (jugadas) |
|---|---|---|
| Bits por partida | 171,7 | 173,0 |
| Sorpresa de la jugada realizada (nats) | 1,3587 | 1,3728 |
| Resultado (nats) | 2,418 | 2,467 |
| Top-1 = jugada realizada | No disponible | 54,9 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el ejemplo oficial del autor ejecuta la generacion en CPU (`dev="cpu"`), viable dado el tamano de 52,6 millones de parametros.
- VRAM estimada en bf16 o fp32: aproximadamente 0,1 a 0,2 GB para pesos, mas el coste de activaciones para contexto de 184 jugadas (varios cientos de MB en funcion del batch); no se han publicado cifras exactas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente capaz; el autor entreno en una unica H100 para el entrenamiento completo, no para inferencia.
- Cabe en GPU consumer y en CPU sin problemas de memoria.
- Opciones de despliegue: carga directa con PyTorch y safetensors (`huggingface_hub.snapshot_download` + `safetensors.torch.load_file`), segun el ejemplo del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el modelo no usa el formato GGUF y requiere los scripts `pgn_model.py` y `move_tokens.py` del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Granuralidad | Licencia | Bits por partida (held-out) |
|---|---|---|---|---|---|
| chess-pgn-strong-twin (este) | 52,6 M | 184 jugadas | Una jugada por token (1.972 tokens) | MIT | 173,0 |
| chess-pgn-strong | ~51 M | 1.024 caracteres | Un caracter por token (33 tokens) | MIT | 171,7 |
| chess-pgn-strong-seed1 | ~51 M | 1.024 caracteres | Un caracter por token | MIT | No disponible |
| chess-board-strong | ~51 M | Posicion actual del tablero | Tablero, no secuencia PGN | MIT | No aplica |

El gemelo a nivel de jugadas obtiene 173,0 bits por partida frente a los 171,7 del modelo de caracteres, una diferencia de 1,3 bits por partida, y una tasa del 54,9 % de acierto top-1 sobre la jugada realmente jugada. No se han publicado comparativas con motores de ajedrez como Stockfish ni con otros modelos de ajedrez de terceros en la informacion disponible.

## Limitaciones y advertencias

- Conoce la posicion unicamente a traves de la historia de jugadas; no dispone de tablero ni de representacion explicita del estado.
- Puede predecir jugadas ilegales (no hay enmascaramiento del espacio de tokens); el script de generacion re-muestrea hasta 5 intentos, tras lo cual devuelve `None`.
- Las partidas de mas de 184 jugadas (alrededor del 2 % de los datos) no caben en su contexto.
- Juega como un humano fuerte de su banda de rating (2400+), con errores incluidos; no es un motor de ajedrez.
- Sesgo de dominio: solo parte de partidas de Lichess (marzo de 2023 a junio de 2025, rating 2400+, tiempo base >= 180 s, tablas incluidas); su distribucion no cubre aperturas, formatos u niveles fuera de ese regimen.
- No dispone de idiomas, tool calling ni capacidades de agentes; no debe usarse para tareas generales de NLP.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia implicita.
- Caveat de produccion: al tratarse de un modelo de investigacion con 16 descargas y 1 like en el repositorio, no existe garantia de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Arisp/chess-pgn-strong-twin
- Gemelo de caracteres: https://huggingface.co/Arisp/chess-pgn-strong
- Chess-board-strong: https://huggingface.co/Arisp/chess-board-strong
- Chess-board-strong-twin: https://huggingface.co/Arisp/chess-board-strong-twin
- Chess-board-strong-rl: https://huggingface.co/Arisp/chess-board-strong-rl
- Chess-board-strong-5ep: https://huggingface.co/Arisp/chess-board-strong-5ep
- Chess-board-strong-5ep-reply: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- Chess-pgn-weak: https://huggingface.co/Arisp/chess-pgn-weak
- Chess-pgn-weak-twin: https://huggingface.co/Arisp/chess-pgn-weak-twin
- Chess-pgn-strong-seed1: https://huggingface.co/Arisp/chess-pgn-strong-seed1
- Chess-pgn-strong-rl: https://huggingface.co/Arisp/chess-pgn-strong-rl
- Chess-pgn-weak-rl: https://huggingface.co/Arisp/chess-pgn-weak-rl
- Chess-board-weak: https://huggingface.co/Arisp/chess-board-weak
- Chess-board-weak-rl: https://huggingface.co/Arisp/chess-board-weak-rl
- No se han encontrado papers, blogs o demos externos en la informacion disponible.
