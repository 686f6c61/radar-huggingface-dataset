# asdas213tdjndg/LFM2.5-24B-A2B-VL

## Resumen

LFM2.5-24B-A2B-VL es una variante multimodal (image-text-to-text) del modelo LFM2.5-24B-A2B de Liquid AI, publicada por el usuario `asdas213tdjndg` como un fine-tune del checkpoint base `LiquidAI/LFM2.5-24B-A2B-Base`. Se trata de un modelo de arquitectura híbrida con mezcla de expertos (MoE) de 24.397 millones de parámetros totales y aproximadamente 2,45 mil millones de parámetros activos por token, diseñado para inferencia rápida en dispositivo (edge) y para cargas de trabajo agénticas con razonamiento y llamada a herramientas.

El modelo pertenece a la familia LFM2.5 de Liquid AI, que abarca desde variantes de 230M hasta esta de 24B, y se posiciona como el miembro de mayor tamaño de la familia. Su principal atractivo es la combinación de un presupuesto de cómputo reducido por token (gracias al enrutamiento MoE top-4 sobre 64 expertos) con una ventana de contexto de 131.072 tokens y soporte para 16 idiomas, lo que lo hace adecuado para agentes locales que necesitan razonar, invocar herramientas y mantener conversaciones largas sin depender de infraestructura en la nube.

La relevancia actual del modelo radica en que compite en tareas agénticas y de uso de herramientas con modelos MoE significativamente más grandes (la model card cita a Qwen3.6-35B-A3B como referencia), manteniendo un coste de inferencia bajo. Esta ficha describe la variante VL publicada en el Hub, que añade capacidades de entrada de imagen y texto sobre el modelo base de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 capas (30 bloques de convolución corta con doble compuerta + 10 capas GQA), con bloques MoE |
| Parametros totales | 24.397.873.008 (24,0B) |
| Parametros activos | 2,45B (MoE, 64 expertos por bloque, enrutamiento top-4) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (block-wise FP8 weights, dynamic FP8 activations), GGUF, ONNX, MLX-4bit; cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (repo de 48,8 GB); variantes GGUF, ONNX y MLX-4bit en repos separados |
| Vocabulario | 128.000 tokens |
| Presupuesto de entrenamiento | 36 billones de tokens |
| Pipeline | text-generation (etiqueta image-text-to-text en el Hub) |
| Parametros de generacion recomendados | temperature 0.1, top_k 50, repetition_penalty 1.05 |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que combina bloques de convolución corta con doble compuerta (30 de las 40 capas) con capas de atención con consultas agrupadas (GQA, 10 capas). Sobre esta columna vertebral se insertan bloques de mezcla de expertos con 64 expertos por bloque y enrutamiento top-4, lo que da lugar a 24,0B parámetros totales pero solo 2,45B activos por token. El modelo fue entrenado con un presupuesto de 36 billones de tokens y emplea un vocabulario de 128.000 tokens.

El modelo es un "modelo de razonamiento puro": según la model card, siempre piensa antes de responder e inserta etiquetas think directamente en la plantilla de chat, que sigue un formato similar a ChatML. La variante VL publicada por `asdas213tdjndg` se presenta como un fine-tune del checkpoint base `LiquidAI/LFM2.5-24B-A2B-Base` con etiqueta de pipeline image-text-to-text, lo que indica la incorporación de capacidades de entrada visual sobre el modelo de texto. No se dispone en la información proporcionada de detalles sobre el conjunto de datos de entrenamiento multimodal, el proceso de alineación (RLHF/DPO) ni innovaciones específicas de la variante VL.

## Capacidades

- Generación de texto y razonamiento explícito mediante modo de pensamiento (etiquetas think en la plantilla de chat).
- Entrada multimodal image-text-to-text (según la etiqueta del Hub y el pipeline declarado).
- Llamada a herramientas y function calling, optimizado para cargas agénticas.
- Razonamiento multi-paso y ejecución de agentes; la model card lo describe como "best-in-class agent" en tareas de uso de herramientas.
- Soporte multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Contexto largo de 131.072 tokens para conversaciones y documentos extensos.
- Capacidad de decodificación especulativa mediante un modelo borrador DSpark (anunciado como "coming soon").
- No se documentan capacidades de audio ni de generación de imagen en la información disponible.

## Casos de uso

