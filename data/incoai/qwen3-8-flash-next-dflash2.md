# incoai/Qwen3.8-Flash-Next-DFlash2

## Resumen

`incoai/Qwen3.8-Flash-Next-DFlash2` es un modelo borrador (*draft model*) de decodificacion especulativa desarrollado por Inco AI para acelerar la inferencia de `Qwen/Qwen3.8-Flash-Next`. No es un modelo de lenguaje autonomo: se ejecuta dentro de un servidor de speculative decoding (SGLang) y propone bloques de tokens que el modelo objetivo verifica, manteniendo la salida sin perdidas (greedy identico al objetivo y muestreo con la misma distribucion).

Tecnicamente es un *drafter* de difusion por bloques (block diffusion): predice un bloque completo de tokens en una sola pasada, conserva los mejores candidatos por posicion y un selector ligero traza una ruta coherente entre ellos. El backbone incorpora convoluciones dinamicas de dos tomas (*two-tap*) para evitar la degradacion de la calidad del borrador hacia el final del bloque. Con 603.065.600 parametros y un repositorio de 1,2 GB, el modelo esta disenado para acompanar al checkpoint FP8 `Qwen3.8-Flash-Next-FP8` y ofrece entre 1,63x y 1,82x de speedup frente a decodificacion autorregresiva a concurrencia 1, y hasta 1,73x a concurrencia 32.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en la palanca principal de reduccion de latencia en despliegues de modelos grandes con atencion dispersa (QSA) y capas hibridas Gated DeltaNet, y este borrador es una alternativa publicada y verificada frente al MTP integrado de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion drafter sobre transformer con convoluciones dinamicas two-tap (modelo borrador de decodificacion especulativa para Qwen3.8-Flash-Next) |
| Parametros totales | 603.065.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitado por el modelo objetivo, `Qwen/Qwen3.8-Flash-Next`) |
| Tipos de cuantizacion | no disponible; en la guia de SGLang se recomienda cargarlo sin cuantizar (`--speculative-draft-model-quantization unquant`) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (el modelo objetivo Qwen3.8-Flash-Next usa Qwen Community License 1.0 con condiciones para uso comercial) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un borrador de difusion por bloques para decodificacion especulativa. En lugar de predecir token a token de forma autoregresiva, propone un bloque completo en una unica pasada, manteniendo los principales candidatos en cada posicion; a continuacion, un selector ligero (*candidate path selector*) elige uno de esos caminos coherentes para que el modelo objetivo lo verifique. Para combatir la perdida de calidad al final del bloque, el backbone usa convoluciones dinamicas de dos tomas. El tamanio de bloque usado en la evaluacion es 4 (3 tokens borrador por paso de verificacion), limitado por la implementacion actual de QSA en el objetivo.

