# nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF es un repositorio de cuantizaciones GGUF en formato FITQ2 del modelo borrador (draft) DFlash-2 del asistente Muse-Glimmer-1.5-30B, publicado por el usuario nbKPS. Se trata, por tanto, de un componente auxiliar de decodificacion especulativa y no de un modelo de proposito general: los pesos derivan directamente del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant` de Meta, sin fine-tuning ni ablacion, y se emplean junto al modelo objetivo `Muse-Glimmer-1.5-30B`.

El repositorio contiene dos archivos GGUF de 991 MiB y 836 MiB que, segun la model card, reducen la huella de VRAM del borrador a entre 1,00 y 1,15 GiB en 48 slots concurrentes, frente a los 3,86 GiB de la combinacion oficial MXFP4 mas KV FP16, y ofrecen incrementos medidos de hasta el 19,6 % en tok/s frente a MXFP4. Es relevante ahora para despliegues de alta concurrencia en GPU de 12 GB o superiores, donde liberar casi 3 GiB de memoria permite ampliar el cache KV del modelo principal.

La informacion disponible es parcial: no se detallan la arquitectura completa del modelo objetivo, el numero de tokens de entrenamiento ni el contexto maximo del modelo base. Los datos de arquitectura que si aparecen en la model card son limitados (5 capas en el asistente, matrices de atencion K/V, fusion de taps y convoluciones causales dinamicas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de cuantizacion GGUF del borrador DFlash-2 sobre el asistente Muse-Glimmer-1.5-30B (5 capas, atencion K/V, fusion de taps, convoluciones causales dinamicas); arquitectura completa del modelo base no disponible |
| Parametros totales | 876.723.616 segun metadatos del Hub para los pesos del repositorio; el modelo base se denomina 30B, pero el conteo exacto de parametros del base no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; la ventana del borrador se configura a 512 tokens en las pruebas (sliding-window draft KV) |
| Tipos de cuantizacion | FITQ2: 3,12 bpw (3,5 bits en atencion, fusion y convoluciones; 3 bits en K/V y MLP) y 2,63 bpw (3 bits en atencion, fusion y convoluciones; 2,5 bits en MLP); KV del borrador en 4 bits (tq4) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, con USAGE_POLICY.md de Meta incluida |
| Formato de pesos | GGUF (variante FITQ2 propia, no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

Los archivos son cuantizaciones directas en Rust puro, mediante la herramienta `kith-incubator` y sin PyTorch, de los pesos originales de `meta-models/Muse-Glimmer-1.5-30B-assistant`. El asistente es un modelo de 5 capas que incorpora fusion de taps, atencion con matrices K/V, proyecciones de query/output y convoluciones causales dinamicas. No hubo fine-tuning ni ablacion: la identidad, el comportamiento de seguridad y la plantilla de chat provienen estrictamente del modelo objetivo.

El mecanismo es un borrador de decodificacion especulativa DFlash-2: el modelo asistente propone tokens candidatos que el modelo objetivo no modificado verifica de forma exacta en modo greedy (temperatura 0) o mediante muestreo de rechazo Coupled Gumbel-Max cuando la temperatura es mayor que 0. En tiempo de carga, el motor Annul lee solo los 4,58 MiB de parametros 1D de normalizacion y convoluciones base del directorio del asistente, omitiendo por completo su bloque de pesos MXFP4 de 1,52 GiB. La cuantizacion FITQ2 aplica 3,5 bits a atencion, fusion y convoluciones y 3 o 2,5 bits a MLP y K/V segun la variante. No se dispone de datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto como borrador especulativo de baja latencia al servicio del modelo objetivo Muse-Glimmer-1.5-30B.
- Verificacion exacta de tokens candidatos en decodificacion greedy y muestreo con rechazo Coupled Gumbel-Max.
- Aceptacion de hasta 3,03 tokens por paso con la variante de 3,12 bpw.
- Servicio concurrente: disenado para 48 slots simultaneos con una huella de 1,00 a 1,15 GiB.
- Buen desempeno en tareas de codigo y salida de herramientas JSON, segun los benchmarks del autor (edicion de codigo en Rust y Python asincrono, planes de despliegue en JSON).
- Soporte multilingue limitado al ingles.
- No es un modelo autonomo: no genera respuestas finales por si mismo, sino candidatos que valida el modelo objetivo. Capacidades de vision, audio o tool calling nativo no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de alta concurrencia en GPU de 12 GB: combinar el borrador de 2,63 bpw (836 MiB) con el modelo objetivo `Muse-Glimmer-1.5-30B-FITQ2-2.74bpw.gguf` (8,90 GiB) suma aproximadamente 9,72 GiB de pesos, lo que deja espacio para el cache KV en una GPU de 12 GB.
- Generacion de codigo en produccion: el borrador acelera la generacion autoregresiva entre un 10 % y un 20 % mientras el modelo objetivo mantiene la calidad; en las pruebas del autor se midieron 110,60 tok/s en edicion de codigo con la variante de 2,63 bpw.
- Salida estructurada y tool calling JSON: la variante de 3,12 bpw alcanza un pico de 195,64 tok/s en generacion de planes de despliegue JSON, adecuado para agentes que necesitan emitir llamadas a herramientas con baja latencia.
- Razonamiento con multiples usuarios simultaneos: 272,16 tok/s en modo 4 usuarios con la variante de 3,12 bpw, un 12,6 % mas que MXFP4, valido para endpoints de chat compartidos.
- Despliegue embebido o en nodos con memoria limitada: 836 MiB frente a 1,52 GiB del borrador oficial MXFP4 permite servir en hardware con VRAM ajustada (AMD Radeon AI PRO R9700 32 GB en las pruebas del autor, pero tambien GPUs de 12 GB).
- Evaluacion de cadenas de decodificacion especulativa: interesante para investigadores que comparan politicas de aceptacion (Coupled Gumbel-Max, tree verify de 32 nodos) y cuantizacion agresiva de borradores.
- Refactorizacion de codigo asincrono: la suite HTTP de 4 prompts incluye refactorizacion de Python asincrono con una media de 102,11 tok/s en la variante de 2,63 bpw.

## Benchmarks y rendimiento

Resultados publicados por el autor en una AMD Radeon AI PRO R9700 de 32 GB, con el mismo modelo objetivo (`Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf`), KV TurboQuant 4 bits y verificacion de arbol de 32 nodos:

| Configuracion del borrador | Single-stream (t=0.0) | 4 usuarios (t=0.0) | Media HTTP 4 prompts | Pico JSON tool | Huella 48 lanes |
|---|---:|---:|---:|---:|---:|
| MXFP4 oficial DFlash-2 + KV FP16 (ventana 2048) | 61,95 tok/s (2,69 tok/paso) | 241,61 tok/s | 93,11 tok/s | 185,91 tok/s | 3,86 GiB |
| FITQ2 3,12 bpw + KV 4 bits (ventana 512) | 74,12 tok/s (+19,6 %, 3,03 tok/paso) | 272,16 tok/s (+12,6 %) | 97,54 tok/s (+4,8 %) | 195,64 tok/s | 1,15 GiB (-2,71 GiB) |
| FITQ2 2,63 bpw + KV 4 bits (ventana 512) | 68,24 tok/s (+10,2 %, 2,82 tok/paso) | 260,99 tok/s (+8,0 %) | 102,11 tok/s (+9,7 %) | 188,69 tok/s | 1,00 GiB (-2,86 GiB) |

Ademas, la model card cita 110,60 tok/s en edicion de codigo con la variante de 2,63 bpw. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: 991 MiB (3,12 bpw) y 836 MiB (2,63 bpw); en las pruebas con KV del borrador en 4 bits y 48 slots, la huella total es de 1,15 y 1,00 GiB respectivamente.
- VRAM del objetivo: segun la model card, el objetivo `Muse-Glimmer-1.5-30B-FITQ2-2.74bpw.gguf` ocupa 8,90 GiB; la combinacion con el borrador de 2,63 bpw suma unos 9,72 GiB y cabe en una GPU de 12 GB.
- GPU probada por el autor: AMD Radeon AI PRO R9700 de 32 GB; el motor Annul declara soporte para backends AMD Catalyst-AQL, NVIDIA Catalyst-CUDA, Apple Silicon Catalyst-Metal e Intel Arc Catalyst-ZE.
- Caber en GPU de consumo: si, en cuanto al borrador (menos de 1 GiB), pero el modelo objetivo completo de 30B en cuantizacion de ~3 bpw exige al menos 12 GB de VRAM.
- Despliegue: exclusivamente con el motor C++20 `Annul` (`annul_muse_serve`, commit c3d4946 o posterior); las compilaciones estandar de llama.cpp no cargan estos overlays FTQ2. No hay soporte declarado de vLLM, Ollama ni TGI.
- Latencia y throughput: 74,12 tok/s en un flujo y 272,16 tok/s con 4 usuarios para la variante de 3,12 bpw en la plataforma de referencia.

## Comparativa con modelos similares

| Borrador | Tamano | Huella 48 lanes | Single-stream | 4 usuarios | Licencia |
|---|---:|---:|---:|---:|---|
| FITQ2 3,12 bpw (este repo) | 991 MiB | 1,15 GiB | 74,12 tok/s | 272,16 tok/s | Apache 2.0 |
| FITQ2 2,63 bpw (este repo) | 836 MiB | 1,00 GiB | 68,24 tok/s | 260,99 tok/s | Apache 2.0 |
| MXFP4 oficial DFlash-2 + KV FP16 | No disponible (pesos del asistente 1,52 GiB segun la model card) | 3,86 GiB | 61,95 tok/s | 241,61 tok/s | Apache 2.0 |

No se dispone en la informacion proporcionada de comparativas con borradores o modelos de la misma categoria ajenos al ecosistema Muse-Glimmer (por ejemplo, borradores EAGLE o Medusa de otros modelos); dato no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador de decodificacion especulativa junto al modelo objetivo `meta-models/Muse-Glimmer-1.5-30B` y los archivos `nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF`.
- Dependencia estricta de un motor no estandar (`Annul`, commit c3d4946 o posterior); no carga en llama.cpp estandar ni, presumiblemente, en otros runtimes GGUF. El formato FITQ2 es propietario del autor.
- Solo soporta ingles; no hay datos de rendimiento multilingue.
- La cuantizacion agresiva de 2,5 a 3 bits en el borrador reduce la tasa de aceptacion (2,82 frente a 3,03 tok/paso), lo que puede degradar el rendimiento efectivo con el modelo objetivo si la tarea exige muchos tokens.
- La ventana del borrador en las pruebas se limita a 512 tokens (sliding window), frente a 2048 de la configuracion MXFP4 oficial; contextos muy largos podrian requerir reajuste.
- Licencia Apache 2.0, pero acompanada de la USAGE_POLICY.md de Meta, que puede imponer restricciones de uso aceptable adicionales a las de Apache; no se detalla su contenido en la informacion disponible.
- Riesgo de alucinacion del modelo base: no evaluado en la model card; el borrador no anade filtraje semantico, la verificacion es exacta respecto al modelo objetivo.
- Los benchmarks son del propio autor en una unica plataforma (Radeon AI PRO R9700) y no se han replicado de forma independiente.
- El repositorio tiene escasa traccion (48 descargas, 0 likes) y fue creado el 25 de diciembre de 2026; su mantenimiento futuro no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF
- Modelo objetivo cuantizado: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Modelo base (objetivo): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base (asistente): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor de inferencia Annul: https://github.com/Kith-Precision-Services/annul
- Herramienta de cuantizacion kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
