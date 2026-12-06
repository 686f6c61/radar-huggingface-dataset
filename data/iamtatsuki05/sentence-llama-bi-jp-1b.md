# iamtatsuki05/Sentence-Llama-Bi-JP-1B

## Resumen

Sentence-Llama-Bi-JP-1B es un modelo de embeddings de frases en japones desarrollado por iamtatsuki05 (Grupo MIREI, Universidad de Shibaura) y publicado bajo licencia MIT. Se trata de un encoder bi-direccional derivado de Llama que transforma oraciones y parrafos en vectores densos de 1.792 dimensiones, pensado para tareas de recuperacion de informacion, similitud semantica y clustering sobre texto japones. Forma parte de una familia de tres encoders (ModernBERT, Llama y Sarashina) que comparten metodologia de entrenamiento y se evaluan conjuntamente en el benchmark JMTEB v2.

El modelo parte de un checkpoint preentrenado con aprendizaje autosupervisado (iamtatsuki05/Sentence-Llama-Bi-JP-1B-PT) y se afina mediante aprendizaje contrastivo supervisado sobre el dataset cl-nagoya/ruri-v3-dataset-ft. La innovacion principal es el uso de una arquitectura decoder-only (Llama) convertida en encoder bidireccional siguiendo la linea de LLM2Vec, lo que permite aprovechar el conocimiento de un modelo de lenguaje grande para producir embeddings de alta calidad. Con 1.224 millones de parametros totales y una ventana de 8.192 tokens, ofrece una alternativa de mayor capacidad que los encoders BERT clasicos para japones.

Es relevante ahora porque el articulo asociado (arXiv 2611.41554) analiza que hace fuertes a los embeddings basados en decoders frente a encoders tradicionales, y porque la serie MIREI publica resultados comparativos transparentes en JMTEB v2. El modelo destaca especialmente en la tarea de clustering (51,70), donde supera a sus dos hermanos de familia, y se distribuye con soporte para text-embeddings-inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder-only adaptado a encoder bidireccional, LLM2Vec) |
| Parametros totales | 1.224.038.144 (1.224 M) |
| Parametros activos | no aplica (modelo denso) |
| Parametros sin embeddings | 1.040 M |
| Longitud de contexto | 8.192 tokens |
| Dimension de embedding | 1.792 (mean pooling) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, uso recomendado en bfloat16) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizer | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Tamano del repositorio | 4,9 GB |
| Libreria | sentence-transformers (>=4.1.0) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Llama (transformer decoder-only) adaptada a la produccion de embeddings de frases mediante la metodologia LLM2Vec, que convierte el enmascaramiento causal en atencion bidireccional y aplica mean pooling sobre las representaciones de la ultima capa. El tokenizer es SentencePiece con un vocabulario de 102.400 entradas y la codificacion posicional usa RoPE, lo que permite manejar secuencias de hasta 8.192 tokens. El checkpoint resultante tiene 1.224 M de parametros totales, de los cuales 1.040 M corresponden a pesos no asociados a embeddings.

El entrenamiento se articula en dos fases: primero un preentrenamiento autosupervisado que da lugar al checkpoint Sentence-Llama-Bi-JP-1B-PT, y despues un ajuste fino con aprendizaje contrastivo supervisado sobre cl-nagoya/ruri-v3-dataset-ft, un dataset japones de pares query-documento y tripletas. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, por lo que esos datos no estan disponibles. El articulo asociado (What Makes Decoder-Based Sentence Embeddings Strong?) analiza empiricamente las diferencias entre encoders y decoders para esta tarea.

## Capacidades

- Generacion de embeddings de frases y parrafos en japones con 1.792 dimensiones por vector.
- Recuperacion de informacion (retrieval) densa sobre corpus japoneses, con ventana de hasta 8.192 tokens por documento.
- Similitud semantica entre oraciones (STS) y deteccion de duplicados o parafrasis.
- Clustering y agrupamiento semantico de textos japoneses; es la tarea donde el modelo rinde mejor dentro de su familia.
- Clasificacion de textos por similitud con prototipos o etiquetas de referencia.
- Reranking de resultados de busqueda mediante puntuacion coseno entre query y candidatos.
- Extraccion de caracteristicas (feature-extraction) para pipelines de NLP posteriores.
- Soporte de normalizacion de embeddings y calculo de similitud coseno integrado en sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles para despliegue como servicio.
- No soporta tool calling, agentes, vision ni audio: es un modelo puramente de embeddings.

## Casos de uso

