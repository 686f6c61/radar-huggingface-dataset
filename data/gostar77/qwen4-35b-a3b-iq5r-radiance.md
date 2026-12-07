# gostar77/qwen4-35b-a3b-iq5r-radiance

## Resumen

Qwen4-35B-A3B IQ5R es una cuantización de 5 bits del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario gostar77. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de imagen-texto, y esta versión concreta ha sido optimizada para el motor de inferencia radiance sobre GPUs AMD con arquitectura RDNA4 y ROCm. El resultado son dos ficheros de pesos cuantizados de aproximadamente 63 GiB cada uno, que incluyen un drafter para decodificación especulativa.

La innovación principal es el esquema de cuantización IQ5R: los expertos enrutados se comprimen a unos 5 bits por peso mediante códigos trellis (TCQ-16) combinados con GPTQ, mientras que la tabla PLE n-gram se mantiene íntegra en BF16 (38,15 GiB) y se lee desde la RAM del host. Esto permite que cada fichero cargue solo unos 25 GiB en las GPUs, frente a los 35,1 GiB de la variante IQ8R. Se ofrecen dos variantes según el drafter: MTP nativo de Qwen (recomendada) o DFlash2 de RadixArk.

El modelo es relevante para quienes despliegan modelos MoE multimodales de gran tamaño en hardware AMD consumer o de gama alta, ya que demuestra que es posible mantener una calidad cercana a BF16 (KL medio de 0,1648 frente a 0,1366 del control) con requisitos de VRAM reducidos y soporte de contexto largo de hasta 262.144 tokens (entrenado hasta 1M).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atención, GatedDeltaNet, shared expert, hiper-conexiones y torre de visión |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | IQ5R: expertos enrutados a 5 bits (TCQ-16, codebook `mad`, FWHT-128, escalas f32 por fila, GPTQ); tronco en int8 rotado (FWHT-128, escala bf16 por fila y por 128 de K); router, normas, hiper-conexiones, embeddings, tabla PLE y torre de visión en BF16; sin FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario del motor radiance) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y aproximadamente 3B activos por token. Incorpora mecanismos destacables como GatedDeltaNet (una variante de atención lineal), hiper-conexiones (`hc_down/up/inject/norm`), un shared expert y una torre de visión que lo convierte en un modelo image-text-to-text. Además, incluye una tabla PLE (probablemente "positional language embedding" o n-gram) que en esta cuantización se mantiene en BF16 completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card se centra exclusivamente en el proceso de cuantización: los expertos enrutados se cuantizan con GPTQ contra Hessianos por experto y códigos trellis TCQ-16 con un `tcq_gain` de 1,16, logrando 5,375 bits por peso incluyendo escalas. El tronco (atención, GatedDeltaNet, shared expert y lm_head) se cuantiza a int8 rotado con FWHT-128 y GPTQ donde existe Hessiano, con activaciones int8. La decodificación especulativa se implementa mediante dos opciones: el bloque MTP nativo de Qwen (pesos actualizados el 2026-12-07) o el drafter DFlash2 de RadixArk con `block_size=8` (7 tokens por pasada).

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (262.144+ tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo comprensión de imágenes mediante torre de visión en BF16.
- Generación de código y matemáticas (heredadas del modelo base Qwen4-35B-A3B).
- Decodificación especulativa mediante MTP nativo o DFlash2, que acelera la inferencia en prosa, 8 streams y decodificación de contexto largo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 35B en GPUs AMD RDNA4: la cuantización IQ5R reduce la carga en VRAM a unos 25 GiB por fichero, permitiendo ejecutar el modelo en tarjetas como la Radeon RX 7900 XTX (24 GB) con descarga parcial de la tabla PLE a RAM del host.
- Inferencia de contexto largo en documentación técnica: con 262.144 tokens de contexto, el modelo puede procesar manuales extensos, bases de código o expedientes completos en una sola pasada, útil para resumen y extracción de información.
- Generación de código asistida en producción: el modelo base Qwen4-35B-A3B destaca en tareas de código; esta cuantización permite integrarlo en pipelines de CI/CD o asistentes de IDE con latencia reducida gracias a la decodificación especulativa MTP.
- Análisis de imágenes en entornos con hardware AMD: la torre de visión en BF16 permite tareas de image-text-to-text (descripción, OCR, VQA) sin depender de GPUs NVIDIA.
- Servicio de atención al cliente multimodal: conversaciones multi-turno con contexto largo e imágenes adjuntas, desplegado sobre ROCm con el motor radiance.
- Investigación en cuantización y eficiencia: el repositorio incluye métricas detalladas de KL frente a BF16, útil para estudiar el impacto de la cuantización en modelos MoE multimodales.
- Evaluación comparativa de drafters: permite comparar MTP nativo frente a DFlash2 en el mismo modelo cuantizado, útil para seleccionar la mejor estrategia de decodificación especulativa según la carga de trabajo.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización (KL frente a BF16) sobre 223 documentos retenidos y 651.762 posiciones evaluadas:

| Ejecución | Tamaño | KL medio | KL mediana | p99 | p99.9 | Top-1 agree | KL posiciones estables | PPL vs BF16 |
|---|---|---|---|---|---|---|---|---|
| IQ6R (referencia) | 67,2 GiB | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 0,01386 | 1,000× |
| IQ5R (este repo) | 63,3 GiB | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 0,01495 | 1,002× |
| StillDeadcode IQ8R | 54,2 GiB | 0,1689 | 0,00448 | 3,52 | 12,21 | 90,77 % | 0,01443 | 0,986× |
| keptn KTQ-v1 m523 | 43,8 GiB | 0,1726 | 0,00504 | 3,55 | 12,07 | 90,52 % | 0,01446 | 0,997× |
| rkcth IQ4.3R-RCO | 41,6 GiB | 0,1848 | 0,00687 | 3,60 | 12,02 | 89,77 % | 0,01886 | 1,010× |
| Control: BF16 + KV int8 | — | 0,1366 | 0,00309 | 2,89 | 11,01 | 91,95 % | 0,00146 | — |
| Control: BF16, prefill batch 4096 | — | 0,0023 | 0,00000 | 0,05 | 0,38 | 99,63 % | 0,00031 | — |
| Control: BF16 rerun | — | 0,0000 | 0 | 0 | 0 | 100 % | 0 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas de rendimiento en velocidad (tokens/s) tampoco están disponibles, aunque la model card indica que MTP es más rápido que DFlash2 en prosa, 8 streams y la mayoría de decodificaciones de contexto largo, y equivalente en código corto.

## Requisitos de hardware

- VRAM estimada: aproximadamente 25 GiB en GPU por fichero (el resto, unos 38,15 GiB de tabla PLE en BF16, se lee desde RAM del host).
- GPU recomendadas: AMD RDNA4 (por ejemplo, Radeon RX 7900 XTX con 24 GB, o GPUs profesionales de la serie Radeon Pro W7900 con 48 GB) con ROCm. El motor radiance está diseñado para AMD; no se menciona soporte para NVIDIA.
- ¿Cabe en GPU consumer? Sí, en GPUs AMD RDNA4 de gama alta con 24 GB o más, siempre que se disponga de RAM del host suficiente (al menos 40-64 GB) para la tabla PLE.
- Opciones de despliegue: motor radiance 2.5.0 (construido) o 2.6.0 (medido), sobre ROCm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño fichero | KL medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B IQ5R (este repo) | 35B (3B activos) | 262.144+ | 63,3–63,6 GiB | 0,1648 | Apache 2.0 | Hugging Face |
| gostar77 IQ6R | 35B (3B activos) | 262.144+ | 67,2 GiB | 0,1566 | Apache 2.0 | Hugging Face |
| StillDeadcode IQ8R | 35B (3B activos) | 262.144+ | 54,2 GiB | 0,1689 | Apache 2.0 | Hugging Face |
| keptn KTQ-v1 m523 | 35B (3B activos) | 262.144+ | 43,8 GiB | 0,1726 | Apache 2.0 | Hugging Face |
| rkcth IQ4.3R-RCO | 35B (3B activos) | 262.144+ | 41,6 GiB | 0,1848 | Apache 2.0 | Hugging Face |

Todas las alternativas son cuantizaciones del mismo modelo base Qwen4-35B-A3B para el motor radiance. IQ5R se sitúa entre IQ6R (mejor KL, mayor tamaño) e IQ8R (peor KL medio pero mejor en posiciones estables y menor tamaño). Las cifras de KL de keptn y rkcth provienen de corpus distintos y no son directamente comparables, según advierte la propia model card.

## Limitaciones y advertencias

- El modelo es extremadamente sensible a cualquier cambio: incluso mantener pesos BF16 con KV cache en int8 produce un KL medio de 0,137, la mayor parte del error observado en las cuantizaciones. Esto sugiere que pequeñas perturbaciones tempranas en la respuesta se amplifican en tokens posteriores.
- Las métricas de KL dependen fuertemente del corpus; las cifras de otras cuantizaciones (keptn, rkcth) no son comparables directamente con las de este repositorio.
- El PPL de IQ8R sale por debajo de BF16 porque el corpus de respuestas fue generado por el propio IQ8R; se recomienda comparar por KL, no por PPL.
- Requiere el motor radiance sobre ROCm y GPUs AMD RDNA4; no hay soporte documentado para NVIDIA, vLLM, llama.cpp u otros runners.
- El formato `.rad` es propietario del motor radiance, lo que limita la portabilidad.
- La tabla PLE en BF16 (38,15 GiB) debe residir en RAM del host, lo que exige un sistema con suficiente memoria y ancho de banda.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización IQ6R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- Cuantización IQ8R de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Cuantización KTQ de keptn: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Cuantización IQ4.3R-RCO de rkcth: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
