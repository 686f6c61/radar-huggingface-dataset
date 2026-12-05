# dragonscale-ai/kniv-v7-ettin-17m-en

## Resumen

kniv-v7-tiny-en es un codificador transformer multitarea en inglés desarrollado por Dragonscale (dragonscale-ai). Se presenta como el estudiante destilado más pequeño de la familia kniv v7, construido sobre el codificador jhu-clsp/ettin-encoder-17m y ampliado con cabeceras de tareas hasta los 55M de parámetros. Resuelve dos capas de análisis en una sola pasada: una capa lingüística (etiquetado gramatical, morfología, lemas, entidades, árboles de dependencias, roles semánticos, acto de diálogo, sentimiento y correferencia) y una capa de conocimiento (extracción de entidades y hechos según un esquema definido en tiempo de inferencia, incluyendo polaridad, modalidad, portador y tiempo de cada hecho).

Su relevancia radica en la relación entre tamaño y funcionalidad: con solo 55M de parámetros ofrece la misma interfaz, grafos de salida y runtime que sus hermanos mayores de 485M y 538M, lo que permite ejecutarlo en CPU o en GPUs de consumo con cuantización int8. Está pensado para memoria de agentes, grafos de conocimiento, búsqueda y analítica documental en inglés, sin necesidad de ajuste fino para cada esquema.

La versión documentada es kniv v7.1.2 (ettin-17m-s-s30-coref, 2026-11-13). El autor ya ha publicado kniv-v8-tiny-en, que añade un verificador de hechos, veredictos de negación y matización, y hechos sin esquema, manteniendo la misma interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (base ModernBERT/Ettin, ettin-encoder-17m) |
| Parametros totales | 55M (17M del encoder base + cabeceras) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (1024 subtokens) |
| Tipos de cuantizacion | fp16, int8 (modelo cuantizado publicado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (librería onnx) |

## Arquitectura y entrenamiento

Se trata de un codificador transformer de tipo ModernBERT (familia Ettin) con cabeceras multitarea añadidas sobre el encoder base jhu-clsp/ettin-encoder-17m. El modelo procesa ventanas de hasta 512 palabras (1024 subtokens) y produce en una sola pasada salidas para etiquetado gramatical, morfología, lemas, reconocimiento de entidades, parsing de dependencias, etiquetado de roles semánticos, clasificación de acto de diálogo y sentimiento por oración, y resolución de correferencia, además de la capa de extracción de conocimiento contra un esquema proporcionado en inferencia.

El modelo es un estudiante destilado de los dos profesores de la familia: kniv-v7-xlarge-u-en (UltraBERT-380M, 485M parámetros) y kniv-v7-xlarge-d-en (deberta-v3-large, 538M parámetros). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. La innovación técnica principal es la unificación de múltiples tareas de PNL en una única arquitectura con salidas estructuradas (grafos y hechos con metadatos de polaridad, modalidad, portador y tiempo), manteniendo la misma interfaz que los modelos mayores.

## Capacidades

- Etiquetado gramatical (POS) y morfología.
- Lematización.
- Reconocimiento de entidades nombradas (NER).
- Parsing de dependencias (árboles de dependencias).
- Etiquetado de roles semánticos (SRL).
- Resolución de correferencia.
- Clasificación de acto de diálogo y sentimiento por oración.
- Extracción de entidades y relaciones de tipo cero-disparo (zero-shot) contra un esquema definido en inferencia.
- Extracción de hechos con polaridad, modalidad, portador y tiempo; en conversaciones, cada hablante se trata como entidad (por ejemplo, "I live in Berlin" produce `(user, lives in, Berlin)`).
- Soporte para memoria conversacional y de agentes, y construcción de grafos de conocimiento.
- Capacidades multilingües: no disponibles (solo inglés).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico en la información disponible.

## Casos de uso

- Memoria de agentes conversacionales: el modelo extrae hechos estructurados de cada turno de diálogo (por ejemplo, `(user, lives in, Berlin)`) con polaridad y tiempo, lo que permite mantener una memoria persistente y consultable del usuario sin ajuste fino.
- Construcción de grafos de conocimiento: a partir de documentos en inglés, genera entidades y relaciones según un esquema proporcionado en inferencia, adecuado para poblar bases de datos de grafos con datos de dominio específico.
- Analítica documental: el análisis lingüístico completo (POS, dependencias, roles semánticos, correferencia) permite indexar y buscar documentos con consultas sintácticas o semánticas avanzadas.
- Procesamiento de reseñas y opiniones: la clasificación de sentimiento por oración y el etiquetado de acto de diálogo facilitan el análisis de opiniones a nivel de oración en inglés.
- Extracción de información para búsqueda empresarial: la capa de conocimiento permite convertir texto no estructurado en hechos consultables para motores de búsqueda internos o sistemas de preguntas y respuestas.
- Preprocesamiento ligero en pipelines de PNL: al ser un modelo de 55M de parámetros con ONNX e int8, puede ejecutarse en CPU o en GPUs de consumo para tareas de anotación lingüística a gran escala sin coste elevado de infraestructura.
- Análisis de conversaciones multi-turno: la combinación de correferencia, acto de diálogo y extracción de hechos con portador permite resumir y estructurar reuniones o chats en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT (test) | UPOS accuracy | 0.968 |
| Dependency parsing | UD English EWT (test) | LAS | 0.904 |
| Named entity recognition | OntoNotes 5.0 (test) | span F1 | 0.818 |
| Semantic role labeling | PropBank EWT (test) | end-to-end argument F1 | 0.754 |
| Coreference resolution | LitBank (test) | CoNLL F1 | 0.608 |
| Document-level relation extraction | Re-DocRED (test) | F1 (gold entities) | 0.644 |
| Document-level relation extraction | Re-DocRED (test) | F1 (end to end) | 0.543 |
| Zero-shot relation classification | FewRel (15 unseen, train+validation) | macro F1, m=5 | 0.773 |
| Zero-shot named entity recognition | CrossNER (test) | span F1, media de 4 dominios | 0.434 |

El autor señala que el modelo está cerca de los profesores en etiquetado y parsing (POS 0.968, LAS 0.904), pero claramente por debajo en NER, roles semánticos, correferencia, relaciones y tipos de entidad.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 55M de parámetros, en fp16 ocupa aproximadamente 110 MB de pesos, y en int8 alrededor de 55 MB, más el overhead de activaciones y cabeceras.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requiere A100 ni H100. Funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual y en la mayoría de iGPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); también puede exportarse a otros runtimes compatibles con ONNX. No se documenta soporte nativo de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base | Licencia | Notas |
|---|---|---|---|---|---|
| kniv-v7-tiny-en (este) | 55M | 512 palabras / 1024 subtokens | ettin-encoder-17m | Apache-2.0 | Estudiante destilado, multitarea, ONNX |
| kniv-v7-small-en | 76M | no disponible | ettin-encoder-32m | Apache-2.0 (presumible, misma familia) | Estudiante destilado |
| kniv-v7-medium-en | 122M | no disponible | ettin-encoder-68m | Apache-2.0 (presumible, misma familia) | Estudiante destilado |
| kniv-v7-large-en | 221M | no disponible | ModernBERT-base | Apache-2.0 (presumible, misma familia) | Estudiante destilado, mejor calidad a tamaño moderado |
| kniv-v7-xlarge-d-en | 538M | no disponible | deberta-v3-large | Apache-2.0 (presumible, misma familia) | Profesor |
| kniv-v7-xlarge-u-en | 485M | no disponible | UltraBERT-380M | Apache-2.0 (presumible, misma familia) | Profesor |

