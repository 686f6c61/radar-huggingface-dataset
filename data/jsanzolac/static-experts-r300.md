# jsanzolac/static-experts-r300

## Resumen

Static Experts (rank 300) es una familia de codificadores de frases estaticos para ingles desarrollada por el usuario jsanzolac. A diferencia de un modelo transformer convencional, no ejecuta una red neuronal en inferencia: cada texto se representa mediante una tabla de embeddings estatica (estilo word2vec/GloVe o Model2Vec), de modo que la codificacion de una frase se reduce a operaciones de búsqueda y agregacion sobre una matriz de pesos. El repositorio contiene una tabla independiente por tipo de tarea (clasificacion, clustering, similitud semantica, recuperacion, resumen, etc.) mas una tabla compartida, lo que da lugar al concepto de "expertos estaticos".

El modelo se distribuye como destilacion de conocimiento (knowledge distillation) desde un modelo profesor hacia representaciones estaticas, entrenado sobre corpus como FineWeb, SmolLM-corpus y CCNews. Su relevancia practica esta en el coste: al no requerir GPU ni forward pass profundo, permite generar embeddings de frases a gran escala con latencia y memoria muy bajas, a cambio de una calidad inferior a la de los encoders transformer.

El rank 300 hace referencia al rango del adaptador de destilacion; este repositorio aislado contiene unicamente las tablas de ese rango y la tabla compartida. En MTEB(eng, v2) obtiene 55.92 de media sobre las 41 tareas y 53.13 sobre los siete grupos de tareas, segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (tablas de lookup por tarea, destiladas de un profesor) |
| Parametros totales | no disponible (repo de 0.8 GB con varias tablas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (una tabla por tarea) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer: se trata de codificadores de frases estaticos en los que cada token o unidad dispone de una fila en una tabla de embeddings y la representacion de la frase se obtiene por agregacion. El modelo se construye por destilacion de conocimiento desde un profesor (probablemente un encoder transformer) hacia estas tablas, con un adaptador de rango 300 que da nombre al repositorio. Se generan tablas separadas por tipo de tarea para especializar la representacion: clasificacion, clustering, pair classification, STS, summarization y retrieval (con tablas distintas para consultas y documentos), ademas de una tabla compartida KD-Avg para usos generales.

Los datos de entrenamiento citados en la model card incluyen stanford-oval/ccnews, HuggingFaceTB/smollm-corpus y HuggingFaceFW/fineweb. El fichero `config.json` del repositorio recoge la instruccion dada al profesor y los textos y pasos de entrenamiento de cada tabla. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco probables en un modelo de embeddings).

## Capacidades

- Generacion de embeddings de frases para similitud semantica (tarea STS).
- Clasificacion de textos y clustering mediante tablas especializadas.
- Pair classification: deteccion de duplicados y parafrasis.
- Recuperacion y reranking con tablas separadas para consultas y documentos.
- Similitud entre resumentes (tabla de summarization).
- Tabla compartida KD-Avg para tareas no cubiertas por los expertos especificos.
- Feature extraction mediante pipeline `sentence-similarity` / `feature-extraction`.
- Solo ingles; no se documentan capacidades multilingues.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Busqueda semantica a gran escala: las tablas de retrieval (query y document) permiten indexar y consultar corpus enormes con coste de computo minimo, ya que la codificacion no requiere GPU.
- Deduplicacion de contenidos: la tabla de pair classification sirve para detectar duplicados y parafrasis en pipelines de limpieza de datos o moderacion.
- Clustering de documentos y temas: la tabla de clustering permite agrupar noticias o tickets sin coste de inferencia profunda.
- Clasificacion de textos en produccion: la tabla de classification ofrece un clasificador ligero basado en embeddings y un cabezal simple, adecuado para entornos con CPU.
- Similitud entre resumenes: evaluacion automatica de la calidad de resumenes generados comparando embeddings.
- Sistemas de recomendacion de contenido: similitud semantica entre articulos o productos con latencia de microsegundos.
- Filtrado previo en pipelines RAG: usar el experto estatico como primera etapa de recuperacion barata antes de un reranker mas costoso.

## Benchmarks y rendimiento

Segun la model card, resultados en MTEB(eng, v2):

| Metrica | Valor |
|---|---|
| Media sobre 41 tareas | 55.92 |
| Media sobre 7 grupos de tareas | 53.13 |

No se han publicado en la informacion disponible los resultados desglosados por grupo de tareas ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- Inferencia en CPU: al ser tablas estaticas, no requiere GPU; la codificacion es esencialmente lookup y agregacion.
- VRAM estimada: no disponible; el repo completo ocupa 0.8 GB y cada tabla individual es una fraccion de ese tamano.
- GPU recomendadas: no necesarias; cualquier GPU sirve para acelerar el lookup, pero no aporta ventajas sustanciales frente a CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Despliegue: carga directa de safetensors con `huggingface_hub` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a embeddings estaticos).
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por diseno son muy inferiores a los de un encoder transformer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB(eng, v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Static Experts r300 | no disponible | no disponible | 55.92 (media 41 tareas) | MIT | Hugging Face |
| Model2Vec (estatico) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| all-MiniLM-L6-v2 | 22M | 256 tokens | no disponible | Apache 2.0 | Hugging Face |
| BGE-small-en-v1.5 | 33M | 512 tokens | no disponible | MIT | Hugging Face |

Los datos de los modelos alternativos no estan en la informacion proporcionada; la comparacion es orientativa por categoria (encoders estaticos frente a encoders transformer pequenos).

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue documentado.
- Calidad inferior a los encoders transformer: 55.92 en MTEB(eng, v2) queda por debajo de los mejores encoders densos.
- Al ser representaciones estaticas, no capturan contexto dependiente de la posicion ni matices sintacticos complejos.
- Riesgo de sesgos heredados de los corpus de entrenamiento (FineWeb, CCNews, SmolLM-corpus) y del profesor de destilacion.
- No es un modelo generativo: no puede usarse para chat, razonamiento ni tool calling.
- Longitud de contexto y truncado no documentados; conviene validar el comportamiento con textos largos.
- Licencia MIT permite uso comercial, pero se recomienda revisar las condiciones de los datasets de entrenamiento subyacentes.
- Repositorio con 0 descargas y 0 likes: ecosistema y validacion externa practicamente inexistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jsanzolac/static-experts-r300
- Model card principal: https://huggingface.co/jsanzolac/static-experts
- Dataset CCNews: https://huggingface.co/datasets/stanford-oval/ccnews
- Dataset SmolLM-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
