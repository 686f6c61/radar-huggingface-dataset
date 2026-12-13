# monk4dunk/Huginn-v7-BF16

## Resumen

Huginn-v7-BF16 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario monk4dunk, especializado en extraccion estructurada de JSON guiada por esquema (schema-guided structured JSON extraction). El modelo parte de una base de 9.653.104.368 parametros (9,65B) e incluye tanto los pesos de vision como los 15 tensores MTP (multi-token prediction) nativos del modelo original, distribuidos en un repositorio de 19,3 GB en formato safetensors y precision bfloat16 sin cuantizar.

La propuesta del modelo es concreta: convertir texto libre en JSON valido siguiendo un esquema predefinido, una tarea critica en pipelines de extraccion de datos, integracion con APIs y automatizacion de formularios. Frente a un modelo generalista, el ajuste fino busca mayor adherencia al esquema y menor tasa de JSON malformado. El modelo se distribuye con plantilla de chat en modo "non-thinking" (span de razonamiento cerrado) y valores por defecto de decodificacion greedy, lo que favorece la reproducibilidad de la salida.

Es relevante ahora porque la extraccion estructurada es una de las tareas mas demandadas en produccion (RAG, ETL, agentes que rellenan parametros de herramientas) y porque se apoya en la familia Qwen3.5, con licencia Apache 2.0, lo que facilita su uso comercial. No obstante, el modelo es muy reciente (creado el 13 de diciembre de 2026), cuenta con 0 descargas y 1 like en el momento de redactar esta ficha, y no publica datos de benchmarks ni de composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5-9B (incluye modulo de vision y tensores MTP) |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 sin cuantizar (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B, un transformer denso de aproximadamente 9,65B parametros que, segun la model card, incorpora un modulo de vision y 15 tensores nativos de multi-token prediction (MTP). El ajuste fino conserva todos esos componentes, de modo que el checkpoint no es solo texto: mantiene las capacidades multimodales del modelo base y la cabeza de prediccion multi-token. Los pesos se publican en bfloat16 sin cuantizar.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de alineacion como RLHF o DPO. La model card solo indica la especializacion en extraccion JSON guiada por esquema y que se usa una plantilla de chat en modo non-thinking, con el span de razonamiento cerrado y decodificacion greedy por defecto. Esta configuracion sugiere un entrenamiento orientado a salidas deterministas y directamente parseables, sin fase de razonamiento explicito.

## Capacidades

- Extraccion estructurada de JSON a partir de texto libre, guiada por un esquema proporcionado en el prompt.
- Generacion de texto y comprension del lenguaje heredadas del modelo base Qwen3.5-9B.
- Capacidades de vision heredadas del modelo base (el checkpoint incluye los pesos del modulo de vision).
- Prediccion multi-token (MTP) mediante los 15 tensores nativos conservados en el checkpoint.
- Modo non-thinking: la plantilla de chat cierra el span de razonamiento, priorizando respuestas directas y parseables.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modo non-thinking limita el razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Extraccion de datos de facturas y recibos: se envia el texto OCR junto con un esquema JSON de campos (importe, fecha, emisor, lineas de detalle) y el modelo devuelve el objeto estructurado listo para insertar en una base de datos.
- Procesamiento de correos entrantes en atencion al cliente: el modelo clasifica y extrae campos como numero de pedido, motivo de contacto y prioridad segun un esquema fijo, alimentando el sistema de tickets.
- Pipelines ETL sobre documentos no estructurados: conversion de contratos, informes o articulos en registros JSON conformes a un esquema, reduciendo el trabajo de parseo posterior.
- Relleno de parametros de herramientas en agentes: dado un esquema de funcion, el modelo genera el JSON de argumentos que necesita la llamada, aprovechando su entrenamiento especifico en salidas estructuradas.
- Enriquecimiento de bases de datos y catalogos: extraccion de atributos normalizados (marca, modelo, precio, especificaciones) desde descripciones de producto en texto libre.
- Generacion de formularios y APIs: sintesis de payloads JSON validos para pruebas de integracion o para prototipado de endpoints, con la ventaja de la decodificacion greedy para obtener salidas reproducibles.
- Extraccion multimodal: al conservar los pesos de vision, puede emplearse para extraer campos estructurados a partir de imagenes de documentos, aunque no hay validacion publicada de esta capacidad tras el ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19,3 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 24 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB, al limite para bfloat16 con contextos cortos).
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) en bfloat16 con secuencias moderadas; en GPUs de 16 GB seria necesaria cuantizacion, que este repositorio no ofrece.
- Opciones de despliegue: vLLM (la model card incluye el comando `vllm serve`), TGI u otros servidores compatibles con safetensors; llama.cpp y Ollama requeririan convertir los pesos a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huginn-v7-BF16 | 9,65B | no disponible | Extraccion JSON guiada por esquema | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Proposito general, vision | Apache 2.0 | Hugging Face |
| Otros fine-tunes de extraccion JSON sobre Qwen | no disponible | no disponible | Extraccion estructurada | variable | Hugging Face |

La comparacion cuantitativa con alternativas no es posible: no hay benchmarks publicados del modelo ni datos de rendimiento frente al modelo base u otros fine-tunes de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de mejora frente al modelo base en tareas de extraccion JSON.
- Sin datos sobre el dataset de entrenamiento: se desconoce la composicion, el volumen y los posibles sesgos introducidos por el ajuste fino.
- Riesgo de alucinacion de campos: en extraccion estructurada, el modelo puede inventar valores o claves no presentes en el esquema si el texto de entrada es ambiguo.
- Idiomas no declarados: no se confirma el soporte multilingue ni la calidad en castellano.
- Contexto no especificado: se desconoce la ventana maxima, lo que complica planificar documentos largos.
- Modo non-thinking con decodificacion greedy: reduce la variedad de salidas, lo que puede ser una limitacion si se necesita exploracion o creatividad.
- Repositorio sin traccion: 0 descargas y 1 like, sin validacion por parte de la comunidad; no se recomienda su uso en produccion sin evaluacion propia.
- Inconsistencia en la model card: el comando de despliegue hace referencia a otro identificador de repositorio (`sidmaadhav/Huginn-v7-BF16`), lo que conviene verificar antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar las salidas y cumplir las condiciones de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monk4dunk/Huginn-v7-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
