# JiauZhang/granite-docling-v2-500m

## Resumen

Granite Docling V2 500M es un modelo de la familia Granite de IBM orientado a la conversion de documentos a formato estructurado (document parsing), sucesor de Granite Docling. Este repositorio concreto, publicado por el usuario JiauZhang, no contiene pesos del modelo: es un meta-repositorio de tipo nnm cuyo fichero `nnm_weights.json` apunta a los pesos originales alojados en `ibm-granite/granite-docling-v2-500m`, que la herramienta nnm descarga en la cache local y mapea al layout de nnm mediante `map_state_dict.py`.

El modelo subyacente tiene aproximadamente 500 millones de parametros, lo que lo situa en la gama de modelos pequenos aptos para inferencia en hardware modesto. Su proposito es transformar documentos (PDF, imagenes de paginas) en representaciones estructuradas como DocTags o Markdown, una tarea relevante para pipelines de ingestión documental, RAG y digitalizacion de archivos.

La relevancia de este repositorio es operativa: permite cargar el modelo mediante la API de nnm (`GraniteDoclingForConditionalGeneration.from_pretrained`) sin duplicar los pesos en Hugging Face. La licencia declarada es Apache 2.0. No se dispone de informacion sobre arquitectura detallada, contexto o datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Granite orientado a document parsing) |
| Parametros totales | aproximadamente 500 millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no incluidos en este repositorio; los pesos originales se referencian via `nnm_weights.json` desde `ibm-granite/granite-docling-v2-500m` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada. Por el nombre y la familia a la que pertenece, se trata de un modelo de la linea Granite de IBM especializado en conversion de documentos, pero no se confirman detalles como el tipo de transformer, el uso de vision o las tecnicas de alineacion (RLHF/DPO).

El unico detalle tecnico explicito de la model card es que el checkpoint upstream incluye cabeceras `mtp.*` destinadas exclusivamente a serving, que no forman parte del modelo y que transformers tambien ignora. Este repositorio actua como capa de mapeo: nnm descarga los pesos originales y los reorganiza mediante `map_state_dict.py`.

## Capacidades

- Conversion de documentos a representaciones estructuradas (DocTags/Markdown), segun el proposito declarado del modelo.
- Carga mediante la API de nnm con la clase `GraniteDoclingForConditionalGeneration`.
- Compatibilidad con el ecosistema transformers en lo relativo al manejo de cabeceras de serving (`mtp.*` ignoradas).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos PDF: el modelo puede convertir paginas de documentos en Markdown o DocTags estructurados, lo que facilita su indexacion y busqueda posterior en sistemas de gestion documental.
- Ingesta para pipelines RAG: al transformar documentos en texto estructurado, se puede alimentar una base vectorial con fragmentos limpios y con jerarquia preservada, mejorando la calidad de las respuestas de un sistema de recuperacion.
- Extraccion de tablas y estructura de informes: en entornos financieros o administrativos, el modelo puede procesar documentos con tablas y secciones para generar representaciones que conserven la organizacion original.
- Procesamiento por lotes en servidores modestos: con aproximadamente 500 millones de parametros, es viable ejecutarlo en GPUs de gama media o incluso en CPU para volumenes moderados, reduciendo costes frente a modelos de mayor tamano.
- Automatizacion de flujos de compliance: conversion de contratos y expedientes a formato estructurado para revisiones automaticas y auditoria, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Prototipado e investigacion en parsing documental: al ser un meta-repositorio ligero, permite a investigadores integrar el modelo en sus propios frameworks (nnm) sin gestionar pesos duplicados, agilizando experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de aproximadamente 500 millones de parametros se estima un rango orientativo de 1 a 2 GB en precision FP16, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable por el tamano reducido, pero no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante nnm (`GraniteDoclingForConditionalGeneration.from_pretrained`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: requiere acceso a `ibm-granite/granite-docling-v2-500m` y a la herramienta nnm para su uso.
- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en dominios especificos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de parsing documental, la salida debe validarse contra el documento original.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia declarada es Apache 2.0, lo que en principio permite uso comercial, pero debe verificarse en el repositorio upstream de IBM.
- Las cabeceras `mtp.*` del checkpoint original no forman parte del modelo; su omision es intencionada y no debe interpretarse como un fallo de carga.
- El repositorio tiene un tamano de 0.0 GB y 32 descargas, lo que sugiere un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JiauZhang/granite-docling-v2-500m
- Pesos originales referenciados: https://huggingface.co/ibm-granite/granite-docling-v2-500m
