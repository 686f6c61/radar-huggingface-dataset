# kiel2/Kiel-2-Index

## Resumen
Kiel-2-Index es un modelo de embeddings densos para similitud semantica y recuperacion de informacion, publicado por el usuario kiel2 sobre el checkpoint base BAAI/bge-large-en-v1.5. Empaquetado como modelo de sentence-transformers, convierte frases y parrafos en vectores de 1024 dimensiones entrenados para busqueda semantica y tareas de recuperacion cross-domain.

El modelo esta orientado a casos empresariales de recuperacion (RAG, busqueda semantica, deduplicacion de documentos) sobre corpus generales y multidisciplinares. Su relevancia practica radica en que hereda la arquitectura BERT-large del checkpoint de BAAI y la expone con el formato estandar de sentence-transformers, lo que permite su despliegue directo en pipelines de embeddings y en Text Embeddings Inference.

La informacion publicada en el Hub es limitada: el autor no detalla datos de entrenamiento propios ni benchmarks de evaluacion, por lo que muchos parametros quedan como no disponibles. El repositorio ocupa 2.7 GB y el modelo cuenta con 62 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertModel) con capa de pooling y normalizacion L2; modelo de sentence-transformers |
| Parametros totales | 335.141.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documenta GGUF ni otras) |
| Idiomas soportados | no disponible (el checkpoint base es en ingles; su nombre indica -en-) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de salida | 1024 |
| Funcion de similitud | Similitud coseno |
| Pooling | CLS (embedding_dimension 1024, include_prompt: true) |

## Arquitectura y entrenamiento
La arquitectura es un Transformer tipo BERT (BertModel) de aproximadamente 335 millones de parametros, con tarea de extraccion de caracteristicas sobre la ultima capa oculta. Sobre esa salida se aplica un pooling CLS que genera un vector de 1024 dimensiones, seguido de normalizacion. El pipeline completo se define en sentence-transformers como Transformer + Pooling + Normalize.

El modelo se presenta como un finetune de BAAI/bge-large-en-v1.5, pero la model card no especifica el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO u objetivos contrastivos. Tampoco se documentan innovaciones tecnicas particulares mas alla del proceso estandar de sentence-transformers basado en Sentence-BERT (paper arXiv:1908.10084). La referencia al modelo base en la ficha apunta a que la mayor parte de las capacidades provienen del checkpoint BAAI original; el ajuste especifico del autor no puede verificarse con la informacion disponible.

## Capacidades
- Generacion de embeddings densos de 1024 dimensiones para frases y parrafos.
- Similitud semantica entre textos mediante distancia coseno.
- Extraccion de caracteristicas (feature-extraction) como backbone de representaciones.
- Recuperacion de informacion (retrieval) y busqueda semantica sobre corpus generales y empresariales.
- Compatible con Text Embeddings Inference y endpoints compatibles del Hub.
- Soporte en la libreria sentence-transformers con una sola llamada de codigo.
- Entrada limitada a 512 tokens por texto.
- No dispone de tool calling, agentes, vision, audio ni modo think documentado.
- Multilingue: no disponible; el checkpoint base y la denominacion (-en) sugieren uso restringido a ingles.

## Casos de uso
- Recuperacion aumentada (RAG): indexar documentos en una base vectorial (por ejemplo FAISS, Qdrant o pgvector) con los embeddings de 1024 dimensiones y consultar fragmentos relevantes antes de pasar el contexto a un LLM. Es adecuado por su formato sentence-transformers y su contexto de 512 tokens, suficiente para chunks habituales.
- Busqueda semantica en conjuntos de datos empresariales: indexar informes, charlas o documentos internos y devolver los mas cercanos a una consulta natural mediante similitud coseno.
- Deduplicacion y agrupacion de textos: comparar embeddings de registros o articulos para detectar duplicados casi identicos; el widget de la model card muestra pares practicamente iguales reescritos que se agruparian de forma natural.
- Clasificacion por similitud (zero-shot): comparar la representacion de un texto contra descripciones de etiquetas predefinidas para clasificar sin entrenamiento adicional.
- Sistemas de recomendacion basados en contenido: generar embeddings de productos, articulos o noticias y recuperar elementos similares para el usuario.
- Moderacion o filtrado de contenido: medir la cercania de un texto a patrones o ejemplos predefinidos para puntuar su riesgo, aprovechando la normalizacion L2 en el espacio de 1024 dimensiones.
- Clustering de laina tematica: agrupar membranas no supervisadas sobre clusters de embeddings para segmentar colecciones de textos empresariales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: al tratarse de un BERT-large de 335 M de parametros, en precision completa (fp32) ronda los 1,4-1,5 GB de memoria de pesos; en fp16/bfloat16 puede reducirse a aproximadamente 700 MB, con overhead adicional para activaciones y batches.
- GPU recomendadas: A100, H100, L40S o A10G para indexado masivo; RTX 4090, RTX A6000 o RTX 3090 para carga media; el modelo cabe ampliamente en tarjetas consumer de 8 GB o superiores.
- Inferencia en CPU: viable para volumenes bajos con surprise, aunque el rendimiento estara limitado por el hardware.
- Opciones de despliegue: sentence-transformers en Python, Text Embeddings Inference (TEI), contenedores Docker y endpoints compatibles del Hub; el uso de llama.cpp u Ollama no esta documentado para este formato.
- Latencia y throughput: no disponibles; al ser un modelo de 512 tokens como maximo, las inferencias suelen ser de decenas de milisegundos por batch pequeno en GPU moderada, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| Kiel-2-Index (kiel2) | 335 M | 512 | 1024 | Apache 2.0 | Derivado de bge-large-en-v1.5; sin benchmarks publicados |
| BAAI/bge-large-en-v1.5 | 335 M | 512 | 1024 | MIT (segun el repositorio base) | Modelo original, ampliamente evaluado (MTEB) |
| sentence-transformers/all-mpnet-base-v2 | ~109 M | 384 | 768 | MIT | Menor tamano y dimensionalidad; muy usado como baseline |
| sentence-transformers/all-MiniLM-L6-v2 | ~22 M | 256 | 384 | Apache 2.0 | Muy ligero para busqueda semantica en CPU |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; el modelo esta entrenado sobre un corpus base predominantemente en ingles de dominio general, por lo que puede heredar sesgos presentes en los datos de BAAI.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings pueden producir similitudes altas para pares superficialmente parecidos y erroneos en dominios muy especializados.
- Contexto limitado a 512 tokens: los textos mas largos deben fragmentarse; los embeddings CLS pueden no representar bien documentos extensos.
- Idiomas: no se documenta soporte multilingue y el nombre del checkpoint base (-en) indica uso restringido a ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no publica evaluacion ni garantias de rendimiento; el modelo base BAAI debe consultarse por si se anaden condiciones propias en el origen.
- Repositorio con muy poca traccion (62 descargas, 0 likes) y sin articulos ni evaluacion publica; se recomienda validar con un conjunto de pruebas propio antes de usarlo en produccion.
- La model card muestra una referencia cruzada a kieltech-models/Kiel-2-Index que no coincide con el ID del repositorio kiel2/Kiel-2-Index, por lo que conviene verificar las rutas de carga.

## Enlaces
- Repositorio principal: https://huggingface.co/kiel2/Kiel-2-Index
- Modelo base: https://huggingface.co/BAAI/bge-large-en-v1.5
- Documentacion de sentence-transformers: https://sbert.net
- Repositorio de sentence-transformers: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
- Referencia al repositorio citado en la model card: https://huggingface.co/kieltech-models/Kiel-2-Index
