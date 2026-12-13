# flintglass/Inkling-2-Mini-PrismDiff

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se publicó el 20 de noviembre de 2026 con pesos abiertos bajo licencia Apache 2.0, y esta ficha concreta (flintglass/Inkling-2-Mini-PrismDiff) es un fine-tune del checkpoint base thinkingmachines/Inkling-2-Mini-Base, distribuido en formato transformers con safetensors y etiquetado como compatible con endpoints.

Arquitectonicamente es un transformer decoder-only con 24 capas y capas de feed-forward de tipo Mixture-of-Experts disperso (8 de 128 expertos por token). Su rasgo diferencial es el bucle de capas: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. El modelo tiene 26,4B parametros totales y 3,4B activos, con un contexto de hasta 1M tokens.

Es relevante porque combina un tamano contenido (checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8) con capacidades multimodales y de contexto largo, lo que permite ejecutarlo en hardware local de gama alta (DGX Spark, Apple Silicon con 32 GB o mas) y desplegarlo con vLLM, SGLang, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y bucle de capas (looped transformer) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B (5,4B efectivos por token con las tres pasadas del bucle) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint oficial); GGUF cuantizado via Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF disponible en repositorios derivados |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas de decoder. Las capas de feed-forward son de tipo Mixture-of-Experts disperso: cada token se enruta a 8 de 128 expertos por capa. La atencion es hibrida, combinando capas locales y globales. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que se producen 48 aplicaciones de capa por token partiendo de 24 capas de pesos; segun la model card, cada pasada adicional por las capas en bucle anade aproximadamente 1,0B de parametros activos efectivos, lo que situa el total efectivo en 5,4B por token.

La multimodalidad es nativa: las imagenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente. El entrenamiento utilizo datos de texto, imagen y video procedentes de fuentes publicas, de terceros, generados internamente y sinteticos, con procesos de curacion que incluyen deduplicacion y filtrado de calidad y seguridad. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones.
- Comprension de imagenes (image-text-to-text) con resolucion recomendada de 40px a 4096px por dimension.
- Razonamiento y tareas de codigo en multiples lenguajes de programacion.
- Soporte para sistemas agénticos y de uso de herramientas (tool use), segun la descripcion del autor.
- Integracion en sistemas de retrieval-augmented generation (RAG).
- Soporte multilingue general, con ingles como idioma principal.
- Contexto de hasta 1M tokens para documentos y conversaciones extensas.
- Capacidad de fine-tuning posterior mediante las plataformas Miles y SkyRL, y de ajuste via Tinker.

## Casos de uso

- Asistentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y asistentes de IDE para autocompletado, revision de codigo y generacion de tests, aprovechando su soporte de multiples lenguajes y su capacidad de tool calling.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, lo que permite mantener contexto de tickets y documentacion de producto sin truncar.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de facturas, formularios o capturas, combinando entrada visual y texto en un unico flujo.
- RAG sobre corpus grandes: indexacion y respuesta sobre bases documentales extensas, donde el contexto largo reduce la necesidad de troceado agresivo.
- Agentes multi-paso: orquestacion de tareas con llamadas a herramientas y razonamiento encadenado en entornos de automatizacion.
- Despliegue en hardware local: inferencia en estaciones de trabajo con Apple Silicon de 32 GB o DGX Spark para prototipado y entornos con requisitos de privacidad.
- Fine-tuning especifico de dominio: ajuste del checkpoint base con Miles o SkyRL para tareas verticales manteniendo la licencia Apache 2.0.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numericos no estan disponibles en la informacion proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- Checkpoint oficial de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o mas para inferencia comoda.
- GPU compatibles: NVIDIA DGX Spark (1 unidad), GPUs con 32 GB o mas de VRAM.
- Apple Silicon: MacBooks, Mac minis y Studios con 32 GB o mas de memoria unificada.
- Cabe en GPU de consumo de gama alta con 32 GB o mas; las versiones GGUF cuantizadas permiten ajustar aun mas el consumo.
- Frameworks de despliegue soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Fine-tuning posterior: Miles y SkyRL.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | 31B (segun denominacion) | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (segun denominacion) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la model card los referencia pero la tabla aparece incompleta.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; al entrenarse con datos de internet es previsible que herede sesgos presentes en esas fuentes.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de razonamiento abierto o con contexto muy largo.
- El soporte multilingue es general pero el idioma principal es el ingles; el rendimiento en castellano no esta documentado.
- Aunque la licencia es Apache 2.0, el autor remite a una politica de uso aceptable del modelo que conviene revisar antes de un despliegue comercial.
- El contexto de 1M tokens puede degradar la calidad en el extremo superior de la ventana y aumenta el coste de atencion.
- Esta ficha corresponde a un fine-tune de terceros (flintglass) sobre el checkpoint base; su comportamiento puede diferir del modelo original y no hay informacion sobre el proceso de ajuste ni evaluaciones propias.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDiff
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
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
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
