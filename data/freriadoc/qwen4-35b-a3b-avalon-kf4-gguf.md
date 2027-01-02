# freriadoc/Qwen4-35B-A3B-Avalon-KF4-GGUF

## Resumen

Qwen4-35B-A3B-Avalon-KF4-GGUF es una cuantizacion GGUF de tipo KF4 (4 bits con una rejilla por grupo de pesos) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario freriadoc el 1 de enero de 2027. Se trata de una cuantizacion experimental orientada exclusivamente a motores de inferencia concretos: los pesos solo pueden cargarse en Avalon 2.0.0 (aun no publicado en el momento de crear el repo) sobre tarjetas NVIDIA con tensor cores de generacion RTX 30 o superior, ya que los expertos enrutados estan dispuestos en mosaicos especificos para esos kernels.

El objetivo de esta variante es maximizar velocidad cuando todos los expertos caben en la VRAM de una GPU de 24 GB, en detrimento de cierta calidad frente a BF16. Segun la model card, KF4 ocupa unos 19,7 GB para los pesos principales (mas 15,4 GB de la tabla PLE) frente a los 23,7 GB de la alternativa IQ4_K del mismo autor, con un incremento medible de divergencia KL (+0,041) y una perdida de 1,81 puntos de coincidencia top-1 respecto a IQ4_K.

