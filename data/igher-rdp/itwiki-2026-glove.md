# igher-rdp/itwiki-2026-glove

## Resumen

`itwiki-2026-glove` es una familia de embeddings estaticos de palabras en italiano, distribuida por el usuario igher-rdp, entrenada desde cero sobre el volcado de Wikipedia en italiano del 1 de diciembre de 2026 (`itwiki-20261201`: 1.824.670 articulos y 765.753.202 tokens). No es un modelo generativo sino un conjunto de vectores GloVe en cinco dimensionalidades (25D, 50D, 100D, 200D y 300D) con un vocabulario comun de 992.781 palabras, pensado para tareas de extraccion de caracteristicas y NLP clasico en italiano.

La relevancia de la publicacion reside en que actualiza y sustituye al referente archivado `MartinoMensio/it_vectors_wiki_spacy` (300D), superandolo en analogias de palabras en italiano (42,43% frente a 37,14% en modo cased full-vocab; 63,11% frente a 58,14% en paridad top-30k) y en 7 de las 8 pruebas de similitud y relacion semantica. Las cinco dimensiones comparten exactamente el mismo corpus, vocabulario (`min_count=5`) y matriz de coocurrencia (1.170.166.800 registros), lo que permite comparar dimensiones sin factores de confusion.

El repositorio ocupa 2,5 GB y se distribuye en formato texto word2vec comprimido (`.txt.gz`), cargable directamente con gensim, NumPy, PyTorch o spaCy. Licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GloVe (modelo de coocurrencia global de palabras), embeddings estaticos; no es un transformer |
| Parametros totales | No aplica en el sentido habitual: 992.781 vectores por dimensionalidad (25D a 300D), es decir, entre ~24,8 M y ~297,8 M de valores float |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; los embeddings estaticos no tienen ventana de contexto, representan tokens individuales |
| Tipos de cuantizacion | No disponible; se publican pesos en texto plano (float sin comprimir a nivel de formato), sin variantes cuantizadas |
| Idiomas soportados | Italiano (`it`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Texto word2vec (`.txt.gz`) con cabecera `992781 <D>`; tambien `vocab.txt` y ficheros JSON de evaluacion por directorio |

## Arquitectura y entrenamiento

Se trata de embeddings GloVe clasicos, no de una red neuronal profunda en el sentido de los LLM: el modelo factoriza una matriz de coocurrencia de palabras mediante perdida de minimos cuadrados ponderada. Los cinco modelos (25D, 50D, 100D, 200D, 300D) se entrenaron desde cero sobre el dump `itwiki-20261201` con tokenizacion `spacy.blank("it")` sensible a mayusculas y que preserva puntuacion, generando un vocabulario de 992.781 palabras con `min_count=5` y una matriz de 1.170.166.800 registros de coocurrencia. Al compartir corpus, vocabulario y matriz, las diferencias de rendimiento entre dimensiones son atribuibles exclusivamente a la dimensionalidad.

No hay informacion disponible sobre numero de epocas, ventana de coocurrencia, funcion de ponderacion, ni sobre tecnicas de refinamiento posteriores (RLHF, DPO, post-procesado de isotropia). Los ficheros `intrinsic_eval.json` incluyen metricas de isotropia y geometria, lo que sugiere que la isotropia se midio, aunque no se detalla si se aplico algun metodo correctivo.

## Capacidades

- Representacion de palabras en italiano como vectores densos de 25, 50, 100, 200 o 300 dimensiones.
- Computo de similitud coseno entre palabras y recuperacion de vecinos mas cercanos (`most_similar`).
- Resolucion de analogias de palabras en italiano (secciones semanticas y sintacticas).
- Extraccion de caracteristicas para modelos posteriores (clasificacion de texto, NER, etiquetado de categorias, clustering).
- Integracion directa con gensim (`KeyedVectors`), NumPy, PyTorch y spaCy.
- Vocabulario amplio de 992.781 entradas, con lista de frecuencias (`vocab.txt`) para filtrar por frecuencia.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: es un modelo puramente de embeddings estaticos.

## Casos de uso

- Linea base de similitud semantica en italiano: usar `most_similar` y `similarity` para construir sistemas de sinónimos, expansión de consultas o detección de duplicados léxicos en corpus italianos, aprovechando los 992.781 términos del vocabulario.
- Extracción de características para clasificación de textos: promediar los vectores de tokens de un documento (con la variante 100D o 200D) y alimentar con ellos un clasificador ligero (regresión logística, SVM) para análisis de sentimiento o categorización de noticias en italiano, sin necesidad de GPU.
- Sistemas de recuperación y búsqueda por similitud: indexar vectores de 100D o 200D en FAISS o hnswlib para búsqueda semántica de términos o expansión de consultas en un motor de búsqueda sobre contenido de Wikipedia italiana.
- Procesamiento en entornos con recursos muy limitados: la variante 25D (99,3 MiB comprimidos) permite prototipado rápido en CPU y despliegue en dispositivos embebidos o contenedores pequeños donde no cabe un modelo neuronal.
- Integración en pipelines de spaCy: cargar los vectores como `vectors` de un modelo `it_core_news` para mejorar la similitud léxica de un pipeline existente sin reentrenar el componente de embeddings.
- Evaluación y comparación metodológica: usar los cinco tamaños con corpus y matriz idénticos para estudiar el efecto de la dimensionalidad en tareas intrínsecas italianas, con los JSON de evaluación ya incluidos.
- Análisis exploratorio de sesgos léxicos: inspeccionar las listas de vecinos más cercanos de términos sensibles sobre un corpus enciclopédico italiano actualizado (diciembre de 2026) para auditorías preliminares de sesgo.

## Benchmarks y rendimiento

Analogías de palabras en italiano (`questions-words-ITA.txt`, 19 secciones, 19.791 cuadrupletas, `gensim 4.4.0`, `dummy4unknown=False`):

| Modelo | Dim | Cased full-vocab | Gensim 4 por defecto (300k) | Paridad MartinoMensio (30k) |
|---|---:|---|---|---|
| `itwiki_2026_glove_25d` | 25 | 9,08% (sem 6,57% / syn 11,43%) | 11,76% (sem 6,64% / syn 16,91%) | 17,93% (sem 12,41% / syn 22,32%) |
| `itwiki_2026_glove_50d` | 50 | 17,75% (sem 15,46% / syn 19,88%) | 22,97% (sem 15,91% / syn 30,08%) | 34,42% (sem 25,78% / syn 41,28%) |
| `itwiki_2026_glove_100d` | 100 | 30,63% (sem 33,33% / syn 28,11%) | 38,36% (sem 33,94% / syn 42,82%) | 51,45% (sem 45,27% / syn 56,35%) |
| `itwiki_2026_glove_200d` | 200 | 39,67% (sem 49,09% / syn 30,87%) | 48,56% (sem 50,06% / syn 47,04%) | 60,67% (sem 59,30% / syn 61,75%) |
| `itwiki_2026_glove_300d` | 300 | 42,43% (sem 54,57% / syn 31,11%) | 51,68% (sem 56,04% / syn 47,29%) | 63,11% (sem 64,18% / syn 62,27%) |
| MartinoMensio (referencia 300D, archivado) | 300 | 37,14% (sem 49,89% / syn 25,24%) | 45,54% (sem 50,92% / syn 40,22%) | 58,14% (sem 59,79% / syn 56,99%) |

Cobertura OOV en analogias: 7,89% en cased full-vocab, 13,87% en Gensim 4 por defecto y 63,26% en paridad 30k.

Similitud y relación semántica en italiano (Spearman ρ, evaluación con búsqueda exacta y fallback a minúsculas/mayúscula inicial, media de vectores normalizados L2 para elementos multi-palabra de SemEval-17): la model card cita cobertura del 98,9% (988/999) en SimLex-999-IT, 97,7% (342/350) en WS353-IT, 99,4% (497/500) en SemEval-17 All (99,2%, 367/370 de palabra única) y 96,9% (63/65) en el conjunto restante, pero los valores numéricos de correlación truncados en la información disponible **no están disponibles**. Los detalles completos están en cada `intrinsic_eval.json` y en `intrinsic_benchmark_summary.json`.

## Requisitos de hardware

- Inferencia puramente en CPU; no requiere GPU. El texto expone entre ~25 M y ~298 M de valores float, por lo que en memoria los vectores caben casi en cualquier equipo moderno.
- Tamaño en disco (comprimido `.txt.gz`): 99,3 MiB (25D), 188,6 MiB (50D), 363,8 MiB (100D), 704,4 MiB (200D) y 1039,3 MiB (300D).
- En RAM tras la carga como `KeyedVectors`, el espacio de vectores es del orden de 100 MB (25D) a ~1,2 GB (300D), más el índice de vocabulario.
- Cabe en cualquier GPU de consumo, pero no es necesario: es un caso de uso típico de portátil o servidor sin acelerador. No hay beneficio sustancial conocido de ejecutarlo en A100, H100 o RTX 4090.
- Opciones de despliegue: gensim (`KeyedVectors.load_word2vec_format`), NumPy (lectura directa del `.txt.gz`), PyTorch (`torchtext` o parsing propio), spaCy (como vectores de un pipeline) y cualquier backend de recuperación vectorial para indexar (FAISS, hnswlib).
- Latencia y throughput: no se han publicado métricas de latencia ni de rendimiento del repositorio. Al ser una búsqueda por tabla de vectores en memoria, la consulta de similitud es O(vocabulario) por búsqueda exacta, aunque el coste dominante es despreciable frente a un modelo neuronal.

## Comparativa con modelos similares

| Modelo | Dimensiones | Vocabulario | Corpus / idioma | Licencia | Estado |
|---|---|---|---|---|---|
| `itwiki-2026-glove` (este) | 25/50/100/200/300 | 992.781 | Wikipedia IT, dic. 2026 | CC-BY-SA-4.0 | Activo, dic. 2026 |
| `MartinoMensio/it_vectors_wiki_spacy` | 300 | 758.358 | Wikipedia IT anterior, tokenización spaCy v2 | No disponible en la información proporcionada | Archivado, referencia |
| `fastText` vectores italianos (cc.it.300) | 300 | No disponible | Common Crawl + Wikipedia IT | No disponible en la información proporcionada | No verificado en esta ficha |

La comparación directa disponible se limita a `MartinoMensio/it_vectors_wiki_spacy`: el conjunto 300D de este repositorio supera a la referencia archivada en 42,43% frente a 37,14% (cased full-vocab) y 63,11% frente a 58,14% (paridad top-30k), y la model card señala que supera a la referencia en 7 de las 8 pruebas intrínsecas italianas. No hay datos de comparación frente a fastText, word2vec, embeddings contextuales tipo BERT italiano ni a embeddings de modelos grandes, por lo que esas comparativas no están disponibles.

## Limitaciones y advertencias

- Son embeddings estáticos: una palabra tiene un único vector, sin desambiguación de sentido según contexto ni capacidad de captar polisemia.
- Vocabulario limitado a 992.781 entradas; las palabras OOV no tienen representación y las tasas de OOV en analogías alcanzan el 7,89% (cased full-vocab) y el 13,87% (Gensim 4 por defecto), con un salto al 63,26% si se restringe el vocabulario a 30.000 entradas.
- La licencia CC-BY-SA-4.0 obliga a atribución y a compartir bajo licencia compatible las obras derivadas; conviene revisar las implicaciones para uso comercial en productos derivados.
- Sesgos heredados de Wikipedia en italiano: el corpus es enciclopédico, con mayor representación de entidades y temas presentes en Wikipedia y menor cobertura de lenguaje coloquial, jerga o redes sociales.
- Potencial de amplificación de sesgos de género, geográficos o políticos presentes en el corpus; las listas de vecinos más cercanos deben auditarse antes de usarse en aplicaciones sensibles.
- No es un modelo generativo: no debe evaluarse frente a benchmarks de MMLU, HumanEval o GSM8K.
- El repositorio tiene 0 descargas y 0 likes al momento de la consulta: no existe evidencia comunitaria de validación independiente más allá de los JSON de evaluación del autor.
- No se han publicado detalles sobre num_epochs, ventana de coocurrencia, ponderación ni validación externa más allá de las pruebas intrínsecas del autor.
- La información de la ficha se basa únicamente en la model card y el listado de la plataforma; el resto de datos del ecosistema de embeddings italianos (fastText, word2vec, otros) no ha sido verificado.
- La fecha de creación del repositorio es 30 de diciembre de 2026, por lo que es una publicación muy reciente y su estabilidad en uso productivo a largo plazo aún no está documentada.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/igher-rdp/itwiki-2026-glove
- DOI del repositorio: https://doi.org/10.57967/hf/12910
- Referencia archivada de comparación: https://github.com/MartinoMensio/it_vectors_wiki_spacy
- Conjunto de datos base: https://huggingface.co/datasets/wikimedia/wikipedia
- Resultados de búsqueda web proporcionados: no contienen enlaces relacionados con este modelo (el único resultado versa sobre un supuesto anuncio de demostración de la hipótesis de Riemann en Zhihu y no es pertinente ni verificable).
