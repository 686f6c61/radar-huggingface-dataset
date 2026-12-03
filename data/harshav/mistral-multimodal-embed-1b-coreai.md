# harshav/Mistral-Multimodal-Embed-1B-CoreAI

## Resumen

Mistral-Multimodal-Embed-1B-CoreAI es una conversión nativa al formato Apple Core AI (`.aimodel`) del modelo `mistralai/Mistral-Multimodal-Embed-1B` (también conocido como Clipstral-1B), publicado por el usuario harshav. El modelo original, desarrollado por Mistral AI bajo licencia Apache 2.0, es un encoder multimodal que proyecta texto, imágenes y vídeo a un espacio de embeddings compartido de 1.024 dimensiones con normalización L2. Esta conversión permite ejecutar el modelo de forma nativa en Apple Silicon (macOS 27+) aprovechando la GPU y el Neural Engine, sin dependencias de Python en tiempo de ejecución.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar recuperación multimodal (texto-imagen-vídeo) en hardware de consumo Apple, con variantes cuantizadas que reducen el peso de 2,4 GB (FP16) a 1,5 GB (INT8 por bloques de 32) manteniendo una similitud coseno superior a 0,999 frente al oráculo PyTorch en FP32. Incluye además una variante optimizada para el Neural Engine que libera la GPU para otras tareas.

El modelo base tiene aproximadamente 1.000 millones de parámetros (1B), soporta contexto de texto de hasta 8.192 tokens, imágenes de hasta 1.036 px con aspecto variable y vídeo de cualquier número de fotogramas y resolución. La conversión mantiene la licencia Apache 2.0 y el soporte multilingüe del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de embeddings compartido; modelo base Clipstral-1B) |
| Parámetros totales | ~1B (modelo base Mistral-Multimodal-Embed-1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Texto: 1..8.192 tokens; imagen: hasta 1.036 px; vídeo: cualquier número de fotogramas y resolución |
| Tipos de cuantización | FP16 (sin cuantizar), INT8 por bloques de 32; variantes descartadas: FP8-E4M3, INT4-block32, ANE pal8 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI), `manifest.json`, `tokenizer.json`; repo de 4,9 GB con variantes |
| Dimensión de embedding | 1.024 (normalizado L2) |
| Checkpoint upstream fijado | `mistralai/Mistral-Multimodal-Embed-1B` @ `bfdaf7bd...` (SHA-256 `e1ce98fb...`) |
| Toolchain | coreai-core 1.0.0, coreai-torch 0.4.4, coreai-opt 0.5.0, macOS 27.3, Xcode 27.3 Beta 2 |
| Runtime | Swift 6.2, CLI `harshav167/clipstral-coreai`, sin dependencias Python |

## Arquitectura y entrenamiento

El modelo base Clipstral-1B es un encoder multimodal que produce embeddings compartidos para texto, imagen y vídeo en un único espacio de 1.024 dimensiones. La conversión a Core AI reorganiza los pesos en tres "torres" (texto, visión y temporal/vídeo) que pueden colocarse de forma independiente en GPU, Neural Engine (ANE) o CPU, permitiendo ejecución híbrida (por ejemplo, texto en GPU y visión en ANE). La variante `ane-fp16` emplea convoluciones `1×1` BC1S, `MaxAbsRMSNorm` y regiones monolíticas `ANE_region_0_0` para maximizar la especialización en el Neural Engine.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo original usó RLHF o DPO. La model card de esta conversión se centra en el proceso de conversión, cuantización y validación de fidelidad numérica, no en el entrenamiento del modelo base. La innovación técnica destacable es la cuantización INT8 por bloques de 32 aplicada a las tres torres con pérdida de fidelidad mínima (coseno ≥ 0,9998), así como el empaquetado de variantes en una frontera de Pareto para elegir entre tamaño, precisión y destino de cómputo.

## Capacidades

