# Convergent-ch/Arkonium-1.6-Lite

## Resumen

Arkonium 1.6-Lite es una red neuronal para ajedrez desarrollada por Convergent, el modelo pequeno de la familia Arkonium 1.6. Con 3,7 millones de parametros (3.655.753 exactamente), es aproximadamente 7 veces mas pequena que Arkonium 0.9 y esta disenada para hardware modesto: la red es lo bastante rapida como para jugar en CPU. Se entrena desde cero con inicializacion aleatoria sobre 55,4 millones de posiciones de Lichess con evaluaciones de Stockfish, y se busca mediante PUCT Monte Carlo tree search (MCTS).

El modelo no es un LLM: es un motor de ajedrez en el sentido clasico, con cabecera de politica (4.168 logits de movimiento, incluidas subpromociones) y cabecera de valor cuya logit da la puntuacion esperada como `tanh(logit / 2)`. Su relevancia radica en ofrecer un motor jugable en CPU con una velocidad de busqueda unas 5 veces superior a Arkonium 0.9 (721 frente a 139 visitas por segundo en CPU de 8 hilos), a costa de una perdida de fuerza de aproximadamente 120-160 Elo.

La estimacion de rating es de unos 2790 en la escala `UCI_Elo` de Stockfish 18 a 0,5 s por movimiento, derivada indirectamente de enfrentamientos contra Arkonium 0.9 y no de una medicion directa contra Stockfish. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con squeeze-and-excitation; 18 planos de entrada (8x8, desde el lado al que le toca mover); cabecera de politica con atencion from-to; cabecera de valor con salida `tanh(logit/2)` |
| Parametros totales | 3.655.753 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el estado es un tablero de ajedrez) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14,7 MB) |

Otros datos: 10 bloques residuales x 128 canales. Busqueda mediante PUCT MCTS. Interfaz UCI. Entrenado con PyTorch.

## Arquitectura y entrenamiento

La red es un ResNet con squeeze-and-excitation sobre 18 planos de entrada de 8x8 representados desde la perspectiva del lado al que le toca mover. La cabecera de politica emplea atencion from-to y produce 4.168 logits de movimiento (incluyendo subpromociones); la cabecera de valor emite una logit que se transforma en puntuacion esperada mediante `tanh(logit / 2)`. La arquitectura es la misma que la de Arkonium 0.9, solo que reducida: 10 bloques x 128 canales frente a 20 x 256.

El entrenamiento usa los mismos 55,4 millones de posiciones de Lichess con evaluaciones de Stockfish que Arkonium 0.9 (dataset `Lichess/chess-position-evaluations`, shards 0, 6 y 13, CC0). El objetivo de politica son los movimientos candidatos de Stockfish ponderados por sus diferencias de evaluacion; el objetivo de valor es la puntuacion esperada de la mejor linea. Se realizaron 53.710 pasos de 1.024 posiciones (55,0 millones de posiciones, aproximadamente una pasada sobre los datos) en una RTX 3060 Ti en cerca de una hora, con AdamW, learning rate 2e-3 con warmup y decaimiento lineal al final. La inicializacion fue aleatoria, sin reutilizar pesos de otro modelo.

El motor de Arkonium 1.6 incorpora una version mas rapida de la busqueda: mientras la GPU evalua un lote de posiciones, la CPU ya selecciona el siguiente lote. Las reglas de busqueda no cambian, solo el orden del trabajo, lo que aporta aproximadamente 1,5 veces las visitas por segundo del motor de Arkonium 0.9 en la misma GPU.

## Capacidades

- Evaluacion de posiciones de ajedrez y seleccion de movimientos mediante PUCT MCTS.
- Politica de movimientos con 4.168 logits, incluidas subpromociones.
- Estimacion de valor (puntuacion esperada) por posicion.
- Interfaz UCI para integracion en GUI y gestores de torneo de ajedrez.
- Juego en CPU: 721 visitas por segundo en CPU de 8 hilos, suficiente para partidas interactivas en hardware modesto.
- Juego en GPU: 3.527 visitas por segundo en una RTX 3060 Ti con el motor de Arkonium 1.6.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un motor de ajedrez, no un modelo de lenguaje.

## Casos de uso

- Analisis de partidas en local sin GPU: el modelo alcanza 721 visitas por segundo en CPU de 8 hilos, por lo que puede analizar posiciones en tiempo razonable en un portatil o en un servidor sin acelerador.
- Motor de ajedrez para GUI de escritorio: al exponer interfaz UCI, se integra en clientes como Arena, CuteChess o similar para juego y analisis.
- Entrenamiento de jugadores de nivel intermedio: con unos 2790 Elo estimados en la escala `UCI_Elo` de Stockfish, ofrece resistencia adecuada a jugadores de club sin la fuerza desmedida de un motor de alto nivel.
- Torneos de motores ligeros: su bajo consumo de recursos permite ejecutar varios motores en paralelo en una sola maquina para pruebas comparativas.
- Investigacion en MCTS y evaluacion de redes pequenas: el modelo sirve como referencia reproducible para estudiar el equilibrio entre tamano de red y visitas de busqueda.
- Despliegue en entornos con restricciones de memoria: el fichero de pesos de 14,7 MB en safetensors cabe holgadamente en cualquier sistema y se carga rapidamente.
- Generacion de puzzles y material didactico: combinado con la busqueda, puede filtrar posiciones por dificultad y verificar soluciones.

## Benchmarks y rendimiento

Posiciones no vistas en entrenamiento (200.000 posiciones, mismo split que Arkonium 0.9):

| Metrica | Arkonium 1.6-Lite | Arkonium 0.9 |
|---|---:|---:|
| Top-1 (coincide con el mejor movimiento de Stockfish) | 48,96 % | 51,82 % |
| Error de valor (MSE) | 0,0477 | 0,0387 |
| Entropia cruzada de politica | 1,6598 | 1,5635 |

