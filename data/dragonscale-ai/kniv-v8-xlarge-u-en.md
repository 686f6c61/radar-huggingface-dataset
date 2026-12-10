# dragonscale-ai/kniv-v8-xlarge-u-en

## Resumen

kniv-v8-xlarge-u-en es un encoder transformer multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina un analisis linguistico completo con una capa de extraccion de conocimiento. Se construye sobre el modelo base dmis-lab/UltraBERT-380M y se distribuye en formato ONNX. Resuelve el problema de extraer entidades y hechos de texto sin necesidad de fine-tuning: el usuario puede declarar sus propios tipos de entidad y relaciones en tiempo de inferencia, o no declarar ninguno y obtener hechos sin esquema.

La version v8 incorpora dos novedades tecnicas: un verificador de hechos (fact verifier) que relee cada candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, y un modo de hechos sin esquema (schema-free facts) que decodifica tripletas (sujeto, predicado, objeto) directamente desde la capa linguistica. Es uno de los dos modelos docentes (teachers) de la familia v8, junto con xlarge-d, y el mas fuerte en tipos de entidad nuevos y en FewRel.

Este modelo es relevante para pipelines de memoria de agentes, construccion de grafos de conocimiento, busqueda y analitica documental en ingles. Admite ventanas de hasta 1.024 subwords y se distribuye bajo licencia Apache-2.0. El repositorio ocupa 17,4 GB e incluye los grafos ONNX, el tokenizer, la configuracion y el paquete Python `kniv_v8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea con verificador de hechos |
| Parametros totales | 380M (modelo base UltraBERT-380M; no se detalla el total del modelo multi-tarea) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 subwords por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Modelo base | dmis-lab/UltraBERT-380M |
| Version | kniv v8.1 (`ultrabert-380m-v8p3-d123`, verificador `ultrabert-380m-v8p3-d123-ver3g`), 2026-12-06 |
| Libreria | onnxruntime |
| Tamano del repositorio | 17,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea construido sobre UltraBERT-380M. La arquitectura separa dos capas: una capa linguistica que produce etiquetado gramatical (part of speech), morfologia, lemas, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por frase, y correferencia; y una capa de conocimiento que extrae entidades de los tipos indicados, hechos para las relaciones nombradas (con nombre y descripcion opcional) y, para cada hecho, su polaridad, modalidad, titular y tiempo. En una conversacion cada hablante se trata como entidad, de modo que "I live in Berlin" produce `(user, lives in, Berlin)`.

La version v8 mantiene el encoder y la capa linguistica de v7.1 y reentrena la capa de conocimiento. Incorpora un verificador de hechos que relee cada candidato en su contexto y decide si el texto lo afirma, y un decodificador de hechos sin esquema que mapea cada tripleta a la relacion conocida mas cercana. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El modelo se distribuye con pesos en fp16 e int8 dentro de grafos ONNX.

## Capacidades

- Etiquetado gramatical: part of speech, morfologia y lematizacion.
- Reconocimiento de entidades nombradas (NER) y tipado de entidades con tipos definidos por el usuario en inferencia.
- Extraccion de relaciones con esquema declarado por el usuario (nombre y descripcion opcional).
- Extraccion de hechos sin esquema: tripletas (sujeto, predicado, objeto) decodificadas desde la capa linguistica.
- Verificacion de hechos: decide si el texto afirma un candidato y fija polaridad, modalidad, titular y tiempo.
- Analisis de dependencias y etiquetado de roles semanticos.
- Resolucion de correferencia.
- Analisis de sentimiento y clasificacion de acto de dialogo por frase.
- Extraccion de entidades y hechos en conversaciones multi-turno, tratando a cada hablante como entidad (util para memoria de agentes).
- Capacidad zero-shot sobre relaciones y tipos de entidad no vistos durante el entrenamiento.
- Soporte de fact verification.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa los turnos de una conversacion y extrae hechos como `(user, lives in, Berlin)`, tratando a cada hablante como entidad, lo que permite construir y actualizar la memoria persistente de un agente sin esquema fijo.
- Construccion de grafos de conocimiento: a partir de documentos en ingles, extrae entidades y relaciones declaradas por el usuario y genera tripletas verificadas con polaridad y modalidad, adecuadas para poblar un KG.
- Analitica documental: analiza prosa en ingles y produce capas linguisticas (dependencias, roles semanticos, correferencia) que alimentan pipelines de busqueda y comprension documental.
- Verificacion de afirmaciones (fact-checking): el verificador relee cada candidato en su contexto y decide si el texto lo afirma, util para validar resumenes o respuestas generadas frente a la fuente.
- Extraccion de informacion en atencion al cliente: procesa conversaciones de negocio y extrae entidades y hechos con su polaridad y modalidad, permitiendo clasificar y enrutar incidencias.
- Analisis de sentimiento y actos de dialogo: etiqueta sentimiento y acto de dialogo por frase, util para monitorizacion de conversaciones y control de calidad.
- Procesamiento de textos cortos con alta precision: segun la model card, es 17 puntos mas preciso en textos cortos reservados a igual recall que v7.1 xlarge-u, con 89 hechos falsos menos por cada 100 textos.
- Extraccion zero-shot con tipos personalizados: permite definir tipos de entidad y relaciones en inferencia sin reentrenar, lo que simplifica la adaptacion a dominios nuevos.

## Benchmarks y rendimiento

Los datos disponibles comparan v8 con v7.1 (v7.1.2) del mismo tamano:

| Benchmark | v7.1 xlarge-u | v8 xlarge-u |
|---|---|---|
| CoNLL04 (entidades gold) | 0,456 | 0,519 |
| FewRel zero-shot 5-way | 0,729 | 0,747 |
| FewRel zero-shot 10-way | 0,675 | 0,772 |
| FewRel zero-shot 15-way | 0,550 | 0,645 |
| CrossNER (tipado de entidades) | 0,574 | 0,593 |
| Conversaciones plantilla exactas (de 400) | 121 | 317 |
| Conversaciones de negocio naturales exactas (de 212) | 19 | 45 |
| Precision en textos cortos reservados | referencia | +17 puntos a igual recall; 89 hechos falsos menos por 100 textos |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a un encoder de extraccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 380M parametros en fp16 el peso ronda los 0,76 GB y en int8 unos 0,38 GB, aunque el repositorio completo ocupa 17,4 GB por incluir multiples grafos y artefactos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del encoder base, aunque no se confirma en la model card.
- Opciones de despliegue: onnxruntime (requerido), con dependencias `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`; el paquete `kniv_v8` se incluye en el repositorio y se anade al Python path.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rol | Licencia |
|---|---|---|---|---|---|
| kniv-v8-xlarge-u-en | UltraBERT-380M | 380M | 1.024 subwords | Teacher | Apache-2.0 |
| kniv-v8-xlarge-d-en | deberta-v3-large | no disponible | no disponible | Teacher | Apache-2.0 |
| kniv-v8-large-en | ModernBERT-base | no disponible | no disponible | Estudiante destilado | Apache-2.0 |
| kniv-v8-medium-en | ettin-encoder-68m | 68M | no disponible | Estudiante destilado | Apache-2.0 |
| kniv-v8-small-en | ettin-encoder-32m | 32M | no disponible | Estudiante destilado | Apache-2.0 |
| kniv-v8-tiny-en | ettin-encoder-17m | 17M | no disponible | Estudiante destilado | Apache-2.0 |

Segun la model card, xlarge-u es el mas fuerte de los dos docentes en tipos de entidad nuevos y en FewRel, y lee ventanas mas largas que xlarge-d (1.024 subwords). No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el resto de idiomas queda fuera de alcance.
- No debe usarse para actuar sobre hechos extraidos sin revision en decisiones medicas, legales, financieras o de empleo sobre personas.
- No debe usarse para perfilado de individuos sin su consentimiento.
- Riesgo de alucinacion o de extraccion de hechos falsos: la propia model card reporta 89 hechos falsos menos por 100 textos frente a v7.1, lo que implica que aun se producen errores.
- El modelo v7 (`kniv_v7`) no ejecuta modelos v8 y omitiria el verificador; es necesario usar el paquete `kniv_v8`.
- La ventana de 1.024 subwords limita el analisis de documentos largos a procesamiento por ventanas.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones de uso responsable de la model card deben respetarse.
- El repositorio es grande (17,4 GB), lo que puede encarecer el despliegue y el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Version anterior: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Docente alternativo: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Estudiante large: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Estudiante medium: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Estudiante small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Estudiante tiny: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Organizacion: https://huggingface.co/dragonscale-ai
