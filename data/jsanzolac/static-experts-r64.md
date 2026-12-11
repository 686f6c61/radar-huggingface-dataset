# jsanzolac/static-experts-r64

## Resumen

Static Experts (rank 64) es una familia de codificadores de frases estáticos para inglés desarrollada por el usuario jsanzolac. El modelo resuelve el problema de la generación de embeddings de frases sin necesidad de ejecutar una red neuronal transformer completa en inferencia: en lugar de calcular representaciones mediante pasadas por capas de atención, utiliza tablas de embeddings estáticos derivadas por destilación de conocimiento desde un modelo profesor. Cada tipo de tarea dispone de su propia tabla, lo que permite seleccionar el experto adecuado según el caso de uso.

El repositorio `jsanzolac/static-experts-r64` contiene únicamente las tablas correspondientes al rango 64 del proyecto principal, junto con la tabla compartida (KD-Avg). La model card remite a `jsanzolac/static-experts` para la descripción completa del método, el uso y los resultados. En MTEB(eng, v2) este rango obtiene 54,93 como media sobre las 41 tareas y 52,15 como media sobre los siete grupos de tareas.

La relevancia del modelo reside en su perfil de coste: al ser embeddings estáticos, la inferencia se reduce a una búsqueda en tabla, lo que elimina el coste computacional asociado a los transformers y facilita el despliegue en entornos con recursos limitados. La licencia MIT y el tamaño del repositorio (0,8 GB) lo hacen accesible para experimentación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (tablas de lookup) destilados de un modelo profesor; un experto por tipo de tarea mas una tabla compartida KD-Avg |
| Parametros totales | no disponible (el repositorio ocupa 0,8 GB en safetensors; el numero de parametros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (un fichero por tabla: Classification, Clustering, PairClassification, STS, Summarization, Retrieval.query, Retrieval.document, kd-avg) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer en inferencia. Se trata de codificadores de frases estáticos: cada token o frase se mapea a un vector mediante tablas de embeddings precomputadas, de modo que la obtención del embedding no requiere pasadas por capas de atención ni cálculos matriciales profundos. La familia se organiza como un conjunto de "expertos" estáticos, con una tabla específica para cada grupo de tareas de MTEB (clasificación, clustering, pair classification, STS, summarization y retrieval, esta última con tablas separadas para consultas y documentos) y una tabla compartida denominada KD-Avg para usos generales.

El entrenamiento se basa en destilación de conocimiento (knowledge distillation) desde un modelo profesor hacia estas tablas estáticas. Los datasets citados en la model card son stanford-oval/ccnews, HuggingFaceTB/smollm-corpus y HuggingFaceFW/fineweb. El fichero `config.json` del repositorio contiene la instrucción dada al profesor y los textos y pasos de entrenamiento de cada tabla. El rango 64 hace referencia a la dimensión o rango del adaptador utilizado en la destilación; el repositorio principal describe el procedimiento completo.

## Capacidades

- Generación de embeddings de frases para inglés mediante tablas estáticas, sin inferencia de red neuronal profunda.
- Similitud semántica entre frases (tabla STS).
- Clasificación de textos (tabla Classification).
- Agrupamiento o clustering de textos (tabla Clustering).
- Clasificación de pares: detección de duplicados y paráfrasis (tabla PairClassification).
- Similitud entre resúmenes (tabla Summarization).
- Recuperación y reranking, con tablas separadas para consultas y documentos (Retrieval.query y Retrieval.document).
- Uso general mediante la tabla compartida KD-Avg para tareas no cubiertas por los expertos específicos.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el pipeline es sentence-similarity y feature-extraction.

## Casos de uso

- Búsqueda semántica y recuperación de documentos: usar las tablas Retrieval.query y Retrieval.document para indexar y consultar un corpus en inglés con embeddings estáticos, reduciendo el coste de inferencia frente a un transformer.
- Deduplicación de contenidos: emplear la tabla PairClassification para detectar duplicados y paráfrasis en grandes volúmenes de texto, como artículos de noticias (ccnews) o textos web (fineweb).
- Clustering de documentos: agrupar noticias o textos por temática con la tabla Clustering, útil para sistemas de recomendación o análisis de corpus.
- Clasificación de textos a escala: etiquetar documentos con la tabla Classification en pipelines de moderación o categorización, donde el bajo coste de inferencia permite procesar grandes lotes.
- Evaluación de resúmenes: medir la similitud entre resúmenes generados y de referencia con la tabla Summarization en pipelines de evaluación automática.
- Reranking en sistemas RAG: combinar las tablas de retrieval con la tabla compartida KD-Avg para reordenar candidatos en un sistema de generación aumentada por recuperación en inglés.
- Prototipado rápido: usar la tabla KD-Avg como solución genérica de embeddings cuando no se conoce de antemano el tipo de tarea.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de MTEB(eng, v2) para este rango:

| Benchmark | Metrica | Resultado |
|---|---|---|
| MTEB(eng, v2) | Media sobre 41 tareas | 54,93 |
| MTEB(eng, v2) | Media sobre 7 grupos de tareas | 52,15 |

Los resultados desglosados por grupo de tareas se encuentran en la model card del repositorio principal `jsanzolac/static-experts`; no se incluyen en la información disponible. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- El repositorio completo ocupa 0,8 GB en safetensors, por lo que cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- Al ser embeddings estáticos, la inferencia consiste en búsquedas en tabla; no requiere VRAM de GPU para funcionar y puede ejecutarse en CPU.
- GPU recomendadas: no aplica de forma estricta; cualquier GPU (incluidas RTX 4090, A100 o H100) puede alojar las tablas, pero no se aprovecha aceleración de atención.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: descarga de tablas vía `huggingface_hub` (como muestra la model card); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento o disponibilidad) para establecer una comparativa rigurosa. La model card remite a `jsanzolac/static-experts` para los resultados por grupo de tareas, que podrían compararse con codificadores de frases transformer, pero esos datos no están incluidos en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Al ser embeddings estáticos, la calidad en tareas semánticas complejas es inferior a la de codificadores transformer; la puntuación MTEB(eng, v2) de 54,93 refleja ese compromiso.
- Es necesario seleccionar la tabla adecuada al tipo de tarea; usar una tabla inadecuada puede degradar la calidad de los embeddings.
- No es un modelo generativo: no produce texto, código ni razonamiento, y no soporta tool calling ni agentes.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al no generar texto, el riesgo de alucinación se limita a posibles errores de similitud.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos de los datasets de entrenamiento citados (ccnews, smollm-corpus, fineweb) si se requiere un análisis de procedencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jsanzolac/static-experts-r64
- Model card principal: https://huggingface.co/jsanzolac/static-experts
- Dataset ccnews: https://huggingface.co/datasets/stanford-oval/ccnews
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
