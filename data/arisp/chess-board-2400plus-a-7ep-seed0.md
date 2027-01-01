# Arisp/chess-board-2400plus-a-7ep-seed0

## Resumen

`chess-board-2400plus-a-7ep-seed0` (nombre actual del repositorio: `chess-board-strong`) es un transformer de 22,2 millones de parametros desarrollado por Arisp que predice el movimiento que jugaria un humano de nivel 2400+ en Lichess a partir de la posicion actual del tablero. No es un motor de ajedrez clasico: no usa busqueda, ni etiquetas de motor, ni mascarilla de legalidad durante el entrenamiento, sino aprendizaje por imitacion puro sobre partidas humanas de alto nivel.

El modelo recibe el tablero como 64 tokens de casilla (vistos desde el lado que mueve) y dispone de dos cabezas: una de movimiento (prediccion de origen-destino sobre un vocabulario fijo de 1.968 movimientos) y otra de resultado (victoria/tablas/derrota para el lado que mueve). Se entrenó sobre 10 millones de partidas de Lichess (marzo de 2023 a junio de 2025) con ambos jugadores por encima de 2400 de Elo y un reloj inicial minimo de 180 segundos.

Su relevancia es doble: por un lado, sirve como modelo de referencia de "como juega un humano fuerte" para analisis de partidas, entrenamiento y evaluacion; por otro, forma parte de una familia disenada para estudiar variabilidad entre entrenamientos (existe un gemelo con distinta semilla, `chess-board-strong-twin`) y para investigacion en interpretabilidad. Tiene licencia MIT, pesa unos 0,1 GB y cabe en cualquier GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con stem convolucional (3 convoluciones 3x3 sobre tablero 8x8) y 12 bloques pre-LayerNorm, d=384, 6 cabezas, MLP ReLU x4, sin mascara de atencion |
| Parametros totales | 22.246.727 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de casilla (tablero completo); sin ventana de contexto textual |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp32; no se documentan recetas de cuantizacion) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; la entrada es estado de tablero) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La entrada se construye desde la perspectiva del lado que mueve (para negras se refleja el tablero y se intercambian colores): un codigo de pieza por casilla, mas derechos de enroque, casilla de en passant, contador de repeticiones y casillas del movimiento anterior, todo embebido y sumado a cada token de casilla. El stem aplica tres convoluciones 3x3 sobre el tablero 8x8 y una proyeccion aprendida por casilla. El cuerpo son 12 bloques transformer pre-LayerNorm con atencion sin mascara. La cabeza de movimiento usa un esquema origen-destino: cada casilla emite una query y una key, y el logit del movimiento es el producto de la query de la casilla origen por la key de la casilla destino, mas un termino de promocion; se puntua sobre un vocabulario fijo de 1.968 movimientos en el sistema de coordenadas del que mueve. La cabeza de resultado promedia los tokens finales para predecir victoria, tablas o derrota del lado que mueve.

El entrenamiento se hizo sobre 10 millones de partidas de Lichess (estandar, con rating, entre marzo de 2023 y junio de 2025, ambos jugadores 2400+, reloj inicial >= 180 s), con 5.000 partidas de validacion (las mas recientes). Cada epoca muestrea 16 posiciones aleatorias de cada partida (nuevas en cada epoca; todas si la partida es mas corta), lo que supone 159,7 millones de posiciones por epoca. La funcion de perdida combina entropia cruzada de movimiento (peso 1,0) y de resultado (peso 0,3). Optimizador AdamW (betas 0,9/0,95, weight decay 0,1), batch de 2.048 posiciones, precision bf16, una sola NVIDIA B200. Se ejecutaron 7 epocas con un unico schedule coseno (pico 0,001, 2.000 pasos de warmup, hasta 1e-05): 545.860 pasos, unos 1.118 millones de posiciones vistas. La perdida de movimiento en validacion al final de cada epoca fue 1.3988, 1.3617, 1.3370, 1.3054, 1.2691, 1.2240 y 1.1972; se selecciono el checkpoint con mejor perdida de validacion. No hubo RLHF, DPO ni busqueda durante el entrenamiento.

