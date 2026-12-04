# dragonscale-ai/kniv-v8-xlarge-d-en

## Resumen

kniv-v8-xlarge-d-en es un codificador transformer multi-tarea en ingles desarrollado por Dragonscale (dragonscale-ai) que combina un analisis linguistico completo con una capa de extraccion de conocimiento. Se construye sobre microsoft/deberta-v3-large como modelo base y se distribuye como grafos ONNX con un paquete Python propio (`kniv_v8`). Resuelve el problema de extraer entidades, relaciones y hechos verificados de texto y conversaciones sin necesidad de ajuste fino por esquema: el usuario nombra sus tipos de entidad y relaciones en inferencia, o no nombra ninguno y obtiene hechos sin esquema.

La version v8 incorpora dos novedades tecnicas: un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, y la extraccion de hechos sin esquema (sujeto, predicado, objeto) decodificados desde la capa linguistica. Este modelo es uno de los dos profesores de la familia v8 y rinde mejor que cualquier otro modelo v8 en conversaciones de negocio con plantilla (343 de 400 exactas).

La relevancia actual reside en su uso para memoria de agentes, grafos de conocimiento, busqueda y analitica documental, con licencia Apache-2.0 y soporte de cuantizacion fp16 e int8. El contexto de entrada esta limitado a 512 subwords por ventana y el modelo solo procesa ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (DeBERTa-v3-large) con verificador de hechos |
| Parametros totales | no disponible (base DeBERTa-v3-large, aproximadamente 435M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 subwords por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer y paquete Python `kniv_v8` |
| Version | kniv v8.0 (`deberta-v3-large-v8p3-d123t-span`, verificador `deberta-v3-large-v8p3-d123-ver3g`), 2026-11-28 |
| Modelo base | microsoft/deberta-v3-large |
| Tamano del repositorio | 14.9 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea derivado de DeBERTa-v3-large. Sobre el encoder se superponen dos capas funcionales: una capa linguistica que produce etiquetado gramatical, morfologia, lemas, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por oracion, y correferencia; y una capa de conocimiento que extrae entidades de los tipos indicados, hechos para las relaciones indicadas (nombre mas descripcion opcional) y, para cada hecho, su polaridad, modalidad, titular y tiempo. En una conversacion cada hablante es una entidad, de modo que "I live in Berlin" produce el hecho (user, lives in, Berlin).

La novedad de v8 es el verificador de hechos, que relee cada candidato en su contexto, decide si el texto lo afirma y fija polaridad y modalidad, junto con la extraccion de hechos sin esquema a partir de la capa linguistica. Los detalles de composicion del dataset de entrenamiento, numero de tokens y uso de RLHF o DPO no estan disponibles en la informacion proporcionada. Respecto a v7.1, la capa linguistica se mantiene y solo se reentrena la capa de conocimiento.

## Capacidades

- Analisis linguistico completo: part of speech, morfologia, lematizacion, entidades nombradas, arboles de dependencia, roles semanticos, acto de dialogo y sentimiento por oracion, y correferencia.
- Extraccion de entidades y relaciones definidas por el usuario en inferencia, sin ajuste fino.
- Extraccion de hechos sin esquema (sujeto, predicado, objeto) sin necesidad de definir relaciones.
- Verificacion de hechos: cada candidato se relee en contexto y se le asigna polaridad y modalidad.
- Atribucion de hechos con titular y tiempo, util para memoria conversacional.
- Extraccion de hechos en conversaciones multi-turno, tratando a cada hablante como entidad.
- Salida en formato token-classification y estructuras de hechos consumibles por codigo.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa los turnos de una conversacion y extrae hechos como (user, lives in, Berlin) con polaridad y modalidad, lo que permite construir una memoria estructurada del usuario sin definir un esquema previo.
- Construccion de grafos de conocimiento: a partir de documentos en ingles, se nombran los tipos de entidad y las relaciones de interes y se obtienen tripletas listas para poblar un grafo, con verificacion para descartar hechos no afirmados por el texto.
- Analitica documental: el analisis linguistico por oracion (POS, dependencias, roles semanticos, sentimiento) permite enriquecer documentos con anotaciones estructuradas para busqueda y clasificacion.
- Extraccion de informacion en atencion al cliente: con conversaciones de negocio plantilladas el modelo es exacto en 343 de 400 casos, lo que lo hace adecuado para extraer datos de contacto, ubicacion o empresa del cliente en flujos guiados.
- Verificacion de hechos en pipelines de datos: el verificador relee cada candidato en su contexto y descarta los que el texto no afirma, reduciendo falsos positivos en la ingesta de informacion.
- Analisis de sentimiento y actos de dialogo: la capa linguistica clasifica sentimiento y acto de dialogo por oracion, util para monitorizacion de conversaciones y control de calidad.
- Enriquecimiento para busqueda semantica: las entidades y hechos extraidos pueden indexarse junto al texto para mejorar la recuperacion y el filtrado por relaciones.

## Benchmarks y rendimiento

| Benchmark | kniv-v8-xlarge-d-en | kniv-v7-xlarge-d-en (v7.1.2) |
|---|---|---|
| CoNLL04 (entidades gold) | 0.525 | 0.429 |
| CoNLL04 (end to end) | 0.407 | 0.330 |
| Conversaciones de negocio con plantilla (exactas) | 343 / 400 | 146 / 400 |
| Conversaciones de negocio naturales (exactas) | 67 / 212 | 9 / 212 |
| Precision en textos cortos held-out (a recall de v7.1) | +24 puntos, 154 falsos hechos menos por 100 textos | referencia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 14.9 GB e incluye grafos ONNX en fp16 e int8; la variante int8 reduce el peso del encoder respecto a fp16.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de encoder (DeBERTa-v3-large, aproximadamente 435M parametros) es plausible su ejecucion en GPU consumer, pero no se confirma.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (dependencia declarada), con el paquete `kniv_v8` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v8-xlarge-d-en | no disponible (base DeBERTa-v3-large) | 512 subwords | Encoder multi-tarea con verificador de hechos | Apache-2.0 | Hugging Face |
| kniv-v8-xlarge-u-en | no disponible (base UltraBERT-380M) | no disponible | Profesor v8, encoder multi-tarea | no disponible | Hugging Face |
| kniv-v8-large-en | no disponible (base ModernBERT-base) | no disponible | Estudiante destilado v8 | no disponible | Hugging Face |
| kniv-v7-xlarge-d-en | no disponible (base DeBERTa-v3-large) | 512 subwords | Version anterior, sin verificador | no disponible | Hugging Face |

La comparativa con modelos de extraccion de informacion de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa ingles; el resto de idiomas queda fuera de alcance.
- Contexto limitado a 512 subwords por ventana, lo que obliga a segmentar documentos largos.
- Riesgo de alucinacion en la extraccion de hechos: aunque el verificador reduce falsos positivos, no se garantiza exactitud total.
- No debe usarse para actuar sobre hechos extraidos sin revision en dominios donde los errores importan (medico, legal, financiero o decisiones laborales sobre personas).
- No debe usarse para perfilado de individuos sin su consentimiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base DeBERTa-v3-large.
- El paquete `kniv_v7` no ejecuta modelos v8 (se saltaria el verificador); es necesario usar `kniv_v8`.
- Los sesgos conocidos del modelo no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Version anterior: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- kniv-v8-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- kniv-v8-small-en: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- kniv-v8-medium-en: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- kniv-v8-large-en: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- kniv-v8-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Organizacion: https://huggingface.co/dragonscale-ai