La evaluacion publicada se realizo con el checkpoint `Qwen/Qwen3.8-Flash-Next-FP8` sobre una NVIDIA GB300 (TP1), con SGLang en el commit `3c56008` mas un parche (`patches/qwen38-dflash2-capture.patch`) que captura el hidden state con el que fue entrenado el borrador. La atencion del objetivo es Qwen Sparse Attention (QSA) en las capas dispersas y Gated DeltaNet con FlashInfer (prefill/decode) y verificacion en Triton; la atencion del borrador es `trtllm_mha`. El muestreo usa temperatura 1.0, top-p 0.95, top-k 20, `xhigh` de esfuerzo de razonamiento y un maximo de 4096 tokens nuevos. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa sin perdidas: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo conserva su distribucion.
- Prediccion paralela de bloques: propone 3 tokens borrador por paso de verificacion con tamanio de bloque 4.
- Seleccion de ruta coherente entre candidatos por posicion mediante un selector ligero.
- Mantenimiento de calidad a lo largo del bloque mediante convoluciones dinamicas two-tap.
- Integracion con SGLang 1.0.1 mediante el algoritmo `DFLASH` y un parche que proporciona el hidden state de entrenamiento.
- Compatibilidad de despliegue con modelos objetivo de la familia Qwen3.8-Flash-Next en formato FP8.
- No ofrece generacion de texto, vision, tool calling ni razonamiento de forma autonoma: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Servido de alta concurrencia con SGLang: para entornos con 8 a 32 peticiones simultaneas, el borrador eleva el throughput del objetivo una media de 1,42x a 1,53x (hasta 1,73x en GSM8K a concurrencia 32), lo que reduce coste por token en backends de inferencia.
- Reduccion de latencia interactiva en concurrency 1: en tareas de razonamiento matematico (MATH-500) el speedup llego a 1,82x sobre autorregresiva, adecuado para asistentes conversacionales sensibles a la latencia percibida.
- Generacion de codigo en pipelines de evaluacion continua: en HumanEval y MBPP el borrador alcanza 1,72x y 1,80x a concurrencia 1, util para barridos de regeneracion masiva con muestreo recomendado.
- Servicio de chat multi-turno con esfuerzo de razonamiento `xhigh`: en MT-Bench mantuvo 1,63x a concurrencia 1 y 1,43x a concurrencia 32, apropiado para chatbots con contexto largo y peticiones intercaladas.
- Benchmarking comparativo de metodos de especulacion: al medirse contra el MTP nativo de Flash-Next con el mismo numero de tokens borrador (3), sirve para validar experimentos de drafter en entornos de investigacion.
- Despliegue hibrido en GPUs Blackwell (GB300): es una pieza concreta para reducir el coste de atencion dispersa QSA sin renunciar a la fidelidad de la salida.
- Inferencia en produccion con modelos cuantizados del objetivo: el borrador se carga en precision completa y el objetivo en FP8, manteniendo la fidelidad y ganando velocidad.

## Benchmarks y rendimiento

Evaluacion publicada sobre `Qwen3.8-Flash-Next-FP8` en una GB300 con SGLang (3 tokens borrador por paso de verificacion). Se compara decodificacion autorregresiva, MTP nativo y DFlash 2.

**Longitud de aceptacion (concurrency 1, mayor es mejor):**

| Tarea | MTP | DFlash 2 |
|---|---:|---:|
| GSM8K | 3,08 | 3,26 |
| MATH-500 | 2,93 | 3,17 |
| HumanEval | 2,52 | 2,94 |
| MBPP | 2,65 | 3,06 |
| MT-Bench | 2,50 | 2,83 |

**Throughput (tok/s y speedup frente a autorregresiva), concurrency 1:**

| Tarea | Autorregresiva | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 205,4 | 326,0 (1,59x) | 368,2 (1,79x) |
| MATH-500 | 210,5 | 325,9 (1,55x) | 383,6 (1,82x) |
| HumanEval | 211,3 | 296,9 (1,40x) | 363,8 (1,72x) |
| MBPP | 210,5 | 304,7 (1,45x) | 378,3 (1,80x) |
| MT-Bench | 211,2 | 285,1 (1,35x) | 343,8 (1,63x) |

**Throughput, concurrency 8:**

| Tarea | Autorregresiva | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 924,8 | 1.122,5 (1,21x) | 1.312,6 (1,42x) |
| MATH-500 | 998,1 | 1.248,4 (1,25x) | 1.473,1 (1,48x) |
| HumanEval | 999,5 | 1.138,2 (1,14x) | 1.397,5 (1,40x) |
| MBPP | 987,7 | 1.156,9 (1,17x) | 1.420,0 (1,44x) |
| MT-Bench | 966,7 | 1.075,6 (1,11x) | 1.261,8 (1,31x) |

**Throughput, concurrency 32:**

| Tarea | Autorregresiva | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 1.680,9 | 2.027,5 (1,21x) | 2.907,3 (1,73x) |
| MATH-500 | 2.075,9 | 2.566,6 (1,24x) | 3.173,3 (1,53x) |
| HumanEval | 2.072,2 | 2.321,2 (1,12x) | 3.039,6 (1,47x) |
| MBPP | 2.044,0 | 2.390,8 (1,17x) | 3.131,0 (1,53x) |
| MT-Bench | 1.884,1 | 2.201,8 (1,17x) | 2.695,5 (1,43x) |

## Requisitos de hardware

