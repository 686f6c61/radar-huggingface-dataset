# EIDORA/MiniLM_L6_v2_Text

## Resumen

MiniLM L6 v2 Text es un encoder de frases (sentence-transformer) compacto distribuido por EIDORA como parte de su model zoo, empaquetado en formato ONNX para inferencia con onnxruntime. Se trata de una reexportacion del checkpoint upstream `sentence-transformers/all-MiniLM-L6-v2` (revision fijada `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`), sin fine-tuning adicional declarado por parte de EIDORA. Su funcion es convertir texto en vectores de 384 dimensiones para comparar pasajes cortos mediante similitud coseno, no generar texto.

El modelo hereda la arquitectura MiniLM: un transformer encoder de seis capas destilado originalmente de un teacher UniLM v2, con 384 dimensiones ocultas. La ventana de entrada esta limitada a 256 tokens (incluyendo tokens especiales), con padding y truncado por la derecha, pooling de media ponderado por attention mask y normalizacion L2. El paquete incluye tokenizer propio y declara ejecucion en CUDA, CoreML y CPU.

Su relevancia practica esta en el despliegue ligero: el repositorio ocupa unos 0.1 GB y el modelo esta pensado para busqueda semantica, deduplicacion y clustering de pasajes en ingles sobre infraestructura modesta. Es una opcion adecuada cuando se necesita un encoder rapido y de baja huella, no un modelo generativo ni multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, 6 capas, 384 dimensiones ocultas) |
| Parametros totales | no disponible (repo de 0.1 GB; el checkpoint base ronda los 22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens incluyendo tokens especiales |
| Tipos de cuantizacion | no disponible (exportacion ONNX opset 17, sin cuantizaciones declaradas) |
| Idiomas soportados | ingles (declarado como intended language) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); tokenizer empaquetado en `tokenizer/` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de seis capas con representacion de 384 dimensiones por item de texto. La inicializacion procede de `nreimers/MiniLM-L6-H384-uncased`, que retiene capas alternas de `microsoft/MiniLM-L12-H384-uncased`, a su vez destilado de un teacher UniLM v2 interno. El paper de MiniLM (arXiv:2002.10957) reporta English Wikipedia y BookCorpus como datos de destilacion, si bien las model cards revisadas no establecen el corpus completo de preentrenamiento del teacher.

El ajuste como sentence-embedding uso aprendizaje contrastivo con un pool de aproximadamente 1.170 millones de tuplas de entrenamiento, mayoritariamente en ingles. Las fuentes incluyen Reddit (2015-2018), S2ORC, WikiAnswers, PAQ, Stack Exchange, MS MARCO, GOOAQ, Yahoo Answers, CodeSearchNet, captions de COCO, SPECTER, SearchQA, ELI5, Flickr30k, AllNLI (SNLI y MultiNLI), Sentence Compression, WikiHow, Altlex, Quora, Simple Wikipedia, Natural Questions, SQuAD2.0 y TriviaQA. El tamano del pool no implica que cada tupla se viera durante el entrenamiento.

En la exportacion de EIDORA, la entrada se tokeniza con el tokenizer empaquetado, se anaden tokens especiales y se aplica padding y truncado por la derecha a 256 tokens. El pooling es una media ponderada por attention mask, seguida de normalizacion L2, de modo que la comparacion se realiza con similitud coseno. Los tensores de entrada son `input_ids` y `attention_mask` (int64, `[batch, 256]`) y la salida es `embedding` (float32, `[batch, 384]`).

## Capacidades

