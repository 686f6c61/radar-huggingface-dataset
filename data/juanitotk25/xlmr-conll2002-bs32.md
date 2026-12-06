# Juanitotk25/xlmr-conll2002-bs32

## Resumen

xlmr-conll2002-bs32 es un ajuste fino (fine-tuning) del modelo multilingüe xlm-roberta-large sobre el corpus conll2002 para la tarea de reconocimiento de entidades nombradas (NER) en español. Lo publica el usuario Juanitotk25 en Hugging Face y se distribuye exclusivamente en formato safetensors, con un total de 558.850.057 parámetros y un repositorio de 2,3 GB. La tarea declarada en el pipeline es token-classification, con la etiqueta ner y el idioma es.

El modelo resuelve un problema acotado y bien definido: etiquetar secuencias de tokens con categorías de entidad (persona, organización, localización, miscelánea, según el esquema de conll2002) en textos en castellano. Su relevancia práctica radica en que parte de una base robusta como xlm-roberta-large, que aporta representaciones multilingües y una ventana de contexto de 512 tokens, y la especializa con un conjunto de datos de referencia en la comunidad NER hispanohablante.

No se dispone de información sobre la licencia, los datos exactos de preentrenamiento del modelo base ni detalles adicionales del proceso de ajuste más allá de los hiperparámetros declarados. Las métricas publicadas en test son sólidas: F1 de 0,8874, precisión de 0,8783 y recall de 0,8966, con una accuracy de 0,9871.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) |
| Parámetros totales | 558.850.057 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor estándar de XLM-RoBERTa; no confirmado en la model card) |
| Tipos de cuantización | no disponible (el repo solo contiene safetensors) |
| Idiomas soportados | español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de xlm-roberta-large, un transformer encoder de tipo BERT con 24 capas, 16 cabezas de atención y una dimensión oculta de 1024, preentrenado de forma multilingüe sobre datos de más de 100 idiomas. Sobre esa base se añade una cabeza de clasificación de tokens para NER. El ajuste se realizó sobre el corpus conll2002 en español con un batch size efectivo de 32, 6 épocas (la mejor fue la 5) y un learning rate de 1,5e-05.

La model card no detalla la composición exacta del dataset de ajuste más allá de la referencia a conll2002, ni si se aplicaron técnicas de regularización adicionales, decodificación condicionada por etiquetas o postprocesado de secuencias. Tampoco se especifica el número de tokens de entrenamiento ni si hubo validación cruzada. La innovación técnica es limitada: se trata de un fine-tuning estándar de un encoder preentrenado, sin mecanismos de atención lineal, decodificación especulativa ni arquitecturas híbridas.

## Capacidades

- Reconocimiento de entidades nombradas en español: identificación de personas, organizaciones, localizaciones y miscelánea según el esquema de conll2002.
- Clasificación a nivel de token, adecuada para tareas de etiquetado de secuencias.
- Procesamiento de textos de hasta 512 tokens por pasada.
- Soporte multilingüe limitado al español en la práctica, aunque la base XLM-R conserva representaciones de otros idiomas que no se han validado en este ajuste.
- No dispone de tool calling ni function calling: es un modelo exclusivamente de clasificación, no generativo.
- No soporta agentes, razonamiento multi-paso ni modos de pensamiento extendido.
- No tiene capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Extracción de entidades en documentos legales y administrativos: el modelo puede etiquetar nombres de personas, organismos y localidades en contratos, expedientes o resoluciones, facilitando la indexación y búsqueda estructurada sobre corpus en castellano.
- Anonimización de datos personales (PII): al detectar entidades de tipo persona y organización, puede integrarse en pipelines de cumplimiento normativo (RGPD) para enmascarar información sensible antes de almacenar o compartir textos.
- Enriquecimiento de noticias y bases documentales: permite poblar grafos de conocimiento extrayendo entidades de artículos periodísticos y asignándoles categorías, con un F1 cercano a 0,89 en el dominio de conll2002.
- Procesamiento de historiales clínicos: identificación de nombres de pacientes, profesionales y centros sanitarios en informes médicos en español, siempre con revisión humana dada la sensibilidad del dominio.
- Análisis de redes sociales y foros: detección de menciones a marcas, personas públicas y lugares en publicaciones en castellano para estudios de opinión o monitorización de marca.
- Preprocesado para sistemas de extracción de relaciones: las etiquetas NER generadas pueden alimentar modelos posteriores de relación de entidades en pipelines de NLP más amplios.
- Búsqueda semántica sobre archivos históricos: etiquetado de entidades en corpus digitalizados para mejorar la recuperación de documentos por nombre de persona o lugar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de conll2002, evaluados con seqeval:

| Métrica | Valor |
|---|---|
| Precisión | 0,8783 |
| Recall | 0,8966 |
| F1 | 0,8874 |
| Accuracy | 0,9871 |

No se han publicado comparaciones con otros modelos en la información disponible, ni resultados desagregados por tipo de entidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos, más memoria para activaciones y batch; en la práctica, entre 3 y 4 GB para batch pequeño.
- VRAM estimada en fp16: alrededor de 1,1 GB para pesos, con un total de 2 a 3 GB incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en batch 1-8; A100, H100 o RTX 4090 ofrecen margen sobrado y alto throughput para lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060, RTX 4070, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida para batch 1.
- Opciones de despliegue: transformers (PyTorch) con pipeline de token-classification, ONNX Runtime, TorchScript, o servidores de inferencia como TGI o vLLM (aunque vLLM está más orientado a modelos generativos; para encoders es preferible TGI o un servidor FastAPI con transformers).
- Latencia y throughput: no disponibles en la información proporcionada; para un encoder de 558 M de parámetros se espera un throughput alto (cientos de secuencias por segundo en GPU moderna con batch adecuado), pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlmr-conll2002-bs32 | 558,8 M | 512 | NER español | no disponible | Hugging Face |
| xlm-roberta-large (base) | 558,8 M | 512 | Representaciones multilingües | MIT | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | 125 M | 512 | NER y clasificación español | Apache 2.0 | Hugging Face |
| mrm8488/bert-spanish-cased-finetuned-ner | 110 M | 512 | NER español (conll2002) | no disponible | Hugging Face |

La comparativa se basa en modelos de la misma categoría (encoders para NER en español). No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible comparar rendimiento numérico de forma rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre conll2002, el modelo hereda los sesgos de ese corpus, que proviene de textos periodísticos y puede sobrerrepresentar ciertos tipos de entidades y infrarepresentar otras (por ejemplo, nombres de personas de determinados orígenes).
- Riesgo de alucinación: bajo en sentido generativo, pero puede producir falsos positivos y falsos negativos en la etiquetación, especialmente en entidades ambiguas o en dominios distintos al de entrenamiento.
- Limitación de contexto: 512 tokens por pasada; textos más largos requieren truncamiento o segmentación con ventanas deslizantes, lo que puede romper entidades a caballo entre fragmentos.
- Limitación de idioma: aunque la base es multilingüe, el ajuste se ha validado solo en español; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: la licencia no está declarada en el repositorio, lo que impide confirmar si el uso comercial está permitido; es necesario contactar con el autor antes de usarlo en producción.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, sin validación externa ni mantenimiento conocido; conviene evaluarlo en el dominio objetivo antes de desplegarlo.
- No es un modelo generativo: no puede usarse para resumir, traducir ni responder preguntas; su uso está restringido al etiquetado de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanitotk25/xlmr-conll2002-bs32
- Modelo base xlm-roberta-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Corpus conll2002: https://huggingface.co/datasets/conll2002
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
- Documentación de seqeval: https://github.com/chakki-works/seqeval