- Generación de embeddings de texto para recuperación semántica, con contexto de hasta 8.192 tokens.
- Embeddings de imagen con aspecto variable y hasta 1.036 px, sin relleno (zero padding).
- Embeddings de vídeo multi-fotograma con cualquier número de fotogramas y resolución.
- Espacio de embeddings compartido texto-imagen-vídeo, apto para recuperación cruzada (texto→imagen, texto→vídeo, imagen→texto).
- Soporte multilingüe heredado del modelo base.
- Ejecución híbrida por torre: GPU, Neural Engine o CPU de forma independiente.
- Integración nativa en macOS 27+ Apple Silicon mediante runtime Swift sin Python.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica de imágenes en bibliotecas fotográficas: indexar imágenes con embeddings de 1.024 dimensiones y consultar por texto en lenguaje natural, aprovechando el espacio compartido y el soporte de aspecto variable sin relleno.
- Recuperación texto→vídeo en archivos audiovisuales: generar embeddings de vídeo multi-fotograma y buscar clips por descripción textual, con la variante `gpu-fp16` para máxima fidelidad o `gpu-int8-block32` para menor huella.
- Deduplicación y clustering de contenido multimodal: calcular similitud coseno entre embeddings de texto, imagen y vídeo para agrupar elementos relacionados en pipelines de moderación o catalogación.
- Búsqueda aumentada (RAG) multimodal en aplicaciones macOS: indexar documentos, capturas e imágenes en una base vectorial y recuperar contexto relevante para un LLM, ejecutando el encoder en el Neural Engine para no competir con la GPU.
- Filtrado de imágenes por similitud en herramientas de edición: comparar la imagen de referencia con candidatas mediante embeddings para sugerir alternativas visualmente cercanas.
- Recomendación de contenido cross-modal: emparejar descripciones textuales con imágenes o vídeos en motores de recomendación, usando la variante INT8 para reducir el peso a 1,5 GB en equipos con memoria limitada.
- Análisis de vídeo en local: procesar fotogramas en el Neural Engine (`ane-fp16`, 31,36 ms a 224×224) mientras la GPU atiende otras tareas, adecuado para aplicaciones de escritorio que deben mantener la GPU libre.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Max 64 GB con macOS 27.3, frente al oráculo PyTorch FP32 en CPU (mediana en caliente de 10 ejecuciones).

Precisión completa (16 bits):

| Runtime y variante | Destino | Tamaño (MB) | Carga en caliente (s) | Coseno texto (med/min) | Coseno visión (med/min) | Coseno vídeo (med/min) | Texto S=16/128/2048 (ms) | Visión 224/448/672 (ms) | Vídeo 8f@224/16f@224/16f@336 (ms) |
|---|---|---:|---:|---|---|---|---|---|---|
| PyTorch MPS fp16 | GPU | 2.480,0 | — | 1,0000 / — | 1,0000 / — | 1,0000 / — | 14,26 / 26,98 / 328,40 | 38,44 / 129,12 / 315,09 | 236,19 / 480,59 / 1112,86 |
| MLX bf16 | GPU | 2.500,4 | 1,78 | 0,999962 / 0,999925 | 0,999944 / 0,999220 | 0,999739 / 0,999629 | 10,00 / 23,41 / 277,44 | 34,71 / 108,21 / 272,52 | 204,42 / 388,58 / 944,80 |
| Core AI gpu-fp16 | GPU | 2.485,7 | 1,40 | 1,000000 / 0,999999 | 0,999998 / 0,999912 | 0,999994 / 0,999987 | 7,80 / 16,62 / 212,38 | 31,92 / 112,18 / 272,31 | 221,39 / 439,74 / 929,69 |
| Core AI ane-fp16 (visión) | ANE | 818,8 | 5,73 | — | 0,999858 / 0,999243 | 0,999490 / 0,999412 | — | 31,36 / 162,04 / — | 288,05 / 686,66 / — |

Cuantizado (8 bits):

