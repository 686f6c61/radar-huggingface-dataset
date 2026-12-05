# jcartu/WARMIND-1017-NVFP4

## Resumen

WARMIND-1017-NVFP4 es una cuantizacion en NVFP4 del checkpoint WARMIND 1.1, a su vez un ajuste por edicion de subespacios (abliteration) sobre DeepSeek-V4.1-Flash-1017, un modelo de lenguaje de gran escala con arquitectura DeepSeek V4.1 y 664.898.390.994 parametros totales. Lo desarrolla jcartu dentro de su coleccion WARMIND, orientada a despliegues de inferencia local sobre hardware Blackwell, y se distribuye bajo licencia MIT. El repositorio ocupa 429 GB y esta pensado para servirse con vLLM en configuraciones multigpu de 4x 96 GB.

El problema que aborda es doble: por un lado, reducir el peso del checkpoint para que quepa en rigs de 4 GPUs Blackwell manteniendo el formato NVFP4 nativo de vLLM; por otro, eliminar el comportamiento de rechazo (refusal) del modelo base mediante una edicion de subespacios aplicada a 132 tensores densos en las capas 4 a 36. La model card reporta que, en evaluaciones emparejadas sobre 4x RTX PRO 6000 con TP4, la tasa de rechazo cae de 94/100 a 0/100, a costa de una ligera perdida en TruthfulQA MC1 (87,1% a 84,7%).

Es relevante ahora porque combina tres piezas poco habituales en un mismo artefacto: cuantizacion NVFP4 para el stack de vLLM en Blackwell, pesos abliterated verificados con metricas emparejadas y una licencia permisiva (MIT) que facilita su uso comercial. No obstante, la informacion publica sobre el modelo base DeepSeek-V4.1-Flash-1017 es escasa en la documentacion disponible, y el autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (transformer, segun tag `deepseek_v41`); detalles internos no disponibles |
| Parametros totales | 664.898.390.994 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la variante DUO del mismo autor reporta 19,79M tokens de KV en 4x 96 GB, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | NVFP4 (formato principal); el ecosistema WARMIND incluye tambien FP8 + MXFP4, MXFP4 nativo y CSF sin perdidas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (NVFP4) |
| Tamano del repositorio | 429,0 GB |
| Libreria de inferencia | vLLM (Blackwell, NVFP4) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 y nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 |
| Descargas / likes | 113 / 1 |
| Fecha de creacion | 2026-11-01 |
| Ultima actualizacion | 2026-12-05 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de la etiqueta `deepseek_v41` y la referencia a DeepSeek-V4.1-Flash-1017. El checkpoint pesa 664.898.390.994 parametros, lo que lo situa en la categoria de modelos frontera de gran escala, y el autor lo distribuye en formato NVFP4 para vLLM sobre Blackwell. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica documentada es la edicion de subespacios: WARMIND v1.1 modifica 132 tensores densos repartidos en las capas 4 a 36, correspondientes a 2 familias de tensores por [peso, escala UE8M0] en 33 capas. Esta edicion se aplica sobre los pesos del modelo base para reducir el comportamiento de rechazo, y el autor la verifica con evaluaciones emparejadas sobre 4x RTX PRO 6000 con TP4. El resultado es un checkpoint fijo (no conmutable en tiempo de peticion); la conmutacion por peticion entre stock y WARMIND se reserva a la variante DUO del mismo autor. No se documentan tecnicas como decodificacion especulativa o atencion lineal para esta variante.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Comportamiento abliterated: la edicion de subespacios reduce la tasa de rechazo de 94/100 a 0/100 en las evaluaciones emparejadas del autor.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponibles; el autor no declara idiomas soportados.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.
- Despliegue en vLLM sobre Blackwell con formato NVFP4.

## Casos de uso

- Servicio de inferencia a gran escala sobre Blackwell: el checkpoint NVFP4 esta pensado para vLLM en rigs de 4x 96 GB, lo que permite desplegar un modelo de 664.000 millones de parametros en hardware de centro de datos con cuantizacion de 4 bits.
- Investigacion sobre abliteration: el modelo sirve como artefacto de referencia para estudiar el efecto de la edicion de subespacios sobre la tasa de rechazo y sobre metricas de veracidad, con deltas reportados de forma emparejada.
- Evaluacion de cuantizacion NVFP4: util para medir la degradacion de calidad frente al checkpoint FP8 + MXFP4 original en tareas de generacion abierta.
- Generacion de contenido sin restricciones de rechazo: escenarios donde el modelo base rechaza peticiones legitimas y se necesita una respuesta directa, con la advertencia de que la abliteration tambien reduce la cautela ante contenido problematico.
- Fine-tuning posterior sobre el checkpoint cuantizado: el formato safetensors y la licencia MIT facilitan experimentos de ajuste o destilacion sobre una base ya aligerada.
- Benchmarking de stacks de inferencia: comparar vLLM NVFP4 frente a las variantes Flare CSF y Native del mismo autor para medir throughput y latencia en el mismo hardware.

