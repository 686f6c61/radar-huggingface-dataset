# Atomic-Germ/NuExtract3-4B-GGUF

## Resumen

NuExtract3-4B-GGUF es la distribucion en formato GGUF de NuExtract3-4B, un modelo de aproximadamente 4.200 millones de parametros (4.205.751.296 exactamente) orientado a la extraccion estructurada de informacion. El repositorio esta publicado por el usuario Atomic-Germ en Hugging Face y contiene unicamente los pesos cuantizados en GGUF, pensados para inferencia local con llama.cpp y herramientas compatibles como Ollama o LM Studio.

La relevancia de esta ficha radica en que se trata de una conversion de pesos, no de un modelo original: el autor del repositorio no es el desarrollador del modelo base. La informacion publica disponible en la pagina de Hugging Face es muy limitada (sin model card, sin licencia declarada, sin idiomas especificados y sin pipeline definido), por lo que muchos de los datos tecnicos habituales no pueden confirmarse y se indican explicitamente como no disponibles.

Por el nombre y el tamano, el modelo se inscribe en la familia NuExtract, especializada en tareas de extraccion de informacion estructurada a partir de texto no estructurado, un caso de uso distinto al de los modelos generativos de proposito general. El formato GGUF y el tamano del repositorio (2,8 GB) indican que se distribuye en cuantizaciones de baja precision para ejecucion en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre y el tamano sugieren un transformer decoder-only de ~4B, sin confirmar) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas en la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors como referencia del conteo de parametros) |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens procesados ni las tecnicas de alineacion (RLHF, DPO u otras) empleadas en el modelo base NuExtract3-4B. La unica certeza es el recuento de parametros (4.205.751.296) y el hecho de que el repositorio contiene pesos en formato GGUF, lo que implica una conversion desde los pesos originales, presumiblemente en safetensors.

Por la denominacion de la familia NuExtract, es razonable inferir que el modelo esta especializado en extraccion de informacion estructurada (por ejemplo, convertir texto libre en JSON con un esquema predefinido), pero esta inferencia no esta respaldada por documentacion en la pagina del repositorio. Cualquier afirmacion sobre innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento careceria de base y no se incluye.

## Capacidades

- Extraccion de informacion estructurada: por el nombre y el linaje de la familia NuExtract, el uso previsto es convertir texto no estructurado en salidas estructuradas (tipicamente JSON) segun un esquema dado; no confirmado en la model card.
- Generacion de texto: capacidad esperable en un transformer decoder-only de ~4B, sin datos publicados que la verifiquen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Extraccion de campos en facturas y albaranes: el modelo recibiria el texto OCR de un documento y devolveria un JSON con campos como importe, fecha o proveedor; el formato GGUF permite desplegarlo en local sin enviar datos sensibles a la nube.
- Procesamiento de curriculos: conversion de CV en texto libre a una estructura con nombre, experiencia y formacion, ejecutable en un portatil con GPU de consumo gracias al tamano de ~4B en cuantizacion.
- Digitalizacion de formularios y encuestas: extraccion de respuestas a partir de texto manuscrito transcrito, con despliegue en llama.cpp dentro de una intranet.
- Enriquecimiento de bases de datos: extraccion por lotes de entidades y atributos de articulos o informes para poblar tablas relacionales, con throughput razonable en una unica GPU.
- Preprocesado de pipelines RAG: normalizacion del texto recuperado a un esquema fijo antes de indexarlo, ejecutandose como paso previo en local.
- Prototipado y evaluacion de esquemas de extraccion: al ser un GGUF ligero, permite iterar rapidamente sobre distintos prompts y esquemas en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~4,2B parametros, una cuantizacion Q4_K_M ocuparia del orden de 2,5-2,8 GB de pesos (coherente con el tamano del repo de 2,8 GB); Q8_0 rondaria los 4,5 GB y FP16 unos 8,4 GB. Son estimaciones por tamano, no datos publicados.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones de 4-5 bits; RTX 3060, RTX 4060, RTX 4090 o superiores sin problema. Para FP16, GPU de 12 GB o mas (RTX 4080, A10, L4).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia de Hugging Face.
- Latencia y throughput: no disponibles; dependeran de la cuantizacion y del hardware.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de extraccion estructurada (por ejemplo, otras variantes de NuExtract u otros modelos especializados en JSON). Comparar solo por numero de parametros seria especulativo.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentacion sobre entrenamiento, datos, sesgos o evaluacion, lo que dificulta valorar su fiabilidad en produccion.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; verificar la licencia del modelo base NuExtract3-4B antes de cualquier despliegue.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores en los campos extraidos; se recomienda validacion posterior contra el esquema y el texto fuente.
- Conversion de terceros: el repositorio lo publica Atomic-Germ, no el desarrollador original; la calidad de la cuantizacion no esta verificada por el autor del modelo.
- Idiomas y contexto desconocidos: no se puede garantizar el comportamiento en castellano ni con entradas largas.
- Repositorio sin descargas ni actividad: 0 descargas y 1 like en el momento de la consulta, lo que reduce la evidencia de uso real y de validacion por la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-12): conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atomic-Germ/NuExtract3-4B-GGUF
- Modelo base NuExtract3-4B: no disponible en la informacion proporcionada
- Paper, blog o repositorio del autor original: no disponible en la informacion proporcionada