La model card recomienda kniv-v7-large-en para mejor calidad a tamaño moderado y kniv-v8-tiny-en como sucesor con verificación de hechos. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está diseñado para otros idiomas.
- El autor advierte que es claramente más débil que los profesores en NER, roles semánticos, correferencia, relaciones y tipos de entidad (por ejemplo, span F1 de 0.434 en NER zero-shot sobre CrossNER).
- Riesgo de alucinación en la extracción de hechos y relaciones, especialmente con esquemas poco representados en los datos de entrenamiento.
- La model card incluye un GUIDE.md con los modos de fallo conocidos de la familia kniv v7 y cómo mitigarlos; se recomienda consultarlo antes de producción.
- Fuera de alcance: idiomas distintos del inglés y actuación sobre hechos extraídos (el modelo extrae, no razona ni ejecuta acciones sobre ellos).
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Los benchmarks son declarados por el autor y no están verificados; no deben tomarse como resultados independientes.
- El modelo ha sido superado por kniv-v8-tiny-en, que añade verificación de hechos y hechos sin esquema; para nuevos desarrollos conviene evaluar la versión v8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-ettin-17m-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Sucesor kniv-v8-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- kniv-v7-small-en: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- kniv-v7-medium-en: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- kniv-v7-large-en: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- kniv-v7-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- kniv-v7-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Guía de modos de fallo (GUIDE.md): https://huggingface.co/dragonscale-ai/kniv-v7-ettin-17m-en/blob/main/GUIDE.md
- Organización en Hugging Face: https://huggingface.co/dragonscale-ai