Enfrentamiento directo contra Arkonium 0.9:

| Ajuste | Partidas | Victorias Lite | Tablas | Derrotas Lite | Puntuacion | Diferencia Elo (IC 95 %) |
|---|---:|---:|---:|---:|---:|---:|
| 400 visitas por movimiento | 59 | 3 | 33 | 23 | 19,5 : 39,5 | -123 (-187 a -66) |
| 0,5 s por movimiento | 60 | 9 | 22 | 29 | 20 : 40 | -120 (-207 a -53) |
| 0,5 s por movimiento, solo CPU | 60 | 5 | 24 | 31 | 17 : 43 | -161 (-241 a -95) |

Velocidad de busqueda (visitas por segundo, una partida a la vez, media sobre tres posiciones tras 3 segundos de busqueda):

| | RTX 3060 Ti | CPU (8 hilos) |
|---|---:|---:|
| Arkonium 1.6-Lite, motor Arkonium 1.6 | 3.527 | 721 |
| Arkonium 0.9, motor Arkonium 1.6 | 3.386 | 139 |
| Arkonium 0.9, motor Arkonium 0.9 (tal como se publico) | 2.058 | - |

Rating estimado (escala `UCI_Elo` de Stockfish 18, 0,5 s por movimiento):

| Motor | Rating | Metodo |
|---|---:|---|
| Arkonium 0.9 | 2910 (IC 95 %: 2827-2990) | medido: 96 partidas contra Stockfish 18 a niveles fijos de `UCI_Elo` |
| Arkonium 1.6-Lite | unos 2790 | estimado a partir del enfrentamiento a 0,5 s (-120, IC 95 %: -207 a -53) |

Puzzles de Lichess (1.050 puzzles, 150 por banda de 400 puntos de rating): 771/1050 resueltos a 400 visitas, frente a 874/1050 de Arkonium 0.9.

## Requisitos de hardware

- VRAM estimada para inferencia: minimos, dado que el fichero de pesos ocupa 14,7 MB en safetensors; la red es lo bastante pequena como para residir en memoria de sistema.
- GPU recomendadas: RTX 3060 Ti (medida en la model card, 3.527 visitas/s con el motor Arkonium 1.6); cualquier GPU con suficiente memoria para el lote de evaluacion sirve, ya que en GPU el cuello de botella es el codigo de busqueda, no la red.
- CPU: funciona en CPU de 8 hilos a 721 visitas/s; es el escenario para el que esta pensado.
- Cabe en cualquier GPU de consumo, incluida la gama baja, y en sistemas sin GPU.
- Opciones de despliegue: motor propio de Arkonium 1.6 con interfaz UCI; el motor de Arkonium 0.9 se conserva en su repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 3.527 visitas/s en RTX 3060 Ti y 721 visitas/s en CPU de 8 hilos (una partida a la vez, media sobre tres posiciones tras 3 segundos de busqueda).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Rating / fuerza | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Arkonium 1.6-Lite | 3.655.753 | SE-ResNet 10x128, PUCT MCTS | ~2790 `UCI_Elo` (estimado) | Apache 2.0 | Hugging Face |
| Arkonium 0.9 | 25.234.441 | SE-ResNet 20x256, PUCT MCTS | 2910 `UCI_Elo` (medido) | Apache 2.0 | Hugging Face |
| Stockfish 18 | no disponible | motor alfa-beta clasico | referencia de la escala `UCI_Elo` | GPL (segun proyecto Stockfish; verificar) | Distribucion oficial del proyecto |

El modelo comparable directo es Arkonium 0.9, del mismo autor y familia: Arkonium 1.6-Lite es unas 7 veces mas pequeno, mas rapido en CPU y aproximadamente 120-160 Elo mas debil. La comparacion con Stockfish 18 es solo de escala de rating, no de arquitectura.

## Limitaciones y advertencias

- El rating de ~2790 es una estimacion derivada de enfrentamientos contra Arkonium 0.9, no una medicion directa contra Stockfish; hereda la incertidumbre de ambas cifras.
- En GPU, el rendimiento esta limitado por el codigo de busqueda mas que por la red: la red mas pequena aporta pocas visitas extra y el modelo sigue siendo claramente mas debil que Arkonium 0.9 (unas 1,7 veces las visitas en el enfrentamiento a 0,5 s y aun asi derrota clara).
- En CPU es mas rapido pero no mas fuerte: 17 : 43 en 60 partidas a 0,5 s (-161 Elo).
- La estimacion de rating solo es valida en GPU; en CPU ambos motores juegan mas debil y Lite puntua peor.
- La escala `UCI_Elo` de Stockfish con un solo hilo no es un rating FIDE.
- Menor precision en politica y valor que Arkonium 0.9 (top-1 48,96 % frente a 51,82 %; MSE 0,0477 frente a 0,0387).
- Resuelve menos puzzles que Arkonium 0.9: 771/1050 frente a 874/1050 a 400 visitas.
- No es un modelo de lenguaje: no tiene capacidades de texto, vision, audio, tool calling ni agentes; los campos de idiomas y contexto no aplican.
- No se documentan sesgos; al entrenarse sobre evaluaciones de Stockfish, hereda las preferencias y posibles sesgos de ese motor.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del dataset de origen (CC0 segun la model card) y de cualquier componente del motor distribuido.
- El repositorio tiene 0,0 GB de tamano reportado y 59 descargas, con adopcion muy baja; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-1.6-Lite
- Arkonium 0.9 (modelo comparable y motor de referencia): https://huggingface.co/Convergent-ch/Arkonium-0.9
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
