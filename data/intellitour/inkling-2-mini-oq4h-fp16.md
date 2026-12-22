# intellitour/Inkling-2-Mini-oQ4h-fp16

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a aplicaciones de desarrollo: sistemas agénticos con uso de herramientas, asistentes de código, chatbots y pipelines de RAG. La ficha que nos ocupa es una conversión cuantizada a 4 bits (oQ4h-fp16) publicada por el usuario intellitour sobre el checkpoint base de Thinking Machines.

El modelo emplea una arquitectura de transformer decoder-only con capas de mezcla de expertos dispersa (MoE) y un mecanismo de "looping" en el que las 12 capas centrales se ejecutan tres veces compartiendo pesos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. Tiene 26,4 mil millones de parámetros totales, de los cuales 3,4 mil millones son activos en una pasada, aunque el autor indica que con las tres pasadas el número efectivo de parámetros activos por token asciende a 5,4 mil millones.

Su relevancia actual radica en la combinación de una ventana de contexto de hasta 1 millón de tokens, multimodalidad nativa (codificador de visión tipo ViT que proyecta imágenes al mismo espacio oculto que el texto) y un formato de pesos mixto NVFP4/MXFP8 pensado para ejecutarse en hardware local modesto, como un DGX Spark o un Apple Silicon con 32 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas centrales en bucle (looped transformer) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por pasada; 5,4 B efectivos por token con las tres pasadas del bucle |
| Longitud de contexto | Hasta 1 M de tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint oficial); conversión oQ4h-fp16 en esta ficha; GGUF disponible en el repositorio ggml-org/Inkling-2-Mini-GGUF |
| Idiomas soportados | Inglés y soporte multilingüe general (lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Enrutamiento MoE | 8 de 128 expertos por capa y por token |
| Modalidades de entrada | Texto UTF-8 e imagen (dimensiones óptimas entre 40 px y 4096 px) |
| Modalidades de salida | Texto |
| Tamaño del repositorio | 17,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo multimodal de 24 capas con capas feed-forward de mezcla de expertos dispersa. Las 12 capas intermedias se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa usando solo 24 capas de pesos; el autor señala que cada pasada adicional por las capas en bucle añade aproximadamente 1,0 B de parámetros activos efectivos. En cada capa, cada token se enruta a 8 de los 128 expertos disponibles. La atención combina capas locales y globales. El modelo es multimodal de forma nativa: las imágenes se codifican mediante un vision transformer y tanto las representaciones de imagen como las de texto se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente.

Los datos de entrenamiento abarcan texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios públicos, datos generados internamente y datos sintéticos o aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y para objetivos de seguridad. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y otros idiomas.
- Comprensión de imágenes: codificación visual nativa con entrada de imágenes de 40 px a 4096 px por dimensión.
- Generación de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool calling / function calling), según la descripción del autor.
- Conversación multi-turno e instrucciones de propósito general.
- Integración en sistemas de generación aumentada por recuperación (RAG).
- Ventana de contexto de hasta 1 M de tokens para documentos extensos y conversaciones largas.
- Modo de razonamiento extendido (etiquetas think) no confirmado en la información disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistentes de código en producción: el modelo puede generar y revisar código en varios lenguajes e integrarse en pipelines de CI/CD mediante tool calling, aprovechando su ventana de 1 M de tokens para analizar repositorios completos en una sola pasada.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con contexto largo gracias al millón de tokens de ventana, manteniendo el historial completo del cliente sin truncamiento.
- Sistemas agénticos con uso de herramientas: el modelo está diseñado explícitamente para razonamiento multi-paso y function calling, por lo que puede orquestar llamadas a APIs externas en flujos de automatización.
- Análisis de documentos con imágenes: extracción de información de facturas, informes escaneados o capturas de pantalla combinando el codificador de visión con el contexto largo para procesar lotes de documentos.
- RAG multimodal: indexación y consulta de bases de conocimiento que mezclan texto e imágenes, con el modelo generando respuestas fundamentadas en los fragmentos recuperados.
- Despliegue en hardware local: con el checkpoint cuantizado de ~20 GB (NVFP4/MXFP8) o la conversión oQ4h-fp16 de 17,4 GB, puede ejecutarse en un DGX Spark o en Apple Silicon con 32 GB de memoria unificada, habilitando asistentes privados sin conexión a la nube.
- Evaluación de imágenes en flujos de control de calidad: clasificación y descripción automática de imágenes industriales o de producto dentro de umbrales de resolución de 40 px a 4096 px.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numéricos de las filas no están presentes en la información proporcionada. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint oficial se distribuye en ~20 GB en precisiones mixtas NVFP4 y MXFP8; la conversión oQ4h-fp16 de esta ficha ocupa 17,4 GB en disco. Se recomienda un mínimo de 32 GB de VRAM o memoria unificada.
- GPU recomendadas: 1x NVIDIA DGX Spark (soporte oficial); otras GPU con 32 GB o más de VRAM.
- Apple Silicon: MacBooks, Mac mini y Mac Studio con 32 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en tarjetas con 32 GB o más de VRAM (por ejemplo, RTX 5090 o superiores); no cabe en GPU de 24 GB sin cuantización adicional.
- Opciones de despliegue: Hugging Face transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluye GGUF cuantizados), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4 B totales / 3,4 B activos (5,4 B efectivos) | 1 M tokens | Apache 2.0 | Pesos abiertos en Hugging Face y plataforma Tinker |
| Gemma 4 31B | 31 B (no se detalla si MoE) | No disponible | No disponible | No disponible |
| Muse Glimmer | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-27B | 27 B | No disponible | No disponible | No disponible |
| Nemotron 3.5 Super VL | No disponible | No disponible | No disponible | No disponible |

Los modelos comparables citados en la model card (Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL) aparecen únicamente como cabeceras de la tabla de evaluaciones; no se dispone de sus especificaciones detalladas ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento con datos de internet y sintéticos implica los riesgos habituales de sesgo.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no se han publicado tasas de alucinación.
- Limitaciones de contexto o idioma: el modelo está orientado principalmente al inglés con soporte multilingüe general, pero no se detalla la lista de idiomas ni su calidad por idioma. La ventana de 1 M de tokens puede degradar la calidad en posiciones muy lejanas, aunque no se aportan datos al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor enlaza una Política de Uso Aceptable (Model Acceptable Use Policy) que puede imponer condiciones adicionales.
- La conversión oQ4h-fp16 de intellitour es una cuantización de terceros sobre el checkpoint base; no está validada por Thinking Machines Lab y puede degradar el rendimiento respecto al checkpoint oficial NVFP4/MXFP8.
- El recuento de parámetros de esta ficha está marcado como no verificado por Hugging Face; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Para producción, verificar la compatibilidad de la cuantización oQ4h-fp16 con los frameworks de despliegue (vLLM, SGLang, llama.cpp) antes de adoptarla, ya que las recetas oficiales apuntan al checkpoint NVFP4/MXFP8.

## Enlaces

- Ficha en Hugging Face de esta conversión: https://huggingface.co/intellitour/Inkling-2-Mini-oQ4h-fp16
- Checkpoint oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF cuantizados: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
