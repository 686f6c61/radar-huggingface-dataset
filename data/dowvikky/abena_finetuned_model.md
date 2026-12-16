# DowVikky/Abena_finetuned_model

## Resumen

Abena_finetuned_model es un modelo de embeddings de frases (sentence transformer) derivado del modelo base Ghana-NLP/abena-base-asante-twi-uncased, especializado en lengua twi (asante twi, Ghana). Lo publica el usuario DowVikky en Hugging Face y su tarea principal es la similitud semantica y la recuperacion de informacion: convierte frases y parrafos en vectores densos de 768 dimensiones que se comparan mediante similitud coseno.

El modelo se ha ajustado con la libreria sentence-transformers usando la funcion de perdida CachedMultipleNegativesRankingLoss sobre un conjunto de datos de 58.664 pares, lo que lo orienta a tareas de retrieval y emparejamiento de frases. Con 177.853.440 parametros y una longitud maxima de secuencia de 128 tokens, es un modelo ligero pensado para busqueda semantica en un idioma de bajos recursos como el twi.

Su relevancia actual radica en que cubre un nicho poco atendido: la mayoria de los modelos de embeddings multilingues tienen un rendimiento desigual en lenguas africanas de bajos recursos, y un modelo afinado especificamente sobre twi puede mejorar la recuperacion de informacion en ese idioma. El repositorio ocupa 0,7 GB y las descargas y likes registrados son 0, por lo que se trata de un modelo reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, sentence transformer) |
| Parametros totales | 177.853.440 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | twi (asante twi); no se declaran otros idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de salida | 768 dimensiones |
| Funcion de similitud | similitud coseno |
| Libreria | sentence-transformers |
| Modalidad | texto |

## Arquitectura y entrenamiento

El modelo es un sentence transformer construido sobre un encoder BERT (Ghana-NLP/abena-base-asante-twi-uncased, variante uncased). Produce embeddings de 768 dimensiones a partir de frases de hasta 128 tokens y se compara con similitud coseno. Al ser un modelo de embeddings, no genera texto: su salida es un vector denso por frase o parrafo.

El ajuste se realizo con la libreria sentence-transformers y la funcion de perdida CachedMultipleNegativesRankingLoss, una variante de contrastive learning con negativos multiples en cache, adecuada para entrenar recuperadores densos con pares positivos. El conjunto de entrenamiento tiene 58.664 ejemplos. No se dispone de informacion sobre el numero de tokens totales, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO (no aplicables en un modelo de embeddings). El modelo base procede del proyecto Ghana-NLP, orientado a procesamiento de lenguaje natural en lenguas ghanesas.

## Capacidades

- Generacion de embeddings de frases y parrafos en twi (vectores de 768 dimensiones).
- Similitud semantica entre frases mediante similitud coseno.
- Recuperacion de informacion (retrieval) y busqueda semantica en twi.
- Extraccion de caracteristicas (feature-extraction) para tareas posteriores de clasificacion o clustering.
- Emparejamiento de frases y deteccion de duplicados semanticos.
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni agentes.
- No tiene capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada: el modelo esta orientado al twi; no se declaran otros idiomas.

## Casos de uso

- Busqueda semantica en twi: indexar un corpus de documentos en twi (por ejemplo, textos biblicos o articulos) y recuperar los pasajes mas relevantes para una consulta mediante similitud coseno entre embeddings.
- Sistemas de preguntas y respuestas extractivas: usar el modelo como recuperador en un pipeline RAG para localizar fragmentos relevantes en twi antes de pasarlos a un modelo generativo.
- Deduplicacion de textos: detectar documentos o frases casi identicas en un corpus en twi comparando embeddings con un umbral de similitud coseno.
- Clustering y organizacion de contenidos: agrupar noticias, comentarios o documentos en twi por tematica usando los embeddings como entrada a algoritmos de clustering.
- Clasificacion de textos con pocas etiquetas: usar los embeddings como caracteristicas para entrenar clasificadores ligeros (regresion logistica, SVM) en tareas de moderacion o categorizacion en twi.
- Recomendacion de contenido: sugerir articulos o pasajes similares a partir de la similitud entre embeddings de los documentos.
- Evaluacion de traduccion o parafraseo: medir la cercania semantica entre una frase original en twi y sus variantes o traducciones candidatas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | twi dev | twi test |
|---|---|---|
| Cosine Accuracy@1 | 0,9652 | 0,9531 |
| Cosine Accuracy@5 | 0,9900 | 1,0000 |
| Cosine Accuracy@10 | 1,0000 | 1,0000 |
| Cosine Precision@1 | 0,9652 | 0,9531 |
| Cosine Precision@10 | 0,1000 | 0,1000 |
| Cosine Recall@1 | 0,9652 | 0,9531 |
| Cosine Recall@10 | 1,0000 | 1,0000 |
| Cosine NDCG@10 | 0,9822 | 0,9827 |
| Cosine MRR@10 | 0,9766 | 0,9766 |
| Cosine MAP@10 | 0,9766 | 0,9766 |

La tarea evaluada es Information Retrieval. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en precision de entrenamiento (pesos safetensors); alrededor de 0,35 GB si se convierte a fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4090 o incluso en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TEI, el modelo esta marcado como endpoints_compatible), y exportacion a ONNX para inferencia optimizada. No se proporcionan pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un BERT base con secuencias de 128 tokens, la inferencia por lote en GPU es rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DowVikky/Abena_finetuned_model | 177,9 M | 128 tokens | Embeddings en twi | no disponible | Hugging Face |
| Ghana-NLP/abena-base-asante-twi-uncased | no disponible | no disponible | Modelo base BERT en twi | no disponible | Hugging Face |
| Modelos de embeddings multilingues (p. ej. familia multilingual-e5 o paraphrase-multilingual) | variable | 512 tokens aprox. | Embeddings multilingues | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La ventaja principal de este modelo frente a los embeddings multilingues genericos es su ajuste especifico sobre twi; la desventaja es su ventana de contexto de solo 128 tokens y la ausencia de datos de licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Ventana de contexto muy corta (128 tokens): los textos largos deben dividirse en fragmentos, lo que puede perder contexto.
- Modelo especializado en twi: no se declaran otros idiomas; su rendimiento fuera del twi es desconocido.
- Sesgos conocidos: no disponibles. Al entrenarse sobre un corpus de 58.664 pares, puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinacion: no aplica directamente porque no genera texto, pero los embeddings pueden producir recuperaciones erroneas si el dominio difiere del de entrenamiento.
- Resultados de benchmarks no verificados: el model-index indica explicitamente "verified: false".
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de uso en produccion ni validacion externa.
- No se proporcionan pesos cuantizados ni formato GGUF, lo que limita el despliegue en entornos sin Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DowVikky/Abena_finetuned_model
- Modelo base: https://huggingface.co/Ghana-NLP/abena-base-asante-twi-uncased
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Multiple Negatives Ranking (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
