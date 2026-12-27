# nasrellahkharroubi/DarijaDZ_skipgram_64

## Resumen

DarijaDZ_skipgram_64 es un conjunto de embeddings de palabras estaticos de tipo word2vec (skip-gram) con dimensionalidad 64, entrenado por Nasrellah Kharroubi sobre el corpus DarijaDZ de comentarios de YouTube y TikTok en dariya argelina (codigo de idioma `arq`). El modelo representa cada palabra como la media de los vectores de sus piezas subword generadas por un tokenizador SentencePiece unigram de 20.000 piezas, con una matriz de embeddings de 20.032 filas x 64 columnas.

El problema que resuelve es la ausencia de representaciones lexicas ligeras para dariya argelina, una variedad arabe de bajos recursos que se escribe de forma heterogenea en alfabeto arabe, en arabizi (caracteres latinos) y en mezclas de ambos, ademas de incorporar prestamos del frances. Al estar entrenado sobre ese registro real de redes sociales, el espacio vectorial cubre tanto formas en arabe como en arabizi y frances.

Es relevante porque ocupa un nicho muy especifico: embeddings de 64 dimensiones, con un fichero de pesos de unos 1,28 millones de parametros, que se pueden cargar en cualquier entorno de CPU con `safetensors` y `sentencepiece`, sin GPU ni frameworks de inferencia de modelos generativos. La contrapartida es que no es un modelo generativo ni de lenguaje: no tiene contexto, no genera texto y no dispone de pipeline en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Word2vec skip-gram sobre piezas subword (SentencePiece unigram); vector de palabra = media de los vectores de sus piezas |
| Parametros totales | 1.282.048 (matriz de 20.032 x 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; embeddings estaticos por pieza) |
| Tipos de cuantizacion | no disponible (pesos float en safetensors; al ser una matriz pequena no se documentan variantes cuantizadas) |
| Idiomas soportados | `arq` (dariya argelina, incluyendo escritura arabe, arabizi y mezcla con frances) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, tensor `embeddings`); tokenizador SentencePiece (`unigram_20000.model`) y `config.json` |

## Arquitectura y entrenamiento

Arquitectura de embeddings estaticos de tipo word2vec skip-gram, sin capas contextuales ni mecanismo de atencion. El vocabulario lo fija un modelo SentencePiece unigram de 20.032 piezas, de las cuales las 20.000 primeras son las piezas reales y las filas extra hasta 20.032 estan acolchadas a un multiplo de 32 para facilitar el alineado en GPU, segun indica la model card. La dimensionalidad es de 64, por lo que cada pieza se representa con un vector de 64 componentes y el vector de una palabra se obtiene promediando los vectores de sus piezas.

El entrenamiento se realizo sobre el corpus DarijaDZ (comentarios de YouTube y TikTok en dariya argelina en alfabeto arabe, arabizi y scripts mixtos), tokenizado con el modelo unigram de 20K. Hiperparametros declarados: skip-gram con 32 filas por lote, 10 epocas (2.797.870 pasos), muestreo negativo con 5 negativos, tasa de aprendizaje 0,002 y submuestreo de tokens frecuentes. No se documenta uso de RLHF, DPO ni ajuste por instrucciones, lo cual es coherente con el tipo de modelo. La model card incluye un grafico t-SNE de palabras frecuentes del corpus frente a palabras de evaluacion curadas, donde se aprecian agrupaciones de arabizi y frances.

## Capacidades

- Representacion vectorial de palabras y piezas subword en dariya argelina (64 dimensiones).
- Manejo de escritura heterogenea: alfabeto arabe, arabizi y mezclas de scripts y prestamos del frances, al estar entrenado sobre comentarios reales de redes sociales.
- Composicion de vectores a nivel de palabra por media de piezas, lo que permite representar palabras fuera de vocabulario mediante sus subwords.
- Utilidades derivables de embeddings estaticos: similitud coseno, busqueda de vecinos mas cercanos, analogias y agrupamiento (la model card muestra un t-SNE).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni comportamiento de agente: es una matriz de embeddings estatica.

## Casos de uso

