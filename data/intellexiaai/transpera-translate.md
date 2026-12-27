# IntellexiaAI/Transpera-Translate

## Resumen

Transpera-Translate es un ajuste fino (fine-tune) del modelo google/gemma-3-4b-it desarrollado por IntellexiaAI, orientado a tareas de traduccion y generacion de texto conversacional entre ingles e hindi. Se distribuye en Hugging Face como un modelo de tipo image-text-to-text dentro de la familia Gemma 3, con 4.300.079.472 parametros y pesos en formato safetensors de 17,2 GB en el repositorio.

El modelo hereda la arquitectura transformer multimodal de Gemma 3-4B y anade especializacion en traduccion y conversacion bilingue en y hi. Su relevancia practica radica en que ofrece una alternativa ligera (4B parametros) para pipelines de traduccion y atencion al cliente en entornos con recursos limitados, aunque su adopcion es todavia muy incipiente (6 descargas y 2 likes en el momento de la consulta).

El acceso al repositorio esta restringido (gated): requiere aceptar las condiciones de uso en Hugging Face antes de poder descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3), image-text-to-text |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en safetensors; cuantizaciones GGUF/4-bit no publicadas en la informacion disponible) |
| Idiomas soportados | ingles (en), hindi (hi) |
| Licencia | Gemma Terms of Use (etiqueta "gemma") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,2 GB |
| Modelo base | google/gemma-3-4b-it |
| Biblioteca | transformers |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer multimodal de 4.300 millones de parametros que procesa texto e imagenes (pipeline image-text-to-text). Sobre esa base, IntellexiaAI aplico un ajuste fino orientado a traduccion y generacion de texto conversacional en el par de idiomas ingles-hindi, segun indican las etiquetas del repositorio (translation, hindi, text-generation, conversational).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la metodologia de ajuste (SFT, RLHF, DPO) ni innovaciones tecnicas especificas del fine-tune. Tampoco se documenta si el ajuste fue de parametros completos o mediante LoRA/QLoRA, ni la longitud de contexto efectiva tras el ajuste.

## Capacidades

- Traduccion entre ingles e hindi (objetivo declarado del fine-tune).
- Generacion de texto conversacional y multi-turno en en y hi.
- Procesamiento de imagenes como entrada (image-text-to-text), heredado de la base Gemma 3-4B.
- Soporte de etiquetas think si la plantilla de chat de Gemma 3 las aplica (heredado de la base; no confirmado en la model card del fine-tune).
- Capacidades de razonamiento, codigo y matematicas: heredadas de la base Gemma 3-4B-it, sin evaluación específica tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion automatica ingles-hindi en aplicaciones web: el modelo puede traducir cadenas de texto y contenido de interfaces entre ambos idiomas aprovechando el ajuste especifico para ese par linguistico.
- Atencion al cliente bilingue: conversaciones multi-turno en ingles o hindi con respuestas generadas por un modelo de 4B parametros, desplegable en GPUs de gama media.
- Localizacion de documentacion tecnica: traduccion de manuales y guias del ingles al hindi manteniendo formato conversacional.
- Preprocesado de contenido para analitica: traduccion de resenas o comentarios de usuarios en hindi al ingles para su posterior clasificacion o analisis de sentimiento.
- Asistentes educativos para estudiantes indios: generacion de explicaciones y material de estudio en hindi e ingles a partir de texto o imagenes (fotos de ejercicios).
- Prototipado rapido de chatbots con entrada de imagen: al heredar la naturaleza multimodal de Gemma 3-4B, permite describir imagenes o extraer texto traducido en flujos conversacionales.
- Traduccion de soporte interno: conversion de tickets y correos entre equipos angloparlantes y hindiparlantes en pipelines de mensajeria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 8,6 GB solo para pesos (4,3B parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda reservar 12-16 GB de VRAM.
- VRAM estimada en cuantizacion 8-bit: en torno a 4,5-5 GB de pesos, con 8-10 GB totales recomendados.
- VRAM estimada en cuantizacion 4-bit: en torno a 2,5-3 GB de pesos, con 5-6 GB totales recomendados (requiere generar cuantizaciones propias; no se publican GGUF en la informacion disponible).
- GPU recomendadas en bf16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia holgada.
- Cabe en GPUs consumer: si, en RTX 3090/4090 (24 GB) sin problemas en bf16; en tarjetas de 8-12 GB sera necesario cuantizar a 8-bit o 4-bit.
- Opciones de despliegue: soporta text-generation-inference y endpoints compatibles; tambien puede cargarse con la biblioteca transformers y, tras conversion a GGUF, con llama.cpp u Ollama (la conversion no esta verificada en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Transpera-Translate | 4,3B | no disponible | en, hi | Gemma Terms of Use | gated |
| google/gemma-3-4b-it | 4,3B | no disponible | multilingue (base) | Gemma Terms of Use | gated |
| Gemma 3 12B-it | ~12B | no disponible | multilingue | Gemma Terms of Use | gated |
| Modelos de traduccion en-hi de la comunidad en HF | no disponible | no disponible | en, hi | variable | variable |

La ventaja diferencial de Transpera-Translate frente a google/gemma-3-4b-it es el ajuste especifico en traduccion en-hi y conversacion en esos dos idiomas; como contrapartida, es un modelo de un solo autor con 6 descargas y sin benchmarks publicados, por lo que su rendimiento real frente a la base no es verificable con los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar de Gemma 3, puede reflejar los sesgos del dataset original de la base.
- Riesgo de alucinacion: presente como en todo modelo generativo de 4B parametros, especialmente en traduccion de dominios especializados no cubiertos por el ajuste.
- Limitaciones de idioma: el ajuste esta declarado solo para ingles e hindi; el comportamiento en otros idiomas es incierto y no debe asumirse.
- No hay benchmarks publicados que validen la calidad de traduccion tras el fine-tune.
- Licencia: Gemma Terms of Use; existen restricciones de uso comercial y responsabilidades derivadas del acuerdo de Gemma, que deben revisarse antes de produccion.
- Acceso restringido (gated): hay que aceptar condiciones en Hugging Face y autenticarse para descargar los pesos.
- El repositorio supera los 17 GB pese a tener 4,3B parametros, lo que sugiere posible contenido adicional (checkpoints, archivos intermedios) que conviene inspeccionar antes de duplicar el almacenamiento.
- Madurez baja del proyecto: 6 descargas y 2 likes, sin garantias de mantenimiento por parte del autor.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar escenarios de documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/IntellexiaAI/Transpera-Translate
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Informacion adicional del autor o papers: no disponible
