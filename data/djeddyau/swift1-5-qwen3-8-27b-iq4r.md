# djeddyau/swift1.5-qwen3.8-27b-iq4r

## Resumen

Swift 1.5 Qwen3.8-27B IQ4R-V4 + DFlash2 es un contenedor de cuantizacion experimental publicado por el usuario djeddyau para el motor de inferencia Radiance sobre GPUs AMD RDNA4 con ROCm. Se trata de una re-cuantizacion del checkpoint bf16 de ukisai/Swift-1.5-Qwen3.8-27b, un modelo de 27 mil millones de parametros derivado de la familia Qwen3.8, orientado a generacion de texto y razonamiento. El contenedor integra ademas el drafter de difusion por bloques DFlash2 de z-lab para decodificacion especulativa.

El modelo resuelve un problema muy concreto: permitir ejecutar un modelo de 27B en una unica GPU de consumo profesional AMD (probado en una Radeon AI PRO R9700 de 32 GB) mediante una receta de cuantizacion mixta IQ4R-V4 de 4,473 bits por peso nominal, con codigos trellis computados, GPTQ en orden de activacion y rotacion Hadamard de 128 anchos. El resultado es un fichero unico de 16,42 GiB en formato `.rad`, no compatible con Transformers ni GGUF.

Es relevante ahora porque el ecosistema de cuantizacion para hardware AMD sigue siendo mucho mas limitado que el de NVIDIA, y este contenedor demuestra una via funcional para inferencia de modelos grandes con contexto largo (262.144 tokens entrenados) en una sola tarjeta RDNA4. No obstante, el propio autor advierte que es una re-cuantizacion experimental no validada en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8), con drafter DFlash2 de difusion por bloques para decodificacion especulativa |
| Parametros totales | 27B (modelo base Swift 1.5 Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens entrenados; configuracion probada de 16.896 tokens en una tarjeta |
| Tipos de cuantizacion | IQ4R-V4 (trellis computado de anchura mixta 4-6 bits), GPTQ en act order, Hadamard de 128; cabeza k4/k5/k6/k7 con media de 4,5 bits; embedding trellis de 3 bits; activaciones int8 rotadas (W8A8); drafter MXFP4 con cabeza de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | `.rad` (contenedor Radiance); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 27B parametros de la familia Qwen3.8, del que no se detallan en la informacion disponible los datos de preentrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card del contenedor se centra en el proceso de cuantizacion y no documenta el entrenamiento del modelo base.

La innovacion tecnica principal de este contenedor es la receta IQ4R-V4: cada capa lineal del tronco se rota con una transformada Hadamard de 128 anchos y se ajusta con GPTQ en orden de activacion, usando codigos trellis computados IQR-V4 (`tcq=16`, `tcq_code=mad`) con anchuras mixtas elegidas por banda de capa y proyeccion. La cabeza de salida se divide en cuatro clases de vocabulario (k4/k5/k6/k7) con media de 4,5 bits, y el embedding usa un trellis de 3 bits sobre la misma rejilla rotada. Las activaciones se cuantizan a int8 rotado (W8A8). El drafter DFlash2 se cuantiza por redondeo simple a MXFP4 con una cabeza de borrador de 2 bits, y sus tokens son verificados por el modelo objetivo. La calibracion usa las matrices de Hessian oficiales del Qwen3.8-27B base bf16 (257 entradas, 10.259.331 tokens de calibracion, incluyendo trazas agenticas largas), no Hessians especificos de Swift.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de tipo reasoning y el servidor Radiance expone su canal de razonamiento.
- Tool calling y function calling: el endpoint `/v1/chat/completions` compatible con OpenAI soporta llamadas a herramientas.
- Salida estructurada: soporte de structured output a traves del servidor Radiance.
- Decodificacion especulativa: integra DFlash2 con 7 tokens especulativos en la ejecucion probada, desactivable con `num-speculative-tokens: 0`.
- Conversacion multi-turno: soportada por el endpoint de chat, con contexto practico limitado por la VRAM y la configuracion de KV.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida; el contenedor es solo texto y omite la torre de vision del modelo fuente.
- Bloque MTP nativo: no incluido en el contenedor.

## Casos de uso

- Inferencia local en hardware AMD RDNA4: ejecutar un modelo de 27B en una unica Radeon AI PRO R9700 de 32 GB mediante Radiance, con unos 15,95 GiB de pesos estaticos y 1,37 GiB de cache KV en la configuracion probada de 16.896 tokens.
- Asistente de razonamiento con contexto largo: el modelo esta entrenado para 262.144 tokens, lo que permite analisis de documentos extensos siempre que la VRAM disponible permita configurar una ventana amplia (la configuracion de una tarjeta probada se limita a 16.896 tokens).
- Pipelines de agentes con tool calling: el endpoint compatible con OpenAI permite integrar el modelo en frameworks de agentes que emiten llamadas a funciones y salidas estructuradas.
- Prototipado de cuantizacion en ROCm: sirve como referencia practica para evaluar la receta IQ4R-V4 y el motor Radiance antes de adoptarlos en un flujo de trabajo mayor.
- Generacion de texto por lotes en una sola GPU: con `max-num-seqs: 1` en la configuracion probada el modelo es adecuado para cargas secuenciales mas que para alto throughput concurrente.
- Evaluacion comparativa de decodificacion especulativa: permite medir el efecto de DFlash2 con 7 tokens especulativos frente a la ejecucion sin especulacion en el mismo hardware.

## Benchmarks y rendimiento

La informacion disponible solo incluye comprobaciones de sanidad de la cuantizacion, no benchmarks de tareas. Las pruebas completadas son: conversion sin avisos de calibracion faltante; evaluacion en una R9700 de 32 GB sobre 586 documentos publicos de hasta 16K tokens; comparacion con una linea base sin Hessian sobre 714.639 posiciones generadas por el modelo; y pruebas de humo de generacion corta con decodificacion especulativa DFlash2.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se ha calculado la KL frente a la referencia bf16 de Swift, ni se ha evaluado el contexto largo de 256K en la configuracion de una tarjeta.

## Requisitos de hardware

- VRAM estimada: en la configuracion probada de una tarjeta, aproximadamente 15,95 GiB de pesos estaticos, 1,37 GiB de cache KV y 578 MiB de arena de activaciones; el embedding de 464 MiB se coloca por defecto en el pool de memoria de host fijada.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GB (probada, gfx1201, ROCm 7.16.26385); se requiere hardware RDNA4 con ROCm.
- GPU de consumo: cabe en una R9700 de 32 GB con la configuracion de 16.896 tokens; contextos mas largos requieren mas VRAM.
- Opciones de despliegue: exclusivamente el motor Radiance 2.3.0 o builds mas recientes con kernels IQR-V4; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint Transformers ni GGUF.
- Latencia y throughput: no disponibles; la model card no publica medidas de velocidad. La decodificacion especulativa DFlash2 se selecciona automaticamente con 7 tokens especulativos en la ejecucion probada.
- Reduccion de memoria: `kv-cache-dtype: i8` reduce la memoria de KV a costa de perdida de precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| djeddyau/swift1.5-qwen3.8-27b-iq4r | 27B | 262.144 entrenados; 16.896 probados en una tarjeta | `.rad` (Radiance) | swift-open-license-1.0 | AMD RDNA4 / ROCm |
| ukisai/Swift-1.5-Qwen3.8-27b (bf16) | 27B | no disponible | safetensors bf16 | no disponible | GPU con VRAM suficiente para bf16 |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible (drafter) | no disponible | no disponible | no disponible | complemento de decodificacion especulativa |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Re-cuantizacion experimental no probada de forma exhaustiva: el autor indica explicitamente que no ha sido validada para produccion y que debe evaluarse en la carga de trabajo propia antes de desplegarla.
- Sin benchmarks de tareas ni de agentes; sin KL frente a la referencia bf16 de Swift; sin evaluacion de contexto largo a 256K en la configuracion de una tarjeta.
- Calibracion no especifica del modelo: los Hessians provienen del Qwen3.8-27B base, no de Swift, lo que puede introducir desviaciones respecto al checkpoint original.
- Solo texto: no incluye la torre de vision ni el bloque MTP nativo del modelo fuente.
- Ecosistema restringido: requiere Radiance 2.3.0 o posterior con kernels IQR-V4; no funciona con las herramientas habituales de inferencia.
- Contexto practico limitado por VRAM: la configuracion probada de 16.896 tokens esta muy por debajo de los 262.144 tokens entrenados.
- Idiomas soportados no documentados; no hay validacion multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Licencia swift-open-license-1.0: las condiciones para uso comercial no se detallan en la informacion proporcionada; debe revisarse el fichero LICENSE antes de cualquier despliegue productivo.
- Sin descargas ni valoraciones en el momento de la consulta, lo que reduce la evidencia externa sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/djeddyau/swift1.5-qwen3.8-27b-iq4r
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta de cuantizacion: https://huggingface.co/StillDeadcode/qwen3.8-27b-iqr-v4/blob/main/recipes/q38-27b-iq4r-v4-df2.recipe
- Dataset de calibracion: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
