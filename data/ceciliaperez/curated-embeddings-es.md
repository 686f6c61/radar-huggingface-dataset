# CeciliaPerez/curated-embeddings-es

## Resumen

`curated-embeddings-es` es un conjunto de embeddings de palabras en castellano publicado por CeciliaPerez en Hugging Face. El modelo se distribuye en formato Gensim Word2Vec y esta etiquetado para la tarea de extraccion de caracteristicas (`feature-extraction`), lo que significa que su proposito es representar palabras como vectores densos de dimension fija para su uso en tareas de procesamiento del lenguaje natural.

A diferencia de los modelos de lenguaje generativos, este artefacto no produce texto: genera representaciones vectoriales que se emplean como entrada en clasificadores, sistemas de recuperacion, analisis de similitud semantica o como capa de embeddings en arquitecturas mas complejas. Su relevancia radica en que ofrece una base vectorial en castellano bajo licencia MIT, lo que facilita su integracion en proyectos comerciales sin restricciones adicionales.

El repositorio ocupa 1,8 GB y fue creado en diciembre de 2026. No se dispone de informacion publica sobre el corpus de entrenamiento, la dimension de los vectores ni los hiperparametros utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Word2Vec (Gensim) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings de palabras, no de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | castellano (es) |
| Licencia | MIT |
| Formato de pesos | Gensim Word2Vec (formato nativo de gensim) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de Word2Vec, un metodo de aprendizaje no supervisado que proyecta palabras en un espacio vectorial continuo de baja dimension. Word2Vec puede entrenarse con dos variantes principales (CBOW o Skip-gram, con o sin negative sampling), pero la model card no especifica cual se utilizo ni los hiperparametros asociados.

No se ha publicado informacion sobre el corpus de entrenamiento: no se indica el numero de tokens, la composicion del dataset, el dominio de las fuentes ni si se aplicaron tecnicas de filtrado o curaduria. El calificativo "curated" en el nombre del repositorio sugiere que el autor realizo algun proceso de seleccion o limpieza del vocabulario, pero no se documenta en que consistio. Tampoco se mencionan tecnicas de refinamiento como retrofitting, post-procesado o alineacion con otros espacios vectoriales.

## Capacidades

- Generacion de representaciones vectoriales de palabras en castellano.
- Calculo de similitud semantica entre palabras mediante distancia coseno o producto escalar.
- Soporte para operaciones algebraicas sobre vectores (analogias del tipo "rey - hombre + mujer").
- Uso como capa de embeddings en modelos supervisados de clasificacion de texto.
- Extraccion de caracteristicas para tareas de recuperacion de informacion y clustering.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio).

## Casos de uso

- Clasificacion de documentos en castellano: el modelo puede generar la representacion vectorial de cada palabra y agregarla (promedio, suma ponderada) para alimentar un clasificador supervisado de noticias, resenas o tickets de soporte. Es adecuado porque ofrece embeddings en castellano listos para usar sin necesidad de entrenar desde cero.
- Busqueda semantica en catalogos: integrado en un indice vectorial, permite recuperar documentos o productos cuya representacion agregada sea cercana a la consulta del usuario. Su utilidad depende de la calidad del vocabulario cubierto, que no se documenta.
- Analisis de similitud y deduplicacion: permite detectar terminos o frases casi identicas en corpus de castellano, util en tareas de normalizacion de datos y limpieza de bases de conocimiento.
- Sistemas de recomendacion basados en contenido: las representaciones de palabras clave de articulos o perfiles de usuario pueden alimentar un motor de recomendacion que calcule afinidad tematica.
- Extraccion de caracteristicas para modelos downstream: sirve como capa de entrada en redes neuronales para tareas de etiquetado de secuencias, analisis de sentimiento o reconocimiento de entidades, especialmente cuando no se dispone de un modelo preentrenado especifico.
- Exploracion de espacios semanticos y visualizacion: los vectores pueden proyectarse con tecnicas como t-SNE o UMAP para estudiar agrupaciones lexicas y relaciones semanticas en castellano, util en investigacion linguistica o analisis exploratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,8 GB en disco, lo que sugiere que el conjunto de vectores puede cargarse integramente en memoria RAM en la mayoria de equipos.
- GPU recomendadas: no se requiere GPU para la inferencia; Word2Vec es una consulta de tabla de vectores y puede ejecutarse en CPU.
- Cabe en GPU consumer: si, aunque no es necesario; la carga en memoria es inferior a 2 GB.
- Opciones de despliegue: Gensim (carga nativa del modelo), conversion a otros formatos mediante herramientas de Gensim, o exportacion a un indice vectorial (FAISS, Annoy) para busqueda por similitud.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| `CeciliaPerez/curated-embeddings-es` | Word2Vec (Gensim) | Castellano | MIT | Hugging Face |
| fastText (cc.es.300) | Embeddings de subpalabras | Castellano | MIT (segun distribucion de fastText) | Web de fastText |
| BETO (`dccuchile/bert-base-spanish-wwm-cased`) | Transformer contextual | Castellano | MIT | Hugging Face |
| Spanish Word2Vec de terceros (varios repositorios) | Word2Vec | Castellano | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La principal diferencia frente a BETO es que este ultimo produce embeddings contextuales (dependientes de la frase), mientras que `curated-embeddings-es` produce vectores estaticos por palabra. Frente a fastText, Word2Vec no modela subpalabras, lo que puede afectar a palabras poco frecuentes u OOV.

## Limitaciones y advertencias

- No se documenta el corpus de entrenamiento, por lo que se desconocen sesgos potenciales derivados de las fuentes utilizadas.
- Al ser un modelo de vectores estaticos, no captura polisemia ni contexto: una misma palabra recibe siempre el mismo vector independientemente de la frase.
- No se especifica la dimension de los vectores ni el tamano del vocabulario, datos clave para planificar su integracion.
- Riesgo de palabras fuera de vocabulario (OOV) sin mecanismo de subpalabras que lo mitigue.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre la procedencia de los datos de entrenamiento.
- No se han publicado evaluaciones de calidad (similitud semantica, analogias, cobertura) que permitan estimar su rendimiento frente a alternativas.
- El modelo no es adecuado para tareas generativas ni para contextos que requieran comprension de secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/CeciliaPerez/curated-embeddings-es
- DOI: https://doi.org/10.57967/hf/12412
