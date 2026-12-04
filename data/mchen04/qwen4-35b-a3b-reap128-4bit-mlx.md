# mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX

## Resumen

Qwen4-35B-A3B-REAP128-4bit-MLX es una conversión cuantizada a 4 bits del modelo Qwen/Qwen4-35B-A3B, empaquetada en formato MLX para inferencia en Apple Silicon mediante la librería mlx-vlm. La publica el usuario mchen04 como checkpoint listo para ejecutarse en un M4 Mac mini con 24 GiB de memoria unificada, preservando tanto la comprensión de texto como la de imagen del modelo original.

El modelo base es un MoE de tipo vision-language de la familia Qwen4, con 35B parámetros nominales y 3B activos por token (de ahí el sufijo A3B). Esta variante aplica una poda de expertos REAP-128 (50% de los expertos eliminados) y cuantización afín de 4 bits con group size 64, además de mantener la tabla de embeddings n-gram PLE en un almacén externo mmap para no consumir memoria GPU cableada.

Su relevancia práctica es que demuestra que un modelo multimodal de esta escala puede caber y funcionar en hardware de consumo Apple, con un tamaño en disco de 22,70 GiB, 10,74 GiB de pesos residentes y una perplejidad held-out de 4,105. El checkpoint incluye mediciones reproducibles de velocidad y calidad sobre el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer vision-language (qwen4_moe) |
| Parametros totales | 19.367.565.203 (según safetensors; nominal 35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (probado hasta 4096 tokens) |
| Tipos de cuantizacion | 4-bit affine, group size 64, gates 8-bit, PLE mmap 4-bit gs=32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con almacén PLE externo mmap |
| Tamano en disco | 22,70 GiB |
| Pesos residentes | 10,74 GiB |
| PLE externo | 11,92 GiB |
| Bits efectivos por peso (residente) | 4,763 |
| Bits efectivos por peso (incl. PLE) | 4,885 |
| Libreria | mlx-vlm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de tipo vision-language. Esta variante concreta no reentrena el modelo, sino que aplica una poda de expertos REAP-128 que elimina el 50% de los expertos, seguida de cuantización afín de 4 bits. La tabla de embeddings n-gram PLE se mantiene en un almacén externo mmap (`ple-store.json`, con fichero `ple-q4.rows`) referenciado desde `text_config.ple_storage`, de modo que no ocupa memoria GPU cableada.

La innovación técnica principal es precisamente esa gestión de memoria: los pesos residentes se limitan a 10,74 GiB y el PLE externo (11,92 GiB) se mapea desde disco. El preflight de memoria exige que los pesos residentes no superen el 85% de la RAM total (20,40 GiB de 24,00 GiB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en formato multimodal image-text-to-text.
- Comprensión de imágenes: el modelo procesa entradas de imagen y texto conjuntamente (pipeline image-text-to-text).
- Respuesta a preguntas sobre texto (held-out text QA: 10/10 en la suite del autor).
- Respuesta a preguntas sobre visión, incluyendo color, forma, OCR y conteo (3/4 en la suite del autor).
- Generación de código y matemáticas (evaluado mediante perplejidad held-out de prosa, código y matemáticas).
- Inferencia en Apple Silicon mediante mlx-vlm, con soporte de decodificación greedy y temperatura configurable.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un chatbot que describa imágenes y responda preguntas sobre ellas sin conexión, aprovechando que el modelo cabe en 24 GiB de RAM unificada con un pico de 13,13 GiB.
- Procesamiento de documentos con OCR: extraer texto de capturas o imágenes y responder preguntas sobre su contenido, dado que la suite de visión incluye pruebas de OCR.
- Generación de código asistida en el escritorio: usar el modelo como copiloto local en un M4 Mac mini, con 34,8 tok/s de decodificación a contexto 4096, suficiente para autocompletado interactivo.
- Análisis de imágenes en flujos de investigación: clasificar o describir lotes de imágenes (color, forma, conteo) en pipelines de preprocesado sin depender de la nube.
- Prototipado de aplicaciones vision-language: validar prompts y flujos multimodales en hardware de consumo antes de desplegar en servidores con GPU, gracias a la paridad de comportamiento con el modelo base.
- Evaluación de cuantización y poda: servir como referencia reproducible para estudiar el impacto de REAP-128 y 4 bits en calidad (PPL 4,105) y velocidad sobre Apple Silicon.
- Inferencia de texto de baja latencia: generar respuestas cortas con decodificación greedy a 39,4 tok/s a contexto 128, adecuado para tareas de clasificación o extracción.

## Benchmarks y rendimiento

Mediciones del autor sobre M4 Mac mini, 24 GiB RAM unificada, decodificación greedy, 1 calentamiento y 3 repeticiones:

| Metrica | Valor |
|---|---|
| Perplejidad held-out (seed 42) | 4,105 |
| Text QA held-out | 10/10 (100,0%) |
| Vision QA held-out | 3/4 (75,0%) |
| Pico de memoria MLX | 13,13 GiB |

| Contexto | Prompt tok/s (mediana) | Decode tok/s (mediana) | Tokens generados | Pico memoria |
|---|---|---|---|---|
| 128 | 283,3 | 39,4 | 64 | 11,77 GiB |
| 1024 | 350,0 | 38,8 | 64 | 12,45 GiB |
| 4096 | 348,1 | 34,8 | 64 | 13,13 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM unificada: mínimo 24 GiB; pico medido de 13,13 GiB en MLX y preflight que exige pesos residentes ≤ 85% de la RAM total (20,40 GiB de 24,00 GiB).
- Hardware objetivo probado: Apple M4 Mac mini con 24 GiB, macOS 26.2, arm64.
- GPU: exclusivamente Apple Silicon (Metal); no hay soporte documentado para CUDA, A100, H100 ni RTX 4090.
- Cabe en GPU de consumo Apple; no se documenta compatibilidad con GPU de consumo NVIDIA.
- Despliegue: mlx-vlm (main, probado en commit f7fcdbe), mlx 0.32.5, transformers 5.26.0, tiktoken, xgrammar, torchvision. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 22,70 GiB en disco, con PLE externo mmap de 11,92 GiB.
- Throughput: 34,8-39,4 tok/s de decodificación y 283-350 tok/s de prompt según contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP128-4bit-MLX (este) | 19,4B reales (35B-A3B nominal) | probado hasta 4096 | PPL 4,105; 34,8-39,4 tok/s en M4 | apache-2.0 | MLX para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | apache-2.0 | pesos originales |
| Variante unpruned 4-bit | 35B-A3B | no disponible | PPL 3,7652 (por capas) | apache-2.0 | no cabe en M4 de 24 GiB |
| Variante unpruned 2-bit | 35B-A3B | no disponible | PPL 1312,34; 0/10 text QA | apache-2.0 | no publicada (calidad fallida) |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La poda REAP-128 elimina el 50% de los expertos, lo que puede degradar capacidades respecto al modelo base; la model card indica "Expert pruning: none; all base experts retained" en la sección Method, en contradicción con la variante declarada REAP-128, por lo que conviene verificar el contenido real de los pesos.
- Riesgo de alucinación inherente a modelos generativos; no se documentan medidas específicas de mitigación.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe.
- Longitud de contexto no documentada; las pruebas solo cubren hasta 4096 tokens.
- La variante unpruned 4-bit provoca OOM en M4 de 24 GiB (límite Metal de 17,76 GiB), por lo que este checkpoint está atado a hardware con al menos 24 GiB.
- Dependencia de versiones concretas de mlx-vlm, mlx y transformers; cambios de versión pueden romper la carga.
- El almacén PLE externo mmap requiere el fichero `ple-q4.rows` y un descriptor de fichero; su ausencia impide la inferencia.
- Licencia apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria independiente.
- El estado de verificación indica commit publicado como "pending".

## Enlaces

- Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- MLX: https://github.com/ml-explore/mlx
