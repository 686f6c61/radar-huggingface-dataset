# dragonscale-ai/kniv-v8-medium-en

## Resumen

kniv-v8-medium-en es un codificador transformer multitarea en inglés desarrollado por Dragonscale (dragonscale-ai) para análisis lingüístico completo y extracción de conocimiento. Se construye sobre el encoder jhu-clsp/ettin-encoder-68m (68 millones de parámetros) y se distribuye en formato ONNX con cuantizaciones fp16 e int8. Su función principal es convertir texto y conversaciones en estructuras de información: entidades, relaciones, hechos con polaridad, modalidad, titular y tiempo, además de una capa lingüística completa (POS, morfología, lemas, dependencias, roles semánticos, actos de diálogo, sentimiento y correferencia).

La relevancia de esta versión v8 radica en dos novedades: un verificador de hechos que relee cada hecho candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, y la extracción de hechos sin esquema (sujeto, predicado, objeto) decodificados directamente de la capa lingüística. El modelo permite nombrar tipos de entidad y relaciones en tiempo de inferencia sin reentrenamiento, o bien obtener hechos libres de esquema. Está pensado para memoria de agentes, grafos de conocimiento, búsqueda y analítica documental.

Este modelo medium es un estudiante destilado de dos profesores v8 de mayor tamaño (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en). Forma parte de una familia de seis tamaños, desde tiny (17M) hasta xlarge. La versión v8.0 se publicó el 28 de noviembre de 2026 bajo licencia Apache-2.0, solo para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (ModernBERT, base ettin-encoder-68m) con verificador de hechos |
| Parametros totales | 68 millones (encoder base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.024 subwords por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 3,0 GB, incluye tokenizer, settings y paquete Python kniv_v8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multitarea construido sobre ettin-encoder-68m, una arquitectura de tipo ModernBERT. Sobre el encoder se superponen cabeceras para las distintas tareas: etiquetado gramatical (POS y morfología), lematización, reconocimiento de entidades nombradas, parsing de dependencias, etiquetado de roles semánticos, clasificación de actos de diálogo y sentimiento por oración, y resolución de correferencia. La capa de conocimiento extrae entidades y relaciones definidas por el usuario en inferencia, y genera hechos con polaridad, modalidad, titular y tiempo.

La versión v8 mantiene el encoder y la capa lingüística de v7.1 y reentrena la capa de conocimiento. El modelo medium es un estudiante destilado: su capa de conocimiento y su verificador aprendieron de los dos profesores v8 xlarge. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. La innovación técnica destacable es el verificador de hechos, que relee cada hecho candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, junto con la extracción de hechos sin esquema que se mapean a la relación conocida más cercana.

## Capacidades

- Análisis lingüístico completo: part of speech, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, actos de diálogo y sentimiento por oración, y correferencia.
- Extracción de entidades y relaciones definidas por el usuario en tiempo de inferencia, sin fine-tuning.
- Extracción de hechos sin esquema (sujeto, predicado, objeto) decodificados de la capa lingüística.
- Verificación de hechos: decide si el texto afirma cada hecho candidato y fija polaridad y modalidad.
- Atribución de hechos con titular y tiempo; en conversaciones cada hablante es una entidad (por ejemplo, "I live in Berlin" produce `(user, lives in, Berlin)`).
- Soporte de conversaciones multiturno con etiquetado de hablante.
- Capacidades orientadas a memoria de agentes y memoria conversacional.
- No soporta otros idiomas distintos del inglés.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa turnos con etiqueta de hablante y extrae hechos atribuidos a cada interlocutor, lo que permite mantener una memoria estructurada de lo dicho en la conversación sin esquema previo.
- Construcción de grafos de conocimiento: a partir de texto en prosa, extrae entidades y relaciones definidas por el usuario y genera tripletas con polaridad y modalidad, listas para poblar un grafo.
- Búsqueda y analítica documental: la capa lingüística (POS, dependencias, roles semánticos) permite indexar documentos con estructura gramatical y semántica para consultas avanzadas.
- Verificación de hechos en pipelines editoriales: el verificador relee cada hecho candidato en su contexto y determina si el texto lo afirma, útil para control de calidad de resúmenes y extracciones.
- Análisis de sentimiento y actos de diálogo por oración: adecuado para monitorización de conversaciones y clasificación de intenciones en atención al cliente.
- Extracción de información en dominios con esquema propio: al nombrar tipos de entidad y relaciones en inferencia, se adapta a dominios como negocios o conversaciones comerciales sin reentrenar (la model card reporta exactitud en 47 de 212 conversaciones de negocios naturales).
- Procesamiento de textos cortos con alta precisión: la model card indica 16 puntos más de precisión en textos cortos retenidos respecto a v7.1 medium con el mismo recall, con 345 hechos falsos menos por cada 100 textos.

## Benchmarks y rendimiento

| Benchmark | kniv-v8-medium-en | kniv-v7-medium-en (v7.1.2) |
|---|---|---|
| CoNLL04 (con entidades gold) | 0,389 | 0,136 |
| FewRel zero-shot (5-way) | 0,785 | 0,749 |
| Conversaciones plantilladas exactas | 162 de 400 | 65 de 400 |
| Conversaciones de negocios naturales exactas | 47 de 212 | 8 de 212 |
| Hechos falsos por 100 textos | 345 menos que v7.1 medium | referencia |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder base tiene 68 millones de parámetros; en fp16 ocupa aproximadamente 0,14 GB de pesos, y en int8 alrededor de 0,07 GB. El repositorio completo ocupa 3,0 GB por incluir todas las variantes y el paquete Python.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe en RTX 4090, RTX 3090, RTX 4060 y GPUs de gama media, e incluso puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, y en CPU con onnxruntime.
- Opciones de despliegue: onnxruntime (dependencia declarada), con el paquete kniv_v8 incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder ONNX de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v8-medium-en | 68M | 1.024 subwords | Extracción de información multitarea | Apache-2.0 | Hugging Face |
| kniv-v8-small-en | 32M | no disponible | Extracción de información multitarea (destilado) | Apache-2.0 | Hugging Face |
| kniv-v8-large-en | ModernBERT-base | no disponible | Extracción de información multitarea (destilado) | Apache-2.0 | Hugging Face |
| kniv-v8-xlarge-u-en | UltraBERT-380M | no disponible | Extracción de información multitarea (profesor) | Apache-2.0 | Hugging Face |
| kniv-v8-xlarge-d-en | deberta-v3-large | no disponible | Extracción de información multitarea (profesor) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no está diseñado para otros idiomas.
- No debe usarse para actuar sobre hechos extraídos sin revisión en contextos donde los errores importan (decisiones médicas, legales, financieras o de empleo sobre personas).
- No debe emplearse para perfilado de individuos sin su consentimiento.
- Riesgo de alucinación y de hechos falsos: aunque v8 reduce los hechos falsos respecto a v7.1, la model card reporta 345 hechos falsos menos por cada 100 textos, lo que implica que sigue habiendo falsos positivos.
- La ventana de contexto está limitada a 1.024 subwords por ventana.
- El paquete kniv_v7 no ejecuta modelos v8 (se saltaría el verificador); es necesario usar kniv_v8.
- No se especifican sesgos conocidos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base ettin-encoder-68m.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Versión anterior: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Profesor xlarge-u: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor xlarge-d: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Modelo tiny: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Modelo small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Modelo large: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
