# Arisp/chess-pgn-strong-rl

## Resumen

chess-pgn-strong-rl es un transformer a nivel de caracter que juega al ajedrez leyendo la notación PGN de la partida disputada hasta el momento, un carácter cada vez. Lo desarrolla el usuario de Hugging Face Arisp (AriSpiesberger) y deriva de chess-pgn-strong, un modelo entrenado exclusivamente con partidas de Lichess de jugadores con Elo 2400 o superior. Esta variante aplica un ajuste fino por imitación ponderada por resultado: en cada partida decisiva el modelo adopta el papel del ganador y solo recibe pérdida sobre los caracteres de sus jugadas, sin auto-juego, sin motor y sin rollouts.

La relevancia reside en el método: el modelo desplaza probabilidad únicamente hacia jugadas que un humano jugó realmente, de modo que aprende a inclinarse por las jugadas humanas que ganaron en lugar de explorar jugadas que ningún jugador de esa banda realizaría. Con 50.997.248 parámetros y una ventana de contexto de 1.024 caracteres, el ajuste eleva la puntuación Glicko-2 frente a Stockfish de 1778 a 1969 con temperatura 0,01 (+190 puntos), manteniendo la semejanza con el juego humano (53,9 % de acierto top-1 frente al 53,6 % del modelo base).