- Clasificacion de sentimiento o toxicidad en comentarios de YouTube y TikTok argelinos: usar la media de vectores de las piezas de cada comentario como caracteristica de entrada para un clasificador ligero (regresion logistica o SVM), aprovechando que el modelo cubre el registro real de comentarios.
- Normalizacion de texto y deteccion de variantes: agrupar por similitud coseno formas arabizi y arabe de una misma palabra (por ejemplo, variantes ortograficas de un termino comun), gracias a que ambos scripts estan presentes en el corpus de entrenamiento.
- Expansion de consultas en buscadores o sistemas de recuperacion sobre contenido argelino: generar vecinos cercanos de una palabra clave para ampliar la consulta con sinonimos o variantes ortograficas.
- Etiquetado y arranque en frio de corpus: inicializar o pre-agrupar vocabulario en tareas de mineria de datos sociales cuando no hay etiquetas, usando agrupamiento sobre los embeddings (el autor publica un t-SNE para este tipo de analisis).
- Deteccion y analisis de prestamos del frances: estudiar las agrupaciones de palabras francesas y arabizi en la dariya argelina mediante vecinos cercanos y visualizacion t-SNE.
- Filtrado previo para pipelines de datos: descartar o marcar comentarios fuera de dominio o en idiomas distintos del `arq` a partir de la distancia de sus tokens al espacio de embeddings, antes de alimentar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un grafico t-SNE cualitativo de palabras frecuentes frente a palabras de evaluacion curadas, sin metricas numericas de similitud, analogia o rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. La matriz de 20.032 x 64 en float32 ocupa alrededor de 5 MB, por lo que cabe en CPU, en movil y en cualquier GPU, incluidos iGPU.
- GPU recomendadas: innecesarias. Cualquier CPU moderna basta; en GPU, cualquier modelo (RTX 3060 en adelante, A100, H100) ejecutaria la operacion de forma trivial.
- Cabe en GPU consumer: si, en cualquiera, con un consumo de memoria del orden de megabytes.
- Opciones de despliegue: carga directa con `safetensors.numpy.load_file` y `sentencepiece` como indica la model card; no aplica vLLM, TGI, llama.cpp ni Ollama, que estan pensados para modelos generativos.
- Latencia y throughput estimados: no disponibles de forma publicada; al tratarse de una matriz de hace 1,28 millones de parametros, la consulta de vectores y vecinos mas cercanos es del orden de microsegundos a milisegundos en CPU, dependiendo del indice de busqueda.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DarijaDZ_skipgram_64 | word2vec skip-gram sobre SentencePiece unigram | 64 | 20.032 piezas | `arq` (dariya argelina) | no disponible | Hugging Face |
| Alternativas especificas de dariya argelina | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Embeddings multilingues generalistas (familia tipo fastText o similares) | no disponible en la informacion proporcionada | no disponible | no disponible | multilingue | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de dariya argelina con los que contrastar parametros, contexto o rendimiento. La comparativa mas alla de esta ficha queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto y no puede responder instrucciones ni ejecutar tareas de razonamiento.
- Sesgos derivados del corpus: los comentarios de YouTube y TikTok sobrerrepresentan registro informal, jerga, insultos y temas virales, lo que condiciona los vecinos mas cercanos y puede introducir sesgos sociales y de genero.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud coseno puede devolver vecinos espurios para palabras raras o piezas con pocas ocurrencias.
- Cobertura lexica limitada a 20.000 piezas y 64 dimensiones; la dimensionalidad es baja, lo que reduce la precision en tareas finas de desambiguacion.
- Mezcla de scripts y ausencia de normalizacion documentada: la model card no especifica reglas de normalizacion del texto de entrada, por lo que los resultados dependen de como se preprocese en produccion.
- Etiquetas y metadatos incompletos: no hay licencia declarada, no hay pipeline en el Hub y el numero de descargas es muy bajo (14) y sin valoraciones, de modo que el mantenimiento y la trazabilidad del modelo no estan garantizados.
- Repo con tamano reportado de 0.0 GB en los metadatos del Hub y datos de creacion y actualizacion en 2026: conviene verificar la integridad de los ficheros antes de integrarlos en un pipeline.
- Restricciones de licencia para uso comercial: no disponibles; sin licencia explicita, el uso en produccion queda sujeto a la normativa de derechos de autor y a la del corpus de origen, lo que es un riesgo relevante.
- No se reportan evaluaciones cuantitativas, por lo que no hay evidencia numerica de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nasrellahkharroubi/DarijaDZ_skipgram_64
- Dataset de entrenamiento: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- Fichero de pesos: https://huggingface.co/nasrellahkharroubi/DarijaDZ_skipgram_64/blob/main/model.safetensors
- Tokenizador SentencePiece: https://huggingface.co/nasrellahkharroubi/DarijaDZ_skipgram_64/blob/main/unigram_20000.model
- Grafico t-SNE citado en la model card: https://huggingface.co/nasrellahkharroubi/DarijaDZ_skipgram_64/blob/main/tsne_frequent_words.png
