# AceVikings/system-one-qwen3.5-9b-ocr-layout-fp8

## Resumen

System One Qwen3.5-9B OCR Layout FP8 es un checkpoint derivado del modelo AceVikings/system-one-qwen3.5-9b-ocr-layout, a su vez un ajuste fino del Qwen3.5-9B base orientado a la extraccion de JSON estructurado a partir de textos como transcripciones OCR, hilos de correo o transcripciones de conversaciones. Lo desarrolla el usuario independiente AceVikings y su proposito es convertir texto no estructurado en salidas JSON validadas contra un esquema proporcionado por el usuario en el mismo mensaje.

Tecnicamente se trata de una cuantizacion FP8 del modelo de 8.953.803.264 parametros (unos 8,95 mil millones), con arquitectura transformer de la familia Qwen3.5 y licencia Apache 2.0. La conversion afecta a 248 matrices de proyeccion en formato E4M3 con escalas FP32 compartidas por 152 grupos lineales fusionados; las activaciones usan escalado dinamico y los embeddings, la cabeza de salida y el resto de pesos no proyectivos mantienen su precision original.

Su relevancia practica esta en el despliegue: al reducir el peso de las proyecciones a FP8, el checkpoint esta pensado para servirse con vLLM 0.35.0 sobre hardware compatible con FP8, con decodificacion determinista (temperatura 0) y modo de razonamiento desactivado. Es una pieza de infraestructura para pipelines de extraccion estructurada, no un modelo conversacional generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, text-only) |
| Parametros totales | 8.953.803.264 (unos 8,95 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 en 248 matrices de proyeccion con escalas FP32; activaciones con escalado dinamico; embeddings y cabeza de salida en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer text-only de la familia Qwen3.5 con 8.953.803.264 parametros. Sobre ese modelo se aplico un ajuste fino orientado a extraccion estructurada (el checkpoint intermedio AceVikings/system-one-qwen3.5-9b-ocr-layout, en el commit 53d050dcc00053e3753693b2492b87cad9329f60), cuyo objetivo es recibir en un unico mensaje de usuario el texto fuente, la tarea y un JSON Schema, y devolver unicamente el JSON que cumple ese esquema.

La innovacion tecnica de este checkpoint es la cuantizacion: se convirtieron 248 matrices de proyeccion a FP8 E4M3 con escalas FP32 compartidas dentro de cada uno de los 152 grupos lineales fusionados, mientras que las activaciones emplean escalado dinamico. Los embeddings, la cabeza de salida y los pesos no proyectivos conservan la precision del modelo fuente. El tokenizador, la plantilla de chat, los ajustes de generacion y la licencia Apache 2.0 se heredan sin cambios. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Extraccion de JSON estructurado a partir de texto libre: transcripciones OCR, hilos de correo y transcripciones de conversaciones.
- Generacion condicionada por esquema: el usuario aporta texto fuente, tarea y JSON Schema en un solo mensaje.
- Salida determinista recomendada (temperatura 0) y modo de razonamiento desactivado mediante la opcion de plantilla de chat.
- Generacion de texto y conversacion en formato chat (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el uso previsto es extraccion en un solo paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles; el modelo es text-only.

## Casos de uso

- Digitalizacion de documentos escaneados: se envia la transcripcion OCR junto con un esquema de factura o albaran y el modelo devuelve los campos normalizados en JSON, validables contra el esquema antes de insertarlos en base de datos.
- Procesamiento de correo entrante: a partir de un hilo de correo y un esquema de ticket (remitente, asunto, prioridad, entidades mencionadas), el modelo extrae la estructura para enrutar automaticamente en un sistema de soporte.
- Analisis de transcripciones de conversaciones: extraccion de acuerdos, acciones pendientes y participantes con un esquema fijo, util para actas automaticas o CRM.
- Enriquecimiento de pipelines ETL: integrado como etapa de normalizacion donde la entrada es texto semiestructurado y la salida debe ser JSON conforme a un contrato, con validacion posterior obligatoria.
- Extraccion de entidades en investigacion documental: conversion de corpus textuales en tablas estructuradas para analisis estadistico, aprovechando el despliegue en vLLM para procesar lotes.
- Servicio interno de extraccion bajo demanda: expuesto con vLLM sobre GPU compatible con FP8, con temperatura 0 para reproducibilidad y validacion de esquema en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 8,95 mil millones de parametros y pesos mayoritariamente FP8, el repo ocupa 11,0 GB, por lo que se necesita margen adicional para cache KV y activaciones.
- GPU recomendadas: hardware compatible con FP8, segun la model card; no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del soporte FP8 del hardware y de la longitud de contexto.
- Despliegue: vLLM 0.35.0 con `vllm serve AceVikings/system-one-qwen3.5-9b-ocr-layout-fp8 --dtype bfloat16 --reasoning-parser qwen3`; la configuracion selecciona el FP8 serializado automaticamente.
- Ajustes de inferencia: temperatura 0 y `chat_template_kwargs.enable_thinking = false`; mensaje de sistema "Extract source-backed values. Return only JSON matching the requested output schema."
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| System One Qwen3.5-9B OCR Layout FP8 | 8,95 mil millones | no disponible | safetensors FP8 | Apache 2.0 | Especializado en extraccion JSON con esquema |
| AceVikings/system-one-qwen3.5-9b-ocr-layout | 8,95 mil millones | no disponible | safetensors (precision original) | Apache 2.0 | Modelo base del que deriva este checkpoint |
| Qwen3.5-9B (base) | 8,95 mil millones | no disponible | safetensors | Apache 2.0 | Modelo generalista sin ajuste de extraccion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: su uso previsto es la extraccion estructurada; no esta disenado como asistente conversacional general.
- Riesgo de alucinacion: las salidas deben validarse siempre contra el JSON Schema solicitado, tal como indica la propia model card.
- Contexto maximo e idiomas soportados no documentados; conviene verificar el comportamiento con textos largos antes de produccion.
- Requiere hardware compatible con FP8 y vLLM 0.35.0; el despliegue fuera de ese entorno no esta garantizado.
- El modo de razonamiento debe desactivarse y la temperatura fijarse a 0 para el comportamiento previsto.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5 del que deriva.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria conocida.
- No hay informacion sobre sesgos; al derivar de un modelo generalista, puede heredar los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/AceVikings/system-one-qwen3.5-9b-ocr-layout-fp8
- Modelo base (checkpoint intermedio): https://huggingface.co/AceVikings/system-one-qwen3.5-9b-ocr-layout/tree/53d050dcc00053e3753693b2492b87cad9329f60
- vLLM: https://github.com/vllm-project/vllm
