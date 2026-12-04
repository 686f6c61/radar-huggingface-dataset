# ehzawad/finetuned-gemma-embedding-300M

## Resumen

`ehzawad/finetuned-gemma-embedding-300M` es un modelo de embeddings de frases obtenido mediante ajuste fino supervisado de `google/embeddinggemma-300m`, el modelo de embeddings publicado por Google a partir de la familia Gemma 3. Lo desarrolla el usuario independiente ehzawad y se distribuye bajo la licencia Gemma. Su funcion es transformar frases y parrafos en vectores densos de 768 dimensiones que pueden compararse por similitud coseno para tareas de busqueda semantica, mineria de parafrasis, clasificacion y agrupamiento de texto.

Tecnicamente es un pipeline de Sentence Transformers que combina un encoder `Gemma3TextModel` con una cabeza de pooling por media de tokens, dos capas densas de proyeccion (768 a 3072 y de nuevo a 768, sin sesgo ni activacion) y una normalizacion final. El modelo tiene 302.863.104 parametros y una longitud maxima de secuencia de 2048 tokens, lo que lo situa en la gama ligera de embeddings, apta para inferencia en CPU y GPU de consumo.

Su relevancia es limitada y practica: al derivar de EmbeddingGemma, hereda un encoder moderno de tipo decoder (Gemma 3) adaptado a recuperacion de informacion, pero el ajuste fino es de autoria individual, con solo 30 descargas y sin tarjeta de modelo completa (las secciones de sesgos, limitaciones y usos fuera de alcance estan sin rellenar). Debe evaluarse como un experimento comunitario, no como un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sentence Transformer sobre encoder `Gemma3TextModel` (transformer decoder) con pooling por media de tokens y cabezas densas 768-3072-768 |
| Parametros totales | 302.863.104 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa; no se documentan variantes GGUF u ONNX) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base EmbeddingGemma se entreno con cobertura multilingue, pero este ajuste fino no lo especifica) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un `SentenceTransformer` de cuatro modulos encadenados: el transformer `Gemma3TextModel` con `max_seq_length` de 2048 y `do_lower_case` desactivado; un pooling por media de tokens (`pooling_mode_mean_tokens`) con `include_prompt` activado; una capa densa de 768 a 3072 dimensiones y otra de 3072 a 768, ambas sin sesgo y con funcion de activacion identidad; y una normalizacion L2 final. La dimensionalidad de salida es de 768 y la similitud recomendada es coseno. No se documenta el uso de atencion lineal ni de decodificacion especulativa; es un encoder estandar para embeddings.

No hay informacion sobre el dataset de ajuste fino: la model card no indica numero de pares, composicion, idiomas ni si se aplicaron tecnicas de contraste (por ejemplo, MultipleNegativesRankingLoss) o destilacion. Solo se registran las versiones del entorno de entrenamiento: Python 3.12.11, Sentence Transformers 5.1.0, Transformers 4.57.0.dev0, PyTorch 2.8.0+cu126, Accelerate 1.10.1 y Tokenizers 0.22.0. El modelo base se referencia en la revision `64614b0b8b64f0c6c1e52b07e4e9a4e8fe4d2da2` de `google/embeddinggemma-300m`.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones para frases y parrafos de hasta 2048 tokens.
- Similitud textual semantica entre pares de textos mediante producto escalar o similitud coseno.
- Busqueda semantica y recuperacion de informacion (retrieval) con codificacion separada de consultas (`encode_query`) y documentos (`encode_document`).
- Mineria de parafrasis y deteccion de duplicados near-duplicate.
- Clasificacion de texto y agrupamiento (clustering) sobre representaciones vectoriales.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible; el modelo es exclusivamente de embeddings.
- Capacidades multilingues: no documentadas en esta ficha; dependen del modelo base y no se verifican en el ajuste fino.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 2048 tokens con `encode_document` y consultar con `encode_query`, usando similitud coseno para recuperar los pasajes mas relevantes en un motor vectorial.
- Deduplicacion de registros en bases de datos: generar embeddings de titulos o descripciones y agrupar vectores con umbral de similitud para detectar entradas duplicadas o casi duplicadas.
- Filtrado y enrutamiento de tickets de soporte: clasificar incidencias por similitud con embeddings de categorias predefinidas, sin necesidad de un clasificador supervisado adicional.
- Recomendacion de contenido: calcular similitud entre el embedding de un articulo o producto y los de un catalogo para sugerir items relacionados.
- Agrupamiento exploratorio de corpus: proyectar embeddings de un conjunto de textos y aplicar clustering para descubrir temas recurrentes en encuestas o resenas.
- Mineria de parafrasis en control de calidad de traducciones: comparar la salida de distintos sistemas con el texto de referencia mediante similitud semantica.
- Recuperacion aumentada por generacion (RAG) en prototipos: usar el modelo como retriever ligero en pipelines RAG de bajo coste, dado su tamano de 300M parametros y su ventana de 2048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MTEB, recuperacion, clasificacion ni pares de similitud, por lo que no es posible comparar su rendimiento con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (302,9M parametros) y en torno a 0,6 GB en fp16/bf16; el repo ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. El modelo es lo bastante pequeno para ejecutarse tambien en CPU con latencia aceptable en lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en iGPU con memoria compartida para cargas ligeras.
- Opciones de despliegue: `sentence-transformers` (libreria nativa), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` presente en el repo), y servidores compatibles con la API de endpoints de Hugging Face. No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ehzawad/finetuned-gemma-embedding-300M | 302,9M | 2048 | 768 | Gemma | Hugging Face (30 descargas) |
| google/embeddinggemma-300m (base) | ~300M | 2048 | 768 | Gemma | Hugging Face (modelo oficial) |
| BAAI/bge-small-en-v1.5 | ~33M | 512 | 384 | MIT | Hugging Face |
| intfloat/multilingual-e5-small | ~118M | 512 | 384 | MIT | Hugging Face |

El modelo se posiciona como una variante afinada del EmbeddingGemma oficial, con la misma dimensionalidad y contexto pero sin metricas publicadas que justifiquen el ajuste. Frente a `bge-small-en-v1.5` o `multilingual-e5-small` ofrece mayor contexto (2048 frente a 512) y mas parametros, a costa de una licencia Gemma mas restrictiva y de una madurez mucho menor (sin evaluaciones ni comunidad). No hay datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks publicados, por lo que no puede afirmarse que el ajuste fino mejore al modelo base `google/embeddinggemma-300m`.
- Model card incompleta: las secciones de sesgos, riesgos, limitaciones, usos fuera de alcance y recomendaciones estan comentadas y vacias en el README.
- Idiomas no declarados: se desconoce la cobertura linguistica real del ajuste fino; no asumir comportamiento multilingue sin validacion propia.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que imponen restricciones y obligaciones adicionales frente a licencias permisivas como MIT o Apache 2.0.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios alejados de los datos de ajuste; conviene calibrar umbrales con datos propios.
- Madurez y mantenimiento: solo 30 descargas, 0 likes y un unico autor; no hay garantia de soporte, actualizaciones ni correccion de errores.
- Longitud de contexto limitada a 2048 tokens: los documentos mas largos deben trocearse, lo que puede perder contexto global.
- Sin variantes cuantizadas documentadas: el despliegue en entornos con llama.cpp u Ollama requeriria conversion propia y validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ehzawad/finetuned-gemma-embedding-300M
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/UKPLab/sentence-transformers
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
- Modelos con libreria sentence-transformers: https://huggingface.co/models?library=sentence-transformers