## Capacidades

- Prediccion del movimiento mas probable segun la distribucion de jugadores humanos de 2400+ Elo en Lichess, a partir de la posicion actual.
- Prediccion del resultado esperado (victoria/tablas/derrota) para el lado que mueve.
- Evaluacion de la probabilidad de cada movimiento legal filtrando la salida con el vocabulario de movimientos y la lista de movimientos legales de python-chess.
- Funciona como modelo de "estilo humano" para analisis de partidas, no como motor de busqueda.
- Entrada basada en tablero (no en secuencia de jugadas), con informacion de enroque, en passant, repeticiones y movimiento previo.
- No dispone de tool calling, function calling ni soporte de agentes; no es un modelo de lenguaje.
- No tiene modo de razonamiento ni vision; la entrada es el estado de tablero.
- Capacidad especial: forma parte de una familia con modelos gemelos (distinta semilla), modelos PGN (secuencia de movimientos en texto) y checkpoints post-self-play, pensados para estudios de interpretabilidad y reproducibilidad.

## Casos de uso

- Analisis de partidas humanas: dada una posicion, el modelo da la probabilidad de cada movimiento legal segun un jugador de 2400+, util para detectar errores o comparar la eleccion del jugador con la distribucion esperada de jugadores fuertes.
- Entrenamiento y tutorizacion: generar recomendaciones de movimiento con probabilidad asociada para mostrar a estudiantes de ajedrez que jugaria un humano fuerte en cada posicion.
- Investigacion en modelado del comportamiento humano: el modelo aprende una distribucion de decisiones humanas de alto nivel, util como referencia en estudios de teoria de juegos o ciencia cognitiva comparando estrategias humanas vs. motores.
- Estudio de reproducibilidad: la familia incluye un gemelo entrenado con la misma configuracion y datos pero distinta semilla (`chess-board-strong-twin`), permitiendo medir la varianza entre entrenamientos.
- Interpretabilidad: al ser un transformer pequeno (22M) sobre 64 tokens de casilla, es viable inspeccionar atenciones y activaciones para entender que informacion usa el modelo (material, rey, estructura, riesgos tacticos) al predecir movimientos.
- Prototipado de agentes de ajedrez estilo humano: como componente de un bot que juegue de forma "realista", combinando la distribucion de movimientos del modelo con muestreo estocastico.
- Benchmarking interno: servir de linea base en tareas de prediccion de movimientos (top-1, loss) frente a modelos PGN de la misma familia u otros modelos de imitacion de ajedrez.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de movimiento (validacion, todas las posiciones de 5.000 partidas) | 1,1975 |
| Top-1 en validacion (el movimiento jugado es el mas probable) | 58,9% |
| Entropia cruzada de resultado (validacion) | 0,8615 |
| Rating frente a niveles del motor de Lichess (400 partidas por nivel, movimiento legal mas probable) | 2378 ± 37 (escala de Maia-2) |
| Comparacion con `chess-board-weak` en la misma prueba | 1939 ± 37 |

