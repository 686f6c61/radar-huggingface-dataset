# dragonscale-ai/kniv-v8-xlarge-u-en

## Resumen

kniv-v8-xlarge-u-en es un encoder multitarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina un modelo base UltraBERT-380M con una capa lingüística completa y una capa de extracción de conocimiento. Resuelve un problema concreto: obtener análisis lingüístico detallado y extracción de entidades y relaciones sin necesidad de fine-tuning, definiendo los tipos de entidad y las relaciones en tiempo de inferencia o dejando que el modelo genere hechos sin esquema. Incluye además un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma y asignarle polaridad, modalidad, titular y tiempo.

Con 380 millones de parámetros y ventanas de hasta 1.024 subwords, es uno de los dos modelos "teacher" de la familia kniv v8 (el otro es xlarge-d, basado en deberta-v3-large). La versión 8.1.1 retrena la capa de conocimiento respecto a v7.1.2 manteniendo el encoder y la capa lingüística, con mejoras notables en precisión de hechos, relaciones nuevas y tipado de entidades. Se distribuye en ONNX (fp16 e int8) bajo licencia Apache-2.0, con un paquete Python `kniv_v8` incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (UltraBERT-380M) con verificador de hechos |
| Parametros totales | 380M (modelo base UltraBERT-380M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 subwords por ventana |
| Tipos de cuantizacion | ONNX fp16 e int8 |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer y settings incluidos en el repo |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multitarea basado en dmis-lab/UltraBERT-380M. Sobre el encoder se montan dos capas: una capa lingüística que produce part-of-speech, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia; y una capa de conocimiento que extrae entidades de los tipos indicados en inferencia, hechos para las relaciones indicadas (nombre más descripción opcional) y, en v8, hechos sin esquema decodificados de la capa lingüística. Cada hecho incluye polaridad, modalidad, titular y tiempo. En conversaciones, cada hablante es una entidad, de modo que "I live in Berlin" produce el hecho `(user, lives in, Berlin)`.

La novedad de v8 es el verificador de hechos: relee cada candidato en su contexto, decide si el texto lo afirma y fija polaridad y modalidad. Los hechos sin esquema se mapean a la relación conocida más cercana. El entrenamiento se realizó sobre datos en inglés; el modelo es uno de los dos teachers de la familia v8 y el más fuerte en tipos de entidad nuevos y en FewRel. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de análisis lingüístico completo: part-of-speech, morfología, lematización, árboles de dependencias, roles semánticos y correferencia.
- Reconocimiento de entidades nombradas (NER) con tipos definidos en inferencia (zero-shot) o sin esquema.
- Extracción de relaciones y hechos con esquema definido en inferencia (nombre más descripción opcional).
- Extracción de hechos sin esquema: tuplas (sujeto, predicado, objeto) decodificadas de la capa lingüística.
- Verificador de hechos: relee cada candidato en contexto, decide si el texto lo afirma y asigna polaridad, modalidad, titular y tiempo.
- Clasificación de acto de diálogo y análisis de sentimiento por oración.
- Soporte de memoria conversacional y de agente: cada hablante se modela como entidad.
- Capacidades multilingües: solo inglés (el modelo está declarado exclusivamente para inglés).

## Casos de uso

- Memoria de agentes conversacionales: el modelo convierte cada turno en hechos estructurados con hablante, polaridad y tiempo, de modo que un agente puede almacenar y recuperar "el usuario vive en Berlín" sin esquema previo.
- Construcción de grafos de conocimiento: a partir de documentos en inglés se extraen entidades y relaciones definidas en inferencia y se vuelcan a un grafo, aprovechando que cada hecho incluye titular y tiempo.
- Verificación de hechos en pipelines de analítica documental: el verificador relee candidatos en contexto y descarta los que el texto no afirma, reduciendo falsos positivos antes de indexar.
- Extracción de información en búsqueda empresarial: se definen tipos de entidad y relaciones propias (por ejemplo, proveedor, producto, contrato) y se enriquecen índices de búsqueda sin fine-tuning.
- Análisis de conversaciones de atención al cliente: acto de diálogo, sentimiento por oración y correferencia permiten segmentar y clasificar interacciones multi-turno.
- Procesamiento lingüístico para pipelines NLP: POS, lemas, dependencias y roles semánticos sirven como capa de features para sistemas posteriores de clasificación o resumen.
- Anonimización y perfilado supervisado: el NER zero-shot con tipos definidos en inferencia permite localizar personas, organizaciones y ubicaciones en textos antes de aplicar reglas de privacidad.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan v8.1.1 con v7.1.2 (mismo tamaño, xlarge-u):

| Benchmark | v7.1.2 | v8.1.1 |
|---|---|---|
| CoNLL04 (entidades gold) | 0,456 | 0,519 |
| FewRel zero-shot 5-way | 0,729 | 0,747 |
| FewRel zero-shot 10-way | 0,675 | 0,772 |
| FewRel zero-shot 15-way | 0,550 | 0,645 |
| CrossNER (tipado de entidades) | 0,574 | 0,593 |
| Textos cortos templados exactos | 121/400 | 317/400 |
| Conversaciones de negocio naturales exactas | 19/212 | 45/212 |

Además, la model card indica 17 puntos más de precisión en textos cortos held-out al recall de v7.1 xlarge-u, con 89 hechos falsos menos por cada 100 textos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de generación, ya que el modelo es un encoder de extracción, no un generador.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 380M en ONNX, la huella es moderada; en fp16 ronda los 1-2 GB de pesos y en int8 aproximadamente la mitad, más el overhead de activaciones para ventanas de 1.024 subwords.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; A100, H100, L4 o RTX 4090 ofrecen margen sobrado y mayor throughput.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4070 o superiores.
- Opciones de despliegue: ONNX Runtime (el runtime previsto por el autor), con el paquete `kniv_v8` incluido en el repositorio; también es posible servir los grafos ONNX con infraestructura propia.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| kniv-v8-xlarge-u-en | 380M | 1.024 subwords | Encoder multitarea + extracción de hechos + verificador | Apache-2.0 |
| kniv-v8-xlarge-d-en | no disponible | no disponible | Teacher alternativo basado en deberta-v3-large | Apache-2.0 |
| kniv-v8-large-en | no disponible (ModernBERT-base) | no disponible | Student destilado | Apache-2.0 |
| kniv-v7-xlarge-u-en | 380M | no disponible | Versión anterior (v7.1.2) | Apache-2.0 |

Dentro de la familia, xlarge-u es el teacher más fuerte en tipos de entidad nuevos y FewRel, y lee ventanas más largas que xlarge-d. Los modelos tiny, small, medium y large son students destilados de menor tamaño. No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; cualquier otro idioma queda fuera de alcance.
- Riesgo de alucinación en la extracción: aunque el verificador reduce falsos positivos, la model card advierte de que no debe actuarse sobre hechos extraídos sin revisión en decisiones médicas, legales, financieras o laborales sobre personas.
- No debe usarse para perfilado de individuos sin su consentimiento.
- La ventana es de 1.024 subwords por ventana; documentos más largos requieren segmentación.
- El paquete `kniv_v7` no ejecuta modelos v8 (se saltaría el verificador); es necesario usar `kniv_v8`.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- El repositorio ocupa 17,4 GB, lo que implica una descarga considerable para su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Versión anterior: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Teacher alternativo: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Student large: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Student medium: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Student small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Student tiny: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
