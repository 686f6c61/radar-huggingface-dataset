# Calcockson/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de proposito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera texto. Se trata de un transformer autoregresivo con arquitectura de Mixture-of-Experts (MoE) y un mecanismo de "looping" en el que las 12 capas centrales se ejecutan tres veces compartiendo pesos, lo que da lugar a 48 aplicaciones de capa por token a partir de 24 capas de pesos. El modelo tiene 26.4B parametros totales y 3.4B activos, aunque el autor senala que cada pasada adicional por las capas en bucle anade aproximadamente 1.0B de parametros activos efectivos, resultando en 5.4B activos efectivos por token con las tres pasadas.

El modelo se distribuye con pesos abiertos bajo licencia Apache 2.0 y un checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite su ejecucion en hardware local como una NVIDIA DGX Spark o equipos Apple Silicon con 32 GB o mas de memoria. Su ventana de contexto alcanza hasta 1M de tokens, y esta disenado para aplicaciones de desarrolladores que incluyen sistemas agenticos, asistentes de codigo, chatbots y sistemas de generacion aumentada por recuperacion (RAG). La ficha corresponde a un fine-tune publicado por el usuario Calcockson sobre el modelo base thinkingmachines/Inkling-2-Mini-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y capas en bucle (looped transformer) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B (5.4B activos efectivos por token con las tres pasadas) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint distribuido); versiones GGUF cuantizadas disponibles via Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de ~20 GB) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas feed-forward de Mixture-of-Experts disperso. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atencion es un hibrido de capas locales y globales. El modelo es nativamente multimodal: las imagenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder.

Los datos de entrenamiento incluyen texto, imagenes y video, procedentes de fuentes publicas de internet y repositorios accesibles publicamente, datos adquiridos de terceros, generados internamente o sinteticamente generados o aumentados. El proceso de curacion incluye limpieza, procesamiento y modificacion de datasets, con pasos de deduplicacion y filtrado para eliminar datos de baja calidad o avanzar en objetivos de seguridad. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones.
- Procesamiento multimodal de imagen y texto: acepta imagenes en cualquier formato basado en pixeles, con un rango optimo de 40px a 4096px por dimension.
- Razonamiento y resolucion de tareas naturales y visuales.
- Soporte de multiples lenguajes de programacion.
- Capacidades multilingues: ingles y soporte multilingue general.
- Disenado para sistemas agenticos y uso de herramientas (tool use).
- Integracion en sistemas de generacion aumentada por recuperacion (RAG).
- Ventana de contexto de hasta 1M tokens, adecuada para documentos extensos y conversaciones largas.

## Casos de uso

- Asistentes de codigo en produccion: el modelo soporta multiples lenguajes de programacion y esta disenado para integrarse en asistentes de codigo; su contexto de 1M tokens permite incluir repositorios completos o archivos extensos en la ventana de inferencia.
- Sistemas agenticos con uso de herramientas: el modelo esta orientado a aplicaciones agenticas y tool-use, por lo que puede orquestar llamadas a funciones y razonamiento multi-paso en flujos automatizados.
- Chatbots multimodales: al aceptar entradas de imagen y texto, puede gestionar conversaciones en las que el usuario adjunta capturas, diagramas o fotografias, manteniendo contexto multi-turno gracias a la ventana de 1M tokens.
- Generacion aumentada por recuperacion (RAG): su contexto extendido permite insertar grandes volumenes de documentos recuperados sin truncar, mejorando la fidelidad de las respuestas en dominios documentales.
- Analisis de documentos visuales: la codificacion mediante vision transformer permite extraer informacion de imagenes de documentos, graficos o interfaces, combinada con razonamiento textual.
- Despliegue en hardware local: con un checkpoint de ~20 GB en NVFP4/MXFP8, puede ejecutarse en una NVIDIA DGX Spark o en Apple Silicon con 32 GB o mas, lo que facilita prototipado y despliegue en entornos sin infraestructura cloud.
- Fine-tuning por desarrolladores: los pesos abiertos bajo Apache 2.0 permiten ajuste fino y post-entrenamiento con herramientas como Miles y SkyRL, asi como integracion en productos de terceros.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los datos numericos de esa tabla no estan disponibles en la informacion proporcionada. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en ~20 GB en precisiones mixtas NVFP4 y MXFP8; se recomiendan 32 GB o mas de VRAM.
- GPU recomendadas: 1x NVIDIA DGX Spark; otras GPU y plataformas son posibles con 32 GB o mas de VRAM.
- Apple Silicon: equipos con 32 GB o mas de memoria (MacBooks, Mac minis y Studios).
- Opciones de despliegue: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card referencia los siguientes modelos comparables, aunque no se dispone de los valores numericos de la tabla de evaluaciones:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales / 3.4B activos (5.4B efectivos) | Hasta 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-27B | No disponible | No disponible | No disponible | No disponible |
| Nemotron 3.5 Super VL | No disponible | No disponible | No disponible | No disponible |

Los datos de parametros, contexto, rendimiento y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible; los datos de entrenamiento provienen de internet publico y fuentes de terceros, lo que puede introducir sesgos no documentados.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; como modelo generativo de texto, existe riesgo inherente de generar contenido incorrecto.
- Limitaciones de contexto o idioma: el modelo esta orientado principalmente al ingles con soporte multilingue general, sin garantias de rendimiento equivalente en todos los idiomas. La ventana de 1M tokens es el maximo declarado, pero el rendimiento efectivo en contextos muy largos no se detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a una politica de uso aceptable (Model Acceptable Use Policy) que puede imponer condiciones adicionales.
- Caveats para produccion: la ficha corresponde a un fine-tune de terceros (Calcockson) sobre el modelo base de Thinking Machines Lab, con 1 descarga y 0 likes en el momento de la consulta; no se documentan en la informacion disponible los datos de entrenamiento ni las evaluaciones especificas de este fine-tune. El recuento de parametros aparece marcado como no verificado por Hugging Face, por lo que no debe inferirse tamano de pesos ni VRAM a partir de el.
- Precisiones NVFP4 y MXFP8: requieren hardware compatible para aprovechar el formato nativo; en otras plataformas sera necesario usar versiones cuantizadas GGUF u otras alternativas.

## Enlaces

- Hugging Face (fine-tune): https://huggingface.co/Calcockson/Inkling-2-Mini
- Hugging Face (modelo base): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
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
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
