# j-llm/Ling-3.3-flash-hVQ-564B-one-dgx

## Resumen

`j-llm/Ling-3.3-flash-hVQ-564B-one-dgx` es una cuantización vectorial (hVQ) experimental del modelo base `inclusionAI/Ling-3.3-flash`, publicada por el usuario `j-llm`. No se trata de un modelo entrenado de forma independiente, sino de una compresión con pérdida de los pesos lógicos de ~564,47B de elementos del modelo original, reducidos a 115,9112 GB (107,9507 GiB), con un promedio efectivo de 1,6428 bits por peso (BPW).

La compresión se aplica a las 68 capas MoE, cada una con 512 expertos enrutados (34.816 estructuras de experto, sin poda de ningún experto), manteniendo ~24,96B de parámetros activos por token. El objetivo declarado es permitir la ejecución en una única máquina NVIDIA DGX Spark (arquitectura GB10 `sm_121a` y ARM64) mediante un runtime nativo propio.

Es relevante ahora porque demuestra una vía de compresión agresiva (cercana a 1,5 BPW en el banco de expertos) para modelos MoE de gran escala, aunque el propio autor la marca como "experimental Stage-1" y sin validar con los cargadores estándar: requiere un runtime personalizado (`ling33-hvq-run`) y los benchmarks end-to-end están pendientes (TBD). Hoy solo tiene 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE (68 capas MoE, 512 expertos enrutados por capa) y cuantización vectorial hVQ (DQV3) |
| Parametros totales | ~564,47B elementos de peso lógicos en el modelo base |
| Parametros activos | ~24,96B por token |
| Longitud de contexto | No disponible (el contexto de 1M del base no se conserva de forma verificada en Stage 1) |
| Tipos de cuantizacion | Cuantización vectorial hVQ/DQV3 a 12 bits (K=4096, capas L04..L63) y 13 bits (K=8192, capas L64..L71); 1,6428 BPW promedio total, 1,5216 BPW en banco de expertos, 1,500/1,625 BPW de índice de código |
| Idiomas soportados | en, ja, zh |
| Licencia | MIT |
| Formato de pesos | Artefactos propios divididos en 4 ficheros principales de peso + JSON de metadatos (11,7570 GB) + 68 capas MoE (104,1542 GB); fichero mayor 10,04 GB; sin safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo transformer con 68 capas de mezcla de expertos y 512 expertos enrutados por capa, totalizando 34.816 estructuras de experto. La versión publicada por `j-llm` no reentrena esos pesos: aplica una cuantización vectorial con pérdida (hVQ, kernel DQV3) sobre el banco de expertos, manteniendo intacto el enrutado conceptual (Top-8 MoE por defecto en decodificación de texto) y sin podar expertos.

La asignación de bits es heterogénea: 60 capas (L04..L63) usan índices de 12 bits con libro de códigos K=4096 y 8 capas (L64..L71) usan 13 bits con K=8192, más escalas y libros de códigos. El autor reporta tres definiciones de BPW para evitar ambigüedad: 1,6428 BPW global, 1,5216 BPW restringido a expertos y 1,500/1,625 BPW de solo índice. No se indica en la información disponible el volumen de tokens, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y conversación en modo chat (pipeline `text-generation`, `conversational`), en inglés, japonés y chino.
- Decodificación Top-8 MoE explícita en el runtime nativo.
- Validación e inspección de pesos sin decodificación GPU mediante `--inspect-only --json`.
- Descarga reanudable y carga por capa gracias al troceado personalizado de ~1,5–1,6 GB por fichero.
- Capacidades NO verificadas en Stage 1: contexto de 1M, visión/multimodal/vídeo, tool calling, decodificación especulativa, extensión "CoE" en bucle y memoria condicional "Engram".

## Casos de uso

- Evaluación de compresión extrema de MoE en hardware único: servir el modelo comprimido en una DGX Spark (GB10, ARM64) para medir si la compresión a ~1,5 BPW del banco de expertos mantiene calidad razonable frente al base `inclusionAI/Ling-3.3-flash`.
- Investigación replicable sobre cuantización vectorial (hVQ/DQV3): el repo incluye `engine/` y un comando `make -C engine ling33-hvq-run` que permite reconstruir el binario y ejecutar pruebas de paridad Python-vs-Nativo (16×16) y comparar libros de códigos 12-bit/13-bit.
- Medición de ancho de banda y latencia de kernels en GB10 `sm_121a`: el microbenchmark aislado de DQV3 (190,97 GB/s a 12-bit, 181,74 GB/s a 13-bit) sirve como test de rendimiento de kernels de cuantización sobre Blackwell.
- Despliegue experimental de inferencia de chat en entornos internos con pocos recursos de almacenamiento: el paquete completo ocupa 115,9112 GB y requiere ≥120 GB libres, por debajo del límite recomendado de 200 GB de Hugging Face Hub.
- Auditoría de contratos de sesión y verificación de integridad de artefactos: `--inspect-only --json` permite validar los ficheros de peso sin necesidad de GPU antes de entrar en producción.
- Estudio de rendimiento de memoria de host: las pruebas previstas miden `VmHWM` y deltas de `pswpin`/`pswpout` en `/proc/vmstat` para evaluar el intercambio (swap) durante inferencia de un modelo de ~116 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los resultados del modelo base `inclusionAI/Ling-3.3-flash` no se heredan y que la evaluación Gate A está en curso (TBD): WikiText-2 (16.384 tokens), ARC-C (N=200), MMLU-Pro (14×20, 0-shot), JMMLU (53×5), JCommonsenseQA (N=200), HumanEval+ (164), 20 prompts de chat EN/JA/ZH y paridad 16×16 Python-vs-Nativo.

