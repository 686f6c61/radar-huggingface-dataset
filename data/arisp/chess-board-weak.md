# Arisp/chess-board-weak

## Resumen

`chess-board-weak` es un transformer de 22,2 millones de parametros desarrollado por Arisp que predice el movimiento que jugaria un humano de nivel 1000-1300 de Elo a partir de la posicion actual del tablero. A diferencia de los motores de ajedrez clasicos, no utiliza busqueda ni etiquetas de motor: se entrena exclusivamente por imitacion de partidas humanas de Lichess, lo que lo convierte en un modelo de comportamiento humano en lugar de un motor de juego.

La arquitectura es un transformer de 12 bloques pre-LayerNorm con dimension oculta 384 y 6 cabezas de atencion, alimentado con 64 tokens (uno por casilla) vistos desde la perspectiva del jugador al que le toca mover. Dispone de dos cabezas de salida: una cabeza de movimiento (prediccion sobre un vocabulario fijo de 1.968 movimientos) y una cabeza de resultado (victoria, tablas o derrota para el bando que mueve).

Su relevancia actual radica en su uso como objeto de estudio de interpretabilidad: reproduce experimentos de *look-ahead* aprendido (Jenner et al., 2024) y forma parte de una familia de modelos comparables (chess-board-strong, chess-pgn-weak-twin) que permiten aislar el efecto de la representacion (tablero frente a secuencia de movimientos) y del nivel de juego en el comportamiento aprendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 bloques pre-LayerNorm, d=384, 6 cabezas, MLP ReLU (x4), sin mascara; stem de 3 convoluciones 3x3 sobre el tablero 8x8 y embedding aprendido por casilla |
| Parametros totales | 22.246.727 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (una casilla por token, perspectiva del bando que mueve); no disponible como ventana de contexto textual |
| Tipos de cuantizacion | No disponible (el repositorio distribuye pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La entrada se construye desde la perspectiva del bando que mueve (para las negras el tablero se refleja y los colores se intercambian): un codigo de pieza por casilla, junto con derechos de enroque, casilla de al paso, contador de repeticiones y casillas del movimiento anterior, todo ello embebido y sumado a cada token de casilla. El stem aplica tres convoluciones 3x3 sobre el tablero 8x8 y produce un embedding por casilla. El cuerpo son 12 bloques transformer pre-LayerNorm con d=384, 6 cabezas y MLP ReLU de expansion x4 sin mascara de atencion. La cabeza de movimiento es de tipo origen-destino: cada casilla genera una query y una key, y el logit de un movimiento es el producto de la query de la casilla origen por la key de la casilla destino, mas un termino de promocion; se puntua sobre un vocabulario fijo de 1.968 movimientos en el marco del jugador que mueve. La cabeza de resultado predice victoria, tablas o derrota para el bando que mueve a partir de la media de los tokens finales.

El entrenamiento se realizo sobre 10.000.000 de partidas estandar valoradas de Lichess (junio de 2025 y parte de mayo de 2025) con ambos jugadores entre 1000 y 1300 de Elo y reloj inicial de al menos 180 segundos, con 5.000 partidas de validacion (las mas recientes). Se excluyeron las partidas origen de puzzles de Lichess usados en los conjuntos de evaluacion. Cada epoca muestrea 16 posiciones aleatorias por partida (157,5 millones de posiciones por epoca). La funcion de perdida combina entropia cruzada de movimiento (peso 1,0) y de resultado (peso 0,3), sin mascara de legalidad ni busqueda. Se optimizo con AdamW (betas 0,9/0,95, weight decay 0,1), batch de 2.048 posiciones, precision bf16, una unica GPU NVIDIA B200 y una sola ejecucion de 5 epocas con schedule coseno (pico 0,001, 2.000 pasos de warmup, hasta 1e-5): 384.600 pasos y aproximadamente 788 millones de posiciones. La perdida de movimiento en validacion al final de cada epoca fue 1,5438, 1,5274, 1,5026, 1,4757 y 1,4568; se conserva el checkpoint con mejor perdida en validacion.

## Capacidades

- Prediccion del movimiento mas probable de un jugador humano de nivel 1000-1300 dada la posicion actual del tablero.
- Prediccion del resultado esperado (victoria, tablas o derrota) para el bando que mueve.
- Evaluacion probabilistica sobre un vocabulario fijo de 1.968 movimientos, lo que permite obtener distribuciones sobre movimientos legales.
- No requiere mascara de legalidad: la probabilidad asignada a movimientos ilegales es muy baja (0,0005 de probabilidad media; 0,0001 de que el movimiento top bruto sea ilegal).
- Modelado de la perspectiva del jugador que mueve mediante reflexion y permutacion de colores.
- Capacidad de interpretabilidad: se documentan sondas y experimentos de parcheo de activaciones para estudiar *look-ahead* aprendido.
- No soporta tool calling, function calling, agentes, vision, audio ni lenguajes naturales; es un modelo especifico de dominio ajedrecistico.

## Casos de uso

- Investigacion en interpretabilidad de redes neuronales ajedrecisticas: replicar y comparar los experimentos de parcheo de activaciones y sondas lineales de Jenner et al. (2024) sobre la casilla destino del tercer movimiento, usando este modelo como caso de estudio de menor escala.
- Modelado de comportamiento humano en ajedrez: generar jugadas realistas de nivel aficionado (1000-1300) para analisis de partidas, simulaciones de jugadores o estudios de errores tipicos de ese rango de Elo.
- Entrenamiento de agentes y curricula: servir como oponente o como fuente de politicas de referencia con rating controlado (la model card reporta puntuacion de 1,000 frente a Lichess nivel 1, 0,910 frente a nivel 3 y 0,495 frente a nivel 5).
- Generacion de posiciones de dificultad calibrada: al disponer de cabeza de resultado con buena calibracion (error de calibracion esperado de 0,0127), puede utilizarse para muestrear posiciones con probabilidad de resultado controlada.
- Estudio comparado de representaciones: comparar el modelo de tablero con su gemelo de secuencia de movimientos (`chess-pgn-weak-twin`), entrenado sobre las mismas partidas, para medir el efecto de la representacion en perdida y top-1 (1,4568 frente a 1,5323 de perdida; 0,5270 frente a 0,5120 de top-1).
- Analisis de la relacion entre capacidad de look-ahead y nivel de juego: comparar este modelo con `chess-board-strong` (misma arquitectura, entrenado con partidas de mayor nivel y 7 epocas) que obtiene 2378 ± 37 en escala Maia-2 frente a 1939 ± 37 de este modelo.
- Evaluacion de robustez ante movimientos legales raros: medir la masa de probabilidad sobre movimientos legales y la calidad de la distribucion en posiciones de validacion a partir de las 5.000 partidas reservadas.
- Uso docente en cursos de aprendizaje por imitacion: ejemplo autocontenido de transformer de 22 millones de parametros entrenado con entropia cruzada sobre acciones en un dominio discreto y de reglas estrictas.

## Benchmarks y rendimiento

Resultados en las 5.000 partidas de validacion. "Gemelo" se refiere al modelo de secuencia de movimientos `chess-pgn-weak-twin`, entrenado con las mismas partidas, evaluado en las mismas posiciones (plies 0-182, la ventana de contexto del gemelo).

| Metrica | chess-board-weak | Gemelo (pgn-weak-twin) |
|---|---|---|
| Perdida de movimiento, plies 0-182 | 1,4568 | 1,5323 |
| Top-1 (el movimiento jugado es el mas probable), plies 0-182 | 0,5270 | 0,5120 |
| Perdida de movimiento / top-1, todos los plies | 1,4568 / 0,5270 | No disponible |
| Entropia cruzada de resultado (linea base por frecuencia; por ply y color) | 0,7605 (0,8838; 0,8710) | No disponible |
| Error de calibracion de resultado (ECE) | 0,0127 | No disponible |
| Probabilidad sobre movimientos ilegales (gemelo incluyendo tokens especiales) | 0,0005 (0,0162) | 0,0162 |
| Movimiento top bruto ilegal | 0,0001 | No disponible |
| Puntuacion frente a Lichess nivel 1 / 3 / 5 (gemelo) | 1,000 (0,990) / 0,910 (0,780) / 0,495 (0,305) | 0,990 / 0,780 / 0,305 |
| Rating, escala Maia-2 (gemelo) | 1969 ± 74 (1707) | 1707 |
| Puntuacion frente al gemelo | 0,645 | No disponible |

Partidas de evaluacion: movimiento top legal codicioso, 50 aperturas de partidas de validacion jugadas con ambos colores, 100 partidas por oponente. Los niveles son los niveles de Stockfish de Lichess (Fairy-Stockfish). Una prueba posterior con 400 partidas por oponente dio 1939 ± 37 en la misma escala, frente a 2378 ± 37 de `chess-board-strong`.

### Look-ahead (Jenner et al., 2024)

Pruebas de *Evidence of Learned Look-Ahead in a Chess-Playing Neural Network* (Leela Chess Zero) sobre puzzles de Lichess. "Comunes": puzzles resueltos por el modelo; "fallidos": los que no resuelve.

| Metrica | Este modelo | Leela T82 (comm., su conjunto) | Maia-3 23M @1900 |
|---|---|---|---|
| Puzzles resueltos, primer movimiento / linea completa (22.517 puzzles) | 0,331 / 0,308 | No disponible | 46,9% / 45,7% |
| Parcheo de la casilla destino del tercer movimiento: caida de log-odds frente a otras casillas (comunes) | L6/12: 0,43 frente a 0,62 otras (1.a: 3,17; n=630) | 2,21 frente a 0,48 | 2,13 frente a 0,41 |
| Sonda para la casilla destino del tercer movimiento (comunes) | 0,812 frente a 0,578 de inicializacion aleatoria (mejor capa 9) | 95% frente a 42% | 86% frente a 24% |
| Atencion casilla destino 1.er movimiento -> casilla destino 3.er movimiento, tasa de top-key (comunes) | 0,323 (L9H2); anulandola 0,18 frente a 0,04 del resto de entradas | No disponible | No disponible |
| Parcheo (fallidos) | L7/12: 0,17 frente a 0,16 otras (1.a: 0,26; n=3038) | No disponible | No disponible |
| Sonda (fallidos) | 0,729 frente a 0,174 de inicializacion aleatoria (mejor capa 7) | No disponible | No disponible |

## Requisitos de hardware

- No se documentan requisitos de inferencia en la model card. Con 22,2 millones de parametros, el peso en bf16 es de aproximadamente 44,5 MB, y de unos 89 MB en float32; el repositorio ocupa 0,1 GB en total.
- GPU recomendadas: cualquier GPU consumer moderna con al menos unos pocos GB de VRAM es suficiente por capacidad de memoria; para inferencia en lote pequeno (una o varias decenas de tableros) cabe con holgura en GPUs de gama media y alta (por ejemplo, RTX 3060, RTX 4090) y en GPU de centro de datos (A100, H100, B200).
- Entrenamiento documentado: una unica NVIDIA B200 con batch de 2.048 posiciones y precision bf16 durante 384.600 pasos.
- Opciones de despliegue: PyTorch con safetensors (flujo documentado en la model card); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y no serian directamente aplicables porque el modelo no emplea una arquitectura de decoder de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias documentadas: `chess` (python-chess), `huggingface_hub` para `snapshot_download`, `safetensors.torch.load_file`, y los modulos incluidos en el repositorio (`bt_model.BoardTransformer`, `bt_data.encode_boards`, `bt_data.mover_move_id`, `move_tokens.py` y `config.json`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-board-weak | 22,2M | 64 tokens de casilla | Top-1 0,5270; rating 1939 ± 37 en escala Maia-2 (400 partidas) | MIT | Hugging Face (Arisp/chess-board-weak) |
| chess-board-strong | No disponible (misma arquitectura) | 64 tokens de casilla | 2378 ± 37 en escala Maia-2 (400 partidas) | No disponible | Hugging Face (Arisp/chess-board-strong) |
| chess-pgn-weak-twin | No disponible | Secuencia de movimientos (ventana de 182 plies) | Top-1 0,5120; perdida 1,5323; rating 1707 en escala Maia-2 | No disponible | Hugging Face (Arisp/chess-pgn-weak-twin) |
| Maia-3 23M @1900 | 23M | No disponible | 46,9% / 45,7% de puzzles resueltos (primer movimiento / linea completa); parcheo 2,13 frente a 0,41; sonda 86% frente a 24% | No disponible | No disponible en la informacion proporcionada |
| Leela T82 | No disponible | No disponible | Parcheo 2,21 frente a 0,48; sonda 95% frente a 42% (conjunto propio) | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de imitacion de un rango de Elo concreto (1000-1300): su objetivo es reproducir el movimiento humano, no jugar de forma optima; obtiene 0,495 frente a Lichess nivel 5 y no debe emplearse como motor de analisis.
- No utiliza busqueda, etiquetas de motor ni mascara de legalidad en el entrenamiento; aunque la masa de probabilidad ilegal es muy baja (0,0005), el modelo puede en principio producir movimientos ilegales si no se filtra con reglas externas.
- La ventana de entrada es fija de 64 tokens de casilla; depende de las reglas y del estado de la partida (derechos de enroque, al paso, repeticiones, movimiento previo) y no modela el historial completo de movimientos, a diferencia de su gemelo de secuencia (comparado solo en plies 0-182).
- La resolution de puzzles es notablemente inferior a la de modelos mayores: 0,331 / 0,308 frente a 46,9% / 45,7% de Maia-3 23M @1900 en su propio conjunto; las cifras no son directamente comparables porque los conjuntos "comunes" difieren.
- Las evidencias de look-ahead son mas debiles que en Leela T82 y Maia-3: caida de log-odds de 0,43 frente a 0,62 (L6/12) y sonda de 0,812 frente a 0,578; en puzzles fallidos el efecto de parcheo es de 0,17 frente a 0,16, practicamente indistinguible del control.
- La evaluacion frente a Stockfish se hizo con jugadas codiciosas sobre el movimiento top legal, con 100 partidas por oponente (400 en una prueba posterior); no se documentan experimentos con temperatura o muestreo.
- El rating de 1969 ± 74 (100 partidas) y 1939 ± 37 (400 partidas) corresponde a la escala Maia-2 y no es intercambiable con ratings de otros sistemas.
- El conjunto de datos procede de Lichess (nivel 1000-1300) y puede arrastrar estilos de juego, aperturas y sesgos propios de esa plataforma y ese rango; no se documentan analisis de sesgos adicionales.
- Licencia MIT: permite uso comercial y modificacion con atribucion y sin garantia; no se documentan restricciones adicionales.
- El modelo no procesa texto, codigo ni imagenes, y no admite instrucciones conversacionales ni tool calling.
- Uso de la API documentada: es necesario conservar la pila de movimientos del objeto `chess.Board` para que el codigo de codificacion obtenga el movimiento previo y las repeticiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-board-weak
- Modelo counterpart de mayor nivel: https://huggingface.co/Arisp/chess-board-strong
- Modelo gemelo de secuencia de movimientos: https://huggingface.co/Arisp/chess-pgn-weak-twin
- Codigo y experimentos: https://github.com/AriSpiesberger/Memorize
- Referencia citada: Jenner et al., 2024, "Evidence of Learned Look-Ahead in a Chess-Playing Neural Network" (Leela Chess Zero); enlace del paper no disponible en la informacion proporcionada.
