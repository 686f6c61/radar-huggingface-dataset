# Diffuspace/Clover-35B-A3B-Preview-Basalt

## Resumen

Clover-35B-A3B-Preview-Basalt es un checkpoint cuantizado en NVFP4 de Clover-35B-A3B-Preview, un modelo de lenguaje de solo texto desarrollado por Diffuspace con arquitectura mixta: mezcla de expertos (MoE) combinada con bloques de difusion para todo el modelo. El modelo original tiene 35B parametros totales con aproximadamente 3B activos por token y una ventana de contexto de 128K tokens. Este fichero concreto empaqueta la version en 4 bits para Basalt, un motor de inferencia para GPUs NVIDIA Blackwell, e incluye los pesos de difusion por bloques que permiten al modelo autoborradorar (self-speculative-decoding): propone siete tokens a la vez y los verifica con su ruta de decodificacion normal, sin necesitar un modelo borrador externo.

Es relevante ahora porque demuestra que la decodificacion especulativa puede implementarse sin un modelo auxiliar, reduciendo la complejidad operativa en produccion. En pruebas con 28 prompts mixtos en una DGX Spark (GB10), el modo con borrador propio alcanza 114,1 tokens por segundo frente a 62,8 sin el, mas del doble de velocidad y sin cambiar los tokens generados. El modelo deriva de Qwen3.6-35B-A3B y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts con difusion por bloques (bloc diffusion) |
| Parametros totales | 35B (modelo base Clover-35B-A3B-Preview) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantizacion | NVFP4 en expertos, 8 bits en capas densas, cabecera de salida FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo proprio del motor Basalt; el modelo base dispone de BF16 y GGUF) |

## Arquitectura y entrenamiento

El modelo base Clover-35B-A3B-Preview emplea una arquitectura de mezcla de expertos con aproximadamente 3B parametros activos de 35B totales, sobre la que Diffuspace ha incorporado difusion por bloques para habilitar la autoborradoracion. En este checkpoint, los expertos estan cuantizados en NVFP4, las capas densas en 8 bits y la cabecera de salida en FP8, de modo que el archivo completo ocupa 19,77 GiB (21,23 GB). Los pesos de difusion incluidos permiten que el modelo proponga siete tokens por paso y los verifique con su trayectoria de decodificacion convencional.

La cuantizacion medida frente al modelo BF16 original sobre 417 conversaciones de la suite de calidad de Basalt (158.913 tokens) arroja una divergencia KL de 0,0253 ± 0,0010 con KV en fp16 y 0,0254 ± 0,0010 con KV en int8, con 95,52% de coincidencia en el token top-1 y ratio de perplejidad de 1,020 en ambos casos. La practica totalidad de la diferencia procede de los expertos de 4 bits. El modelo original deriva de Qwen3.6-35B-A3B; la model card no detalla los datos de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO. El informe tecnico esta referenciado en arXiv 2611.24636.

## Capacidades

- Generacion de texto en un modelo de solo texto.
- Razonamiento y generacion asistida mediante borrador propio (decodificacion especulativa sin modelo auxiliar).
- Decodificacion por bloques con propuestas de siete tokens por paso verificadas por el propio modelo.
- Ventana de contexto de 128K tokens (configurable en Basalt hasta 131.072).
- Penalizaciones de presencia (0,9) y repeticion (1,05) recomendadas para evitar repeticiones en respuestas largas, aunque no vienen preconfiguradas en el archivo.
- Servidor con API compatible con OpenAI a traves de Basalt.
- Soporte de tool calling / function calling, agentes y capacidades multilingues: no disponible en la informacion facilitada.

## Casos de uso

- Inferencia de baja latencia en produccion con GPU Blackwell: ejecutando el archivo con Basalt y la autoborradoracion activada se obtienen 175,3 tok/s en salida estructurada y 114,1 tok/s en prompts mixtos, frente a 61,9 y 62,8 sin borrador, lo que acelera respuestas cortas y salida JSON.
- Generacion de salida estructurada: los mayores incrementos de velocidad (61,9 a 175,3 tok/s) corresponden a tareas de salida estructurada, utiles para extraccion de campos, clasificacion de entidades y validacion de esquemas.
- Asistentes conversacionales multi-turno: la ventana de 128K permite mantener historial largo; en pruebas, conversacion pasa de 63,0 a 76,8 tok/s con borrador.
- Procesamiento de documentos largos: con 128K de contexto el modelo puede atender contratos, informes o bases de codigo que no caben en ventanas de 32K o 64K.
- Servicios OpenAI-compatibles autogestionados: Basalt expone `/v1/chat/completions`, por lo que el modelo se puede conectar a clientes habituales sin adaptadores propios y en un unico nodo de DGX Spark.
- Evaluacion comparativa de cuantizacion: gracias a las metricas publicadas (KL 0,0253, 95,52% de coincidencia top-1, ratio de perplejidad 1,02) este archivo sirve como referencia controlada para medir el impacto de NVFP4 en modelos MoE.
- Prototipos en investigacion sobre decodificacion especulativa: la bifurcacion de Basalt con el borrador integrado permite experimentar con la verificacion de bloques y la variacion de penalizaciones sin entrenar un modelo borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo proporciona las siguientes metricas de velocidad en una DGX Spark (GB10) con KV int8 y de fidelidad de cuantizacion.

