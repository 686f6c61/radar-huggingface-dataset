# fmorgens/NextBoard

## Resumen

NextBoard es una familia de modelos de ajedrez desarrollados por fmorgens que abordan la generacion de jugadas de una forma poco convencional: en lugar de predecir una lista de movimientos o puntuar jugadas, el modelo genera directamente el tablero siguiente completo (las 64 casillas) mediante difusion enmascarada. No hay lista de movimientos, ni puntuacion de jugadas, ni busqueda, ni motor de ajedrez; las reglas solo se emplean para comprobar si el tablero generado corresponde a una jugada legal, y en caso contrario se vuelve a muestrear (hasta 50 intentos) o se pierde la partida por forfeit.

La arquitectura es un transformer de tipo "block-causal every-board": cada tablero atiende a si mismo y a los tableros anteriores, y el entrenamiento predice todos los tableros de la ventana a la vez. La familia incluye cuatro tamanos (1.6M, 5.1M, 17.6M y 33.6M parametros) entrenados sobre partidas de Lichess, con ventanas de contexto de 18 y 40 tableros. Los modelos no reciben la valoracion Elo de los jugadores como entrada.

Su relevancia radica en que demuestra que un modelo de difusion sobre representaciones de tablero puede jugar al ajedrez de forma legal y razonablemente humana sin busqueda ni motor, alcanzando un Elo estimado de 1504 (NextBoard 32M con 40 tableros) frente a Stockfish 19, y una tasa de coincidencia con la jugada humana del 54,1% en partidas de Lichess reservadas para evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer block-causal "every-board" con difusion enmascarada sobre las 64 casillas del tablero |
| Parametros totales | 33.6M (32M), 17.6M (16M), 5.1M (4M), 1.6M (1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40 tableros (versiones 40-board) o 18 tableros (version 18-board) |
| Tipos de cuantizacion | Pesos en safetensors; ONNX almacenado en media precision (float16) y convertido a float32 al cargar |
| Idiomas soportados | No disponible (modelo especifico de ajedrez, no de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors, ONNX (con tokenizer.json y config.json) |

## Arquitectura y entrenamiento

NextBoard emplea un transformer de tipo "block-causal every-board": cada tablero atiende a si mismo y a los tableros que le preceden en la historia, y durante el entrenamiento se predicen simultaneamente todos los tableros de la ventana. La generacion se realiza por difusion enmascarada: dado el historial de tableros, el modelo rellena las 64 casillas del tablero siguiente. No existe cabeza de politica de movimientos ni evaluador de posiciones; las reglas del ajedrez solo se aplican como filtro de legalidad tras el muestreo.

El entrenamiento se realizo sobre partidas de Lichess. La primera pasada cubrio 10 millones de partidas (agosto de 2025, sin filtro de rating) con una ventana de 18 tableros. Las versiones de 40 tableros se entrenaron despues con ventanas de 40 tableros sobre 1M, 4M y 16M de partidas, y la variante 32M con una ejecucion mas corta de 77.000 partidas. Los modelos no reciben como entrada el rating Elo de los jugadores. Los modelos "NextBoard 51.8M" y "NextBoard 27.5M" son previsualizaciones tempranas con una arquitectura bidireccional distinta y estan superados por los modelos actuales.

## Capacidades

- Generacion de jugadas de ajedrez mediante generacion del tablero siguiente por difusion enmascarada.
- Juego legal sin motor ni busqueda: el modelo muestrea hasta 50 intentos para obtener un tablero legal; si no lo consigue, pierde por forfeit.
- Modelado del estilo humano: reproduce la jugada humana con una tasa del 54,1% en partidas de Lichess reservadas (NextBoard 32M, 40 tableros).
- Historial de contexto de hasta 40 tableros, lo que permite condicionar la jugada en funcion de la secuencia completa de la partida.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- No es un modelo de lenguaje natural: no genera texto ni soporta conversacion multilingue.

## Casos de uso

- Analisis de estilo humano en ajedrez: el modelo permite estudiar que jugada es mas probable que un humano elija en una posicion dada, util para investigacion sobre comportamiento humano en ajedrez y para comparar con modelos como Maia. Su tasa de coincidencia con la jugada humana (54,1% en Lichess reservado) lo hace adecuado para este fin.
- Generacion de partidas sinteticas con estilo humano: al muestrear tableros sucesivos se pueden generar partidas completas sin motor, utiles para aumentar datasets de ajedrez o para entrenar otros modelos.
- Jugador artificial integrado en interfaces web: el checkpoint ONNX esta pensado para onnxruntime en el navegador (el autor ofrece una demo en Hugging Face Spaces), lo que permite desplegar un oponente de ajedrez sin backend.
- Estudio de difusion enmascarada aplicada a dominios estructurados: el modelo sirve como caso de estudio de generacion por difusion sobre representaciones discretas de 64 casillas, relevante para investigadores que exploran alternativas a la prediccion autoregresiva de tokens.
- Evaluacion comparativa de modelos de ajedrez sin busqueda: al no usar motor ni busqueda, es un punto de referencia limpio para medir cuanto puede lograr un modelo puramente neuronal en ajedrez.
- Prototipado de agentes de ajedrez en entornos educativos: su tamano reducido (1,6M a 33,6M de parametros) y su formato ONNX permiten ejecutarlo en recursos modestos para demostraciones y experimentos docentes.

## Benchmarks y rendimiento

Fuerza: Elo frente a Stockfish 19 (fastchess, 60+0,6 segundos, 50 partidas por motor contra Stockfish 19 en UCI_Elo 1320, 1600, 1900 y 2200; 2.400 partidas en un ajuste conjunto de maxima verosimilitud con intervalos bootstrap del 95%). La escala es UCI_Elo de Stockfish (anclada a CCRL), no Lichess ni FIDE. Los modelos base juegan su mejor jugada; Maia-2 a rating 2000 y Maia-3 a 2800.

| Motor | Elo | IC 95% | Puntuacion | V/E/D | Legal al primer intento | Forfeits /100 partidas | Elo estricto |
|---|---|---|---|---|---|---|---|
| DeepMind searchless 9M | 2241 | 2174-2311 | 85,5% | 149/44/7 | | | |
| Maia-3 79M (2800) | 2135 | 2059-2211 | 79,0% | 151/14/35 | | | |
| Maia-3 5M (2800) | 1815 | 1748-1887 | 55,0% | 102/16/82 | | | |
| Maia-2 rapid (2000) | 1628 | 1558-1700 | 40,0% | 71/18/111 | | | |
| Maia-1 1900 | 1590 | 1523-1656 | 37,0% | 63/22/115 | | | |
| NextBoard 32M (40 tableros) | 1504 | 1432-1567 | 30,2% | 51/19/130 | 100,0% | 0,5 | 1497 |
| NextBoard 16M (40 tableros) | 1457 | 1390-1518 | 26,8% | 43/21/136 | 99,9% | 1,0 | 1450 |
| Maia-1 1500 | 1450 | 1383-1522 | 26,2% | 45/15/140 | | | |
| NextBoard 32M (18 tableros) | 1416 | 1347-1480 | 23,8% | 40/15/145 | 99,9% | 0,5 | 1416 |
| Maia-1 1100 | 1391 | 1324-1462 | 22,0% | 37/14/149 | | | |
| NextBoard 4M (40 tableros) | 1376 | 1315-1434 | 21,0% | 31/22/147 | 99,6% | 3,5 | 1346 |
| NextBoard 1M (40 tableros) | 1298 | 1231-1360 | 16,0% | 22/20/158 | 99,6% | 3,0 | 1263 |

Cada multiplicacion por 4 en tamano anade unos 80 Elo (de 1M a 4M a 16M). El 32M con 40 tableros supera en 47 Elo al 16M (intervalos solapados) y en 88 Elo al mismo modelo con 18 tableros.

Humanidad: misma jugada que el humano (%) sobre 20.000 posiciones por conjunto. H1 = conjunto de test Allie 2022 blitz, H2 = conjunto de test Maia-2, H3 = partidas de Lichess reservadas. Las filas de NextBoard corresponden a las versiones de 18 tableros salvo la indicada de 40 tableros. "Blind" indica que el modelo base no recibe ratings de jugadores.

| Modelo | Parametros | H1 | H2 | H3 |
|---|---|---|---|---|
| NextBoard 1M | 1,6M | 45,8 | 46,6 | 47,9 |
| NextBoard 4M | 5,1M | 47,9 | 49,2 | 50,2 |
| NextBoard 16M | 17,6M | 50,1 | 52,2 | 53,2 |
| NextBoard 32M (18 tableros) | 33,6M | 51,9 | 53,6 | 54,4 |
| NextBoard 32M (40 tableros) | 33,6M | 52,0 | 53,7 | 54,1 |
| Maia-1 1100 | | 47,8 | 50,0 | 50,7 |
| Maia-1 1500 | | 49,9 | 51,7 | 52,3 |
| Maia-1 1900 | | 49,6 | 50,5 | 51,3 |
| Maia-1 star | | 51,7 | 52,3 | 52,8 |
| Maia-2 rapid, blind | | 50,7 | 52,8 | 53,1 |
| Maia-2 blitz, blind | | 50,9 | 52,2 | 52,8 |
| Maia-3 5M, blind | 5M | 52,8 | 54,9 | 55,7 |
| Maia-3 79M, blind | 79M | 53,8 | 56,4 | 57,1 |
| Maia-2 rapid, native | | 51,8 | 53,2 | 53,7 |
| Maia-2 blitz, native | | 52,2 | 52,7 | 53,8 |
| Maia-3 5M, native | 5M | 54,8 | 55,8 | 56,7 |
| Maia-3 79M, native | 79M | 56,6 | 57,3 | 58,4 |

NextBoard 32M esta aproximadamente 1 punto por encima de Maia-2 (blind) en todos los conjuntos y entre 0,8 y 1,6 puntos por debajo de Maia-3 5M (blind). NextBoard 16M esta a la par de Maia-1 star y Maia-2 (blind).

Evaluacion de perdida y legalidad sobre partidas de Lichess reservadas (20.000 posiciones, ±0,0004):

| Modelo | Parametros | Historial | Perdida de evaluacion | Legal | Misma jugada que el humano |
|---|---|---|---|---|---|
| NextBoard 32M (por defecto) | 33,6M | 40 tableros | 0,0375 | 100,0% | 49,4% |
| NextBoard 16M | 17,6M | 40 tableros | 0,0377 | 100,0% | 48,8% |
| NextBoard 4M | 5,1M | 40 tableros | 0,0396 | 99,9% | 47,1% |
| NextBoard 1M | 1,6M | 40 tableros | 0,0415 | 99,7% | 43,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo mas grande tiene 33,6M de parametros. En float32 ocupa aproximadamente 134 MB de pesos; en float16, unos 67 MB. Con el estado de la ventana de 40 tableros y buffers de atencion, el consumo total es de unos cientos de MB, muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU y en el navegador via onnxruntime.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: onnxruntime (web y escritorio, formato ONNX incluido), safetensors con PyTorch, y cualquier runtime que cargue safetensors. No hay integracion anunciada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo (Stockfish UCI_Elo) | Misma jugada que humano (H3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NextBoard 32M | 33,6M | 40 tableros | 1504 | 54,1% | No disponible | Hugging Face (safetensors, ONNX) |
| Maia-3 5M | 5M | No disponible | 1815 (rating 2800) | 55,7% (blind) | No disponible | Disponible como referencia en la model card |
| Maia-2 rapid | No disponible | No disponible | 1628 (rating 2000) | 53,1% (blind) | No disponible | Disponible como referencia en la model card |
| Maia-1 1900 | No disponible | No disponible | 1590 | 51,3% | No disponible | Disponible como referencia en la model card |

NextBoard 32M se situa entre Maia-1 1500 y Maia-1 1900 en fuerza, por debajo de Maia-2 rapid y Maia-3 5M, pero con la particularidad de no usar motor ni busqueda y de generar el tablero completo por difusion.

## Limitaciones y advertencias

- Riesgo de jugada ilegal: aunque la tasa de legalidad al primer intento es del 99,6-100%, en caso de no obtener un tablero legal tras 50 intentos el modelo pierde por forfeit (0,5 a 3,5 forfeits por 100 partidas segun el tamano).
- Fuerza limitada: el Elo estimado (1504 para el 32M con 40 tableros) es modesto frente a motores clasicos y frente a modelos como Maia-3 79M (2135).
- Sin entrada de rating: el modelo no condiciona por Elo del jugador, lo que limita su capacidad de adaptarse al nivel del oponente en comparacion con Maia en modo "native".
- Dependencia del historial: la fuerza depende de la ventana de contexto; el mismo 32M con 18 tableros pierde 88 Elo respecto a la version de 40 tableros.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas no disponibles: no es un modelo de lenguaje, por lo que no aplica soporte multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Caveat de produccion: el muestreo con temperatura 0,1 y el sampler "tail16" se usan en los benchmarks; otros ajustes de muestreo pueden alterar la legalidad y la fuerza.

## Enlaces

- Hugging Face: https://huggingface.co/fmorgens/NextBoard
- Demo en el navegador: https://huggingface.co/spaces/fmorgens/NextBoard
