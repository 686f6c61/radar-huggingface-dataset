# AIHeikki/mishra-chess-5m

## Resumen

Mishra-Chess-5M es un transformer espacial de tablero de ajedrez de 5.000.455 parámetros desarrollado por AIHeikki, entrenado desde cero en Apple Silicon con la librería `mlx` y compilado a un motor C++17 con Apple Accelerate AMX. El modelo recibe exclusivamente el estado del tablero como tensor canónico de 64 casillas por 32 canales (sin tokens de texto) y produce logits de política factorizados sobre pares (casilla origen, casilla destino), enmascarados estrictamente a movimientos legales de bitboard, junto con una cabeza de valor WDL (win/draw/loss). Forma parte de la trilogía especialista Mishra-Class 5M junto a mishra-grid-5m y mishra-rescue-5m.

El modelo resuelve un problema acotado pero relevante para investigación: la toma de decisiones espaciales ultra-rápidas en local, con latencias declaradas de 2,1 a 2,3 ms por movimiento en el motor AMX y 1,86 ms en inferencia neuronal pura, a coste cero de GPU en la nube. Su interés actual radica en demostrar que un transformer diminuto, entrenado con 38.785 posiciones y sin texto, puede competir en escenarios concretos con motores de decisión basados en LLM alojados, mucho más lentos (148,6 ms de mediana HTTP en el motor Jev 1.13.0).

No es un sustituto de Stockfish ni un modelo de propósito general: es una prueba de concepto de investigación sobre decisión neuronal espacial local, con licencia Apache-2.0 y pesos en safetensors FP16 (9,56 MiB) más artefactos NumPy/MLX y binario AMX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espacial de tablero (7 bloques Pre-RMSNorm, d_model=256, 8 cabezas de atención, sesgo relativo espacial 2D aprendido de 8x64x64, SwiGLU con d_ff=512) |
| Parametros totales | 5.000.455 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de tokens de texto; entrada fija de tensor [64, 32] (64 casillas x 32 canales) |
| Tipos de cuantizacion | FP16 (safetensors y NPZ); FP32 en el binario AMX contiguo; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo sin texto; entrada exclusivamente de estado de tablero) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16), NPZ (NumPy/MLX, FP16), binario AMX contiguo (FP32) |

## Arquitectura y entrenamiento

La entrada es un tensor canónico [64, 32] por lado a mover, con 12 planos de piezas, planos de seguridad del rey, enroque y captura al paso, planos tácticos de ataque y clavadas, y un rastro de movimientos recientes; no hay tokens de texto en ningún punto. El tronco son 7 bloques transformer con Pre-RMSNorm, 8 cabezas de atención y un sesgo relativo espacial 2D aprendido de dimensiones 8x64x64, más una MLP SwiGLU con d_ff=512. Las cabezas son una política bilineal factorizada (origen, destino) enmascarada estrictamente a movimientos legales de bitboard y una cabeza de valor WDL.

El entrenamiento se realizó íntegramente en local sobre Apple Silicon con `mlx`, usando 38.785 posiciones y con una auditoría de cero fugas: 0 colisiones de FEN contra las 446 FEN de evaluación (Holdout-120 más Jevlab). No se documentan en la información disponible el número de tokens de entrenamiento (no aplica), la composición del dataset más allá del recuento de posiciones, ni si hubo RLHF o DPO. La innovación destacable es la paridad numérica entre la GPU MLX y el motor C++17 AMX (diferencia máxima de WDL de 1e-7) y la separación explícita entre pesos neuronales puros (Mode 0) y ejecución híbrida System-1.5 (Mode 1, v9.1), que añade Flood-Fill King-Cage, un finalizador de mate en 2 y un StatefulZobristSessionTracker.

## Capacidades

- Generación de movimientos de ajedrez legales mediante política bilineal enmascarada a bitboard.
- Evaluación posicional WDL (victoria, tablas, derrota) con cabeza de valor dedicada.
- Decisión espacial pura sin tokens de texto: entrada exclusiva de estado de tablero canónico.
- Invariancia de orden por representación canónica del tablero (24/24 en la sonda JevBench Menu-Reversal).
- Ejecución local de baja latencia: 1,86 ms en inferencia neuronal pura y 2,00-2,26 ms en modo híbrido.
- Ejecución híbrida System-1.5 con finalizador de mate y seguimiento de estado Zobrist para evitar estancamientos con rey desnudo.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento textual.
- No dispone de etiquetas think ni de ningún mecanismo de razonamiento en lenguaje natural.

## Casos de uso

