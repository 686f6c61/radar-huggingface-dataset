# athulvroffical/TouchlineLM

## Resumen

TouchlineLM es un modelo de lenguaje de 4,2 millones de parámetros desarrollado por el usuario athulvroffical, un transformer decoder-only de estilo NanoGPT entrenado desde cero sobre datos estructurados de analítica de fútbol. El modelo se distribuye junto con un motor de inferencia propio en PyTorch que implementa caché KV dinámica y estática, batching lockstep y batching continuo a nivel de iteración. Su propósito no es competir con LLM de propósito general, sino servir como artefacto de investigación reproducible para el dominio estrecho del análisis de eventos futbolísticos.

La arquitectura es deliberadamente compacta: 4 capas, dimensión de modelo 256, 4 cabezas de atención y 1.024 tokens de contexto, con embeddings de entrada y salida atados y un vocabulario de 4.096 tokens BPE a nivel de byte, ampliado con tokens especiales de dominio (narrative, player_dossier, tactical_qa). El entrenamiento se realizó sobre 1.980 documentos analíticos derivados de los 64 partidos del Mundial de Fútbol 2022 del conjunto de datos abierto de StatsBomb, con particiones a nivel de partido para evitar fugas de información.

Su relevancia actual es fundamentalmente metodológica: demuestra un pipeline completo de entrenamiento e inferencia de un modelo de dominio específico, con métricas de rendimiento de inferencia medidas sobre una GPU de consumo (RTX 4050 Laptop, 6 GB). No obstante, con 3.000 pasos de entrenamiento y un corpus de unas 456.000 palabras, sus capacidades lingüísticas son muy limitadas y no debe confundirse con un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only custom (`TouchlineNanoGPT`), estilo NanoGPT |
| Parametros totales | 4.198.912 (~4,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`final_model.pt`) y `model_config.json`; no compatible con `transformers.AutoModelForCausalLM` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 4 capas, `d_model=256`, 4 cabezas de atención de dimensión 64 y feed-forward de 1.024 unidades. Usa Pre-LayerNorm con epsilon 1e-5, codificación posicional rotatoria (RoPE, base 10.000), atención con `scaled_dot_product_attention` de PyTorch (SDPA) y atado de embeddings de entrada y salida. El vocabulario es de 4.096 tokens mediante un BPE a nivel de byte entrenado sobre el corpus futbolístico, con tokens especiales `<|narrative|>`, `<|player_dossier|>`, `<|tactical_qa|>` y `<|endoftext|>`.

El entrenamiento se realizó desde cero durante 3.000 pasos con AdamW (lr 6e-4, min_lr 6e-5, weight_decay 0,1, betas 0,9/0,95, warmup 200 pasos, grad_clip 1,0), longitud de secuencia 512, batch de 16 y semilla determinista 42, con dropout 0,1 y sin sesgo. El corpus procede de StatsBomb Open Data: 64 partidos del Mundial 2022 convertidos en 1.980 documentos (narrativas de partido, dosieres de jugadores y preguntas tácticas), con partición a nivel de partido: 47 partidos de entrenamiento (1.445 documentos, 332.752 palabras), 8 de validación (247 documentos, 57.128 palabras) y 9 de prueba (288 documentos, 66.252 palabras). No se documenta fase de RLHF ni DPO.

## Capacidades

- Generación de texto corto dentro del dominio de analítica de eventos futbolísticos (narrativas de partido, resúmenes estadísticos).
- Generación de dosieres de jugadores y respuestas tácticas mediante los tokens especiales de tarea.
- Producción de métricas y terminología del dominio (por ejemplo, key passes, expected assists, xA) en formato de texto estructurado.
- Inferencia con caché KV dinámica y estática a través del motor propio `TouchlineInferenceEngine`.
- Batching lockstep homogéneo y batching continuo a nivel de iteración con slots configurables.
- Generación determinista con `temperature=0.0` y semilla fija.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe nula más allá del inglés.

## Casos de uso

