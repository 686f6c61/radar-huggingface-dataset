# jsanzolac/static-experts-r128

## Resumen

Static Experts r128 es una coleccion de codificadores de frases estaticos para ingles desarrollada por jsanzolac, vinculada al articulo sobre static experts. A diferencia de los modelos de embeddings basados en transformers, este modelo utiliza tablas de embeddings estaticas: una por tipo de tarea, mas una tabla compartida (KD-Avg) para casos generales. El repositorio alberga las tablas de la carpeta `rank-128/` del repositorio principal `jsanzolac/static-experts`, con un tamano total de 0,8 GB.

El modelo resuelve el problema de generar embeddings de frases de forma extremadamente eficiente en coste computacional, ya que al ser estatico no requiere ejecutar un transformer en inferencia. Se obtiene mediante destilacion de conocimiento (knowledge distillation) desde un modelo profesor, con un rango de adaptador de 128. Esta orientado a tareas de similitud semantica, clasificacion, clustering, recuperacion y resumen en ingles.

Su relevancia radica en que ofrece un equilibrio entre calidad y eficiencia: alcanza 55,43 de media en MTEB(eng, v2) sobre 41 tareas y 52,68 sobre los siete grupos de tareas, con una huella de almacenamiento inferior a 1 GB y sin necesidad de GPU para inferencia. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos por tarea (static experts), destilados con rango de adaptador 128 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; al ser tablas estaticas no requiere cuantizacion tradicional) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,8 GB |
| Dimension del embedding | no disponible (rango de adaptador 128) |

## Arquitectura y entrenamiento

El modelo se basa en embeddings estaticos, es decir, representaciones vectoriales de tokens o frases que no dependen de un transformer en tiempo de inferencia. La innovacion principal es el uso de "expertos estaticos": una tabla de embeddings independiente por tipo de tarea (clasificacion, clustering, pair classification, STS, resumen, retrieval para queries y para documentos) mas una tabla compartida KD-Avg para usos generales. Cada tabla se entrena mediante destilacion de conocimiento desde un modelo profesor, con un rango de adaptador de 128.

Los datos de entrenamiento provienen de los corpus stanford-oval/ccnews, HuggingFaceTB/smollm-corpus y HuggingFaceFW/fineweb. El archivo `config.json` del repositorio documenta la instruccion dada al profesor y los textos y pasos de entrenamiento de cada tabla. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de embeddings de frases estaticos para ingles, sin ejecutar un transformer en inferencia.
- Similitud semantica entre frases (tabla STS).
- Clasificacion de textos (tabla Classification).
- Clustering de textos (tabla Clustering).
- Deteccion de pares de textos, como duplicados o parafrasis (tabla PairClassification).
- Similitud entre resumenes (tabla Summarization).
- Recuperacion y reranking, con tablas separadas para queries y documentos (Retrieval.query y Retrieval.document).
- Uso general mediante la tabla compartida KD-Avg para tareas no cubiertas por las tablas especificas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas, no generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica y recuperacion de documentos: usar las tablas `Retrieval.query` y `Retrieval.document` para indexar y consultar un corpus en ingles con embeddings estaticos, reduciendo coste de inferencia frente a un transformer.
- Deduplicacion y deteccion de parafrasis: la tabla `PairClassification` permite identificar duplicados o reformulaciones en grandes volumenes de texto sin GPU.
- Clustering de noticias o documentos: la tabla `Clustering` agrupa textos tematicamente, por ejemplo articulos de ccnews, para organizar contenidos.
- Clasificacion de textos a bajo coste: la tabla `Classification` permite etiquetar contenidos en pipelines de moderacion o enrutamiento sin infraestructura de GPU.
- Similitud entre resumenes: la tabla `Summarization` evalua la cercania entre resumenes generados y de referencia en sistemas de evaluacion automatica.
- Similitud semantica de frases: la tabla `STS` sirve para tareas de matching de preguntas, comparacion de respuestas o sistemas de FAQ.
- Despliegue en entornos con recursos limitados: al ser tablas estaticas de menos de 1 GB, puede ejecutarse en CPU y en dispositivos con poca memoria, lo que facilita su integracion en servicios de bajo coste.

## Benchmarks y rendimiento

Resultados en MTEB(eng, v2) segun la model card:

| Metrica | Valor |
|---|---|
| Media sobre 41 tareas | 55,43 |
| Media sobre los siete grupos de tareas | 52,68 |

No se han publicado en la informacion disponible los desgloses por grupo de tareas ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de tablas estaticas, la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no aplica; no requiere GPU para funcionar.
- Cabe en GPU consumer: si, aunque no es necesario; el repositorio completo ocupa 0,8 GB.
- Opciones de despliegue: carga directa de los archivos safetensors mediante `huggingface_hub` (`hf_hub_download`) y el codigo de la model card principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; al ser embeddings estaticos, la latencia esperada es muy baja en comparacion con transformers, pero no se aportan cifras.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con modelos alternativos de embeddings estaticos o de frases. Los modelos comparables habituales en la categoria (por ejemplo, codificadores de frases basados en transformers) no aparecen referenciados en la model card.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado para otros idiomas.
- Al ser un modelo estatico, no captura contexto dependiente de la secuencia como un transformer; la calidad puede degradarse en tareas que requieren desambiguacion contextual.
- No es un modelo generativo: no puede usarse para generar texto, razonar ni seguir instrucciones.
- Riesgo de sesgos heredados de los corpus de entrenamiento (ccnews, smollm-corpus, fineweb), no documentado en la informacion disponible.
- Riesgo de alucinacion no aplica en sentido estricto, pero la similitud estimada puede ser imprecisa en dominios alejados de los datos de entrenamiento.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los corpus de entrenamiento subyacentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- No se documentan limitaciones de longitud de contexto ni de tamano maximo de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jsanzolac/static-experts-r128
- Model card principal: https://huggingface.co/jsanzolac/static-experts
- Dataset stanford-oval/ccnews: https://huggingface.co/datasets/stanford-oval/ccnews
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
