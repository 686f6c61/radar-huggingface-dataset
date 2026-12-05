# dragonscale-ai/kniv-v7-xlarge-u-en

## Resumen

kniv-v7-xlarge-u-en es un encoder transformer multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina un analizador lingüístico completo con un extractor de conocimiento guiado por esquema definido en tiempo de inferencia. Se construye sobre el encoder dmis-lab/UltraBERT-380M y suma 485 millones de parámetros, con ventanas de hasta 512 palabras (1.024 subtokens). Su función principal es convertir texto en estructuras reutilizables: árboles de dependencias, roles semánticos, entidades, correferencias y hechos con polaridad, modalidad, portador y tiempo, lo que lo hace idóneo para memoria de agentes y grafos de conocimiento.

El modelo se distribuye exclusivamente en formato ONNX (fp16 e int8) junto con el tokenizador, la configuración y el paquete Python `kniv_v7`, de modo que no requiere dependencias externas para ejecutarse. Es la variante "teacher" de la familia kniv v7 junto a kniv-v7-xlarge-d-en (basada en deberta-v3-large); esta versión prioriza el rendimiento zero-shot en tipos de entidad y relación nuevos, la extracción de memoria conversacional y ventanas más largas.

Resulta relevante para pipelines de extracción de información en producción porque evita el ajuste fino por esquema: el usuario declara las relaciones y entidades en la llamada y el modelo extrae los hechos correspondientes, incluyendo la atribución por hablante en conversaciones ("I live in Berlin" produce el hecho `(user, lives in, Berlin)`). La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (base UltraBERT-380M) |
| Parámetros totales | 485M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (1.024 subtokens) |
| Tipos de cuantización | fp16, int8 (ONNX) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos fp16 e int8), tokenizer y configuración incluidos en el repo |
| Versión | kniv v7.1.2 (`ultrabert-380m-v7b8ev`), 2026-11-13 |
| Tamaño del repositorio | 13,4 GB |
| Pipeline declarado | token-classification |

## Arquitectura y entrenamiento

Se trata de un encoder transformer multi-tarea derivado de dmis-lab/UltraBERT-380M, con 485M de parámetros, que resuelve simultáneamente varias cabeceras de token-classification y text-classification: etiquetado morfosintáctico (POS y morfología), lematización, reconocimiento de entidades, parsing de dependencias, etiquetado de roles semánticos, resolución de correferencia, clasificación de acto de diálogo y sentimiento por oración, y extracción de relaciones a nivel de documento. La capa de conocimiento añade extracción de entidades y hechos contra un esquema declarado en inferencia, con anotación de polaridad, modalidad, portador y tiempo por cada hecho.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona una variante destilada de la familia (kniv-v7-tiny/small/medium/large) que actúa como estudiante respecto a los modelos teacher, lo que sugiere un pipeline de destilación para las versiones pequeñas, aunque no se detalla el procedimiento. El modelo se publica como grafos ONNX optimizados en fp16 e int8, lo que indica un enfoque claro hacia el despliegue en producción sin framework de entrenamiento.

## Capacidades

- Análisis lingüístico completo en inglés: part-of-speech, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, correferencia, acto de diálogo y sentimiento por oración.
- Extracción de conocimiento guiada por esquema: entidades de los tipos indicados por el usuario y hechos para las relaciones indicadas (nombre más descripción opcional).
- Anotación de cada hecho con polaridad, modalidad, portador y tiempo.
- Extracción de memoria conversacional: cada hablante se trata como entidad, permitiendo construir memoria de agente a partir de diálogos.
- Extracción de relaciones a nivel de documento (DocRED/Re-DocRED), incluyendo modo end-to-end.
- Capacidades zero-shot para tipos de entidad y relación no vistos durante el entrenamiento (CrossNER, FewRel).
- Clasificación de sentimiento y acto de diálogo a nivel de oración.
- Soporte de cuantización int8 y fp16 para despliegue.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es un encoder de análisis y extracción, no un modelo generativo.

## Casos de uso

