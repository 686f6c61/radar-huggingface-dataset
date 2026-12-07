# JuanSebastian6174/beto-ner-conll2002-32

## Resumen

beto-ner-conll2002-32 es un modelo de reconocimiento de entidades nombradas (NER) para castellano, obtenido por ajuste fino (fine-tuning) del modelo base BETO, concretamente `dccuchile/bert-base-spanish-wwm-cased`, sobre el corpus CoNLL-2002 en su versión española. Lo desarrolla el usuario JuanSebastian6174 como parte de un taller final de procesamiento de lenguaje natural, y se publica en Hugging Face con la librería transformers y pesos en formato safetensors.

El modelo resuelve la tarea de etiquetado de tokens (token classification) para cuatro tipos de entidad: persona (PER), organización (ORG), localización (LOC) y miscelánea (MISC). Con 109.267.209 parámetros totales y una arquitectura BERT base, se posiciona como una alternativa ligera y de bajo coste computacional frente a modelos generativos de gran tamaño para tareas de extracción de entidades en producción.

Su relevancia actual es la de un modelo especializado, pequeño y desplegable en hardware modesto, útil como componente de pipelines de extracción de información en castellano. No obstante, se trata de un artefacto académico con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, lo que condiciona su uso comercial y su madurez como solución de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) |
| Parámetros totales | 109.267.209 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BETO admite hasta 512 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, sin variantes GGUF/ONNX declaradas) |
| Idiomas soportados | español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | token-classification |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |
| Etiquetas | O, B-LOC, I-LOC, B-MISC, I-MISC, B-ORG, I-ORG, B-PER, I-PER |

## Arquitectura y entrenamiento

La arquitectura es la de BETO, un transformer encoder basado en BERT base con vocabulario en castellano y enmascaramiento de palabras completas (whole word masking), en su variante cased. Sobre esa base se añade una cabeza de clasificación de tokens para el esquema BIO de CoNLL-2002 con nueve etiquetas. El ajuste fino se realizó con lote 32, tasa de aprendizaje 3e-05, un máximo de 8 épocas con parada temprana de paciencia 3 (se completaron 6 épocas), warmup del 10 % y weight decay de 0,01. No se documentan en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición exacta del dataset más allá de CoNLL-2002, ni el uso de técnicas de RLHF o DPO, que en un modelo de este tipo y tamaño no resultan aplicables.

No se declaran innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el modelo es un ajuste fino estándar de un encoder BERT. La información disponible no detalla la estrategia de tokenización de subpalabras ni si se aplicaron aumentos de datos o validación cruzada.

## Capacidades

- Reconocimiento de entidades nombradas en castellano con cuatro categorías: PER, ORG, LOC y MISC.
- Etiquetado de tokens a nivel de subpalabra con esquema BIO, agregable a entidades completas mediante seqeval.
- Procesamiento de textos de hasta la longitud máxima admitida por el modelo base (hasta 512 tokens, aunque no confirmado en la información disponible).
- No soporta tool calling ni function calling: es un modelo discriminativo de clasificación, no generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad monolingüe: únicamente español.

## Casos de uso

- Extracción de entidades en artículos de prensa: el modelo identifica personas, organizaciones y lugares en titulares y cuerpos de noticia, permitiendo construir índices de entidades y grafos de relaciones para sistemas de monitorización de medios.
- Enriquecimiento de bases de datos documentales: se aplica sobre registros textuales (contratos, informes, expedientes) para poblar campos estructurados de personas y organizaciones, reduciendo la introducción manual de datos.
- Preprocesado para pipelines de RAG: al ser un modelo pequeño y rápido, puede ejecutarse antes de la indexación para extraer metadatos de entidad y mejorar la recuperación filtrada por organización o localización.
- Anonimización y seudonimización de textos: la detección de etiquetas PER permite localizar nombres de personas y sustituirlos por marcadores antes de compartir documentos, útil en entornos con requisitos de protección de datos.
- Análisis de opiniones y reseñas: extracción de marcas y organizaciones (ORG) y lugares (LOC) en reseñas de productos o servicios para agregar opiniones por entidad.
- Componente en sistemas de atención al cliente: identificación de nombres de cliente, empresa o ubicación en correos y tickets para enrutamiento automático o extracción de campos en formularios.
- Investigación en PLN en castellano: al ser un ajuste fino reproducible sobre CoNLL-2002, sirve como línea base para comparar arquitecturas o estrategias de entrenamiento en tareas de NER.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de CoNLL-2002 (español):

| Métrica | Valor |
|---|---|
| Precisión | 0,8710 |
| Recall | 0,8880 |
| F1 (seqeval, entidad) | 0,8794 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (MMLU, HumanEval, GSM8K no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo de pesos, más activaciones y overhead; en la práctica cabe en cualquier GPU con 2 GB o más.
- En FP16: alrededor de 0,22 GB de pesos, con un consumo total por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU moderna, incluidas NVIDIA T4, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere GPU de gama alta.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU con latencias aceptables para volúmenes moderados.
- Opciones de despliegue: transformers con PyTorch, pipeline de token-classification, ONNX Runtime y servidores de inferencia compatibles con modelos de la familia BERT (por ejemplo, Text Embeddings Inference o infraestructura propia basada en transformers). No se declaran variantes GGUF ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-ner-conll2002-32 | 109,3 M | no disponible | NER español (CoNLL-2002) | no disponible | Hugging Face, 0 descargas |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | ~110 M | 512 tokens | Modelo base enmascarado | no disponible en la información | Ampliamente usado como base |
| Modelos NER españoles de la familia BETO en Hugging Face | ~110 M | 512 tokens | NER español | variable según autor | Múltiples variantes comunitarias |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de F1.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso para uso comercial; es necesario contactar con el autor o consultar el repositorio antes de integrarlo en productos.
- Modelo académico con cero descargas y cero likes: sin validación externa, sin mantenimiento documentado y sin garantías de soporte.
- Dominio limitado: entrenado sobre CoNLL-2002, un corpus de noticias; el rendimiento puede degradarse en dominios como textos clínicos, jurídicos o conversacionales.
- Esquema de entidades restringido a PER, ORG, LOC y MISC; no cubre fechas, cantidades, productos ni otras categorías habituales en producción.
- Riesgo de alucinación bajo en sentido generativo (el modelo no genera texto), pero puede producir falsos positivos y falsos negativos en la detección de entidades, especialmente en textos con ruido, abreviaturas o entidades anidadas.
- Sesgos potenciales derivados del corpus de entrenamiento (prensa española de finales de los noventa y principios de los dos mil), con posible infrarrepresentación de ciertos nombres, organizaciones y variantes dialectales.
- Modelo monolingüe: no procesa textos en otras lenguas ni en contextos multilingües mixtos.
- Longitud de contexto no confirmada en la información disponible; textos largos requerirán segmentación en ventanas y agregación de predicciones.
- Sin información sobre cuantizaciones ni formatos alternativos de despliegue, lo que limita la optimización en entornos de bajos recursos más allá de ONNX o cuantización manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuanSebastian6174/beto-ner-conll2002-32
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Corpus CoNLL-2002: no disponible enlace directo en la información proporcionada
- Paper de BETO: no disponible enlace en la información proporcionada