Es un modelo de investigación de nicho (14 descargas, 0 likes en el momento de la consulta), publicado bajo licencia MIT, que resulta útil para estudiar imitación ponderada por resultado en dominios de texto estructurado y como oponente de estilo humano de nivel maestro, no como motor de análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de caracter (procesa el PGN carácter a carácter) |
| Parametros totales | 50.997.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 caracteres de PGN |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de uso carga el modelo en CPU sin cuantizar) |
| Idiomas soportados | no disponibles (la entrada es notacion PGN de ajedrez, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch; tamano del repo 0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es la misma que la del modelo base chess-pgn-strong: un transformer que recibe la secuencia de caracteres del PGN (números de jugada y notación algebraica estándar) y genera el siguiente carácter hasta completar una jugada. Los detalles concretos del transformer (número de capas, dimensiones, cabezas de atención, tipo de atención) no están disponibles en la información proporcionada; el script de construcción (`PGNTransformer`) se distribuye en el propio repositorio de Hugging Face junto con un `config.json` con el bloque `architecture`.

El ajuste fino se realiza sobre las mismas partidas de entrenamiento del modelo base de la banda 2400+: 6.169.600 partidas terminadas con normalidad (excluidas las perdidas por tiempo, abandonadas o por infracción de reglas), en una sola pasada. En cada partida decisiva el modelo actúa como el ganador y solo sus jugadas contribuyen a la pérdida, calculada como entropía cruzada de siguiente carácter; las jugadas del perdedor y los números de jugada son solo contexto. En tablas el modelo toma un bando aleatorio con peso 0,5. Se añade un término KL de 0,01 entre la política del modelo y la del modelo base en los mismos caracteres para no alejarse de la distribución humana de partida. Optimizador AdamW, learning rate 1e-05, 256 partidas por paso. No hay auto-juego, ni evaluación con motor, ni búsqueda.

## Capacidades

- Predicción de jugadas de ajedrez en formato SAN a partir del historial PGN completo de la partida, sin tablero explícito: el modelo infiere la posición únicamente a partir del texto de las jugadas.
- Generación autoregresiva a nivel de carácter, con control de temperatura (evaluado entre 0,001 y 1) y reintentos ante jugadas ilegales (hasta 5 intentos; devuelve `None` si todos fallan).
- Estilo de juego propio de jugador fuerte de la banda 2400+ en Lichess, incluidos los errores típicos de esa banda; no es un motor de análisis.
- Capacidad de resolver puzles de Lichess dotados de su historial de partida (puntuación de puzle 1.271 con temperatura 0,001).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito; no es un modelo conversacional y no tiene capacidades multilingües en el sentido habitual.
- No dispone de etiquetas think ni de formatos de chat.

## Casos de uso

- Estudio de imitación ponderada por resultado: reproducir el experimento con el script público `rl_pgn_games.py` sobre dominios de texto estructurado (notación de partidas, registros de acciones) para comparar el ajuste por resultado del ganador frente a imitación estándar.
- Oponente de entrenamiento con estilo humano: usar el modelo como rival en partidas contra jugadores o contra otros modelos para practicar contra líneas realistas de nivel 2400+, con la ventaja de que sus jugadas corresponden a humanos reales y no a líneas de motor.
- Análisis comparativo de modelos de ajedrez de la misma familia: la serie de Arisp incluye variantes fuerte/débil, entrada por tablero frente a PGN, gemelos y versiones tras auto-juego, lo que permite evaluar el efecto de la representación de entrada y del método de ajuste con el mismo `eval.py`.
- Generación y anotación de partidas sintéticas de estilo humano: a temperaturas altas (1) el modelo produce partidas variadas con Elo Glicko-2 estimado de 1.405, útiles para aumentar corpus de PGN con diversidad estilística.
- Investigación sobre fidelidad a la distribución humana: con las métricas de human-likeness (top-1/top-3/top-5 y puntuación perdida frente a la mejor jugada de Stockfish a profundidad 12) se puede medir cuánto diverge un ajuste por recompensa de la política humana de referencia.
- Docencia y demostraciones de transformers carácter a carácter: el modelo (51 M de parámetros, 0,4 GB) se carga en CPU con safetensors y un script mínimo, lo que permite ilustrar generación autoregresiva y evaluación de jugadas legales en un entorno sin GPU.

## Benchmarks y rendimiento

Partidas contra los niveles 1, 3, 5, 7 y 8 de Stockfish de Lichess (Fairy-Stockfish), 100 partidas por nivel desde 50 aperturas; rating Glicko-2 calibrado con los niveles 1, 3 y 5 (intervalo del 95 % de aproximadamente +/-74):

| Temperatura | chess-pgn-strong | chess-pgn-strong-rl | Cambio |
|---|---|---|---|
| 0,001 | 1790 | 1885 | +95 |
| 0,01 | 1778 | 1969 | +190 |
| 0,1 | 1735 | 1861 | +126 |
| 1 | 1278 | 1405 | +127 |

Puzles de Lichess con su historial de partida (2.000 por nivel en 1050, 2400, 2600 y 2800), rating de puzle:

| Temperatura | chess-pgn-strong | chess-pgn-strong-rl |
|---|---|---|
| 0,001 | 1192 | 1271 |
| 0,01 | 1189 | 1269 |
| 0,1 | 1186 | 1270 |
| 1 | 1021 | 1074 |

Semejanza humana en posiciones reservadas de partidas de la banda, temperatura 0,001:

| Metrica | chess-pgn-strong | chess-pgn-strong-rl |
|---|---|---|
| Top-1 contiene la jugada humana | 53,6 % | 53,9 % |
| Top-3 contiene la jugada humana | 79,1 % | 80,4 % |
| Top-5 contiene la jugada humana | 89,7 % | 88,3 % |
| Puntuacion perdida frente a la mejor jugada (Stockfish, profundidad 12) | 5,94 % | 6,11 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 50.997.248 parámetros en precisión completa (fp32) el peso ocupa aproximadamente 204 MB, por debajo de 1 GB en cualquier formato habitual. El repositorio completo ocupa 0,4 GB.
- GPU recomendadas: no se especifican; el ejemplo de la model card ejecuta la inferencia en CPU (`dev="cpu"`), lo que indica que cualquier GPU consumer es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 1 GB de memoria (por ejemplo GTX 1650, RTX 3060, RTX 4090), y también en CPU.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y `huggingface_hub.snapshot_download`, usando el módulo `pgn_model.py` incluido en el repositorio. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-pgn-strong-rl (este) | 50.997.248 | 1.024 caracteres | Glicko-2 1969 frente a Stockfish (temp. 0,01); puzles 1.271 | MIT | Hugging Face |
| chess-pgn-strong (modelo base) | no disponible en la informacion (misma arquitectura) | 1.024 caracteres | Glicko-2 1778; puzles 1.192; top-1 53,6 % | MIT | Hugging Face, enlazado en la model card |
| chess-pgn-strong-twin | no disponible | no disponible | no disponible | no disponible | Hugging Face, enlazado en la model card |
| chess-board-strong | no disponible | no disponible | no disponible | no disponible | Hugging Face, enlazado en la model card (entrada por tablero) |

El resto de modelos de la familia (chess-board-strong-rl, chess-pgn-weak, chess-board-weak, entre otros) se listan en la model card sin datos comparativos de parámetros ni de rendimiento en la información disponible.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado solo con partidas de jugadores de Elo 2400+ en Lichess; su estilo y sus errores reflejan esa población y no el ajedrez de otros niveles ni de otras plataformas.
- Alucinación: conoce la posición únicamente por el historial de jugadas y ocasionalmente genera jugadas ilegales; la función `generate_moves` reintenta hasta 5 veces y puede devolver `None`.
- Contexto: a partir de la jugada 80-100 aproximadamente la partida deja de caber en la ventana de 1.024 caracteres, lo que degrada la calidad de las jugadas posteriores.
- Calidad de juego: juega como un jugador fuerte de su banda, con sus errores incluidos; no es un motor y no debe usarse para análisis de partidas ni como referencia táctica.
- Evaluación: los ratings Glicko-2 tienen un intervalo del 95 % de aproximadamente +/-74 puntos y se calibran con solo tres niveles de Stockfish; las diferencias inferiores a ese margen no son concluyentes.
- Licencia: MIT, permisiva para uso comercial, sin restricciones documentadas adicionales; el autor no ofrece garantías sobre el comportamiento en producción.
- Componentes del repositorio: el código de inferencia (`pgn_model.py`) debe ejecutarse desde el directorio descargado del repositorio, por lo que conviene auditar el código antes de ejecutarlo (el ejemplo usa `sys.path.insert`).
- Madurez: 14 descargas y 0 likes en el momento de la consulta; sin documentación de integración con servidores de inferencia ni de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-strong-rl
- Modelo base: https://huggingface.co/Arisp/chess-pgn-strong
- Repositorio de código (rama archive): https://github.com/AriSpiesberger/Memorize/tree/archive/chess_beyond/transcend/pgn
- Script de evaluación: https://github.com/AriSpiesberger/Memorize/blob/archive/chess_beyond/transcend/pgn/eval.py
- Script de entrenamiento: https://github.com/AriSpiesberger/Memorize/blob/archive/chess_beyond/transcend/pgn/rl_pgn_games.py
- chess-board-strong: https://huggingface.co/Arisp/chess-board-strong
- chess-board-weak: https://huggingface.co/Arisp/chess-board-weak
- chess-board-strong-twin: https://huggingface.co/Arisp/chess-board-strong-twin
- chess-board-strong-rl: https://huggingface.co/Arisp/chess-board-strong-rl
- chess-board-weak-rl: https://huggingface.co/Arisp/chess-board-weak-rl
- chess-board-strong-5ep: https://huggingface.co/Arisp/chess-board-strong-5ep
- chess-board-strong-5ep-reply: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- chess-pgn-weak: https://huggingface.co/Arisp/chess-pgn-weak
- chess-pgn-strong-twin: https://huggingface.co/Arisp/chess-pgn-strong-twin
- chess-pgn-weak-twin: https://huggingface.co/Arisp/chess-pgn-weak-twin