- Pesos del borrador: 603.065.600 parametros, ~1,2 GB en safetensors sin cuantizar; en bfloat16 caben comodamente en menos de 2 GB de VRAM.
- GPU consultada en la evaluacion oficial: una NVIDIA GB300 (TP1) sirviendo el objetivo FP8; el borrador comparte la memoria restante.
- Cabe en GPUs de consumo (por ejemplo, RTX 4090 o RTX 3090) si el modelo objetivo se ajusta a la VRAM disponible; no es el cuello de botella de memoria.
- Opciones de despliegue: SGLang 1.0.1 con `--speculative-algorithm DFLASH`, `--speculative-draft-model-quantization unquant` y `--speculative-num-draft-tokens 4`. No se menciona soporte para llama.cpp, Ollama ni TGI en la informacion disponible; el campo `inference: false` de la model card indica que no se sirve de forma autonoma.
- Latencia y throughput estimados: medidos sobre GB300 y SGLang, entre 368 tok/s a concurrencia 1 y 3.173 tok/s a concurrencia 32 en MATH-500, con speedups de 1,63x a 1,82x a concurrencia 1 y de 1,31x a 1,73x a concurrency 8 y 32.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Atributos clave | Rendimiento | Licencia |
|---|---|---|---|---|---|
| incoai/Qwen3.8-Flash-Next-DFlash2 | Drafter de spec decoding (block diffusion) | 603 M | Bloques de 4 tokens, selector de ruta, convoluciones two-tap | Speedups 1,63x-1,82x (c=1), 1,31x-1,73x (c=32); mejor longitud de aceptacion que MTP | Apache-2.0 |
| MTP nativo de Qwen3.8-Flash-Next | Drafter primario del objetivo | no disponible | Propone 3 tokens por verificacion | Speedups 1,35x-1,59x (c=1), 1,11x-1,24x (c=32) | Sujeta a Qwen Community License 1.0 |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter de spec decoding | no disponible en la informacion | Borrador para la familia Qwen4-35B-A3B | no disponible | no disponible |
| Autorregresiva (objetivo sin borrador) | Linea base | no disponible | Sin speculation | 205,4-211,3 tok/s a c=1; 1.680,9-2.075,9 a c=32 | Qwen Community License 1.0 |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el servidor de spec decoding (SGLang) y el modelo objetivo no genera texto por si mismo (`inference: false` en la model card).
- Requiere el parche `sglang-1.0.1-stream-mean.patch` para proporcionar el hidden state con el que fue entrenado; sin el, SGLang arranca pero la tasa de aceptacion cae.
- El entorno Python debe instalarse separado: otros borradores como `Qwen4-35B-A3B-DFlash2` necesitan SGLang sin ese parche.
- El tamanio de bloque de speculacion esta limitado a 4 por la implementacion actual de QSA en el objetivo; escalar a bloques mayores puede no ser posible hasta que cambie esa capa.
- El modelo objetivo `Qwen/Qwen3.8-Flash-Next` esta bajo Qwen Community License 1.0, con condiciones para uso comercial: los operadores que ofrezcan servicios de Model as a Service o AI Work Assistant deben obtener una licencia separada de Qwen.
- Los benchmarks publicados se refieren a throughput y longitud de aceptacion, no a calidad; no hay datos sobre calidad en tareas fuera del conjunto de evaluacion ni sobre idiomas distintos del ingles.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento o riesgo de alucinacion del drafter (que hereda las trazas del objetivo en la salida).
- La evaluacion publicada se realizo sobre una unica GPU (GB300), con tamanio de lote 128 muestras y hasta 4096 tokens de salida; el rendimiento en otras plataformas no esta cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint FP8 usado en la evaluacion: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Blog del lanzamiento: https://inco.ai/blog/dflash2/
- Repositorio GitHub del proyecto: https://github.com/z-lab/dflash
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Commit de SGLang usado en la evaluacion: https://github.com/sgl-project/sglang/tree/3c560089e1818a5217a73f2168273485a5350341
- Patch de captura: `patches/qwen38-dflash2-capture.patch` (en el repositorio del modelo)
- Borrador relacionado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Licencia del modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
