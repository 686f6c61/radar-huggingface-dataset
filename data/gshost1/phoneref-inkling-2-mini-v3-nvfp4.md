# gshost1/phoneref-inkling-2-mini-v3-nvfp4

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a aplicaciones de agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su arquitectura es un transformer decoder-only con capas de mezcla de expertos (MoE) dispersa y un esquema de "looping" en el que las 12 capas centrales se ejecutan tres veces con pesos compartidos.

El modelo cuenta con 26.400 millones de parámetros totales y 3.400 millones activos, que ascienden a unos 5.400 millones efectivos por token al ejecutarse tres pasadas sobre las capas repetidas. Soporta una ventana de contexto de hasta 1 millón de tokens y se distribuye en un único checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite su ejecución en hardware local de gama alta para consumidores.

La relevancia de esta ficha en particular radica en que el repositorio identificado (`gshost1/phoneref-inkling-2-mini-v3-nvfp4`) es una publicación de terceros con 0 descargas y 0 likes, creada el 9 de diciembre de 2026, que reproduce el modelo original de Thinking Machines Lab. No dispone de model card propia más allá de los metadatos, por lo que los datos técnicos proceden de la model card del modelo original referenciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas centrales repetidas (looped); vision transformer para imágenes |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones (5,4 mil millones efectivos por token con las tres pasadas) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint mixto); versiones GGUF cuantizadas disponibles en el repo oficial |
| Idiomas soportados | Inglés y soporte multilingüe general; lenguajes de programación múltiples |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio oficial |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autorregresivo multimodal de 24 capas con capas de alimentación hacia delante de tipo MoE dispersa. Las 12 capas centrales se ejecutan tres veces compartiendo pesos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención combina capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta. Cada pasada adicional por las capas repetidas añade aproximadamente 1.000 millones de parámetros activos efectivos.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet y repositorios accesibles, de terceros, generados internamente o sintéticos. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar datos de baja calidad y para objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El checkpoint se distribuye en precisiones NVFP4 y MXFP8, lo que reduce el peso a unos 20 GB.

## Capacidades

- Generación de texto e instrucciones de propósito general, con soporte conversacional multi-turno.
- Comprensión de imágenes: acepta cualquier imagen basada en píxeles, con rendimiento óptimo entre 40 px y 4096 px por dimensión.
- Razonamiento y resolución de tareas de lenguaje natural y visuales.
- Generación de código en múltiples lenguajes de programación.
- Soporte para sistemas de agentes y uso de herramientas (tool use), según la descripción del autor.
- Capacidades multilingües generales, con inglés como idioma principal.
- Contexto de hasta 1 millón de tokens para documentos y conversaciones extensas.
- Integración con frameworks de inferencia y post-entrenamiento (SGLang, vLLM, TokenSpeed, NIM, Dynamo, Unsloth, llama.cpp, Ollama, Miles, SkyRL).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1 millón de tokens, manteniendo el hilo de incidencias extensas sin truncar el historial.
- Asistentes de código en producción: su soporte de múltiples lenguajes de programación y su capacidad de tool calling permiten integrarlo en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores.
- RAG sobre documentación extensa: con 1 millón de tokens de contexto puede ingerir manuales, contratos o bases de conocimiento completas y responder preguntas con referencias al contenido.
- Análisis de documentos con imágenes: al ser nativamente multimodal, puede procesar facturas, capturas de pantalla o diagramas junto con el texto asociado en un mismo flujo.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool use y contexto largo lo hace adecuado para orquestar tareas que requieren varias llamadas a herramientas y mantener el estado entre pasos.
- Despliegue en hardware local: con un checkpoint de unos 20 GB en NVFP4/MXFP8 puede ejecutarse en un DGX Spark o en Apple Silicon con 32 GB o más, lo que facilita prototipos y entornos de investigación sin clúster.
- Fine-tuning y adaptación: al publicarse con pesos abiertos y licencia Apache 2.0, puede ajustarse con Tinker, Miles o SkyRL para dominios específicos.

## Benchmarks y rendimiento

La model card del modelo original incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero el contenido proporcionado se interrumpe antes de mostrar los valores numéricos. No se han podido extraer resultados concretos de benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- Ejecución soportada en 1x NVIDIA DGX Spark.
- Apple Silicon con 32 GB o más de memoria unificada (MacBook, Mac mini y Mac Studio).
- Otras GPU y plataformas son posibles, con 32 GB o más de VRAM recomendados.
- Cabe en GPU de consumo de gama alta con 32 GB o más de VRAM; no se especifican modelos concretos.
- Frameworks de despliegue: Hugging Face transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth, llama.cpp (GGUF), Ollama y Llama App en Apple Silicon.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card original compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. No obstante, los datos numéricos de esa tabla no están disponibles en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos | 1M tokens | Apache 2.0 | Pesos abiertos en HF |
| Gemma 4 31B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (según nombre) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los datos de los modelos comparables no están disponibles en la información proporcionada; solo se conocen sus nombres y, en el caso de Qwen3.8-27B, el tamaño implícito en la denominación.

## Limitaciones y advertencias

- El repositorio `gshost1/phoneref-inkling-2-mini-v3-nvfp4` es una publicación de terceros con 0 descargas y 0 likes; no es el repositorio oficial de Thinking Machines Lab, por lo que su integridad y procedencia no están verificadas.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- La model card del repositorio de terceros no incluye información propia sobre sesgos, alucinación o limitaciones; los datos proceden del modelo original.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- El soporte de idiomas se describe como inglés y multilingüe general, sin lista concreta de idiomas ni evaluación por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo original remite a una Política de Uso Aceptable de Thinking Machines Lab que puede imponer restricciones adicionales.
- No se detallan los volúmenes ni la composición exacta del dataset de entrenamiento, ni si se aplicaron RLHF o DPO.
- El contexto de 1 millón de tokens puede degradar la calidad en los extremos de la ventana; no se documentan evaluaciones de aguja en pajar.
- La fecha de creación del repositorio (diciembre de 2026) y la fecha de publicación del modelo original (noviembre de 2026) son posteriores a la información de referencia habitual; verificar la vigencia de los enlaces.

## Enlaces

- Repositorio de terceros en Hugging Face: https://huggingface.co/gshost1/phoneref-inkling-2-mini-v3-nvfp4
- Modelo original en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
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
- GGUF oficial: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de Uso Aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