- Investigación en decisión espacial neuronal: usar el modelo como banco de pruebas reproducible para estudiar cómo un transformer diminuto aprende representaciones de tablero sin texto, aprovechando la auditoría de cero fugas y los artefactos con checksums publicados.
- Motor de ajedrez local en Apple Silicon: compilar el motor C++17 AMX y desplegarlo en macOS con latencias de 2,1-2,3 ms por movimiento, sin GPU en la nube ni coste por hora.
- Comparativa de paradigmas de decisión: enfrentar el modelo contra motores basados en LLM alojados (como Jev 1.13.0) para medir latencia y calidad en partidas controladas con aperturas ECO, dado el resultado declarado de 2-0 y 16-0 en el barrido de 8 aperturas.
- Estudio de híbridos neuro-simbólicos: analizar la diferencia entre Mode 0 (70/120 en Holdout-Chessmaster-120) y Mode 1 (95-96/120) para cuantificar cuánto aporta el código táctico sobre los pesos puros.
- Docencia y divulgación: el modelo cabe en 9,56 MiB y se ejecuta en portátiles Apple, lo que permite demostrar en aula un transformer completo de ajedrez con pesos inspeccionables.
- Servicio local compatible con OpenAI: el servidor `autogame_server.py` expone una API compatible con OpenAI en 127.0.0.1:8788, útil para integrar el motor en herramientas de análisis o autogame studio sin dependencias externas.
- Pruebas de regresión de motores: usar la invariancia de orden (24/24) y la paridad MLX/AMX (1e-7) como casos de prueba en pipelines de validación de motores de ajedrez.

## Benchmarks y rendimiento

| Suite de evaluacion | Mode 0 (neural puro) | Mode 1 (hibrido v9.1) | Referencia |
|---|---|---|---|
| Holdout-Chessmaster-120 (puzzles tácticos) | 70/120 (58,33%), 1,86 ms | 95-96/120 (79,2-80,0%), 0,0% trampas, 2,00-2,26 ms | Gemma Gladiator E2B: 77,5% (109,9 ms); Qwen3.5-4B: 70,8% (260,8 ms) |
| Partida en vivo vs. Jev 1.13.0 (2 partidas, colores cambiados) | No disponible | 2-0 (2 mates): 21...Bf5# con negras y 29.Rd5# con blancas | Jev 1.13.0: 0 victorias, 148,6 ms mediana HTTP |
| Match 8 aperturas ECO (16 partidas, colores cambiados, tope 100 ply) | Baseline: +0 =10 -6 vs. Mode 1 | +16 =0 -0 vs. Greedy (16/16 mates, 0 sin terminar), 2,10 ms | Sin estancamientos de rey desnudo en Italiana, Ruy López, Siciliana, Francesa, QGD, Caro-Kann, Inglesa e India de Rey |
| JevBench Menu-Reversal Invariance | 24/24 (100%) acción idéntica | 24/24 (100%) acción idéntica | Invariancia de orden exacta por representación canónica |

## Requisitos de hardware

- VRAM estimada: 9,56 MiB en FP16 (safetensors o NPZ) y 19,08 MiB en el binario AMX FP32; el modelo cabe holgadamente en cualquier GPU consumer y en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M3 o superior según la model card) para el motor AMX; la inferencia MLX funciona en GPU de Apple. No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en sistemas integrados, dado su tamaño inferior a 10 MiB en FP16.
- Opciones de despliegue: motor propio C++17 con Apple Accelerate AMX (`libpicogladiator_5m.dylib`), runtime MLX, y servidor FastAPI/uvicorn con API compatible con OpenAI (`autogame_server.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,1-2,3 ms por movimiento en el motor AMX (v9.1, top_k=3), 1,86 ms en inferencia neuronal pura y 11,16 ms con top_k=12. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mishra-Chess-5M | 5.000.455 | Tensor [64, 32], sin texto | 79,2-80,0% en Holdout-120 (Mode 1); 2,00-2,26 ms | Apache-2.0 | Hugging Face, MLX y motor C++17 AMX |
| Gemma Gladiator E2B | No disponible | Texto | 77,5% en Holdout-120; 109,9 ms | No disponible | Referencia de comparación en la model card |
| Qwen3.5-4B | No disponible | Texto | 70,8% en Holdout-120; 260,8 ms | No disponible | Referencia de comparación en la model card |
| Jev 1.13.0 | No disponible | Texto (servicio alojado) | 0 victorias en 2 partidas; 148,6 ms mediana HTTP | No disponible | Servicio alojado |

## Limitaciones y advertencias

- Los pesos neuronales puros (Mode 0) resuelven 70/120 puzzles y se estancaron al forzar mate con rey desnudo en 50 movimientos en una partida en vivo (25.Rxh7); el mate solo se logró con el código táctico del modo híbrido.
- El modelo no acepta texto: no puede responder benchmarks de texto abierto, como la suite de tickets de soporte de JevBench.
- No es un sustituto de Stockfish: con 5M de parámetros y 2 ms no alcanza el nivel de un motor alfa-beta clásico de 3600 Elo.
- No se documentan sesgos conocidos, riesgo de alucinación en el sentido habitual (no genera lenguaje) ni limitaciones idiomáticas, al carecer de entrada y salida de texto.
- La licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantías sobre robustez en producción ni sobre el nivel de juego fuera de los escenarios evaluados.
- El motor AMX depende de Apple Accelerate y de macOS en Apple Silicon; no se documenta soporte para otras plataformas.
- El repositorio registra 0 descargas y 0 likes, y la model card no incluye resultados de benchmarks independientes fuera de los publicados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/AIHeikki/mishra-chess-5m
- Modelo hermano (microgrid): https://huggingface.co/AIHeikki/mishra-grid-5m
- Modelo hermano (rescue): https://huggingface.co/AIHeikki/mishra-rescue-5m
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada.
