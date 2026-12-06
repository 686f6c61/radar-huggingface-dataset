# Mikaano/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se trata de un transformer decoder-only de 24 capas con capas de feed-forward de tipo Mixture-of-Experts disperso, con un total de 26.400 millones de parámetros y 3.400 millones de parámetros activos por pasada. Su rasgo arquitectónico más distintivo es el bucle de capas: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos.

El modelo está diseñado para aplicaciones de agentes, uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG), además de conversación general e instrucciones. Se publica con pesos abiertos bajo licencia Apache 2.0, lo que permite investigación, ajuste fino e integración en productos de terceros.

Es relevante por su relación entre tamaño y eficiencia: un checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8 que puede ejecutarse en hardware de consumo y estaciones locales, con una ventana de contexto de hasta 1 millón de tokens. La fecha de publicación indicada es el 20 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y bucle de capas (looped transformer) |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.4B por pasada; 5.4B efectivos por token con las tres pasadas del bucle (cada pasada adicional añade ~1.0B) |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 y MXFP8 nativas; versiones GGUF cuantizadas vía Unsloth y llama.cpp; etiqueta 8-bit en el repo |
| Idiomas soportados | Inglés y soporte multilingüe general (sin lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint único de ~20 GB en precisiones mixtas) |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo multimodal con 24 capas de decoder. Las 12 capas centrales se ejecutan tres veces compartiendo pesos, de modo que cada token atraviesa 48 aplicaciones de capa efectivas. Cada capa enruta cada token a 8 de 128 expertos (MoE disperso). La atención es híbrida, combinando capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet y repositorios accesibles, datos adquiridos a terceros, generados internamente o sintéticos y aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar datos de baja calidad y reforzar objetivos de seguridad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e instrucciones generales en inglés y otros idiomas.
- Comprensión de imágenes (image-text-to-text) con entradas de cualquier imagen basada en píxeles; rendimiento óptimo con dimensiones entre 40 y 4096 píxeles por lado.
- Soporte de conversación multi-turno.
- Capacidades de codificación en múltiples lenguajes de programación.
- Uso en sistemas agénticos y de uso de herramientas (tool use), según la model card.
- Integración en sistemas de generación aumentada por recuperación (RAG).
- Ajuste fino y post-entrenamiento soportado por la plataforma Tinker y frameworks como Miles y SkyRL.
- Ventana de contexto de hasta 1M tokens para documentos e historiales extensos.

## Casos de uso

- Asistentes de código en producción: el modelo soporta múltiples lenguajes de programación y puede integrarse en pipelines de revisión y generación de código; su contexto de 1M tokens permite analizar repositorios completos o diffs extensos en una sola pasada.
- Sistemas agénticos con uso de herramientas: la model card lo orienta explícitamente a tool-use y flujos multi-paso, de modo que puede orquestar llamadas a APIs y funciones dentro de agentes autónomos.
- RAG sobre documentación extensa: con 1M tokens de contexto puede ingerir manuales, bases de conocimiento o expedientes completos y responder con recuperación aumentada sin fragmentación agresiva.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de contexto, con soporte multilingüe general.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto de forma nativa, puede procesar capturas, formularios escaneados o diagramas junto con texto en una misma consulta.
- Despliegue local en estaciones de trabajo: el checkpoint de ~20 GB en NVFP4/MXFP8 cabe en un DGX Spark o en Apple Silicon con 32 GB o más, lo que permite prototipado y fine-tuning en hardware propio sin depender de la nube.
- Fine-tuning especializado: mediante Tinker, Miles o SkyRL se puede post-entrenar el modelo para dominios concretos (legal, médico, soporte interno) partiendo de pesos abiertos Apache 2.0.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, los valores numéricos de esa tabla no están disponibles en la información proporcionada (el contenido citado se interrumpe antes de los datos). Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint único de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o más para inferencia en GPU.
- Plataformas soportadas oficialmente: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio); otras GPU y plataformas con 32 GB o más de VRAM.
- Cabe en GPU de consumo de gama alta con 32 GB o más (por ejemplo, configuraciones con memoria unificada en Apple Silicon); no se detallan modelos concretos de GPU de consumo en la información disponible.
- Frameworks de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp (GGUF), Llama App, y en Apple Silicon Ollama y Exo Labs.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales / 3.4B activos (5.4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face, Tinker, GGUF |
| Gemma 4 31B | 31B (según nombre) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (según nombre) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los modelos de comparación aparecen únicamente en la tabla de evaluaciones de la model card; no se dispone de sus especificaciones detalladas ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la información disponible; como modelo entrenado con datos de internet, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas de alucinación.
- El soporte multilingüe se describe como "general" sin lista de idiomas ni evaluaciones por idioma; el inglés es el idioma principal declarado.
- La ventana de 1M tokens es la máxima declarada; el rendimiento efectivo en contextos muy largos no está documentado.
- Aunque la licencia es Apache 2.0, la model card remite a una Política de Uso Aceptable del proveedor que conviene revisar antes de un uso comercial.
- El modelo se distribuye en precisiones NVFP4 y MXFP8; la calidad de las versiones GGUF cuantizadas por terceros puede variar respecto al checkpoint original.
- Fecha de creación del repositorio en Hugging Face (2026-12-06) posterior a la fecha de publicación declarada (2026-11-20); conviene verificar la procedencia y autoría del repositorio concreto antes de usarlo en producción.
- No se documentan limitaciones específicas de seguridad, sesgo ni robustez adversarial en la información disponible.

## Enlaces

- Repositorio en Hugging Face (referenciado en la model card): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio consultado: https://huggingface.co/Mikaano/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
