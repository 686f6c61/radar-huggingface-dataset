# dragonscale-ai/kniv-v8-medium-en

## Resumen

kniv-v8-medium-en es un encoder multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina análisis lingüístico completo con extracción de conocimiento estructurado. Está construido sobre jhu-clsp/ettin-encoder-68m, un encoder ModernBERT de 68 millones de parámetros, y se distribuye en formato ONNX con cuantizaciones fp16 e int8. Su ventana de entrada es de hasta 1.024 subwords por ventana.

El modelo resuelve dos capas de análisis en un único pase: una capa lingüística (POS tagging, morfología, lematización, NER, parsing de dependencias, roles semánticos, coreference, sentimiento y actos de diálogo) y una capa de conocimiento que extrae entidades y relaciones definidas en tiempo de inferencia sin necesidad de fine-tuning, además de hechos sin esquema (subject, predicate, object). La novedad principal de v8 es un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma, junto con su polaridad, modalidad, titular y tiempo.

Es relevante porque permite construir memoria de agente, grafos de conocimiento y pipelines de analítica documental en inglés con un modelo pequeño (68M) que cabe en CPU y GPU de consumo, sin entrenar extractores específicos por dominio. Esta versión medium es un estudiante destilado de los dos profesores xlarge de la familia v8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (ModernBERT, base ettin-encoder-68m) con verificador de hechos |
| Parametros totales | 68M (modelo base jhu-clsp/ettin-encoder-68m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 1.024 subwords por ventana |
| Tipos de cuantizacion | fp16, int8 (ONNX cuantizado) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos exportados, tokenizer y settings incluidos en el repo) |
| Tamano del repo | 4,2 GB |
| Pipeline HF | token-classification |
| Version | kniv v8.1.1 (modelo ettin-68m-v8f3t, verificador ettin-68m-v8f3t-ver3biz) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-cabeza (ModernBERT de 68M de parámetros) que produce simultáneamente múltiples salidas supervisadas: etiquetado POS, morfología, lemas, NER, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y coreference. Sobre esa capa lingüística se añade una capa de conocimiento que decodifica entidades de los tipos indicados en inferencia, hechos para relaciones nombradas (nombre más descripción opcional), y hechos sin esquema (subject, predicate, object) derivados directamente de la capa lingüística, mapeados después a la relación conocida más cercana.

El verificador de hechos (nuevo en v8) relee cada hecho candidato en su contexto y decide si el texto lo afirma, asignando polaridad y modalidad. La versión medium es un estudiante destilado: su capa de conocimiento y su verificador aprendieron de los dos profesores v8 (kniv-v8-xlarge-u-en sobre UltraBERT-380M y kniv-v8-xlarge-d-en sobre deberta-v3-large). La capa lingüística y el encoder se mantienen respecto a v7.1.2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Análisis lingüístico: part of speech, morfología, lematización, NER, parsing de dependencias, etiquetado de roles semánticos, coreference, sentimiento y clasificación de acto de diálogo por oración.
- Extracción de entidades con tipos definidos en tiempo de inferencia (zero-shot, sin fine-tuning).
- Extracción de relaciones nombradas en tiempo de inferencia, con nombre y descripción opcional.
- Hechos sin esquema (subject, predicate, object) decodificados de la capa lingüística, sin necesidad de esquema de relaciones.
- Verificación de hechos: relee cada candidato en contexto y determina polaridad, modalidad, titular y tiempo.
- Modelado de conversaciones: cada hablante es una entidad, de modo que "I live in Berlin" produce (user, lives in, Berlin).
- Memoria conversacional y de agente: los hechos extraídos pueden alimentar memoria de agente o grafos de conocimiento.
- Soporte de texto en inglés hasta 1.024 subwords por ventana.
- No dispone de capacidades de generación de texto, visión, audio ni tool calling; es un encoder de análisis, no un modelo generativo.

## Casos de uso