- Investigación educativa sobre entrenamiento de LLM desde cero: el modelo y su configuración completa permiten reproducir un pipeline NanoGPT de principio a fin en hardware de consumo, útil para docencia y experimentación.
- Estudio de motores de inferencia: el `TouchlineInferenceEngine` sirve como referencia práctica para comparar caché KV dinámica frente a estática, batching lockstep frente a continuo, con métricas de TTFT y throughput publicadas.
- Prototipado de generación de narrativas de partido: dado un contexto de eventos, el modelo puede completar frases descriptivas breves con terminología estadística, útil como base para sistemas de resumen deportivo.
- Extracción de plantillas de dosieres de jugadores: los tokens de tarea permiten condicionar la generación a formatos de ficha, aprovechables como generador de borradores en herramientas de scouting.
- Benchmark de referencia para modelos de dominio: sirve como línea base de perplexidad y latencia contra la que comparar modelos especializados más grandes en analítica deportiva.
- Pruebas de despliegue en entornos con VRAM mínima: con unos 105 MB de VRAM pico en batching continuo, cabe en GPUs integradas o de gama baja para validar infraestructura de serving antes de escalar.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Pasos de entrenamiento | 3.000 |
| Mejor pérdida de validación | 0,4492 |
| Pérdida en test (held-out) | 0,4808 |
| Perplejidad en test | 1,6174 |
| Throughput, caché KV dinámica (1 petición) | ~950–1.025 tok/s |
| Throughput, batching lockstep estático (B=8) | 4.482,3 tok/s (4,44x sobre secuencial) |
| Throughput agregado, batching continuo (M=8, λ=15 req/s) | 615,01 tok/s |
| TTFT extremo a extremo, batching continuo | 2,39 ms (9,23x mejor que 22,05 ms lockstep) |
| Espera en cola, batching continuo | 0,43 ms (46,5x menor que 19,96 ms) |
| VRAM pico asignada, batching continuo | 104,69 MB (33,7% menos que 157,86 MB estático a B=8) |

Mediciones realizadas en NVIDIA GeForce RTX 4050 Laptop GPU (6 GB VRAM, CUDA 12.8, FP32). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP32 de 4,2 M de parámetros ocupa del orden de 17 MB en pesos; con caché KV y batching continuo el pico medido es de 104,69 MB a M=8, y de 157,86 MB en lockstep estático a B=8.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 1 GB de VRAM; el modelo fue validado en una RTX 4050 Laptop de 6 GB.
- Cabe holgadamente en GPUs de consumo (RTX 3050, RTX 4060, GTX 1660) e incluso en entornos con poca memoria; también puede ejecutarse en CPU, aunque no se documentan métricas.
- Opciones de despliegue: únicamente el motor propio `TouchlineInferenceEngine` (`src/inference/engine.py`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: TTFT de 2,39 ms y throughput agregado de 615 tok/s en batching continuo con 8 slots y llegadas Poisson a 15 req/s sobre RTX 4050.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|
| TouchlineLM | 4,2 M | 1.024 | Apache 2.0 | Motor propio PyTorch | Dominio futbolístico, entrenado desde cero |
| GPT-2 small | 124 M | 1.024 | MIT | `transformers`, llama.cpp | Modelo generalista, mucho mayor |
| TinyLlama 1.1B | 1,1 B | 2.048 | Apache 2.0 | `transformers`, vLLM, llama.cpp | Generalista, entrenado con ~3 billones de tokens |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | `transformers`, llama.cpp | Generalista compacto, con datos multilingües |

TouchlineLM no es directamente comparable en capacidad con estos modelos por su escala y especialización; la comparación relevante es metodológica (pipeline propio, dominio cerrado) más que de rendimiento en tareas generales. No se dispone de benchmarks comunes para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Escala muy reducida: 4,2 M de parámetros y 3.000 pasos de entrenamiento limitan severamente la coherencia y la generalización del texto generado.
- Dominio cerrado: entrenado solo con 64 partidos del Mundial 2022; el vocabulario y los patrones fuera de ese corpus no están cubiertos.
- Riesgo elevado de alucinación: al ser un modelo pequeño sin alineamiento (sin RLHF/DPO), puede generar estadísticas o nombres plausibles pero falsos.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Incompatibilidad con el ecosistema `transformers`: requiere el motor de inferencia incluido, lo que dificulta su integración en stacks estándar.
- Los datos brutos de StatsBomb no se redistribuyen; conviene revisar los términos de uso de StatsBomb Open Data para cualquier uso derivado.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero la calidad del modelo hace desaconsejable su uso en producción sin validación exhaustiva.
- Sin soporte de tool calling, agentes ni multimodalidad; no apto como asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/athulvroffical/TouchlineLM
- Repositorio GitHub: https://github.com/Athullvr/TouchlineLM
- StatsBomb Open Data: https://github.com/statsbomb/open-data
- NanoGPT (referencia arquitectónica): https://github.com/karpathy/nanoGPT