- Generacion de embeddings de texto: un vector de 384 dimensiones por item, normalizado en L2.
- Similitud semantica entre pasajes cortos en ingles mediante coseno.
- Busqueda semantica y recuperacion densa sobre corpus de pasajes.
- Deduplicacion y clustering de textos por cercania en el espacio de embeddings.
- Clasificacion y filtrado por similitud (por ejemplo, umbral sobre pares de pasajes).
- Entrada por fichero de texto: admite `.txt`, `.md`, `.rst`, `.tex`, `.html`, `.xml`, `.json`, `.jsonl`, `.csv`, `.tsv`, `.yaml`, `.toml`, `.ini`, `.cfg`, `.log`, `.srt`, `.vtt`, entre otras extensiones, leyendo su contenido literal.
- Soporte de UTF-8 con BOM y UTF-16/UTF-32 con BOM.
- Ejecucion en ONNX Runtime con execution providers declarados CUDA, CoreML y CPU.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni OCR; tampoco extraccion de layout de documentos ni transcripcion.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar cada seccion como pasaje de hasta 256 tokens, generar embeddings con el modelo y recuperar por similitud coseno las secciones mas cercanas a la consulta, sin necesidad de GPU dedicada.
- Deduplicacion de catalogos: comparar descripciones de productos o fichas entre si y marcar pares con similitud por encima de un umbral para revision, aprovechando el bajo coste de inferencia del encoder.
- Clustering de transcripciones y subtitulos: trocear ficheros `.srt` o `.vtt` en pasajes, embeberlos y agrupar por tema para generar indices o resumenes navegables; el modelo lee el contenido literal incluyendo marcas de tiempo.
- Filtrado de FAQ y atencion al cliente: precalcular embeddings de una base de respuestas y, ante una consulta entrante en ingles, recuperar las respuestas candidatas antes de pasarlas a un modelo generativo, reduciendo coste y latencia del pipeline.
- Deteccion de contenido duplicado en repositorios de issues o foros: embeber titulos y cuerpos de mensajes (truncados a 256 tokens) y señalar hilos potencialmente repetidos para moderacion.
- Preprocesamiento para RAG ligero: usar el modelo como retriever de primera etapa en entornos con CPU o Apple Silicon (CoreML), reservando modelos mayores para la etapa de reranking.
- Etiquetado y triaje de pasajes cientificos: embeber abstracts o fragmentos de papers y agruparlos por tematica para construir vistas exploratorias de una coleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0.1 GB; la inferencia en precision nativa (float32) requiere del orden de unos cientos de MB incluyendo runtime, aunque no se proporcionan cifras oficiales de memoria.
- GPU recomendadas: no se especifican; el modelo declara execution providers CUDA, CoreML y CPU, por lo que puede ejecutarse en GPU NVIDIA con CUDA, en Apple Silicon con CoreML y en CPU.
- Cabe en GPU de consumo: si, por el tamano del checkpoint (encoder de seis capas, 384 dimensiones); no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (formato nativo del paquete); no se declaran integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EIDORA/MiniLM_L6_v2_Text | no disponible (base ~22,7 M) | 256 tokens | Ingles | Apache 2.0 | ONNX |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Ingles | Apache 2.0 | safetensors / PyTorch |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Ingles | Apache 2.0 | safetensors / PyTorch |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | Multilingue | Apache 2.0 | safetensors / PyTorch |

El modelo de EIDORA es funcionalmente equivalente al checkpoint upstream del que deriva, con la diferencia de estar empaquetado en ONNX con tokenizer incluido y metadatos de runtime. Frente a las variantes multilingues, sacrifica cobertura de idiomas a cambio de menor tamano y simplicidad de despliegue. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el propio autor advierte que las representaciones generales pueden ser menos utiles para material no ingles o terminologia especializada.
- Limite estricto de 256 tokens por item, con truncado por la derecha que elimina el final de pasajes largos; es necesario trocear manualmente los documentos y conservar identificadores y orden.
- No realiza OCR, extraccion de layout, seleccion de columnas de tablas ni transcripcion de audio; el texto debe prepararse de antemano.
- Rechaza texto vacio y documentos de mas de 2.000.000 caracteres antes de la tokenizacion.
- Riesgo de que similitudes aparentes no reflejen el mismo tema, significado o autoria; el autor recomienda inspeccionar los pasajes originales antes de interpretar agrupaciones.
- Sesgos heredados de los datos de entrenamiento (Reddit, Yahoo Answers, foros y otros corpus web), que pueden afectar a los resultados; errores de OCR y ortografia historica tambien influyen.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del checkpoint upstream y de los datos de entrenamiento citados.
- Los execution providers declarados dependen del runtime, sistema operativo y hardware instalados; la lista no garantiza que cada uno haya sido probado.
- No se declara fine-tuning adicional por parte de EIDORA sobre el checkpoint fijado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/MiniLM_L6_v2_Text
- Checkpoint upstream: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Revision fijada del upstream: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/blob/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/README.md
- Inicializacion intermedia: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Modelo de origen de la destilacion: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Paper de MiniLM: https://arxiv.org/abs/2002.10957