| Prueba | Sin borrador (tok/s) | Con borrador (tok/s) |
|---|---:|---:|
| Salida estructurada | 61,9 | 175,3 |
| Conversacion | 63,0 | 76,8 |
| Prosa | 63,0 | 73,6 |
| 28 prompts mixtos, greedy | 62,8 | 114,1 |
| 28 prompts mixtos con penalizaciones | 60,7 | 93,4 |

| KV cache | Divergencia KL | Mismo token top-1 | Ratio de perplejidad |
|---|---:|---:|---:|
| fp16 | 0,0253 ± 0,0010 | 95,52% | 1,020 |
| int8 | 0,0254 ± 0,0010 | 95,51% | 1,021 |

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria; se exige CUDA 13, GCC 13 o superior, CMake 3.24 o superior y Ninja para compilar Basalt.
- El archivo de pesos ocupa 19,77 GiB (21,23 GB), por lo que se necesita VRAM adicional para el contexto y los buffers de trabajo.
- Las mediciones publicadas se han realizado unicamente en una DGX Spark (GB10) con `--kv int8`; no hay datos de rendimiento para GPUs Blackwell discretas.
- La configuracion de ejemplo sugiere `max-context` de 32768 y permite subirlo hasta 131072 si la memoria lo permite.
- Opciones de despliegue: motor Basalt, concretamente la bifurcacion con borrador propio en el commit `5113f1fb6` (autoborradoracion disponible), Basalt 0.11.0 o main en `345aee0ee` (funciona sin borrador). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para este formato `.basalt`.
- La ganancia del borrador se reduce a medida que aumentan las peticiones concurrentes y se desactiva por encima de 8 peticiones simultaneas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview-Basalt | 35B (3B activos) | 128K | NVFP4 (expertos) | Apache-2.0 | Solo Basalt en GPU Blackwell; autoborradoracion en bifurcacion |
| Clover-35B-A3B-Preview | 35B (3B activos) | 128K | BF16 | Apache-2.0 | Modelo original, mayor huella de memoria |
| Clover-35B-A3B-Preview-GGUF | 35B (3B activos) | 128K | GGUF | Apache-2.0 | Orientado a motores de cuantizacion portable; sin datos de rendimiento disponibles |
| Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva Clover |

## Limitaciones y advertencias

- Es un modelo de solo texto; no dispone de capacidades de vision, audio ni multimodalidad.
- Los datos de idiomas soportados no estan disponibles.
- No hay benchmarks estandar publicados; las cifras de calidad existentes miden la fidelidad de la cuantizacion respecto al BF16, no el rendimiento frente a otros modelos.
- El despliegue requiere NVIDIA Blackwell, CUDA 13, GCC 13+, CMake 3.24+ y Ninja, lo que excluye hardware mas antiguo o despliegue en CPU.
- Las ganancias de velocidad solo se han medido en una DGX Spark (GB10); en GPUs Blackwell discretas los numeros seran distintos.
- La autoborradoracion solo funciona en una bifurcacion concreta de Basalt (`5113f1fb6`); la propuesta de integrarla (PR #4206) fue cerrada el 28 de diciembre de 2026 y las versiones de Basalt posteriores a 0.11.0 dejan esta familia fuera por defecto.
- Las penalizaciones recomendadas (presence 0,9 y repetition 1,05) no se configuran en el archivo y deben enviarse en cada peticion; Basalt las aplica contando tambien los ultimos tokens del prompt, por lo que las respuestas pueden diferir de las del modelo original.
- Los controles de longitud y razonamiento del modelo original (`dllm_length_penalty`, `dllm_think_end_bias`) no estan disponibles en Basalt.
- Riesgo de repeticion en respuestas largas si no se aplican las penalizaciones recomendadas.
- La licencia Apache-2.0 permite uso comercial; se conserva tambien la licencia y derechos de autor upstream de Qwen en el archivo LICENSE.
- Basalt es un proyecto separado con su propia licencia, distinta de la del modelo.
- La mayoria de la perdida de fidelidad de la cuantizacion atribuye a los expertos de 4 bits, segun la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview-Basalt
- Modelo BF16 original: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Version GGUF: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview-GGUF
- Articulo tecnico: https://arxiv.org/abs/2611.24636
- Blog de lanzamiento: https://diffuspace.ai/blog/clover-35b/
- Sitio del desarrollador: https://diffuspace.ai/
- Motor Basalt: https://github.com/jesdga95/basalt
- Bifurcacion de Basalt con borrador de Clover: https://github.com/BoomMccloud/basalt/tree/clover-self-draft
- Commit de la bifurcacion con autoborradoracion: https://github.com/BoomMccloud/basalt/tree/5113f1fb6312240b5a3420e653beae0b1847f8b1
- Commit de main probado: https://github.com/jesdga95/basalt/commit/345aee0ee
- PR #4206 (cerrada): https://github.com/jesdga95/basalt/pull/4206
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