Es relevante porque propone un formato de cuantizacion (KF4, introducido por QEngine) y un motor (Avalon) que habilitan modelos MoE de decenas de miles de millones de parametros en GPUs de consumo con decodificacion especulativa y contextos de cientos de miles de tokens, aunque hoy solo es utilizable en entornos de pruebas con NVIDIA y con el software adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen4-35B-A3B; cuantizacion KF4 en expertos enrutados y tabla PLE en Q5_1 |
| Parametros totales | 55.518.065.792 (metadatos del Hub); etiquetado como 35B-A3B por el modelo base |
| Parametros activos | no disponible (nombre del modelo base indica ~3B activos) |
| Longitud de contexto | hasta 262.144 tokens configurados en el ejemplo de uso; la model card muestra pruebas hasta ~588k de prompt |
| Tipos de cuantizacion | KF4 (4 bits, GPTQ) en expertos enrutados; tabla PLE en Unsloth Q5_1; otros tensores segun la receta del paquete IQ4_K |
| Idiomas soportados | no disponibles (la model card menciona pruebas en ingles, frances y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en 3 partes (10,4 GB + 9,3 GB + 15,4 GB), mas `moe-cache-ranking.bin` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un modelo MoE de Qwen con 55,5 mil millones de parametros totales en el repositorio cuantizado. Esta publicacion no es un entrenamiento nuevo: es una cuantizacion post-entrenamiento a 4 bits de los expertos enrutados mediante GPTQ sobre los pesos BF16 (con la conversion BF16 de Unsloth), usando una calibracion propia de 163.840 tokens tomada del conjunto publico de calibracion del convertidor de QEngine. La parte densa del modelo coincide con la de los ficheros IQ4_K.

La innovacion tecnica principal es el formato KF4, introducido por QEngine (MIT, Krzysztof Jagus), que agrupa los pesos en rejillas por grupo y los dispone en mosaicos optimizados para los kernels CUDA de tensor cores desde la generacion RTX 30. La model card indica ademas la disponibilidad de una cabeza MTP para decodificacion especulativa y un borrador DFlash2 (hasta 7 tokens) con el que se midieron las velocidades reportadas. No hay informacion sobre el dataset de preentrenamiento del modelo base, ni de fases de RLHF o DPO, en la informacion proporcionada.

## Capacidades

- Generacion de texto y prosa en varios idiomas (se citan pruebas en ingles y frances).
- Generacion, resumen y reescritura de codigo, incluidas tareas sobre repositorios largos (pruebas con prompts de 32k y 98k tokens).
- Modo conversacional (tag `conversational` en el repo).
- Soporte de tool calling/función a traves del formato de chat jinja (`--jinja` en el ejemplo de uso) y del modelo base Qwen, aunque no se detalla en la model card.
- Decodificacion especulativa con cabeza MTP (ejemplo de uso) y con borrador DFlash2 (mediciones de velocidad).
- Contexto largo: la configuracion de ejemplo usa 262.144 tokens, y las pruebas de la card llegan a prompts de ~588k tokens.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Autocompletado y generacion de codigo en local sobre GPU NVIDIA de 24 GB: la model card reporta 452 tokens/s en prompts nuevos de codigo, lo que permite uso interactivo de un modelo MoE de este tamano en una RTX 3090.
- Resumen y reescritura de ficheros de codigo extensos: las pruebas con prompts de 32k y 98k tokens muestran 329 y 325 tokens/s, adecuado para tareas de analisis sobre repositorios completos.
- Generacion de prosa y correos en entornos de sobremesa: 296 tokens/s en ingles y 286 en frances con prompts cortos, suficiente para escribir y traducir documentos largos con baja latencia percibida.
- Procesado de documentos muy extensos (novelas, informes, actas): hasta ~588k tokens de prompt con 283 tokens/s, util para preguntas sobre material de cientos de miles de tokens.
- Experimentacion con decodificacion especulativa y motores alternativos (Avalon, QEngine): el paquete sirve como banco de pruebas para MTP y DFlash2 en GPUs de gama consumer.
- Despliegue de un chatbot conversacional local con contexto largo: el modelo es compatible con `llama-server` de llama.cpp con `--jinja` y `--parallel 1`, permitiendo servir conversaciones multi-turno en una sola GPU.
- Evaluacion comparativa de formatos de cuantizacion: permite medir KL y coincidencia top-1 frente a IQ4_K y BF16 en las mismas condiciones de hardware.

## Benchmarks y rendimiento

No hay tablas de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica dos tablas propias: calidad frente a BF16 y velocidad.

Calidad (40 textos x 1.000 tokens, RTX 3090, misma referencia y codigo):

| Cuantizacion | Ficheros (pesos + PLE) | KL media | Coincidencia top-1 |
|---|---|---|---|
| IQ4_K GPTQ | 23,7 + 15,4 GB | 0,1085 | 90,98 % |
| Este modelo (KF4 GPTQ) | 19,7 + 15,4 GB | 0,1496 | 89,17 % |

Diferencia KF4 - IQ4_K: KL +0,041 (IC 95 %: +0,031 a +0,052), top-1 -1,81 puntos (-2,21 a -1,44).

Velocidad (RTX 3090 24 GB, Avalon 1-1-2027, borrador DFlash2 hasta 7 tokens, greedy):

| Prompt | KF4 | IQ4_K | Primer token KF4 |
|---|---|---|---|
| Codigo nuevo | 452 t/s | 401 t/s | 0,03 s |
| Prosa inglesa | 296 t/s | 283 t/s | 0,03 s |
| Prosa francesa | 286 t/s | 275 t/s | 0,03 s |
| Codigo tras 8k | 351 t/s | 330 t/s | 0,6 s |
| Prosa tras 11k | 323 t/s | 323 t/s | 0,9 s |
| Codigo tras 32k | 329 t/s | 323 t/s | 2,8 s |
| Prosa tras 35k | 321 t/s | 289 t/s | 3,0 s |
| Codigo tras 98k | 325 t/s | 305 t/s | 8,9 s |
| Prosa tras 110k | 293 t/s | 271 t/s | 10,0 s |
| Prosa tras 240k | 323 t/s | 267 t/s | 22,8 s |
| Prosa tras 588k | 283 t/s | 222 t/s | 63,0 s |

La card subraya que las velocidades se midieron con DFlash2, no con la cabeza MTP que se incluye en la configuracion de ejemplo. No hay medidas de calidad en tareas concretas ni en contexto largo.

## Requisitos de hardware

- VRAM estimada en inferencia: los pesos KF4 ocupan ~19,7 GB y la tabla PLE ~15,4 GB; la model card indica que esta variante esta pensada para GPU NVIDIA de 24 GB donde caben todos los expertos en cache.
- GPU recomendadas: cualquier NVIDIA con tensor cores desde generacion RTX 30 (se usaron RTX 3090 de 24 GB); no es cargable en AMD ni en GPUs sin esos tensor cores.
- En GPU de consumo: si cabe en RTX 3090 (24 GB) segun las mediciones; en RTX 4090 (24 GB) no hay datos publicados pero el perfil de VRAM es equivalente.
- Motores de despliegue: exclusivamente Avalon 2.0.0 o superior (no publicado en el momento de crear el repo); la configuracion de ejemplo usa `llama-server` de llama.cpp con `--jinja`, `-fa on`, KV cache cuantizada (`-ctk q8_0 -ctv q4_0`) y MTP (`--spec-type draft-mtp`).
- Latencia y throughput: 0,03 s al primer token con prompt corto; 63 s al primer token con un prompt de 588k; entre 283 y 452 tokens/s con decodificacion especulativa DFlash2. Con MTP no se han publicado cifras.
- Datos adicionales: `moe-cache-ranking.bin` permite precargar en GPU los expertos por frecuencia de uso.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Avalon-KF4-GGUF (este) | MoE cuantizado KF4 | 19,7 GB + 15,4 GB PLE | configurable hasta 262.144 en ejemplo; pruebas hasta ~588k | Apache 2.0 | solo Avalon 2.0.0+ en NVIDIA RTX 30+ |
| Qwen4-35B-A3B-Avalon-GGUF (IQ4_K) | MoE cuantizado IQ4_K | 23,7 GB + 15,4 GB PLE | no detallado | Apache 2.0 | Avalon; tambien usable en AMD segun la card |
| Unsloth UD-Q4_K_XL | MoE cuantizado | no detallado | no detallado | no detallado | formato GGUF convencional; la card indica que KF4 esta mas lejos de BF16 que UD-Q4_K_XL |
| Qwen/Qwen4-35B-A3B (base) | MoE BF16 | 55,5 B parametros (metadatos del cuantizado) | no detallado en la informacion disponible | Apache 2.0 | Hugging Face |

El modelo IQ4_K del mismo autor se distingue del presente por mayor calidad (KL 0,1085 frente a 0,1496) y menor velocidad (por ejemplo, 222 frente a 283 tokens/s tras 588k tokens). La model card recomienda KF4 cuando se busque velocidad en NVIDIA de 24 GB e IQ4_K cuando se priorice calidad o se use AMD.

## Limitaciones y advertencias

- Requiere Avalon 2.0.0, que no estaba publicado en el momento de crear la ficha; versiones anteriores no pueden cargar los ficheros.
- Solo funciona en NVIDIA con tensor cores desde la generacion RTX 30; no es compatible con AMD ni con GPUs sin esos tensor cores, y no hay mediciones fuera de NVIDIA.
- La cuantizacion KF4 es mas agresiva que IQ4_K y que UD-Q4_K_XL: la card reconoce un aumento de KL de +0,041 y una perdida de 1,81 puntos de top-1 frente a IQ4_K.
- No se han publicado pruebas de calidad en tareas concretas ni en contexto largo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base MoE de 55B cuantizado a 4 bits puede arrastrar o ampliar errores de generacion, pero no hay datos para cuantificarlo.
- Sesgos: no disponibles.
- Idiomas: no se especifican oficialmente; solo se citan pruebas en ingles y frances, y no hay garantia de calidad en castellano.
- Licencia Apache 2.0, igual que el modelo base, por lo que no hay restricciones adicionales para uso comercial; aun asi, depende del cumplimiento del modelo base Qwen y de las condiciones del motor Avalon, cuyo codigo no se ha detallado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y el autor advierte de que los ficheros estan construidos para el nucleo de Avalon del 1 de enero de 2027, por lo que pueden romper con cambios futuros.
- La decodificacion especulativa con MTP se incluye en la configuracion de ejemplo, pero las velocidades publicadas se midieron con DFlash2 (conversion de RadixArk); no hay cifras con MTP.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-KF4-GGUF
- Repositorio IQ4_K del mismo autor: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF
- Cabeza MTP: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF/tree/main/MTP
- Motor Avalon: https://github.com/freriadoc/Avalon
- QEngine (formato KF4): https://github.com/bpx03/QEngine
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion BF16 y tabla PLE de Unsloth: https://huggingface.co/unsloth
- Paper de GPTQ: Frantar et al., 2022 (sin enlace en la informacion disponible)