La escala del rating sigue la de Maia-2 y debe usarse para comparar modelos, no como rating humano. El modelo no puede superar aproximadamente 2449 en esa escala.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,25M de parametros. En fp32 ocupa unos 89 MB de pesos; en bf16/fp16 unos 45 MB. Con overhead de activaciones en un batch pequeno de posiciones (tokens de 64 casillas) el consumo total se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre. Para entrenamiento del autor se uso una NVIDIA B200 (bf16, batch 2.048); para inferencia y evaluacion son suficientes GPUs de consumo.
- GPU de consumo: si, cabe en cualquier GPU consumer (RTX 3060, RTX 4090, RTX 4060 Ti, incluso iGPU con suficiente memoria), asi como en Apple Silicon (MPS) o incluso CPU para batches pequenos.
- Opciones de despliegue: el modelo se carga directamente como modulo PyTorch con `safetensors.torch.load_file` y los modulos `bt_model`/`bt_data` del repositorio; no se documenta soporte para vLLM, TGI, llama.cpp u Ollama (no es un LLM). Entorno minimo: `torch`, `python-chess`, `numpy`, `safetensors`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano (22M) y entrada corta (64 tokens), la inferencia individual deberia ser del orden de milisegundos en GPU moderna, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chess-board-strong` (este) | 22,25M | Tablero (64 tokens) | Top-1 58,9%; rating 2378 ± 37 en escala Maia-2 | MIT | Hugging Face |
| `chess-board-weak` | No disponible en la ficha | Tablero | Rating 1939 ± 37 en misma prueba | MIT (presumible, mismo autor) | Hugging Face |
| `chess-board-strong-twin` | Igual configuracion que este (22M) | Tablero | No disponible en la informacion | MIT (mismo autor) | Hugging Face |
| `chess-pgn-strong-twin` | No disponible | Secuencia de movimientos en texto (PGN) | No disponible | MIT (mismo autor) | Hugging Face |
| Maia-2 | No disponible en la informacion | Posicion de tablero | Referencia de la escala usada (no hay datos directos) | No disponible | No disponible |

La comparacion relevante en rendimiento solo esta disponible frente a `chess-board-weak` (mismo protocolo de evaluacion: 2378 ± 37 frente a 1939 ± 37). El resto de modelos de la familia comparten datos o configuracion, pero no se han publicado numeros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de imitacion de jugadores humanos de 2400+: no se comporta como un motor optimizado y su eleccion de jugada no es necesariamente la mejor objetivamente. No debe usarse como sustituto de un motor en contextos competitivos o de analisis de mejor jugada exacta.
- Riesgo de alucinacion en sentido ajedrecistico: la salida de la cabeza de movimiento se evalua sobre un vocabulario fijo de 1.968 movimientos; para jugar es legal es necesario filtrar con la lista de movimientos legales del tablero. No aplica una mascarilla legal durante el entrenamiento.
- Sesgos derivados de los datos: las partidas provienen solo de Lichess, con ambos jugadores 2400+, reloj inicial >= 180 s, entre marzo de 2023 y junio de 2025. Estilos, aperturas y aperturas especificas de la comunidad de Lichess estan sobrerrepresentados respecto a otras modalidades (ajedrez clasico lento, OTB u otras plataformas).
- El rating en escala Maia-2 (2378 ± 37) no debe interpretarse como un Elo humano; el autor indica que el modelo no puede superar aproximadamente 2449 en esa escala.
- Licencia MIT: uso comercial permitido con atribucion y sin garantia; conviene revisar los terminos de la licencia completa.
- No es un modelo de lenguaje: no maneja idiomas, tool calling ni texto libre; entrada y salida estan restringidas al estado del tablero y a la prediccion de movimiento y resultado.
- Los datos de idiomas y de cuantizacion no estan disponibles; no hay recetas oficiales de cuantizacion ni versiones cuantizadas publicadas.
- La evaluacion de resultado (victoria/tablas/derrota) tiene entropia cruzada de 0,8615, lejos de una prediccion perfecta; no debe tomarse como evaluacion fiable de posiciones fuera de la distribucion de partidas 2400+ de Lichess.

## Enlaces

- Hugging Face: https://huggingface.co/Arisp/chess-board-2400plus-a-7ep-seed0
- Modelo gemelo (misma configuracion, otra semilla): https://huggingface.co/Arisp/chess-board-strong-twin
- Modelo PGN con las mismas partidas: https://huggingface.co/Arisp/chess-pgn-strong-twin
- Modelo debil de la familia: https://huggingface.co/Arisp/chess-board-weak
- Variante tras self-play (strong): https://huggingface.co/Arisp/chess-board-strong-rl
- Variante tras self-play (weak): https://huggingface.co/Arisp/chess-board-weak-rl
- Modelo de 5 epocas (strong): https://huggingface.co/Arisp/chess-board-strong-5ep
- Modelo de 5 epocas que ademas predice la respuesta: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- Codigo y experimentos: https://github.com/AriSpiesberger/Memorize