- Memoria de agente conversacional: en un asistente multi-turno, el modelo extrae hechos del estilo (user, lives in, Berlin) con polaridad y tiempo, lo que permite mantener un perfil de usuario persistente sin esquema predefinido.
- Construcción de grafos de conocimiento: a partir de documentos en inglés, se definen tipos de entidad y relaciones en inferencia y se obtienen tripletas verificadas listas para cargar en un grafo.
- Búsqueda y analítica documental: extracción de entidades, relaciones y hechos sin esquema para indexar corpus y responder consultas estructuradas sobre el contenido.
- Verificación de afirmaciones: el verificador relee cada hecho candidato en su contexto y decide si el texto lo afirma, útil para pipelines de fact-checking sobre fuentes en inglés.
- Análisis lingüístico para NLP downstream: POS, lemas, dependencias, roles semánticos y coreference en un solo pase, como preprocesado para sistemas de extracción o resumen.
- Análisis de conversaciones de negocio: clasificación de actos de diálogo, sentimiento por oración y extracción de hechos en conversaciones naturales (la model card reporta 47 de 212 conversaciones de negocio naturales exactas en v8 frente a 8 en v7.1).
- Extracción de entidades y relaciones zero-shot en dominios nuevos: al definir tipos y relaciones en inferencia, no requiere fine-tuning por dominio, adecuado para prototipado rápido.

## Benchmarks y rendimiento

La model card reporta comparativas frente a kniv-v7-medium-en (v7.1.2) del mismo tamaño:

| Metrica | v7.1 medium | v8 medium |
|---|---|---|
| Precision en textos cortos held-out (a igual recall) | referencia | +16 puntos, 345 hechos falsos menos por 100 textos |
| CoNLL04 (con entidades gold) | 0,136 | 0,389 |
| FewRel zero-shot (5-way) | 0,749 | 0,785 |
| Conversaciones plantilla exactas | 65 de 400 | 162 de 400 |
| Conversaciones de negocio naturales exactas | 8 de 212 | 47 de 212 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un encoder de 68M parámetros, la inferencia en fp16 requiere aproximadamente 0,2-0,5 GB de VRAM; en int8, menos de 0,3 GB. El tamaño del repo (4,2 GB) incluye múltiples grafos ONNX exportados, no solo los pesos de un único modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU con onnxruntime.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; en CPU es viable para cargas moderadas.
- Opciones de despliegue: onnxruntime (dependencia principal), con el paquete Python kniv_v8 incluido en el repositorio; se instala con pip install onnxruntime tokenizers numpy huggingface_hub.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| kniv-v8-medium-en | 68M | 1.024 subwords | Análisis lingüístico + extracción de conocimiento multi-tarea | Apache-2.0 |
| kniv-v8-small-en | 32M (ettin-encoder-32m) | no disponible | Estudiante destilado, mismas tareas | Apache-2.0 |
| kniv-v8-large-en | ModernBERT-base | no disponible | Estudiante destilado, mismas tareas | Apache-2.0 |
| kniv-v8-xlarge-d-en | deberta-v3-large | no disponible | Profesor, mismas tareas | Apache-2.0 |
| kniv-v8-xlarge-u-en | UltraBERT-380M | no disponible | Profesor, mismas tareas | Apache-2.0 |

La comparativa natural es dentro de la propia familia kniv v8, ya que no se dispone de información sobre modelos externos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas.
- No debe usarse para actuar sobre hechos extraídos sin revisión en contextos donde los errores importan (decisiones médicas, legales, financieras o de empleo sobre personas).
- No debe usarse para perfilar individuos sin su consentimiento.
- Riesgo de alucinación en la extracción de hechos: aunque el verificador reduce falsos positivos, la model card reporta 345 hechos falsos menos por 100 textos frente a v7.1, lo que implica que aún existen hechos falsos.
- Limitación de ventana: 1.024 subwords por ventana, lo que obliga a trocear documentos largos.
- Es un encoder de análisis, no un modelo generativo: no produce texto libre ni respuestas conversacionales.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos antes de producción.
- La versión v8 requiere el paquete kniv_v8; kniv_v7 no ejecuta modelos v8 (omitiría el verificador).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Versión anterior: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Profesor xlarge-d: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Profesor xlarge-u: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Hermano tiny: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Hermano small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Hermano large: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
