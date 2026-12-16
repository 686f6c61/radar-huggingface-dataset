# dragonscale-ai/kniv-v8-large-en

## Resumen

kniv-v8-large-en es un encoder multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina un análisis lingüístico completo con una capa de extracción de conocimiento. Está construido sobre el encoder ModernBERT-base de AnswerDotAI y se distribuye en formato ONNX con cuantizaciones fp16 e int8, con una ventana de entrada de hasta 1.024 subwords.

El modelo resuelve dos problemas en una sola pasada: por un lado, el análisis lingüístico clásico (POS tagging, morfología, lemas, NER, árboles de dependencias, roles semánticos, actos de diálogo, sentimiento y correferencia); por otro, la extracción de entidades y relaciones definidas por el usuario en tiempo de inferencia sin necesidad de fine-tuning, además de hechos libres de esquema (subject, predicate, object). La novedad de la versión v8 es un verificador de hechos que relee cada hecho candidato en su contexto para decidir si el texto lo afirma y asignar polaridad y modalidad.

Es relevante porque permite construir memoria de agentes, grafos de conocimiento y analítica documental sobre texto en inglés con un único modelo compacto y licencia Apache-2.0, sin entrenar extractores específicos por dominio. Esta variante "large" es un estudiante destilado de los dos profesores xlarge de la familia v8 (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multi-tarea (ModernBERT-base) con verificador de hechos |
| Parametros totales | no disponible (modelo base: ModernBERT-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 1.024 subwords por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 8,3 GB, incluye tokenizer, settings y paquete Python `kniv_v8`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea basado en answerdotai/ModernBERT-base, con una ventana de entrada de hasta 1.024 subwords. Sobre el encoder se añaden cabezas para la capa lingüística (POS, morfología, lemas, NER, parsing de dependencias, roles semánticos, clasificación de actos de diálogo, sentimiento por oración y correferencia) y la capa de conocimiento (extracción de entidades y relaciones a partir de un esquema proporcionado en inferencia, más hechos libres de esquema decodificados desde la capa lingüística). La versión v8 incorpora un verificador de hechos que relee cada hecho candidato en su contexto, decide si el texto lo afirma y fija polaridad y modalidad.

El entrenamiento de esta variante large es de destilación: la capa de conocimiento y el verificador aprendieron de los dos profesores v8, kniv-v8-xlarge-u-en (UltraBERT-380M) y kniv-v8-xlarge-d-en (deberta-v3-large). La versión documentada es kniv v8.1.1 (checkpoint `modernbert-base-v8f3t`, verificador `modernbert-base-v8f3t-ver3biz`, runtime 2026-12-10, modelos 2026-12-06), que reexporta los modelos v8.0 del 2026-11-28. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Análisis lingüístico completo en inglés: POS tagging, morfología, lematización, NER, parsing de dependencias, etiquetado de roles semánticos, actos de diálogo y sentimiento por oración, y resolución de correferencia.
- Extracción de entidades y relaciones definidas por el usuario en tiempo de inferencia (nombre de entidad y nombre de relación con descripción opcional), sin fine-tuning.
- Hechos libres de esquema (subject, predicate, object) decodificados desde la capa lingüística, que el verificador filtra y mapea a la relación conocida más cercana.
- Verificador de hechos: relee cada hecho candidato en su contexto, decide si el texto lo afirma y asigna polaridad, modalidad, titular (holder) y tiempo.
- Modelado de conversaciones: cada hablante se trata como una entidad, de modo que "I live in Berlin" produce el hecho (user, lives in, Berlin).
- Soporte de extracción orientada a memoria de agentes y grafos de conocimiento.
- Capacidad zero-shot para relaciones nuevas.
- No se documenta soporte de tool calling, capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Memoria conversacional de agentes: el modelo procesa turnos etiquetados por hablante y extrae hechos como (user, lives in, Berlin) con polaridad y modalidad, lo que permite mantener un almacén estructurado de preferencias y datos del usuario entre sesiones sin esquema fijo.
- Construcción de grafos de conocimiento: a partir de documentos en inglés se extraen entidades y relaciones definidas por el usuario (por ejemplo, "employer" o "lives in") y hechos libres de esquema, que se insertan directamente como triples en un grafo.
- Analítica documental y búsqueda: la combinación de NER, roles semánticos y verificación de hechos permite indexar documentos por entidades y afirmaciones verificadas, útil para recuperación aumentada con filtros factuales.
- Verificación de afirmaciones en pipelines de contenido: el verificador relee cada hecho candidato en su contexto y decide si el texto lo afirma, lo que sirve para marcar afirmaciones no sustentadas en resúmenes o borradores generados.
- Procesamiento de conversaciones de negocio: la model card reporta resultados exactos en 96 de 212 conversaciones naturales de negocio, lo que lo hace adecuado para extraer hechos de transcripciones de atención al cliente o ventas.
- Análisis lingüístico para preprocesado de NLP: POS, lemas, dependencias y correferencia en una sola pasada con ventana de 1.024 subwords, útil como capa de features para sistemas posteriores de clasificación o resumen.
- Extracción zero-shot en dominios nuevos: al definir relaciones y tipos de entidad en inferencia, se puede desplegar sobre un dominio sin datos etiquetados propios (la model card reporta FewRel zero-shot 5-way de 0,852).

## Benchmarks y rendimiento

La model card reporta comparaciones frente a kniv-v7-large-en (v7.1.2), el modelo del mismo tamaño de la versión anterior:

| Metrica | kniv-v7-large-en (v7.1.2) | kniv-v8-large-en |
|---|---|---|
| Precisión en textos cortos held-out (a igual recall) | referencia | +17 puntos; 204 hechos falsos menos por cada 100 textos |
| CoNLL04 (entidades gold) | 0,265 | 0,429 |
| FewRel zero-shot (5-way) | 0,798 | 0,852 |
| Conversaciones plantilla exactas | 48 de 400 | 231 de 400 |
| Conversaciones naturales de negocio exactas | 5 de 212 | 96 de 212 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparativas con modelos externos a la familia kniv.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 8,3 GB e incluye grafos ONNX en fp16 e int8, tokenizer, settings y el paquete `kniv_v8`; el peso en memoria de inferencia depende de la cuantización elegida y del número de cabezas cargadas.
- GPU recomendadas: no disponible. Al tratarse de un encoder de tamaño base (ModernBERT-base) con ventana de 1.024 subwords, es previsible que quepa en GPU de consumo, pero la información proporcionada no especifica modelos concretos.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: el modelo se ejecuta con `onnxruntime` (instalación: `pip install onnxruntime tokenizers numpy huggingface_hub`), cargando el paquete `kniv_v8` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v8-large-en | ModernBERT-base | estudiante destilado | 1.024 subwords | Apache-2.0 | Hugging Face (ONNX) |
| kniv-v8-medium-en | ettin-encoder-68m | estudiante destilado | no disponible | no disponible en la información | Hugging Face |
| kniv-v8-xlarge-d-en | deberta-v3-large | profesor | no disponible | no disponible en la información | Hugging Face |
| kniv-v8-xlarge-u-en | UltraBERT-380M | profesor | no disponible | no disponible en la información | Hugging Face |
| kniv-v7-large-en | no disponible | versión anterior (v7.1.2) | no disponible | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de extracción de información ajenos a la familia kniv.

## Limitaciones y advertencias

- Solo soporta inglés; el resto de idiomas queda fuera del alcance declarado.
- No debe usarse para actuar sobre hechos extraídos sin revisión en decisiones médicas, legales, financieras o de empleo que afecten a personas.
- No debe emplearse para perfilar individuos sin su consentimiento.
- Riesgo de alucinación: aunque el verificador de hechos relee cada candidato en su contexto, la model card reporta 96 de 212 conversaciones naturales exactas, lo que implica errores residuales en la extracción.
- La ventana de 1.024 subwords limita el análisis a fragmentos; los documentos largos requieren troceado y gestión de correferencia entre ventanas.
- El paquete `kniv_v7` no ejecuta modelos v8 (se saltaría el verificador); es necesario usar `kniv_v8`. Ambos paquetes pueden cargarse en el mismo proceso.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Profesor kniv-v8-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor kniv-v8-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Versión anterior kniv-v7-large-en: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- kniv-v8-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- kniv-v8-small-en: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- kniv-v8-medium-en: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Organización Dragonscale: https://huggingface.co/dragonscale-ai
