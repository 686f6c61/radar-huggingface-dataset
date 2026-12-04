# flintglass/Inkling-2-Mini-PrismVerify

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está pensado para aplicaciones de agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su peso total es de 26.400 millones de parámetros, con 3.400 millones activos por capa y 5.400 millones efectivos por token gracias a su mecanismo de capas repetidas.

La arquitectura es un transformer decoder-only de 24 capas con capas de alimentación hacia delante de tipo mezcla de expertos dispersa (MoE): cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. La atención combina capas locales y globales, y el modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y se proyectan junto al texto a un espacio oculto compartido.

La relevancia de esta versión concreta, alojada por el usuario flintglass bajo el identificador Inkling-2-Mini-PrismVerify, radica en que se distribuye en precisiones mixtas NVFP4 y MXFP8 en un único checkpoint de aproximadamente 20 GB, lo que permite inferencia en hardware local de consumo (DGX Spark, Apple Silicon con 32 GB o más). Su ventana de contexto de hasta 1 millón de tokens y su soporte de tool calling lo sitúan como candidato para pipelines agénticos de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas repetidas (looped transformer), atención híbrida local/global, vision transformer para imágenes |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 3,4B por capa; 5,4B efectivos por token (tres pasadas por las capas centrales) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint oficial); versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; lenguajes de programación múltiples |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,9 GB); GGUF para llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo con arquitectura de bucle (looped transformer). Consta de 24 capas de pesos, de las cuales las 12 centrales se aplican tres veces de forma secuencial con pesos compartidos, resultando en 48 aplicaciones de capa por token. Cada capa de alimentación hacia delante es una MoE con 128 expertos, de los que se activan 8 por token. La atención es híbrida: alterna capas de atención local y global para gestionar eficientemente contextos de hasta 1 millón de tokens. La componente multimodal se resuelve con un vision transformer que codifica las imágenes y las proyecta al mismo espacio oculto que los embeddings de texto, procesándose conjuntamente por el decoder.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios públicos, datos generados internamente y datos sintéticos o aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y reforzar objetivos de seguridad. La model card no detalla el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal más allá del esquema de capas repetidas y atención híbrida descrito.

## Capacidades

- Generación de texto conversacional multi-turno con instrucciones en inglés y otros idiomas.
- Comprensión de imágenes: cualquier imagen basada en píxeles, con rendimiento óptimo entre 40 px y 4096 px por dimensión.
- Razonamiento y resolución de tareas de lenguaje natural de propósito general.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling para sistemas agénticos.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidad de contexto largo: ventana de hasta 1 millón de tokens para documentos extensos o historiales de conversación prolongados.
- Modo de pensamiento (thinking mode): la model card no lo menciona explícitamente; no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1 millón de tokens, manteniendo el contexto de incidencias previas sin truncar.
- Asistentes de código en producción: su soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión de código, generación de parches y consultas a repositorios mediante llamadas a funciones.
- RAG sobre documentación técnica extensa: con contexto de 1M tokens puede ingerir manuales completos o bases de conocimiento y responder citando fragmentos, reduciendo la necesidad de fragmentación agresiva.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto de forma conjunta, sirve para extraer información de capturas, diagramas o formularios escaneados junto a instrucciones textuales.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento multi-paso y contexto largo lo hace adecuado para orquestar tareas que requieren varias llamadas a herramientas y mantener el estado entre pasos.
- Despliegue en local para prototipado: su checkpoint de ~20 GB en NVFP4/MXFP8 cabe en un DGX Spark o en Apple Silicon con 32 GB, lo que permite iterar sin costes de API en fases de desarrollo.
- Fine-tuning específico de dominio: al publicarse con pesos abiertos y licencia Apache 2.0, puede ajustarse con Tinker, Miles o SkyRL para tareas verticales (legal, sanitario, soporte interno).

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, el contenido proporcionado de la tabla está truncado y no incluye los valores numéricos de las métricas, por lo que no es posible reproducir los resultados sin inventar datos.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint oficial de ~20 GB en precisiones mixtas NVFP4 y MXFP8; el repo de Hugging Face ocupa 54,9 GB (incluye pesos en otros formatos).
- VRAM recomendada: 32 GB o más para inferencia con el checkpoint oficial.
- Hardware soportado oficialmente: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o más (MacBook, Mac mini, Mac Studio).
- Otras GPU: posibles con 32 GB o más de VRAM; no se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo de gama alta con 32 GB o más; para GPUs con menos VRAM se requieren las versiones GGUF cuantizadas.
- Frameworks de despliegue soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento soportado: Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 5,4B efectivos | 1M tokens | Apache 2.0 | Pesos abiertos en HF, Tinker, playground |
| Gemma 4 31B | 31B (no confirmado en detalle) | No disponible | No disponible en la información | No disponible |
| Muse Glimmer | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-27B | 27B (según denominación) | No disponible | No disponible | No disponible |
| Nemotron 3.5 Super VL | No disponible | No disponible | No disponible | No disponible |

Los modelos comparables aparecen citados en la tabla de evaluaciones de la model card, pero la información proporcionada no incluye sus especificaciones detalladas ni los resultados numéricos de la comparación. Los datos de la columna de Inkling 2 Mini son los únicos verificables a partir de la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la model card; el entrenamiento con datos de internet y sintéticos implica riesgo de sesgos no cuantificados.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no se reportan tasas de alucinación ni evaluaciones de veracidad.
- Limitaciones de idioma: el soporte principal es el inglés; el multilingüe es "general" sin garantías por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proveedor aplica además una Política de Uso Aceptable que puede imponer condiciones adicionales al despliegue.
- El identificador del repo (flintglass/Inkling-2-Mini-PrismVerify) no coincide con el repo oficial citado en la model card (thinkingmachines/Inkling-2-Mini); conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El checkpoint oficial requiere precisiones NVFP4/MXFP8; el soporte en GPUs sin estas capacidades depende de conversiones a GGUF u otros formatos, con posible pérdida de calidad.
- La ventana de 1M tokens no garantiza rendimiento uniforme en todo el rango; no se publican evaluaciones de recuperación en contextos extremos.
- No se especifican límites de resolución de imagen más allá del rango recomendado de 40 px a 4096 px por dimensión.

## Enlaces

- Modelo en Hugging Face (este repo): https://huggingface.co/flintglass/Inkling-2-Mini-PrismVerify
- Repo oficial citado en la model card: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta en SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta en vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta en TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Receta en NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- Receta en NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
