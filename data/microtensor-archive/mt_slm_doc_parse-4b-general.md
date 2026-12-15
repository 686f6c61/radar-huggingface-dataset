# microtensor-archive/mt_slm_doc_parse-4b-general

## Resumen

`microtensor-archive/mt_slm_doc_parse-4b-general` es un modelo de lenguaje pequeno (SLM) de tipo vision-lenguaje, afinado a partir de `Qwen/Qwen3.5-4B` por el usuario `microtensor-archive`, y orientado a tareas de analisis y extraccion de documentos (document parsing) con capacidad OCR. El pipeline declarado en el Hub es `image-text-to-text`, lo que indica que acepta imagenes de documentos junto a instrucciones en texto y devuelve texto estructurado.

El modelo tiene 4.659.865.088 parametros (aproximadamente 4,66 mil millones) y un repositorio de 9,3 GB en formato safetensors. La arquitectura subyacente es la de Qwen3.5-4B (etiqueta `qwen3_5`), un transformer denso con soporte de vision integrado en el modelo base. El acceso esta restringido (gated) en Hugging Face y la licencia es `microtensor-submission`, una licencia personalizada de tipo "other" que requiere revision.

Su relevancia radica en ser un ejemplo de fine-tuning especializado de un modelo Qwen3.5 para parsing de documentos, un caso de uso muy demandado en automatizacion de back-office (facturas, formularios, contratos). No obstante, la ausencia de descargas, likes, benchmarks publicos y documentacion detallada en la informacion disponible limita seriamente su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (etiqueta `qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | `microtensor-submission` (licencia "other" personalizada) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 9,3 GB |
| Fecha de creacion | 2026-12-14 |
| Ultima actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer denso de aproximadamente 4,66 mil millones de parametros con capacidad multimodal (procesamiento de imagen y texto). La etiqueta `qwen3_5` y el campo `base_model:finetune:Qwen/Qwen3.5-4B` confirman que se trata de un fine-tuning del modelo base de Qwen, no de un entrenamiento desde cero.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas especificas del fine-tuning (por ejemplo, LoRA, QLoRA o full fine-tuning). La unica pista sobre el dominio de especializacion es el nombre `doc_parse-4b-general` y las etiquetas `document-parsing` y `ocr`, que sugieren un ajuste orientado a extraccion de informacion de documentos escaneados o fotografias de documentos.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`).
- Parsing de documentos: extraccion de texto y estructuracion de contenido a partir de imagenes de documentos (etiquetas `document-parsing` y `ocr`).
- Reconocimiento optico de caracteres (OCR) integrado en el flujo multimodal.
- Capacidad de razonamiento y generacion de codigo heredada del modelo base Qwen3.5-4B (no verificada en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo recibe la imagen de una factura y devuelve los campos extraidos (proveedor, fecha, importe, lineas de detalle) en texto estructurado. Es adecuado porque el fine-tuning especifico en `doc_parse` reduce la necesidad de post-procesado sobre la salida del modelo base.
- Extraccion de datos de formularios escaneados: a partir de una imagen de formulario, el modelo puede transcribir campos y valores, lo que permite alimentar sistemas de gestion documental sin OCR separado ni reglas manuales por plantilla.
- Procesamiento de contratos y documentos legales: el modelo puede transcribir y segmentar clausulas de documentos en imagen, facilitando la indexacion posterior en un sistema de busqueda o en un RAG documental.
- Automatizacion de back-office contable: integrado en un pipeline que recibe documentos por correo o escaneo, el modelo extrae la informacion contable y la envia a un ERP, reduciendo la intervencion manual en la entrada de datos.
- Accesibilidad documental: conversion de documentos impresos o fotografias de documentos a texto legible para lectores de pantalla o sistemas de sintesis de voz, aprovechando la capacidad OCR del modelo.
- Preprocesado para RAG sobre archivos historicos: digitalizacion de archivos en papel o PDF escaneado para construir un corpus textual indexable, usando el modelo como primer eslabon del pipeline de ingestion.
- Clasificacion y enrutado de documentos: el modelo puede leer el contenido de un documento en imagen y generar una descripcion o categoria textual que alimente un sistema de enrutado (por ejemplo, distinguir facturas de contratos o albaranes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 12-16 GB de VRAM para el modelo multimodal completo.
- Cuantizacion a 8 bits: aproximadamente 4,7 GB de pesos; cuantizacion a 4 bits: aproximadamente 2,3-2,5 GB de pesos, aunque no se ofrecen ficheros GGUF ni cuantizaciones en el repositorio.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o A10G para despliegue con vLLM o TGI en bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con margen; en RTX 3090 (24 GB) tambien; en GPUs de 12 GB seria necesario cuantizar, pero no hay cuantizaciones publicadas en el repo.
- Opciones de despliegue: vLLM y TGI para servidor; llama.cpp/Ollama no estan confirmados porque no hay GGUF publicado. El pipeline `image-text-to-text` requiere un runtime que soporte entrada multimodal (por ejemplo, transformers con el procesador correspondiente de Qwen3.5).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `microtensor-archive/mt_slm_doc_parse-4b-general` | ~4,66 B | No disponible | `microtensor-submission` (other) | Gated, 0 descargas | Fine-tuning de Qwen3.5-4B para document parsing |
| `Qwen/Qwen3.5-4B` (modelo base) | ~4 B | No disponible en esta ficha | Licencia de Qwen (no confirmada aqui) | Publico | Modelo base multimodal; no especializado en parsing |
| Otros SLM de document parsing | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa con alternativas especificas de document parsing no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Qwen3.5-4B, del que este modelo hereda arquitectura y tamano.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que anade friccion a cualquier evaluacion o despliegue.
- Licencia `microtensor-submission` de tipo "other": no es una licencia estandar (Apache, MIT, Llama); es necesario revisar los terminos concretos antes de cualquier uso comercial.
- Cero descargas y cero likes en el Hub: no hay evidencia publica de uso ni validacion por parte de la comunidad.
- Ausencia total de benchmarks: no se puede verificar la calidad del parsing ni comparar con alternativas.
- Sin informacion sobre idiomas soportados: no se puede asumir buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- Sin informacion sobre longitud de contexto: no se puede planificar el procesamiento de documentos largos o multi-pagina sin validacion previa.
- Riesgo de alucinacion: como todo modelo generativo aplicado a OCR, puede inventar campos o valores en documentos con baja calidad de imagen o tipografias complejas; se recomienda validacion posterior en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en hardware de consumo requiere generar las cuantizaciones por cuenta propia.
- Modelo creado en 2026-12-14 y actualizado el mismo dia: no hay historial de mantenimiento ni versionado.

## Enlaces

- Hugging Face: https://huggingface.co/microtensor-archive/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
