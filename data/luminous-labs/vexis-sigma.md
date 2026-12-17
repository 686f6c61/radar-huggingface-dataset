# Luminous-Labs/Vexis-Sigma

## Resumen

Vexis-Sigma es un ajuste fino (finetune) del modelo multimodal Inkling 2 Mini Base, desarrollado por Thinking Machines Lab y publicado en Hugging Face por Luminous-Labs bajo licencia Apache 2.0. Se trata de un transformer autoregresivo con arquitectura de bucle ("looped transformer") y capas de mezcla de expertos (MoE) dispersa, disenado para aceptar entradas de texto e imagen y generar salidas de texto. El modelo esta orientado a casos de uso conversacionales, agentes, uso de herramientas y asistentes de codigo.

La relevancia de este modelo radica en su eficiencia: con 26.400 millones de parametros totales y solo 3.400 millones activos (5.400 millones efectivos por token debido a las tres pasadas por las capas centrales), ofrece una ventana de contexto de hasta 1 millon de tokens y capacidades multimodales nativas. Su checkpoint de aproximadamente 20 GB en precisiones NVFP4 y MXFP8 permite ejecutarlo en hardware local como un DGX Spark o un Mac con 32 GB de memoria unificada.

La ficha se basa en la informacion disponible del modelo base Inkling 2 Mini, ya que la model card de Vexis-Sigma no aporta detalles adicionales sobre el proceso de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle en capas centrales (looped transformer) |
| Parametros totales | 26.400 millones |
| Parametros activos | 3.400 millones (5.400 millones efectivos por token con 3 pasadas) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint nativo); versiones GGUF cuantizadas via llama.cpp y Unsloth |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 19,6 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea un transformer decoder-only de 24 capas con capas feed-forward de tipo Mixture-of-Experts dispersa. Las 12 capas centrales se ejecutan tres veces compartiendo pesos, lo que produce 48 aplicaciones de capa por token a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atencion es un hibrido de capas locales y globales. El modelo es nativamente multimodal: las imagenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder. Cada pasada adicional por las capas en bucle anade aproximadamente 1.000 millones de parametros activos efectivos.

Los datos de entrenamiento incluyen texto, imagenes y video, procedentes de fuentes publicas, terceros, generacion interna y datos sinteticos o aumentados. El procesamiento incluye limpieza, deduplicacion y filtrado para eliminar contenido de baja calidad. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla el proceso concreto de ajuste fino aplicado por Luminous-Labs para producir Vexis-Sigma.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones.
- Razonamiento multimodal: procesa imagenes junto con texto en un espacio compartido.
- Generacion de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling para sistemas agente.
- Razonamiento multi-paso y uso en pipelines agenticos.
- Capacidades multilingues generales, con ingles como idioma principal.
- Ventana de contexto de hasta 1 millon de tokens para documentos extensos.
- Compatible con endpoints y despliegue en multiples frameworks de inferencia.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1 millon de tokens, manteniendo el historial completo de la interaccion sin truncar.
- Asistentes de codigo en produccion: soporta tool calling y generacion en multiples lenguajes, lo que permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o sugerencias contextuales.
- Analisis de documentos con imagenes: al ser multimodal nativo, puede procesar facturas, capturas de pantalla o diagramas junto con texto para extraer informacion estructurada.
- Sistemas RAG (retrieval-augmented generation): la ventana de 1M tokens permite inyectar grandes volumenes de contexto recuperado sin necesidad de tecnicas agresivas de compresion.
- Agentes autonomos multi-paso: el soporte de function calling y razonamiento multi-paso lo hace adecuado para orquestar herramientas y ejecutar tareas encadenadas.
- Despliegue en local para prototipado: su tamano de checkpoint (~20 GB) y las versiones GGUF permiten ejecutarlo en un Mac con 32 GB o en un DGX Spark para desarrollo y pruebas sin depender de la nube.
- Clasificacion y descripcion de imagenes: puede generar descripciones textuales de imagenes para catalogacion o accesibilidad.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla de evaluaciones comparativa, pero los datos numericos de la misma no estan disponibles en la informacion proporcionada. Los modelos de comparacion mencionados en la cabecera de la tabla son Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB para el checkpoint nativo en NVFP4/MXFP8; las versiones GGUF cuantizadas pueden reducir este requisito segun el nivel de cuantizacion.
- GPU recomendadas: 1x NVIDIA DGX Spark; GPUs con 32 GB o mas de VRAM en general.
- Apple Silicon: dispositivos con 32 GB o mas de memoria unificada (MacBook, Mac mini, Mac Studio).
- Cabe en GPU de consumo: si, en GPUs con 32 GB o mas de VRAM; las versiones GGUF cuantizadas amplian la compatibilidad a GPUs con menos memoria.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vexis-Sigma (Inkling 2 Mini) | 26,4B totales / 3,4B activos | 1M tokens | Apache 2.0 | Hugging Face, Tinker |
| Gemma 4 31B | 31B | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |

Los modelos de comparacion aparecen en la tabla de evaluaciones de la model card del modelo base, pero no se dispone de sus especificaciones detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos de internet, es probable que herede sesgos presentes en esas fuentes.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta o inventada, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: el ingles es el idioma principal; el soporte multilingue es general pero no se detallan niveles de calidad por idioma. La ventana de 1M tokens puede degradar la precision en posiciones muy lejanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base remite a una politica de uso aceptable de Thinking Machines Lab que debe consultarse.
- Caveats para produccion: el ajuste fino realizado por Luminous-Labs no esta documentado en detalle; se recomienda validar el comportamiento en el dominio objetivo antes de desplegar. La model card de Vexis-Sigma no aporta informacion sobre el proceso de finetune ni sobre diferencias respecto al modelo base.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face (Vexis-Sigma): https://huggingface.co/Luminous-Labs/Vexis-Sigma
- Hugging Face (Inkling 2 Mini base): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Blog Hugging Face: https://hf.co/blog/inkling2mini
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
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
