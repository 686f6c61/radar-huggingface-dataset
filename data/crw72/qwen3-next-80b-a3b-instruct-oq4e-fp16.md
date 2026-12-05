# crw72/Qwen3-Next-80B-A3B-Instruct-oQ4e-fp16

## Resumen

Qwen3-Next-80B-A3B-Instruct-oQ4e-fp16 es una cuantización mixta de precisión del modelo Qwen3-Next-80B-A3B-Instruct de Alibaba Qwen, publicada por el usuario crw72 en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 79.674 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, disenado para tareas de instrucción general: generación de texto, razonamiento, código y matemáticas. Esta versión concreta no es un modelo nuevo, sino una redistribución de pesos optimizada para la librería MLX de Apple, lo que permite ejecutar el modelo en hardware Apple Silicon.

La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.0) aplicando precisión mixta: el 97,03% de los pesos lógicos se almacenan en affine 4-bit con grupo de 64, mientras que una fracción pequena (2,9%) se mantiene en 8-bit y un 0,065% en FP16. El resultado es un checkpoint de 42,881 GiB (46,043 GB) con un promedio efectivo de 4,623 bits por peso, lo que reduce el peso del modelo original de forma sustancial manteniendo una calidad cercana a la del modelo sin cuantizar.

La relevancia de esta ficha radica en que permite desplegar un MoE de casi 80.000 millones de parámetros en un Mac con memoria unificada de 64 GB o superior, algo imposible con los pesos en bf16 (que requerirían aproximadamente 160 GB). La licencia Apache 2.0 del modelo base se hereda en esta redistribución, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) del modelo base Qwen3-Next-80B-A3B-Instruct; pesos cuantizados para MLX |
| Parametros totales | 79.674.391.296 (79,674B) |
| Parametros activos | aproximadamente 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 (97,032%), affine 8-bit grupo 128 (0,190%), affine 8-bit grupo 64 (2,714%), FP16 (0,065%); promedio efectivo 4,623 bits/peso |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx; tags: mlx, safetensors, quantized, 4-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Instruct es un transformer con arquitectura mixture-of-experts: de los 79.674B parámetros totales, solo una fracción (del orden de 3B, según el sufijo A3B) se activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La informacion proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se incluyen en esta redistribución.

La innovación técnica de esta publicación es la cuantización mixta de precisión: oQ (oMLX v0.8.0) asigna 4 bits con grupo de 64 a la gran mayoría de los pesos, pero conserva en 8 bits (grupos de 64 y 128) un 2,9% de los pesos lógicos y en FP16 un 0,065%, presumiblemente capas o tensores sensibles a la cuantización agresiva. El checkpoint resultante ocupa 42,881 GiB y se distribuye como safetensors para la librería MLX. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal en la informacion disponible.

## Capacidades

- Generación de texto en modo instrucción (el modelo base es un modelo Instruct).
- Razonamiento multi-paso y matemáticas, capacidades propias del modelo base Qwen3-Next.
- Generación de código, herencia del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta redistribución.
- Soporte de agentes: no confirmado en la informacion proporcionada.
- Capacidades multilingües: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 42,881 GiB cabe en equipos Apple Silicon con 64 GB o más de memoria unificada, permitiendo ejecutar un MoE de 80B sin GPU dedicada. Es el caso de uso principal de esta redistribución.
- Prototipado de asistentes de razonamiento en estación de trabajo: un desarrollador puede cargar el modelo con MLX y evaluar respuestas de razonamiento y matemáticas antes de decidir un despliegue en servidor.
- Generación de código en local para equipos pequenos: al ser un modelo Instruct con capacidades de código heredadas, sirve para autocompletado y revisión en entornos sin acceso a la nube.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir la degradación de calidad de la cuantización mixta 4,623 bits frente al modelo base en bf16 sobre el mismo hardware Apple.
- Fines educativos y de investigación: el formato MLX y la licencia Apache 2.0 permiten estudiar el comportamiento de un MoE de gran escala en hardware de consumo.
- Despliegue en pipelines de CI para pruebas de regresión de prompts: el modelo puede ejecutarse en un runner Mac para validar cambios en plantillas de instrucción sin coste de API.
- No recomendado para servir a muchos usuarios concurrentes: MLX no está pensado como servidor de alto throughput y el modelo ocupa la mayor parte de la memoria del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta redistribución solo documenta la distribución de bits y el tamano de almacenamiento; no incluye MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo base.

## Requisitos de hardware

- VRAM/memoria estimada: 42,881 GiB de pesos; con overhead de ejecución de MLX, se recomienda un mínimo de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con 64 GB o más de memoria unificada (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max y superiores). No es compatible de forma nativa con CUDA; requeriría conversión a otro formato.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB (RTX 4090) en este formato; sí en equipos Apple con memoria unificada de 64 GB o superior.
- Opciones de despliegue: MLX (librería nativa del checkpoint) y mlx-lm. Para vLLM, llama.cpp, Ollama o TGI sería necesaria una conversión de formato, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| crw72/Qwen3-Next-80B-A3B-Instruct-oQ4e-fp16 (esta ficha) | 79,674B | ~3B | no disponible | Apache 2.0 | safetensors MLX, 4,623 bits/peso |
| Qwen/Qwen3-Next-80B-A3B-Instruct (modelo base) | 79,674B | ~3B | no disponible | Apache 2.0 | safetensors bf16 |
| Cuantizaciones GGUF del mismo modelo base | 79,674B | ~3B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, etc.) |

La comparación con cuantizaciones GGUF es pertinente porque compiten por el mismo nicho (ejecución local de un MoE de 80B), pero difieren en el runtime objetivo: MLX para Apple Silicon frente a llama.cpp para CPU/GPU. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantización a 4,623 bits/peso introduce degradación de calidad respecto al modelo base en bf16; no se han publicado mediciones de esa degradación.
- El modelo base puede alucinar y presentar sesgos heredados de sus datos de entrenamiento; esta redistribución no los corrige.
- La model card no documenta los idiomas soportados; no se debe asumir cobertura multilingüe sin verificarla.
- La longitud de contexto no está indicada en la informacion proporcionada; conviene consultar la model card del modelo base antes de usarlo con contextos largos.
- Dependencia de MLX: el checkpoint no es directamente utilizable en ecosistemas CUDA sin conversión previa.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de las herramientas de cuantización empleadas.
- El autor advirtió de una recuantización el 2026-11-19 con oMLX v0.8.0; copias anteriores pueden diferir y deberían descartarse.
- Modelo con 0 likes y 129 descargas en el momento de la consulta: no hay validación comunitaria amplia de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/crw72/Qwen3-Next-80B-A3B-Instruct-oQ4e-fp16
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