- Memoria de agentes conversacionales: procesar cada turno con el modelo para extraer hechos atribuidos al hablante (`(user, lives in, Berlin)`) y persistirlos en una base de datos de memoria estructurada, aprovechando la ventana de 512 palabras para cubrir conversaciones de varios turnos por llamada.
- Construcción de grafos de conocimiento: definir un esquema de entidades y relaciones propio y extraer tripletas con polaridad y tiempo directamente del texto, sin ajuste fino, para alimentar un almacén tipo Neo4j o similar.
- Análisis de documentos y búsqueda semántica: enriquecer pasajes con dependencias, roles semánticos y entidades para indexación y recuperación basada en estructuras lingüísticas, no solo en embeddings.
- Extracción de información en pipelines de noticias o informes: identificar entidades y relaciones a nivel de documento (Re-DocRED) y resolver correferencias para consolidar menciones de una misma entidad.
- Análisis de sentimiento y actos de diálogo en atención al cliente: clasificar cada oración por sentimiento y tipo de acto para enrutar tickets o medir satisfacción en transcripciones.
- Anotación asistida de corpus lingüísticos: generar automáticamente capas UPOS, dependencias, roles semánticos y correferencia sobre textos en inglés para revisión humana en proyectos de anotación.
- Verificación de hechos y control de calidad documental: usar la anotación de polaridad y modalidad para distinguir afirmaciones negadas o hipotéticas de hechos confirmados antes de incorporarlos a una base de conocimiento.
- Preprocesamiento para RAG: extraer hechos estructurados de los documentos fuente para complementar la recuperación vectorial con consultas sobre relaciones y entidades.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT (test) | UPOS accuracy | 0,978 |
| Dependency parsing | UD English EWT (test) | LAS | 0,927 |
| Named entity recognition | OntoNotes 5.0 (test) | span F1 | 0,860 |
| Semantic role labeling | PropBank EWT (test) | end-to-end argument F1 | 0,797 |
| Coreference resolution | LitBank (test) | CoNLL F1 | 0,709 |
| Document-level relation extraction | Re-DocRED (test) | F1 (gold entities) | 0,728 |
| Document-level relation extraction | Re-DocRED (test) | F1 (end to end) | 0,616 |
| Zero-shot relation classification | FewRel (15 unseen) | macro F1, m=5 | 0,729 |
| Zero-shot NER | CrossNER (test) | span F1, media de 4 dominios | 0,580 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de la misma categoría.

## Requisitos de hardware

- El repositorio ocupa 13,4 GB, pero el modelo tiene 485M parámetros: en fp16 los pesos rondan 1 GB y en int8 aproximadamente 0,5 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 con batch moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. Para int8 puede ejecutarse incluso en CPU con latencias aceptables.
- Cabe en GPU de consumo: sí, en toda la gama RTX y en muchas iGPU mediante ONNX Runtime.
- Despliegue: al publicarse como ONNX, se ejecuta con ONNX Runtime (CPU o GPU) y con el paquete `kniv_v7` incluido en el repositorio; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| kniv-v7-xlarge-u-en | 485M | 1.024 subtokens | Multi-tarea lingüística + extracción zero-shot | Apache-2.0 |
| kniv-v7-xlarge-d-en | 538M | no disponible | Mismo diseño, base deberta-v3-large | Apache-2.0 |
| kniv-v7-large-en | 221M | no disponible | Estudiante destilado (ModernBERT-base) | Apache-2.0 |
| kniv-v7-medium-en | 122M | no disponible | Estudiante destilado (ettin-encoder-68m) | Apache-2.0 |

Según la model card, esta variante ofrece mejor rendimiento zero-shot en tipos nuevos, mejor extractor de memoria y ventanas más largas que kniv-v7-xlarge-d-en, con unos 50M menos de parámetros. No se dispone de datos de benchmarks comparativos frente a modelos de la competencia (por ejemplo, encoders NER o relation extraction especializados) en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa inglés; el resto de idiomas queda fuera del alcance declarado.
- Es un encoder de análisis y extracción, no un modelo generativo: no produce texto libre ni soporta tool calling.
- El autor advierte de que no debe usarse para actuar sobre hechos extraídos sin revisión en contextos médicos, legales, financieros o de decisiones laborales sobre personas.
- Prohibido el perfilado de individuos sin consentimiento según las condiciones de uso del autor.
- Riesgo de alucinación en la extracción: los hechos, entidades y relaciones pueden ser incorrectos o incompletos, especialmente en dominios alejados del entrenamiento (CrossNER zero-shot obtiene un F1 medio de 0,580, notablemente inferior al NER supervisado).
- La ventana de 512 palabras implica truncamiento o segmentación en documentos largos; los resultados de correferencia y relaciones a nivel de documento dependen de cómo se gestione esa segmentación.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El repositorio es grande (13,4 GB) por incluir múltiples grafos ONNX y el paquete Python; conviene revisar el tamaño antes de descargarlo en entornos con almacenamiento limitado.
- La model card recomienda kniv-v8 para verificación de hechos con relectura y hechos sin esquema, y v7.1 cuando prima la velocidad; conviene evaluar la versión adecuada antes de fijar una dependencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Variante hermana: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Versión siguiente: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- kniv-v7-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- kniv-v7-small-en: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- kniv-v7-medium-en: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- kniv-v7-large-en: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Guía de la familia (GUIDE.md): referenciada en el repositorio del modelo, no se dispone de URL directa en la información proporcionada.
- Organización en Hugging Face: https://huggingface.co/dragonscale-ai