| Runtime y variante | Alcance | Tamaño (MB) | Carga en caliente (s) | Coseno texto (med/min) | Coseno visión (med/min) | Coseno vídeo (med/min) | Texto S=16/128/2048 (ms) | Visión 224/448/672 (ms) | Vídeo 8f@224/16f@224 (ms) |
|---|---|---:|---:|---|---|---|---|---|---|
| Core AI gpu-int8-block32 | 3 torres (INT8, bloque 32) | 1.545,4 | 2,06 | 0,999942 / 0,999861 | 0,999959 / 0,999869 | 0,999897 / 0,999869 | 8,34 / 19,40 / 239,27 | 36,38 / 117,46 / 298,60 | 254,31 / 502,03 |
| MLX 8bit | Solo texto; visión/temporal bf16 | 1.768,5 | 1,13 | 0,999845 / 0,999754 | 0,999944 / 0,999220 | 0,999739 / 0,999629 | 4,88 / 17,67 / 249,54 | 24,68 / 93,82 / 224,53 | 166,96 / 347,96 |
| MLX mxfp8 | Solo texto; visión/temporal bf16 | 1.744,1 | 1,03 | 0,999855 / 0,999602 | 0,999944 / 0,999220 | 0,999739 / 0,999629 | 6,84 / 23,93 / 352,83 | 32,51 / 131,87 / 323,06 | 233,96 / 469,73 |
| MLX 6bit | Solo texto; visión/temporal bf16 | 1.573,3 | 0,82 | 0,998738 / 0,997954 | 0,999944 / 0,999220 | 0,999739 / 0,999629 | 6,50 / 21,53 / 350,63 | 29,35 / 117,15 / 316,25 | 208,46 / 411,02 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,4 GB para la variante FP16 (`gpu-fp16`); 1,5 GB para INT8 (`gpu-int8-block32`); 0,8 GB para la torre de visión en ANE (`ane-fp16`).
- GPU recomendadas: Apple Silicon (M-series) con macOS 27+; la model card valida en Apple M4 Max 64 GB. No se documentan requisitos para GPU NVIDIA o AMD en esta conversión.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama M1 en adelante (memoria unificada); no es una conversión para GPU dedicadas convencionales.
- Opciones de despliegue: runtime Swift 6.2 `harshav167/clipstral-coreai` con CLI; colocación por torre en `gpu`, `ane` o `cpu`; sin dependencias Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: texto S=16 a 7,80 ms (FP16) y 8,34 ms (INT8); visión 224×224 a 31,92 ms (GPU FP16) y 31,36 ms (ANE); vídeo 16f@336 a 929,69 ms (GPU FP16). Carga en caliente de 1,40 s (FP16) y 2,06 s (INT8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B (Core AI, esta ficha) | ~1B | Texto 8.192 tok; imagen hasta 1.036 px; vídeo variable | Texto, imagen, vídeo | Apache 2.0 | Hugging Face (`.aimodel`), runtime Swift |
| Mistral-Multimodal-Embed-1B (MLX, upstream) | ~1B | Texto 8.192 tok; imagen hasta 1.036 px; vídeo variable | Texto, imagen, vídeo | Apache 2.0 | Hugging Face (MLX) |
| Mistral-Multimodal-Embed-1B (PyTorch) | ~1B | Texto 8.192 tok; imagen hasta 1.036 px; vídeo variable | Texto, imagen, vídeo | Apache 2.0 | Hugging Face (safetensors) |

No se dispone en la información proporcionada de comparativas con otros modelos de embeddings multimodales de tamaño similar (por ejemplo, CLIP o SigLIP); los datos comparativos se limitan a las distintas implementaciones del mismo modelo base.

## Limitaciones y advertencias

- Requiere macOS 27+ y Apple Silicon; no es portable a Linux, Windows ni GPU NVIDIA/AMD en este formato.
- El modelo es un encoder de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero sí existe riesgo de recuperaciones irrelevantes si los embeddings se usan fuera de dominio.
- La cuantización INT4-block32 rompe la recuperación (coseno 0,986 en texto y 0,849 en visión) y no se distribuye; FP8-E4M3 quedó por debajo del umbral de 0,999 y fue descartado.
- La variante `ane-fp16` usa formas estáticas (224, 336, 448, 448×252, 252×448), lo que limita la flexibilidad de resolución en el Neural Engine.
- No se documentan sesgos concretos del modelo base en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar la licencia del modelo base upstream y las dependencias del toolchain Core AI.
- El repo pesa 4,9 GB; la model card recomienda descargar solo la carpeta de la variante necesaria más `manifest.json` y `tokenizer.json`.

## Enlaces

- Hugging Face: https://huggingface.co/harshav/Mistral-Multimodal-Embed-1B-CoreAI
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Runtime Swift y CLI: https://github.com/harshav167/clipstral-coreai