- Agentes locales en dispositivo: el modelo puede ejecutar bucles de razonamiento y llamada a herramientas con solo 2,45B parámetros activos por token, lo que permite desplegarlo en portátiles y estaciones de trabajo con GPU de consumo manteniendo latencias interactivas (la model card cita 184 tok/s en un Apple M5 Max).
- Atención al cliente automatizada: con 131.072 tokens de contexto y soporte para 16 idiomas, puede gestionar conversaciones multi-turno largas y derivar a herramientas internas (consultas de pedidos, estado de cuenta) mediante function calling.
- Asistentes de código en pipelines de CI/CD: el soporte de tool calling permite integrarlo en flujos que invocan linters, ejecutan tests o consultan repositorios, con el modo de razonamiento activado para depuración de errores.
- Procesamiento de documentos con imagen y texto: la variante VL puede recibir capturas, diagramas o documentos escaneados junto con instrucciones textuales para extracción de información estructurada.
- Búsqueda aumentada y RAG: la model card recomienda explícitamente emparejarlo con recuperación o búsqueda web para tareas intensivas en conocimiento, aprovechando su fortaleza en llamada a herramientas.
- Automatización de flujos internos con múltiples herramientas: agentes que encadenan consultas a APIs, resúmenes y acciones sobre sistemas internos, beneficiándose del contexto largo para mantener el estado de la tarea.
- Despliegue en Apple Silicon: la disponibilidad de un checkpoint MLX-4bit permite ejecutar el modelo en Macs con memoria unificada, útil para prototipado y agentes privados sin conexión.

## Benchmarks y rendimiento

La model card del modelo base cita un resultado de 48,09 en LiveClaw frente a 38,19 de Qwen3.6-35B-A3B en tareas agénticas y de uso de herramientas. No se han publicado en la información disponible resultados detallados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta variante VL.

| Benchmark | LFM2.5-24B-A2B | Qwen3.6-35B-A3B |
|---|---|---|
| LiveClaw (agéntico/tool-use) | 48,09 | 38,19 |

Rendimiento de inferencia citado en la model card: hasta 1,7× más rápido que MoE comparables en dispositivo, 184 tok/s en Apple M5 Max y hasta 21K tokens de salida por segundo en una NVIDIA B300.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo en safetensors ocupa 48,8 GB, por lo que la inferencia en precisión nativa requiere aproximadamente 48-50 GB de memoria. Con FP8 se reduce a la mitad (unos 24-25 GB) y con MLX-4bit a unos 12-13 GB.
- GPU recomendadas: NVIDIA B300 para máximo throughput (hasta 21K tok/s de salida según la model card); GPUs de datacenter como A100/H100 para servicio en FP8 con vLLM o SGLang.
- GPU de consumo: con cuantización 4-bit (MLX-4bit o GGUF) el modelo puede caber en GPUs de 16-24 GB, como RTX 4090 o RTX 3090, aunque el rendimiento no está cuantificado en la información disponible.
- Apple Silicon: existe checkpoint MLX-4bit optimizado para Mac; se cita 184 tok/s en un Apple M5 Max.
- Opciones de despliegue: Transformers, vLLM, SGLang (incluye soporte para decodificación especulativa con el modelo borrador DSpark), llama.cpp y herramientas compatibles con GGUF, ONNX Runtime para despliegue multiplataforma y MLX para Apple Silicon.
- Latencia y throughput: 184 tok/s en Apple M5 Max y hasta 21K tok/s de salida en una NVIDIA B300; no se proporcionan cifras de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-VL (esta ficha) | 24,0B | 2,45B | 131.072 | lfm1.0 | Hugging Face (repo de usuario) |
| LFM2.5-24B-A2B (base de texto) | 24,0B | 2,45B | 131.072 | lfm1.0 | Hugging Face (LiquidAI) |
| Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | no disponible | citado en la model card como referencia |
| LFM2.5-230M | 230M | no disponible | no disponible | lfm1.0 | Hugging Face (LiquidAI) |

En tareas agénticas, la model card sitúa a LFM2.5-24B-A2B por delante de Qwen3.6-35B-A3B en LiveClaw (48,09 frente a 38,19) pese a tener menos parámetros totales y activos. No se dispone de comparativas con otros modelos multimodales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La model card recomienda no usarlo en solitario para tareas intensivas en conocimiento; debe combinarse con recuperación o búsqueda web.
- Es un modelo de razonamiento puro que siempre genera etiquetas think antes de responder, lo que incrementa el número de tokens generados y puede afectar a la latencia en respuestas simples.
- La variante VL es un fine-tune publicado por un usuario tercero (`asdas213tdjndg`) con 34 descargas y 0 likes; no hay evidencia de validación independiente de la calidad de la adaptación multimodal.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia lfm1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegarlo en producción.
- El tamaño del repo (48,8 GB) y los requisitos de memoria en precisión nativa limitan el despliegue a hardware con suficiente VRAM o a cuantizaciones específicas (FP8, GGUF, MLX-4bit).
- No se han publicado resultados de benchmarks específicos para la variante VL en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asdas213tdjndg/LFM2.5-24B-A2B-VL
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-Base
- Modelo de texto post-entrenado: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Checkpoint FP8: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-FP8
- Checkpoint GGUF: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Checkpoint ONNX: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-ONNX
- Checkpoint MLX-4bit: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-MLX-4bit
- Modelo borrador DSpark: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-DSpark
- Variante pequeña: https://huggingface.co/LiquidAI/LFM2.5-230M
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-24b-a2b
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Plantilla de chat: https://docs.liquid.ai/lfm/key-concepts/chat-template
- Playground: https://playground.liquid.ai/
- Discord: https://discord.com/invite/liquid-ai
- Paper (arXiv): https://arxiv.org/abs/2511.23404
