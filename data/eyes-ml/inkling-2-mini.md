# eyes-ml/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a desarrolladores que construyen aplicaciones con agentes, uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG).

Arquitectónicamente es un transformer decoder-only de 24 capas con capas de alimentación adelantada Mixture-of-Experts (MoE) dispersas, con un bucle de repetición en las 12 capas centrales que se ejecutan tres veces compartiendo pesos. El modelo tiene 26.4B parámetros totales con 3.4B activos por pasada, lo que da 5.4B parámetros activos efectivos por token. Soporta una ventana de contexto de hasta 1M tokens y se distribuye en un único checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8.

La relevancia actual del modelo radica en su combinación de contexto extremadamente largo (1M tokens), naturaleza nativamente multimodal y tamaño reducido que permite inferencia en hardware local como un DGX Spark o un Apple Silicon con 32 GB de memoria, además de su amplio soporte en frameworks de despliegue (vLLM, SGLang, llama.cpp, Ollama, NVIDIA NIM, entre otros).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y bucle de capas (looped transformer) |
| Parámetros totales | 26.4B |
| Parámetros activos | 3.4B por pasada; 5.4B efectivos por token (3 pasadas) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantización | NVFP4 y MXFP8 en el checkpoint oficial; versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con capas MoE dispersas en las capas de alimentación adelantada. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es un híbrido de capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas, terceros, generación interna y datos sintéticos o aumentados. El curado de datos incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y avanzar objetivos de seguridad. No se especifican en la información disponible el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y comprensión de imágenes (entrada image-text-to-text).
- Razonamiento y resolución de tareas de lenguaje natural e instrucciones.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Soporte de conversación multi-turno.
- Capacidad de uso en sistemas agénticos y de uso de herramientas (tool-use), según la descripción del autor.
- Integración en sistemas RAG.
- Ventana de contexto de hasta 1M tokens para documentos y conversaciones extensas.
- Soporte multilingüe general, con inglés como idioma principal.
- Entrada de imagen con dimensiones recomendadas entre 40 px y 4096 px por lado.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para generación y revisión de código en varios lenguajes, aprovechando su soporte de tool calling y su contexto de 1M tokens para incluir repositorios completos.
- Sistemas RAG sobre documentación extensa: con 1M tokens de contexto, puede procesar grandes volúmenes de documentos recuperados en una sola ventana, reduciendo la necesidad de resúmenes intermedios.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con historial largo gracias a la ventana de contexto extendida y al soporte conversacional.
- Análisis de documentos con imágenes: extracción y razonamiento sobre información contenida en capturas, formularios o diagramas, al ser nativamente multimodal.
- Agentes autónomos multi-paso: planificación y ejecución de tareas encadenadas con uso de herramientas, apoyándose en el razonamiento y el contexto largo.
- Despliegue en local para desarrolladores: inferencia en un DGX Spark o en Apple Silicon con 32 GB de memoria, adecuado para prototipado y aplicaciones de privacidad de datos.
- Fine-tuning y post-entrenamiento: al publicarse con pesos abiertos bajo Apache 2.0, permite ajuste con plataformas como Tinker, Miles o SkyRL.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numéricos de esa tabla no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint oficial de unos 20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o más.
- Compatible con 1x NVIDIA DGX Spark.
- Compatible con Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Otras GPU con 32 GB o más de VRAM.
- Frameworks de despliegue soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales / 3.4B activos (5.4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables aparecen en la tabla de evaluaciones de la model card, pero no se dispone de sus especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; el entrenamiento con datos de internet y sintéticos puede introducir sesgos no documentados.
- Riesgo de alucinación: no se cuantifica en la información disponible; como modelo generativo de lenguaje, existe riesgo inherente de alucinación.
- Limitaciones de idioma: el idioma principal es el inglés; el soporte multilingüe es general y no se especifican idiomas concretos ni niveles de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo que debe respetarse.
- El modelo está diseñado para generar texto únicamente como salida; no genera imágenes.
- Para rendimiento óptimo con imágenes, cada dimensión debe estar entre 40 px y 4096 px.
- El checkpoint se distribuye en precisiones NVFP4 y MXFP8, lo que puede requerir hardware o frameworks con soporte específico para estas precisiones.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyes-ml/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Versiones GGUF: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
