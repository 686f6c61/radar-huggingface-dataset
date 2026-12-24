# ExclusiveMoviesOfficial/all-MiniLM-L6-v2

## Resumen

Este repositorio de Hugging Face es una réplica de los pesos de `sentence-transformers/all-MiniLM-L6-v2` en la revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, republicada por EXCLUSIVE MOVIES LTD el 9 de diciembre de 2026. Según la model card del repositorio, los 28 ficheros compartidos con el original son idénticos byte a byte (verificados por sha256, object ids LFS y hashes de ficheros): esta organización no ha entrenado, ajustado, evaluado ni modificado nada. La ficha describe, por tanto, el modelo original de sentence-transformers con la advertencia de que la copia no añade ni garantiza nada más allá de sus pesos.

`all-MiniLM-L6-v2` es un modelo de embeddings de frases basado en BERT que proyecta frases y párrafos cortos a un espacio vectorial denso de 384 dimensiones. Se entrenó con un objetivo contrastivo sobre aproximadamente 1.000 millones de pares de frases, partiendo del checkpoint preentrenado `nreimers/MiniLM-L6-H384-uncased` (6 capas, oculto de 384), y se concibió para búsqueda semántica, clustering y similitud de frases en inglés.

Su relevancia práctica es la de un codificador ligero de referencia: ~22,7 millones de parámetros (22.713.728 según los metadatos del Hub), truncado por defecto a 256 word pieces, con licencia Apache 2.0 y amplio soporte de formatos de exportación (PyTorch, TensorFlow, ONNX, OpenVINO, Rust, safetensors). La copia aquí descrita tiene 101 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM) con pooling de media y normalización L2 posterior |
| Parametros totales | 22.713.728 (22,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 word pieces por defecto (truncado automático) |
| Tipos de cuantizacion | no disponible (el repo declara base_model:quantized, sin detallar esquemas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, ONNX, OpenVINO, Rust |
| Dimension de embeddings | 384 |
| Pipeline | sentence-similarity / feature-extraction |
| Libreria | sentence-transformers (tambien transformers) |
| Tamano del repo | 0,9 GB |
| Revision de referencia | `1110a243fdf4706b3f48f1d95db1a4f5529b4d41` (origen) |
| Fecha de creacion en el Hub | 2026-12-09 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo parte de `nreimers/MiniLM-L6-H384-uncased`, un MiniLM destilado de BERT con 6 capas y dimensión oculta de 384, y se ajusta con un objetivo contrastivo de similitud de frases: en cada lote se calcula la similitud coseno entre todos los pares posibles y se aplica entropía cruzada frente a los pares verdaderos. El texto de la model card menciona un entrenamiento sobre ~1.000 millones de pares de frases y el proyecto comunitario de Hugging Face "Train the Best Sentence Embedding Model Ever with 1B Training Pairs", desarrollado durante la Community Week de JAX/Flax sobre 7 TPUs v3-8.

Los conjuntos de datos declarados en las etiquetas del Hub incluyen s2orc, stackexchange_xml, ms_marco, gooaq, yahoo_answers_topics, code_search_net, search_qa, eli5, snli, multi_nli, wikihow, natural_questions, trivia_qa, sentence-compression, flickr30k-captions, altlex, simple-wiki, QQP, SPECTER, PAQ_pairs y WikiAnswers. El entrenamiento es autosupervisado y contrastivo; la información disponible no menciona fases de RLHF, DPO ni microajuste de instrucciones. La inferencia requiere aplicar pooling de media teniendo en cuenta la máscara de atención y normalizar los vectores con norma L2.

## Capacidades

- Generación de embeddings densos de 384 dimensiones para frases y párrafos cortos en inglés.
- Similitud semántica entre textos (similitud coseno sobre vectores normalizados).
- Búsqueda semántica y recuperación de información sobre corpus indexados.
- Clustering y detección de duplicados o casi-duplicados semánticos.
- Codificación de consultas y documentos para sistemas de recuperación híbridos.
- Integración con la librería sentence-transformers y con la API de transformers aplicando mean pooling manual.
- Exportación a múltiples runtimes (ONNX, OpenVINO, Rust) para despliegue sin PyTorch.
- Soporte de Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`).
- Capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling y agentes: no disponibles en este modelo, cuyo fin es exclusivamente el encoding de frases.

## Casos de uso

- Búsqueda semántica en bases de conocimiento internas: indexar títulos, snippets y documentos en vectores de 384 dimensiones y recuperar los pasajes más cercanos a una consulta en inglés; el bajo coste del modelo permite reindexar grandes corpora en pocas horas.
- Deduplicación de registros en pipelines de datos: comparar embeddings de descripciones de productos o entradas de un CRM con umbral de similitud coseno para detectar duplicados antes de la ingesta.
- Clasificación de tickets de soporte por similitud: agrupar consultas entrantes en inglés frente a un conjunto de prototipos etiquetados y asignar la categoría del vecino más cercano sin necesidad de entrenar un clasificador.
- Aumento de recuperación (RAG) con reordenación ligera: usar el modelo como primer recuperador barato sobre fragmentos cortos (hasta 256 word pieces) antes de un reranker más pesado, reduciendo el número de pasajes a evaluar.
- Moderación y detección de contenido repetido en foros: calcular embeddings de publicaciones y aplicar clustering para localizar spam o mensajes plantilla idénticos o parafraseados.
- Sistemas de recomendación basados en contenido: codificar descripciones y titulares de artículos o catálogo y calcular vecinos semánticos para sugerir elementos relacionados.
- Evaluación de calidad de traducciones o resúmenes en inglés: medir la similitud entre la fuente y la salida generada como métrica complementaria a BLEU/ROUGE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio replica la del modelo original y no incluye tablas con métricas (MMLU, HumanEval, GSM8K ni métricas específicas de MTEB/STS).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 90-100 MB de pesos (22,7 M de parámetros); con el overhead de activaciones para lotes pequeños, cabe holgadamente en menos de 1 GB.
- En fp16/bf16, los pesos ocupan aproximadamente 45 MB; el modelo se ejecuta con comodidad en CPU.
- GPU recomendadas: cualquier GPU consumer moderna o integrada es suficiente. Una RTX 4090, RTX 3090, A100 o H100 no aportan ventaja frente a una GPU de gama media salvo por el procesamiento de lotes muy grandes.
- Cabe en GPUs consumer de gama baja (GTX 1650, RTX 3050, incluso iGPU con OpenVINO) y en instancias CPU de Hugging Face Spaces.
- Opciones de despliegue: sentence-transformers, transformers, Text Embeddings Inference (TEI), ONNX Runtime, OpenVINO, llama.cpp no aplica (modelo encoder), y servicios gestionados del Hub compatibles con endpoints.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; con solo 6 capas y dimensión 384 el modelo está pensado para codificar cientos o miles de frases por segundo por núcleo/GPU en lotes batched, pero no se han publicado cifras en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2 (esta copia, ExclusiveMoviesOfficial) | 22,7 M | 256 word pieces | 384 | Apache 2.0 | Hub, repo de 0,9 GB |
| sentence-transformers/all-MiniLM-L6-v2 (original) | 22,7 M | 256 word pieces | 384 | Apache 2.0 | Hub, muy extendido |
| nreimers/MiniLM-L6-H384-uncased (checkpoint base) | 22,7 M | 512 tokens BERT | 384 | Apache 2.0 | Hub |
| otros encoders tipo MiniLM-L12-v2 (no verificados aquí) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks para comparar rendimiento entre las alternativas en la información proporcionada. La diferencia entre esta copia y el modelo original de sentence-transformers es exclusivamente la organización responsable de publicarla: los pesos son byte-idénticos según la model card.

## Limitaciones y advertencias

- Solo mate: el modelo está entrenado y etiquetado exclusivamente para inglés (`en`); el uso en otros idiomas degrada la calidad de los embeddings.
- Ventana de 256 word pieces: cualquier entrada más larga se trunca por defecto, lo que puede perder información relevante en documentos largos.
- No es un modelo generativo: no produce texto, no razona, no ejecuta tool calling ni soporta agentes.
- Riesgo de sesgo y alucinación de similitud: al basarse en similitud coseno, puede considero similares textos que comparten vocabulario pero difieren en matiz o polaridad; se recomienda validar umbrales con datos del dominio.
- Los vectores son de solo 384 dimensiones, lo que puede resultar insuficiente en tareas de recuperación de alta precisión frente a modelos más grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con atribución y aviso de licencia. La copia declara la misma licencia que el original.
- Naturaleza de la copia: la organización exclusiva no ha entrenado ni evaluado el modelo; cualquier reclamación sobre calidad debe verificarse en el repositorio de sentence-transformers.
- El tamaño del repositorio (0,9 GB) es mayor que los pesos del modelo por incluir múltiples formatos; para despliegue basta con la variante PyTorch o ONNX.
- No se ha publicado información sobre esquemas de cuantización concretos ni métricas de evaluación en esta copia.

## Enlaces

- Repositorio en el Hub: https://huggingface.co/ExclusiveMoviesOfficial/all-MiniLM-L6-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Checkpoint base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Sentence-Transformers: https://www.sbert.net
- Hilos del proyecto comunitario: https://discuss.huggingface.co/t/train-the-best-sentence-embedding-model-ever-with-1b-training-pairs/7354
- Community week JAX/Flax: https://discuss.huggingface.co/t/open-to-the-community-community-week-using-jax-flax-for-nlp-cv/7104
- Paper MiniLM (arXiv:2002.10957 no aparece en las etiquetas): referencias etiquetadas en el Hub: arxiv:1904.06472, arxiv:2102.07033, arxiv:2104.08727, arxiv:1704.05179, arxiv:1810.09305
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