- Busqueda semantica en corpus japoneses: indexar documentos de hasta 8.192 tokens como vectores de 1.792 dimensiones y recuperar los mas relevantes ante una query en lenguaje natural, aprovechando la ventana larga para articulos o informes completos.
- Sistemas de preguntas y respuestas sobre documentacion tecnica en japones: generar embeddings de fragmentos de manuales y de la pregunta del usuario, y seleccionar los pasajes con mayor similitud coseno antes de pasarlos a un LLM generador (patron RAG).
- Deduplicacion y near-duplicate detection en grandes volumenes de texto japones: agrupar noticias, tickets o registros con embeddings normalizados y umbral de coseno para eliminar redundancias.
- Clustering de opiniones o resenas de clientes: agrupar comentarios por tematica usando la fortaleza del modelo en JMTEB-Clustering (51,70) para descubrir patrones de queja o satisfaccion.
- Reranking en motores de busqueda hibridos: combinar BM25 con la puntuacion coseno de este modelo para reordenar los candidatos iniciales y mejorar la precision del top-k.
- Clasificacion zero-shot y few-shot de textos japoneses: comparar el embedding de un documento con los embeddings de descripciones de cada categoria y asignar la clase mas proxima sin entrenamiento adicional.
- Moderacion o triaje de contenido: medir similitud contra un conjunto de ejemplos etiquetados para enrutar mensajes hacia colas de revision especificas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre JMTEB v2 (media macro de las cinco familias):

| Modelo | Arquitectura | Parametros | JMTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-JP-1B | Llama | 1224 M | 66,36 | 65,03 | 83,16 | 61,90 | 71,37 | 50,34 |
| Sentence-ModernBERT-JP-1B | ModernBERT | 1304 M | 63,51 | 60,52 | 81,61 | 57,92 | 67,04 | 50,47 |
| Sentence-Llama-Bi-JP-1B (este modelo) | Llama | 1224 M | 61,50 | 56,38 | 79,14 | 55,63 | 64,66 | **51,70** |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no es generativo, sino un encoder de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB solo para pesos (1.224 M x 2 bytes), mas overhead de activaciones y del runtime; en la practica unos 4-6 GB con batch pequeno y secuencias cortas.
- En float32: aproximadamente 4,9 GB de pesos, con pico de 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para uso comodo; A100, H100, L40S o RTX 4090 para alto throughput; RTX 3060/4060 Ti de 8-12 GB suficientes para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (soporte explicito segun tags), vLLM no aplica de forma directa por ser encoder, llama.cpp no soportado oficialmente por requerir codigo custom y atencion bidireccional.
- Requisitos de software: sentence-transformers >=4.1.0, transformers >=4.51.0, accelerate >=1.6.0, sentencepiece >=0.2.0, flash-attn >=2.7.3 (opcional pero recomendado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | JMTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-Llama-Bi-JP-1B | Llama (LLM2Vec) | 1224 M | 8192 | 61,50 | MIT | Hugging Face |
| Sentence-Sarashina-Bi-JP-1B | Llama | 1224 M | no disponible | 66,36 | MIT (misma familia) | Hugging Face |
| Sentence-ModernBERT-JP-1B | ModernBERT | 1304 M | no disponible | 63,51 | MIT (misma familia) | Hugging Face |
| cl-nagoya/ruri-v3 (familia) | varios | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Dentro de la propia familia MIREI, Sentence-Sarashina-Bi-JP-1B obtiene la mejor media global (66,36) y lidera en retrieval, STS, clasificacion y reranking, mientras que este Sentence-Llama-Bi-JP-1B solo gana en clustering (51,70 frente a 50,34 y 50,47). Sentence-ModernBERT-JP-1B queda en posicion intermedia. No se dispone de datos comparativos con encoders japoneses externos a la familia en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones: el rendimiento en otros idiomas, incluido el castellano, no esta validado y probablemente sea deficiente.
- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma autoregresiva y no soporta tool calling ni agentes.
- Riesgo de sesgos inheridos del corpus de preentrenamiento y del dataset cl-nagoya/ruri-v3-dataset-ft, que no se documenta en detalle en la model card.
- La similitud coseno puede producir falsos positivos en textos con solapamiento lexico pero significado distinto; conviene calibrar umbrales por dominio.
- Requiere trust_remote_code=True y codigo custom, lo que implica revisar el repositorio antes de desplegar en entornos sensibles.
- Dependencia de flash-attn para el maximo rendimiento; sin el, la inferencia funciona pero con mayor consumo de memoria y menor velocidad.
- La ventana de 8.192 tokens es amplia, pero el mean pooling sobre documentos muy largos puede diluir la senal semantica de fragmentos especificos; para retrieval fino conviene trocear.
- No se publican datos de cuantizacion oficial ni pesos GGUF, lo que limita el despliegue en CPU o GPUs de gama muy baja.
- Licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte; el modelo tiene solo 90 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa.
- El articulo asociado es de 2026 y puede no estar replicado de forma independiente; los resultados de JMTEB proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-1B
- Checkpoint preentrenado base: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-1B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de ajuste fino: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-1B
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-JP-1B
- Articulo arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
