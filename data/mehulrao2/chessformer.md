# mehulrao2/chessformer

## Resumen

ChessFormer es una familia de modelos transformer recurrentes y "conscientes de la geometria" disenados por Mehul Rao para jugar al ajedrez sin busqueda (searchless), es decir, prediciendo la jugada en un unico forward pass. El objetivo declarado es empujar la frontera de eficiencia en parametros: el checkpoint mas pequeno tiene 898.102 parametros (1,81 MB en bf16) y el mayor 8.929.998 parametros (17,88 MB), ambos con arquitectura de nucleo recurrente con bucles y supervision profunda por paso.

El modelo resuelve el problema de generar jugadas legales y razonables de ajedrez sin recurrir a arboles de busqueda tipo MCTS, lo que reduce drasticamente el coste computacional por jugada (el autor reporta 7-10 ms por movimiento en CPU para el checkpoint de 898K). Es relevante porque demuestra que un modelo de menos de 1 millon de parametros puede alcanzar Elo de nivel maestro en protocolos Stockfish con 600 partidas, y porque incorpora un mecanismo de geometria exacta de rayos (RayGeometry) sin parametros aprendidos.

El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y el codigo, scripts de entrenamiento y servidor de juego en navegador se distribuyen en el repositorio de GitHub del autor bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con nucleo en bucle (looped recurrent core), atencion con sesgo relativo 2D y RayGeometry estatica |
| Parametros totales | 898.102 (variante 898K) / 8.929.998 (variante 8.93M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (tablero de 8x8 con estado de enroque y al paso fusionado en los embeddings de casilla) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el autor no documenta esquemas de cuantizacion) |
| Idiomas soportados | No aplica (modelo de ajedrez, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

ChessFormer representa el tablero como exactamente 64 tokens, uno por casilla, con los derechos de enroque y el estado de captura al paso fusionados mediante broadcast en todos los embeddings de casilla. La innovacion central es RayGeometry: un unico producto matricial estatico `[own_occ, opp_occ] @ BETWEEN[64, 4096]` calcula, sin parametros aprendidos ni bytes en disco, rayos ortogonales y diagonales libres, rayos X con un bloqueador propio o rival (pines), ataques directos de pieza y seis contadores tacticos por casilla.

El nucleo es recurrente con bucles: la variante 898K itera 4 bloques x 4 bucles (16 capas efectivas, d=128, 8 cabezas) con FiLM por paso, embeddings de paso, una puerta residual de anclaje x0 y una matriz W_ray por paso; la variante 8.93M itera 6 bloques x 2 bucles (12 capas efectivas, d=320, 16 cabezas). Incluye una convolucion depthwise 5x5 de caballo y rey aplicada dentro del MLP SwiGLU sobre el tablero reestructurado como 8x8, para cubrir los ocho saltos de caballo y vecindades de rey y peon de forma nativa. La atencion usa un sesgo condicionado al tablero (GAB) sobre un banco de plantillas compartido, tabla de sesgo relativo 2D de 15x15, residuales de valor tipo ResFormer y compuerta sigmoide posterior a SDPA (estilo Qwen3 G1 Gate). Las cabezas son una cabeza de politica bilineal enriquecida en FP32 (Q·K^T, urgencia from/to y RayPolicyBias) y una cabeza de valor categorica HL-Gauss de 32 bins (898K) o 64 bins (8.93M).

En entrenamiento, la variante 898K-KD uso 180M posiciones mas 90M de destilacion de conocimiento; la variante 898K-GRPO anade un ajuste "Gentle Regret-GRPO"; la variante 8.93M uso 80M posiciones. Todos los pools de entrenamiento fueron depurados de posiciones solapadas con el conjunto DeepMind 10k mediante coincidencia exacta de tablero codificado en 66 bytes, para evitar fuga de datos en la evaluacion.

## Capacidades

- Prediccion de jugada legal en un unico forward pass (searchless), con logits de politica sobre slots legales y logit de valor de victoria.
- Evaluacion posicional: cabeza de valor categorica HL-Gauss que estima probabilidad de victoria.
- Generacion de jugadas legales mediante enmascarado de slots legales (`legal_slots`).
- Juego en navegador en modo "Tu contra el modelo" y "modelo contra modelo" (self-play), a traves de `scripts/play.py`.
- Integracion con MCTS en Rust (v2, 800 nodos) para mejorar la fuerza de juego.
- No soporta tool calling, ni agentes genericos, ni capacidades multilingues, ni vision, ni audio: es un modelo especifico de ajedrez.

## Casos de uso

- Motores de ajedrez ligeros para entornos con recursos limitados: el checkpoint 898K ocupa 1,81 MB en bf16 y se ejecuta en CPU a 7-10 ms por jugada, lo que permite desplegarlo en navegador, moviles o dispositivos embebidos sin GPU.
- Analisis de posiciones y evaluacion de jugadas: la cabeza de valor devuelve una probabilidad de victoria util para clasificar posiciones o priorizar candidatos en un motor hibrido.
- Generacion de datos de entrenamiento por self-play: el modo modelo contra modelo permite generar partidas sinteticas para entrenar otros modelos de ajedrez o sistemas de evaluacion.
- Prototipado de investigacion en "searchless chess": el codigo y los scripts de evaluacion permiten reproducir los benchmarks DeepMind 10k y el protocolo Stockfish 19 de 600 partidas.
- Integracion como prior de politica en MCTS: el autor reporta que con MCTS v2 en Rust (800 nodos) el 8.93M alcanza 3256 +/- 57 Elo en el protocolo de 600 partidas, util en pipelines de motores hibricos.
- Educacion y demostraciones interactivas: el servidor de juego en navegador sirve para mostrar el funcionamiento de transformers recurrentes aplicados a juegos de tablero.
- Comparacion de protocolos de evaluacion: sirve como referencia para estudiar la inflacion por tablas de las puntuaciones Elo de Stockfish con `UCI_LimitStrength`.

## Benchmarks y rendimiento

| Modelo | DeepMind 10k Puzzles | SF19 Pawn Protocol (600g) | SF19 Std Raw (100k nodos) | vs. SF 2500 (100g, 0 search) | + Rust MCTS v2 (800n) |
|---|---:|---:|---:|---:|---:|
| ChessFormer-898K (v0.2 KD) | 80,05% (78,9% S1) | 2203 +/- 38 | 2369 +/- 65 | 50,5% (+27 =47 -26) | 3188-3208 +/- 57 |
| ChessFormer-898K-GRPO | 79,17% | 2227 +/- 39 (+118 vs Pawn) | 2363 +/- 65 | No disponible | No disponible |
| ChessFormer-8.93M | 83,30% | 2284 +/- 41 | 2474 +/- 66 | 58,0% (+32 =52 -16) | 3256 +/- 57 |

Los ratings Elo con `UCI_LimitStrength` de Stockfish estan inflados por tablas en comparacion con pools humanos FIDE/Lichess, segun advierte el propio autor. El protocolo de 600 partidas a 50 ms contra `d3xvn/pawn` (Stockfish 19) se usa para comparacion homogenea, junto con la escalera estandar de 100k nodos y el benchmark de 10.000 puzzles de DeepMind con secuencia exacta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para el checkpoint 898K en bf16 (1,81 MB de pesos mas activaciones de 64 tokens); inferior a 200 MB para el 8.93M (17,88 MB de pesos).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; el modelo esta disenado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer, e incluso en CPU sin GPU dedicada (7-10 ms por jugada reportados en CPU para el 898K).
- Opciones de despliegue: paquete Python instalable con `pip install -e .` desde el repositorio de GitHub; carga via `load_from_hf("mehulrao2/chessformer", variant="898k"|"8.93m")`; servidor de juego en navegador con `python scripts/play.py`; MCTS v2 en Rust para busqueda opcional.
- Latencia y throughput: 7-10 ms por jugada en CPU (898K, segun el autor); no se reportan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ChessFormer-898K | 898.102 | 64 tokens (tablero) | 80,05% DeepMind 10k; 2203 Elo (600g) | MIT | Hugging Face + GitHub |
| ChessFormer-8.93M | 8.929.998 | 64 tokens (tablero) | 83,30% DeepMind 10k; 2284 Elo (600g) | MIT | Hugging Face + GitHub |
| d3xvn/pawn (Stockfish 19) | No disponible | No aplica (motor de busqueda) | Referencia del protocolo de 600 partidas | No disponible | Usado como baseline por el autor |
| Motores searchless previos (p. ej. enfoques tipo AlphaZero sin busqueda) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos searchless de ajedrez no esta documentada en la informacion disponible; el unico baseline explicito es el motor Stockfish 19 con `d3xvn/pawn` usado como referencia en el protocolo de evaluacion.

## Limitaciones y advertencias

- Modelo de dominio especifico: solo ajedrez; no es un modelo de lenguaje y no admite instrucciones en lenguaje natural ni tool calling.
- Riesgo de alucinacion en el sentido de jugadas ilegales: el muestreo debe enmascararse con `legal_slots`; sin ese enmascarado la cabeza de politica puede producir slots no legales.
- Ratings Elo con `UCI_LimitStrength` de Stockfish inflados por tablas; no son comparables directamente con Elo humano FIDE o Lichess.
- Evaluacion con posible fuga mitigada pero no eliminada: el autor depuro posiciones solapadas con DeepMind 10k mediante coincidencia exacta de 66 bytes, pero no se documentan analisis adicionales de contaminacion.
- Contexto fijo de 64 tokens: no escala a variantes del juego con tableros mayores sin rediseno.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo se distribuye sin garantias y con 0 descargas/0 likes en Hugging Face, lo que implica ausencia de validacion comunitaria.
- Repositorio de Hugging Face con tamano reportado de 0.0 GB en la metadata, aunque la model card indica pesos bf16 de 1,81 MB y 17,88 MB; conviene verificar la integridad de los ficheros al descargar.
- No se documentan sesgos de otro tipo (geograficos, de idioma) porque el dominio es puramente ajedrecistico.

## Enlaces

- Hugging Face: https://huggingface.co/mehulrao2/chessformer
- GitHub (codigo, scripts de entrenamiento, evaluacion y servidor de juego): https://github.com/mehulrao/chessformer
- Benchmark DeepMind 10k Puzzles: referenciado en la model card (sin URL directa en la informacion proporcionada)
- Protocolo Stockfish 19 / d3xvn/pawn: referenciado en la model card (sin URL directa en la informacion proporcionada)
