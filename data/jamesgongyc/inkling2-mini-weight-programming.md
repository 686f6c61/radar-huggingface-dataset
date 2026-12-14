# jamesgongyc/inkling2-mini-weight-programming

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a aplicaciones de agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su rasgo arquitectónico más distintivo es que combina una arquitectura Mixture-of-Experts (MoE) con un transformer "looped": las 12 capas centrales se ejecutan tres veces compartiendo pesos.

El modelo tiene 26.400 millones de parámetros totales, de los cuales 3.400 millones están activos por pasada; dado que el bucle se ejecuta tres veces, el cómputo efectivo por token equivale a unos 5.400 millones de parámetros activos. Cada token se enruta a 8 de 128 expertos por capa y la atención es híbrida, combinando capas locales y globales. Soporta una ventana de contexto de hasta 1 millón de tokens.

Se distribuye como un único checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite ejecutarlo en hardware local de gama alta para consumidores (DGX Spark, Apple Silicon con 32 GB o más, GPUs con 32 GB de VRAM). Su relevancia actual radica en ofrecer capacidades multimodales y de contexto largo en un formato compacto y abierto, con soporte amplio de frameworks de inferencia y post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y bucle de capas (looped transformer); vision transformer para imágenes |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por pasada; 5,4B efectivos por token (tres pasadas del bucle) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | Pesos nativos en NVFP4 y MXFP8; versiones GGUF cuantizadas vía Unsloth y llama.cpp; tag 8-bit / modelopt |
| Idiomas soportados | Inglés y soporte multilingüe general (no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint único de ~20 GB en precisiones mixtas NVFP4/MXFP8); GGUF disponible |
| Capas | 24 capas de pesos; las 12 centrales se ejecutan 3 veces (48 aplicaciones por token) |
| Expertos | 128 expertos por capa, 8 activos por token |
| Atención | Híbrida de capas locales y globales |
| Modalidades de entrada | Texto (UTF-8) e imagen (dimensiones óptimas entre 40 px y 4096 px) |
| Modalidad de salida | Texto |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autoregresivo decoder-only de 24 capas con capas feed-forward de tipo Mixture-of-Experts disperso. La innovación principal es el esquema de pesos compartidos en bucle: las 12 capas intermedias se aplican tres veces, de modo que cada token atraviesa 48 aplicaciones de capa a partir de solo 24 conjuntos de pesos. Según la model card, cada pasada adicional por las capas en bucle añade aproximadamente 1000 millones de parámetros activos efectivos, lo que eleva el cómputo efectivo a 5,4B por token. En cada capa, cada token se enruta a 8 de 128 expertos. La atención combina capas locales y globales, presumiblemente para equilibrar eficiencia y alcance de contexto en ventanas de hasta 1M tokens.

El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y tanto las representaciones de imagen como las de texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta. Los datos de entrenamiento provienen de fuentes públicas de internet, repositorios accesibles públicamente, datos generados internamente y datos sintéticos o aumentados, e incluyen texto, imágenes y vídeo. El pipeline de curación aplica deduplicación y filtrado para eliminar contenido de baja calidad y para objetivos de seguridad. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Comprensión de imágenes combinada con texto (image-text-to-text), con soporte para imágenes de 40 px a 4096 px por dimensión.
- Razonamiento y resolución de tareas de lenguaje natural de propósito general.
- Generación de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool use / function calling), según la orientación declarada del modelo.
- Integración en sistemas RAG.
- Ventana de contexto de hasta 1M tokens, adecuada para documentos extensos y conversaciones largas.
- Capacidades multilingües generales, con inglés como idioma principal.
- Post-entrenamiento y fine-tuning soportados mediante Tinker, Miles y SkyRL.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, manteniendo el contexto de interacciones previas sin truncamiento agresivo.
- Asistentes de código en producción: su generación de código multilingüe y su soporte de tool calling permiten integrarlo en pipelines de CI/CD para revisión automática, generación de tests o resolución de incidencias.
- Agentes autónomos multi-paso: la combinación de razonamiento, uso de herramientas y contexto largo lo hace apto para orquestar flujos que consultan APIs, leen documentación y ejecutan acciones encadenadas.
- RAG sobre corpus extensos: con 1M tokens de contexto puede ingerir grandes volúmenes de documentación directamente en la ventana, reduciendo la dependencia de recuperación fragmentada.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto de forma conjunta, sirve para extraer información de capturas, diagramas o formularios combinados con texto explicativo.
- Despliegue en local para prototipado: su checkpoint de ~20 GB en NVFP4/MXFP8 permite ejecutarlo en un DGX Spark o en un Mac con 32 GB o más, útil para desarrollo y pruebas sin infraestructura cloud.
- Fine-tuning específico de dominio: mediante Tinker, Miles o SkyRL se puede adaptar a tareas verticales manteniendo la licencia Apache 2.0.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, en la información proporcionada la tabla aparece truncada y no se incluyen los valores numéricos de los benchmarks. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint único de ~20 GB en precisiones mixtas NVFP4 y MXFP8.
- Hardware soportado oficialmente: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Otras GPUs y plataformas son posibles, con recomendación de 32 GB o más de VRAM.
- Cabe en GPUs de consumo de gama alta con 32 GB de VRAM; no se especifican modelos concretos más allá del DGX Spark.
- Frameworks de inferencia soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp (GGUF), Llama App, y en Apple Silicon Ollama y Exo Labs.
- Frameworks de post-entrenamiento: Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card proporciona una comparación con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los datos de la tabla están truncados en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 5,4B efectivos | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face, Tinker |
| Gemma 4 31B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | ~27B (por nombre) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La información sobre sesgos conocidos no está detallada en la model card; cabe esperar sesgos derivados de datos de internet y datos sintéticos.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas ni tasas de error.
- El inglés es el idioma principal; el soporte multilingüe es "general" y no se detalla por idioma, por lo que el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, existe una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales al uso comercial; conviene revisarla.
- El modelo está orientado a texto e imagen de entrada con salida solo de texto; no genera imágenes ni audio.
- El contexto de 1M tokens puede degradar la calidad en los extremos de la ventana; no se documentan evaluaciones específicas de recuperación en contexto largo.
- La fecha de creación del repositorio (diciembre de 2026) y el estado del ecosistema de herramientas asociadas deben verificarse antes de usarlo en producción.
- El recuento de parámetros de Hugging Face figura como no verificado; los datos de tamaño proceden de la model card.
- No se especifican detalles de cuantización GGUF concretos ni sus impactos en calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesgongyc/inkling2-mini-weight-programming
- Modelo original del proveedor: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta en SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta en vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
