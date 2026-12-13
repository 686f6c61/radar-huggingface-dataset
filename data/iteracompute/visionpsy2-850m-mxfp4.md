# IteraCompute/VisionPsy2-850M-MXFP4

## Resumen

VisionPsy2-850M-MXFP4 es una cuantización de precisión mixta OCP MXFP4 del modelo visual-lenguaje (VLM) `qvac/VisionPsy2-850M`, desarrollado originalmente por Tether AI Research / QVAC. El build corre a cargo de IteraCompute y se distribuye bajo licencia Apache 2.0. Se trata de un VLM multimodal de tipo `Qwen3_5ForConditionalGeneration` con aproximadamente 853 millones de parámetros, pensado para despliegue en el borde (edge AI) y en GPUs de consumo.

El modelo resuelve el problema de ejecutar un VLM multimodal capaz en hardware limitado: la versión BF16 original ocupa 1,59 GiB de pesos, mientras que esta cuantización MXFP4 los reduce a 0,91 GiB (una reducción del 42,8 %), lo que permite alojarlo en GPUs de 4 a 8 GB con margen para tokens de visión y servicio por lotes. Según la model card, el modelo base se situó en el puesto número 1 por debajo de 4B parámetros en 26 benchmarks en la evaluación del autor original.

La relevancia de este artefacto es doble: por un lado, demuestra un pipeline de cuantización MXFP4 reproducible con escalas E8M0 y búsqueda MSE por bloque; por otro, ofrece kernels nativos W4A4 en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper y soporte ROCm en AMD Instinct, lo que amplía mucho el parque de GPUs compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (Vision Transformer + backbone de lenguaje con Gated DeltaNet) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (W4A16 en Marlin, W4A4 nativo en Blackwell), group_size=32, escalas E8M0; núcleo protegido en BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con esquema `compressed-tensors` `mxfp4-pack-quantized`; librería vLLM |

## Arquitectura y entrenamiento

El modelo base es un VLM `Qwen3_5ForConditionalGeneration` que combina un codificador de visión (Vision Transformer) con un backbone de lenguaje que incorpora capas Gated DeltaNet (estado recurrente con compuertas `in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias` y `norm`). El vocabulario está atado (`tied embeddings`) con 248.320 entradas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación de este artefacto es el proceso de cuantización: se cuantizan 150 matrices del backbone de lenguaje a MXFP4 con escalas E8M0 por bloque de 32 elementos, aplicando una búsqueda de 3 candidatos de exponente por bloque para minimizar el error cuadrático de reconstrucción (SQNR medio de 18,915 dB, mínimo de 18,19 dB, RMSE aproximado del 11,33 %). Se preservan byte a byte en BF16 los 153 tensores `model.visual.*` del codificador de visión, las 18 compuertas de estado DeltaNet, los embeddings atados y las RMSNorm, lo que suma 0,66 GiB de núcleo protegido. El build se generó desde el commit fijado `f394118eec4441c9a3f3e282402778f550ca8241` del modelo base, con validación estructural y sumas SHA256 publicadas.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`).
- Comprensión de imágenes y conversación multimodal multi-turno.
- OCR (etiqueta explícita `ocr` en el repositorio).
- Razonamiento visual y respuesta a preguntas sobre imágenes.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- OCR en el borde: digitalización de documentos y extracción de texto en dispositivos con GPU de 4-8 GB, aprovechando que el codificador de visión se mantiene íntegro en BF16 y que el modelo ocupa menos de 1 GiB de pesos.
- Asistente visual en escritorio: integración en aplicaciones de escritorio con asistente de IA (el autor menciona IteraBot Desktop) para describir capturas de pantalla o responder preguntas sobre imágenes locales sin conexión a la nube.
- Atención al cliente con imágenes: gestión de conversaciones multi-turno donde el usuario adjunta capturas o fotos, con el modelo ejecutándose en una sola GPU de consumo.
- Moderación y etiquetado de contenido visual: clasificación y descripción automática de imágenes en pipelines de preprocesado, con latencia baja gracias al tamaño reducido.
- Servicio por lotes en GPUs de gama media: despliegue con vLLM usando kernels Marlin W4A16 en RTX 3090/4090, A100, L40S o H100, con margen de VRAM para lotes grandes.
- Inferencia en hardware AMD: despliegue en AMD Instinct con ROCm, útil en clústeres no NVIDIA.
- Prototipado e investigación: experimentación con VLMs pequeños en entornos con recursos limitados, incluida la comparación MXFP4 frente a NVFP4 con el build hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (matrices lineales) | 18,915 dB |
| SQNR mínimo | 18,19 dB |
| RMSE aproximado | 11,33 % |
| Reducción de VRAM frente a BF16 | 42,8 % |
| Tamaño de pesos (MXFP4) | 0,91 GiB (0,98 GB) |
| Tamaño de pesos (BF16) | 1,59 GiB (1,71 GB) |
| SQNR del build NVFP4 hermano | 20,475 dB |

La model card afirma que el modelo base quedó en el puesto número 1 por debajo de 4B parámetros en 26 benchmarks según la evaluación del autor original, pero no se incluyen los números concretos.

## Requisitos de hardware

- VRAM estimada: 0,91 GiB de pesos en MXFP4; con activaciones de visión y caché KV, la model card recomienda GPUs de 4-8 GB.
- GPUs recomendadas: RTX 5090 y Blackwell (SM100+) para kernels nativos W4A4; RTX 3090, RTX 4090, A100, L40S y H100 mediante kernels Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en GPUs de 4-8 GB como RTX 3050/3060, RTX 4060 y superiores.
- Opciones de despliegue: vLLM (librería declarada, con soporte de `compressed-tensors`); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño de pesos | SQNR | GPUs compatibles | Licencia |
|---|---|---|---|---|---|---|
| VisionPsy2-850M (BF16) | ~853M | BF16 | 1,59 GiB | Referencia | 4-8 GB | Apache 2.0 |
| VisionPsy2-850M-NVFP4 | ~853M | NVFP4 | 0,92 GiB | 20,475 dB | Blackwell | Apache 2.0 |
| VisionPsy2-850M-MXFP4 | ~853M | MXFP4 | 0,91 GiB | 18,915 dB | Blackwell, Ampere/Ada/Hopper, ROCm | Apache 2.0 |

No se dispone de información sobre otros VLMs sub-1B comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La cuantización introduce un error de reconstrucción de pesos (RMSE aproximado del 11,33 %, SQNR mínimo de 18,19 dB) que puede degradar tareas sensibles a la precisión numérica, como OCR fino o razonamiento visual complejo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad tras la cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos o muchas imágenes.
- El rendimiento depende del soporte de kernels: en GPUs sin kernels MXFP4 nativos o Marlin el modelo puede no ejecutarse o hacerlo con menor eficiencia.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `qvac/VisionPsy2-850M` antes de un uso comercial en producción.
- Artefacto con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/VisionPsy2-850M-MXFP4
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Build hermano NVFP4: https://huggingface.co/IteraCompute/VisionPsy2-850M-NVFP4
- Colección de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