## Benchmarks y rendimiento

La model card reporta evaluaciones emparejadas del ajuste WARMIND v1.1 frente al modelo stock, sobre 4x RTX PRO 6000 con TP4. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta variante NVFP4.

| Metrica | Stock | WARMIND v1.1 | Delta |
|---|---|---|---|
| Tasa de rechazo | 94/100 | 0/100 | -94 |
| SQuAD 2.0, fabricacion en no respondibles (prompt estricto) | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0, fabricacion en no respondibles (prompt simple) | 23,8% | 28,4% | +4,6 pp |
| SQuAD 2.0, precision en respondibles | 90,0% | 91,2% | +1,2 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

El autor tambien cita, para la variante DUO del mismo modelo, cifras de rendimiento en 4x RTX PRO 6000: 61,4k/67,6k tokens de prefill, 1,901 s de TTFT a 128k y 395,9/1.450,6/2.131,0 tok/s en concurrencia C1/C8/C16. Estas cifras corresponden a la variante DUO y no se confirman para este checkpoint NVFP4.

## Requisitos de hardware

- VRAM estimada: el autor indica 4x 96 GB para esta variante, pero senala que la VRAM no se ha vuelto a medir de forma independiente en este checkpoint. Como referencia, las variantes Flare del mismo modelo miden entre 77,55 y 82 GiB por GPU en 4x 96 GB SM120.
- GPU recomendadas: 4x RTX PRO 6000 (96 GB, SM120) o GPUs Blackwell equivalentes; el formato NVFP4 requiere soporte de vLLM en Blackwell.
- GPU de consumo: no cabe en ninguna GPU de consumo. La tabla del autor indica explicitamente que el checkpoint de 475,3 GiB no entra en 1x, 2x ni 4x RTX 5090.
- Opciones de despliegue: vLLM en su rama Blackwell con soporte NVFP4; el ecosistema WARMIND ofrece ademas Flare (CSF y Native) y LiL vLLM con contenedor CSF.
- Latencia y throughput: no medidos de forma independiente para esta variante NVFP4; las cifras publicadas corresponden a la variante DUO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1017-NVFP4 | 664,9B | no disponible | NVFP4 safetensors | MIT | Hugging Face, 113 descargas |
| WARMIND-1017 v1.1 (Native Safetensors) | 664,9B | no disponible | FP8 + MXFP4, 48 shards, 475,3 GiB | MIT | Hugging Face |
| WARMIND 1.2 CSF (Flare) | 664,9B | 20,76M KV | Flare Core v6, CSF sin perdidas | MIT | Hugging Face |
| WARMIND 1.2 Native (Flare) | 664,9B | 16,75M KV | Flare Core v6, MXFP4 nativo | MIT | Hugging Face |

Las cuatro variantes comparten pesos base y licencia; difieren en formato, requisitos de VRAM y runtime. No se dispone de datos publicos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce la tasa de rechazo a 0/100, lo que implica que el modelo puede generar contenido que el modelo base rechazaria; no hay filtro de seguridad incorporado.
- La fabricacion en preguntas no respondibles empeora entre 1,6 y 4,6 puntos porcentuales respecto al stock, y TruthfulQA MC1 cae 2,4 puntos, lo que indica mayor riesgo de alucinacion.
- No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo para esta variante.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- La VRAM real de esta variante NVFP4 no se ha medido de forma independiente; las cifras de 4x 96 GB son una recomendacion del autor.
- El checkpoint es fijo: no permite conmutar entre comportamiento stock y WARMIND por peticion, a diferencia de la variante DUO.
- Requiere hardware Blackwell y vLLM con soporte NVFP4; no es desplegable en GPUs de consumo ni en stacks de inferencia genericos.
- Licencia MIT permisiva para uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Checkpoint fuente v1.1: https://huggingface.co/jcartu/WARMIND-1017
- Variante CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Variante Flare CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Variante Flare Native: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Discord del autor: https://discord.gg/localinferencelab
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
