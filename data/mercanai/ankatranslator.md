# MercanAI/AnkaTranslator

## Resumen

AnkaTranslator es un modelo de traduccion automatica neuronal (NMT) desarrollado por MercanAI, disenado especificamente para la direccion ingles-turco. Se distribuye como un modelo encoder-decoder con acceso restringido en Hugging Face, lo que implica que los usuarios deben aceptar condiciones de uso antes de descargar los pesos. El pipeline declarado es `translation` y los unicos idiomas soportados son ingles (`en`) y turco (`tr`).

El modelo se publica bajo una licencia `all-rights-reserved` (etiquetada como `license:other` en los tags), lo que lo situa fuera del ecosistema open source estricto: no se permite su uso comercial ni la redistribucion sin autorizacion expresa de MercanAI. Su relevancia radica en cubrir un par linguistico concreto (en-tr) con un modelo dedicado, en lugar de recurrir a modelos multilingues genericos de mayor tamano.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks. La ficha refleja unicamente los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | all-rights-reserved (license:other) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card identifica el modelo como un sistema de traduccion automatica neuronal con arquitectura encoder-decoder, el esquema clasico para tareas de traduccion secuencia a secuencia. Los tags confirman que se trata de un modelo dedicado a la direccion ingles-turco (`english-to-turkish`), aunque no se especifica si soporta tambien la direccion inversa.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de tecnicas de alineacion o ajuste fino (RLHF, DPO), ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se detalla el proceso de tokenizacion ni el vocabulario empleado.

## Capacidades

- Traduccion automatica neuronal del ingles al turco (direccion declarada en los tags).
- Pipeline de Hugging Face especifico para traduccion (`translation`).
- Soporte limitado a dos idiomas: ingles y turco.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento (thinking) ni capacidades multimodales (vision, audio).
- No se documenta generacion de codigo, matematicas ni razonamiento multi-paso.

## Casos de uso

- Traduccion de documentacion tecnica en ingles a turco: el modelo puede integrarse en pipelines de localizacion para convertir manuales, guias y README de productos dirigidos al mercado turco, aprovechando su especializacion en el par en-tr.
- Localizacion de interfaces y contenido web: util para traducir cadenas de texto de aplicaciones y sitios web al turco dentro de un flujo de CI/CD, siempre que la licencia lo permita mediante acuerdo con MercanAI.
- Atencion al cliente en turco: un sistema de soporte que reciba consultas en ingles y las traduzca al turco (o viceversa, si el modelo lo soporta) para agentes humanos o para alimentar un chatbot en turco.
- Traduccion de articulos y contenido editorial: medio o plataformas que publiquen contenido en ingles y necesiten versiones en turco con menor coste que la traduccion humana.
- Procesamiento de correos y comunicaciones empresariales: traduccion automatica de hilos de correo entre equipos angloparlantes y turcoparlantes dentro de una organizacion.
- Generacion de subtitulos y transcripciones traducidas: conversion de guiones o transcripciones en ingles a turco para videos y materiales formativos.
- Investigacion en NMT para el par en-tr: uso como linea base o punto de comparacion en estudios academicos sobre traduccion automatica de lenguas turquicas, sujeto a las restricciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del numero de parametros, que no se publica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; al ser un modelo de Hugging Face con pipeline `translation`, en principio seria desplegable con frameworks estandar de transformers, pero no hay confirmacion en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnkaTranslator (MercanAI) | no disponible | no disponible | en, tr | all-rights-reserved | Acceso restringido (gated) |
| Helsinki-NLP/opus-mt-en-tr | no disponible | no disponible | en, tr | Apache 2.0 (segun repositorio publico) | Abierta |
| NLLB-200 (Meta) | hasta 54.500M (version 54B) | no disponible | 200 idiomas | CC-BY-NC 4.0 | Abierta con restricciones |
| M2M-100 (Meta) | hasta 10.000M | no disponible | 100 idiomas | MIT | Abierta |

Nota: los datos de los modelos comparativos provienen de conocimiento general del ecosistema y no de la informacion proporcionada en esta ficha; se incluyen como referencia orientativa. La comparacion directa de rendimiento no es posible porque AnkaTranslator no publica benchmarks.

## Limitaciones y advertencias

- Licencia `all-rights-reserved`: no se permite uso comercial, redistribucion ni modificacion sin autorizacion expresa de MercanAI.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Cobertura linguistica limitada a ingles y turco; no apto para otros pares linguisticos.
- No se publican datos sobre sesgos, calidad de traduccion ni dominios de entrenamiento.
- Riesgo de alucinacion y errores de traduccion no cuantificado; no hay evaluacion publica (BLEU, COMET, etc.).
- Ausencia de informacion sobre requisitos de hardware, cuantizacion y despliegue en produccion.
- Sin soporte documentado de tool calling, agentes o razonamiento multi-paso.
- La direccion inversa (turco a ingles) no esta confirmada en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MercanAI/AnkaTranslator
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
