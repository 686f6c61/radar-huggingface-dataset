# flintglass/Inkling-2-Mini-PrismCite

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se distribuye como un fine-tune con pesos abiertos bajo licencia Apache 2.0, y esta ficha concreta (PrismCite, publicada por el usuario flintglass) es una adaptacion derivada del checkpoint base oficial. El modelo esta pensado para aplicaciones de agentes, asistentes de codigo, chatbots y sistemas de generacion aumentada por recuperacion (RAG).

Tecnicamente destaca por su arquitectura poco convencional: un transformer decoder-only de 24 capas con capas de mezcla de expertos (MoE) dispersa, donde las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. Con 26.4B parametros totales y 3.4B activos (5.4B efectivos por token tras los tres pasos del bucle), ofrece una ventana de contexto de hasta 1M tokens y soporte nativo de imagenes mediante un vision transformer.

Es relevante ahora porque combina un tamano contenido (checkpoint de unos 20 GB en precisiones NVFP4 y MXFP8) con capacidades multimodales y de contexto largo, lo que permite ejecucion en hardware local de gama alta para consumidores, como un DGX Spark o equipos Apple Silicon con 32 GB o mas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B (5.4B efectivos por token con los tres pasos del bucle) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 nativas; versiones GGUF cuantizadas disponibles |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint mixto NVFP4/MXFP8); GGUF para llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas y capas feed-forward de mezcla de expertos dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se reutilizan tres veces con pesos compartidos, de modo que el modelo aplica 48 capas por token a partir de solo 24 conjuntos de pesos. La atencion combina capas locales y globales. La multimodalidad es nativa: las imagenes se codifican mediante un vision transformer y tanto imagen como texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta.

Los datos de entrenamiento incluyen texto, imagenes y video, procedentes de fuentes publicas de internet, repositorios accesibles publicamente, datos generados internamente y datos sinteticos o aumentados. El proceso de curacion incluye limpieza, deduplicacion y filtrado para eliminar contenido de baja calidad y avanzar objetivos de seguridad. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas especificas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones.
- Razonamiento y tareas de lenguaje natural de proposito general.
- Comprension de imagenes (image-text-to-text) con entrada de cualquier imagen en pixeles; rendimiento optimo con dimensiones entre 40 px y 4096 px.
- Soporte de multiples lenguajes de programacion, segun la model card.
- Uso en sistemas agénticos y de tool-use, asistentes de codigo y pipelines de RAG.
- Soporte multilingue general, con ingles como idioma principal.
- Ventana de contexto de hasta 1M tokens para documentos y conversaciones extensas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales largos gracias a su ventana de hasta 1M tokens, manteniendo el contexto de incidencias previas sin truncar.
- Asistentes de codigo en produccion: su soporte para sistemas agénticos y tool-use permite integrarlo en entornos de desarrollo para autocompletado, explicacion de codigo y generacion de parches sobre multiples lenguajes.
- RAG sobre documentacion extensa: con contexto de 1M tokens puede ingerir manuales, contratos o bases de conocimiento completas y responder citando el contenido, reduciendo la dependencia de recuperacion fragmentada.
- Analisis de documentos con imagenes: al aceptar entradas visuales, sirve para extraer informacion de capturas, diagramas o formularios escaneados junto a texto asociado.
- Despliegue local en estaciones de trabajo: su tamano contenido y sus precisiones NVFP4/MXFP8 permiten ejecutarlo en un DGX Spark o en Apple Silicon con 32 GB o mas, util para prototipado sin depender de la nube.
- Agentes multi-paso: la combinacion de contexto largo y tool calling lo hace adecuado para flujos que encadenan busquedas, llamadas a API y sintesis de resultados.
- Fine-tuning downstream: al publicarse con pesos abiertos y licencia Apache 2.0, equipos de investigacion pueden adaptarlo a dominios concretos mediante Tinker, Miles o SkyRL.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numericos no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8; el repositorio de esta ficha ocupa 27.5 GB.
- Ejecucion local soportada en 1x NVIDIA DGX Spark.
- Apple Silicon con 32 GB o mas de memoria unificada (MacBook, Mac mini, Mac Studio).
- Otras GPU y plataformas son posibles, con 32 GB o mas de VRAM recomendados.
- Frameworks de inferencia soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp, Llama App, y en Apple Silicon Ollama y Exo Labs.
- Post-entrenamiento soportado con Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales, 3.4B activos (5.4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face y Tinker |
| Gemma 4 31B | 31B | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables aparecen citados en la tabla de evaluaciones de la model card, pero no se dispone de sus especificaciones detalladas ni de los resultados numericos de la comparacion.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; como modelo entrenado con datos de internet, es previsible que herede sesgos presentes en esas fuentes.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas de error ni mecanismos de mitigacion especificos.
- El idioma principal es el ingles; el soporte multilingue se describe como general, sin garantias por idioma.
- Aunque la ventana es de 1M tokens, el rendimiento en contextos muy largos no esta cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a una politica de uso aceptable del modelo que debe revisarse antes de desplegarlo en produccion.
- Esta ficha corresponde a una adaptacion de terceros (flintglass/Inkling-2-Mini-PrismCite) sobre el checkpoint base oficial; conviene validar el comportamiento frente al modelo original antes de usarla en produccion.
- El modelo no genera imagenes ni audio; la salida es exclusivamente texto.
- No se especifican los datos de entrenamiento en cuanto a volumen de tokens ni el proceso de alineacion, lo que dificulta evaluar su robustez frente a instrucciones adversarias.

## Enlaces

- Modelo en Hugging Face (esta ficha): https://huggingface.co/flintglass/Inkling-2-Mini-PrismCite
- Modelo base en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base declarado: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face sobre Inkling 2 Mini: https://hf.co/blog/inkling2mini
- Receta en SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta en vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta en TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Receta en NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- Receta en NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Documentacion de Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Versiones GGUF: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