Sí existen mediciones preliminares de desarrollo, que no son resultados de leaderboard ni end-to-end `tok/s`:

| Medición | Valor |
|---|---|
| Prototipo Python de decodificación (72 capas, DGX Spark GB10, prompt corto) | 2,95–2,96 tok/s |
| Microbenchmark DQV3 aislado 12-bit K=4096 (GB10) | 190,97 GB/s (7,73× frente a kernel ingenua) |
| Microbenchmark DQV3 aislado 13-bit K=8192 (GB10) | 181,74 GB/s (8,58× frente a kernel ingenua) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete pesa 115,9112 GB (107,9507 GiB) con cuantización hVQ nativa; el almacenamiento libre requerido antes de descargar y compilar es ≥120 GB.
- GPU objetivo declarada: NVIDIA DGX Spark GB10 (`sm_121a`) con ARM64 y CUDA Toolkit.
- La información disponible no confirma compatibilidad con A100, H100, RTX 4090 ni otras GPUs; el runtime no se ha validado con cargadores estándar.
- Opciones de despliegue: binario nativo `engine/runtime/ling33-hvq-run` compilado con `make -C engine ling33-hvq-run`; NO validado con Transformers, llama.cpp, Ollama, vLLM ni SGLang.
- Latencia y throughput: prototipo Python 2,95–2,96 tok/s (prompt corto, B=1); throughput nativo E2E TBD (medición de `B=1` con entrada 128/1024 y salida ≥128 pendiente).

## Comparativa con modelos similares

| Modelo | Parámetros listos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `j-llm/Ling-3.3-flash-hVQ-564B-one-dgx` | ~564,47B lógicos, ~24,96B activos, 115,9112 GB en disco | No disponible (1M no verificado) | Benchmarks TBD; prototipo ~2,96 tok/s | MIT | Hugging Face (0 descargas) |
| `inclusionAI/Ling-3.3-flash` (base) | Base original sin comprimir; tamaño exacto no disponible en la información | No disponible | El autor no lo hereda para la versión hVQ | MIT (según la ficha del modelo derivado) | Hugging Face |
| `j-llm/Ling-3.3-flash-hVQ-564B-looped-one-dgx` (planificado) | Reutiliza base hVQ con extensión CoE en bucle | No disponible | No disponible (Stage-2 futuro) | MIT (previsible) | Planificado, no publicado |

No se ofrecen otros modelos comparables del mismo tamaño o tarea en la información disponible.

## Limitaciones y advertencias

- Etapa experimental Stage-1: es una cuantización con pérdida (no un modelo nuevo ni un checkpoint de 1T); puede degradar calidad frente al base.
- Runtime personalizado obligatorio (`ling33-hvq-run`); no se ha validado con Transformers, llama.cpp, Ollama, vLLM ni SGLang, lo que impide su integración directa en pilas estándar de producción.
- Benchmarks nativos end-to-end y de calidad (Gate A) aún TBD; el autor no hereda ni reclama resultados del modelo base.
- Capacidades del base no conservadas ni verificadas en Stage 1: contexto de 1M, visión/multimodal/vídeo, tool calling, decodificación especulativa, CoE bucle y memoria condicional Engram.
- Riesgo de alucinación no cuantificado para esta versión comprimida; sin datos de evaluación no se puede acotar.
- Licencia MIT declarada en la ficha, pero conviene revisar la ficha del modelo base por si aplica alguna restricción adicional de uso comercial (no disponible en la información proporcionada).
- Soporte lingüístico documentado limitado a inglés, japonés y chino.
- Rendimiento preliminar bajo: 2,95–2,96 tok/s solo en prototipo Python y prompt corto; los microbenchmarks de kernel no son `tok/s` end-to-end.
- Repositorio con tamaño de 101,3 GB informado frente a 115,9112 GB declarados; conviene verificar la integridad al descargar (el autor menciona la subida en curso).
- Almacenamiento requerido ≥120 GB libres; el límite oficial de fichero de Hugging Face Hub es 500 GB (recomendado <200 GB), según el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j-llm/Ling-3.3-flash-hVQ-564B-one-dgx
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Repo planificado Stage-2 (CoE en bucle): `j-llm/Ling-3.3-flash-hVQ-564B-looped-one-dgx` (sin URL disponible en la información)
- No se han proporcionado papers, blogs, repositorios de código independientes ni demos adicionales en la información disponible.
