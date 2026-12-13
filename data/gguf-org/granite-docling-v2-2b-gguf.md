# gguf-org/granite-docling-v2-2b-gguf

## Resumen

Granite-docling-v2-2b es un modelo de visión-lenguaje de 2.008.595.792 parámetros (aproximadamente 2 mil millones) desarrollado por IBM, especializado en la conversión de documentos a formato estructurado (document parsing o document understanding). El repositorio que nos ocupa, gguf-org/granite-docling-v2-2b-gguf, es una distribución comunitaria de cuantizaciones GGUF del modelo original ibm-granite/granite-docling-v2-2b, publicada bajo licencia Apache 2.0.

El modelo resuelve el problema de extraer estructura semántica a partir de imágenes de documentos (páginas de artículos, PDFs renderizados, formularios) y transformarla en texto enriquecido o formatos de marcado. Su tamaño compacto lo hace apto para despliegue en hardware de consumo, y la disponibilidad en GGUF permite ejecución local mediante runtimes de inferencia especializados.

La relevancia actual del modelo radica en la combinación de un tamaño reducido (2B), licencia permisiva (Apache 2.0) y soporte de visión para tareas de document AI, un nicho tradicionalmente dominado por modelos propietarios de mayor tamaño. Esta distribución GGUF añade, además, variantes cuantizadas (f8_e4m3, nvfp4) y un acelerador opcional basado en decodificación especulativa de múltiples tokens (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2.008.595.792 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f8_e4m3, nvfp4 (segun model card del repo GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (composicion del encoder de visión, tipo de transformer de lenguaje, mecanismo de atencion). Se sabe que es un modelo multimodal con capacidad de procesar imágenes de documentos y generar texto estructurado, y que requiere un componente de visión separado (referido en la model card como `pig_docling_vision_bf16.gguf`) cargado mediante la opción `--clip_vision` del runtime `ggk`.

La model card del repositorio GGUF menciona un acelerador opcional denominado "mtp accelerator clip" (`mtp_docling_bf16.gguf`), que según el autor duplica la velocidad de inferencia. MTP hace referencia a multi-token prediction, una técnica de decodificación especulativa que predice varios tokens por paso. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Procesamiento de imágenes de documentos y extracción de contenido estructurado.
- Conversión de páginas (articulos, papers, formularios) a texto enriquecido o formatos de marcado.
- Comprensión de layout documental (secciones, tablas, figuras) segun el proposito declarado del modelo Docling.
- Generación de texto condicionada por imagen de referencia (`--ref-image`).
- Aceleración opcional mediante decodificación especulativa MTP.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Digitalizacion de articulos cientificos: el modelo recibe la imagen de una pagina de paper y genera una representacion textual estructurada, adecuada para pipelines de indexacion y busqueda academica.
- Extraccion de contenido de PDFs escaneados: en flujos donde no existe capa de texto, el modelo actua como OCR semantico que preserva la estructura del documento.
- Construccion de bases de conocimiento internas: conversion masiva de documentacion corporativa a formatos estructurados para su ingestion en sistemas RAG.
- Procesamiento de formularios y documentos administrativos: extraccion de campos y secciones a partir de imagenes, con licencia Apache 2.0 que permite uso comercial sin restricciones de atribucion adicionales.
- Despliegue en local o edge: gracias a su tamano de 2B y a las cuantizaciones GGUF (f8_e4m3, nvfp4), puede ejecutarse en estaciones de trabajo sin GPU de datacenter, util para entornos con requisitos de privacidad de datos.
- Preprocesado en pipelines de datos para entrenamiento: generacion automatica de pares imagen-texto estructurado a partir de corpus documentales, con throughput mejorado si se activa el acelerador MTP.
- Prototipado rapido de aplicaciones de document AI: el runtime `ggk` y los ficheros GGUF permiten iterar localmente sin infraestructura de servido compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2.008.595.792 parametros, una cuantizacion de 8 bits rondaria los 2 GB de pesos, y nvfp4 aproximadamente 1 GB, mas el componente de vision (`pig_docling_vision_bf16.gguf`) y el overhead del runtime.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, el modelo es apto para GPUs de consumo con suficiente VRAM para pesos y vision.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 2B en cuantizaciones de 8 y 4 bits, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runtime `ggk` (segun la model card); soporte de llama.cpp, Ollama, vLLM o TGI no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles; el autor afirma que el acelerador MTP duplica la velocidad, sin cifras concretas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de document parsing que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre evaluaciones de robustez.
- Riesgo de alucinacion en la transcripcion de contenido documental: al ser un modelo generativo, puede introducir texto no presente en la imagen; no se han publicado tasas de error.
- Longitud de contexto e idiomas soportados no documentados en la informacion disponible, lo que limita la planificacion de despliegues multilingues o con documentos extensos.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero esta distribucion GGUF es una cuantizacion comunitaria: conviene validar la procedencia y fidelidad de los pesos frente al original de IBM.
- La model card del repo GGUF es muy escueta y no documenta el proceso de cuantizacion ni las perdidas de calidad asociadas a f8_e4m3 o nvfp4.
- El uso del acelerador MTP y del componente de vision requiere ficheros adicionales (`mtp_docling_bf16.gguf`, `pig_docling_vision_bf16.gguf`) cuya disponibilidad y versiones deben verificarse por separado.
- El runtime `ggk` no es un estandar ampliamente adoptado; la portabilidad a otros motores de inferencia no esta garantizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gguf-org/granite-docling-v2-2b-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Paper, blog, repositorio o demo oficiales: no disponibles en la informacion proporcionada.
