# MineAITechnology/mine-embed-v3-pilot

## Resumen

`mine-embed-v3-pilot` es un modelo de embeddings de texto multilingue y multidominio (texto general, codigo y matematicas) desarrollado por MineAI Technology. Se trata de un ajuste continuado de `intfloat/multilingual-e5-small` (MIT) al que se le anadieron cuatro capas adicionales sobre el backbone y se entreno con objetivos contrastivos y de destilacion. El resultado es un encoder de 124,8 millones de parametros con dimension de embedding de 384 y una ventana de secuencia entrenada con consultas de 64 tokens y pasajes de 256 tokens.

El modelo cubre 42 idiomas en sus datos de entrenamiento (incluido el castellano) y el backbone subyacente abarca unos 100 idiomas. Su relevancia radica en que compite en la franja de modelos pequenos (107-135 M de parametros) con un promedio de 66,33 puntos en una evaluacion propia de 16 tareas de MTEB, superando a su modelo base y quedando tercero de ocho modelos medidos. Es importante senalar que los pesos son privados y no se distribuyen: el repositorio de Hugging Face contiene unicamente la model card y los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone `intfloat/multilingual-e5-small` con 4 capas adicionales) |
| Parametros totales | 124,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con consultas de 64 tokens y pasajes de 256 tokens; evaluado a 128 tokens |
| Dimension de embedding | 384 |
| Pooling | Mean pooling con normalizacion L2; no requiere prefijo de prompt |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 42 idiomas en entrenamiento (ar, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, gl, he, hi, hr, hu, id, it, ja, ka, ko, lt, mk, nl, pl, pt, ro, ru, sk, sl, sr, sv, sw, th, tr, uk, ur, vi, zh); el backbone cubre unos 100 |
| Licencia | MIT segun metadatos de Hugging Face; la model card indica que la licencia final depende de los datos de entrenamiento y del modelo base y "no esta fijada todavia" |
| Formato de pesos | No disponible (pesos privados, no distribuidos) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small` como backbone y le anade cuatro capas extra con inicializacion cercana a la identidad, lo que incrementa el total hasta 124,8 M de parametros. Sobre esa arquitectura se aplica un entrenamiento contrastivo con InfoNCE simetrico (temperatura 1/50) combinado con destilacion de embeddings desde `BAAI/bge-m3` con peso 3,0, manteniendo congelados los embeddings de palabra. El entrenamiento consta de 6700 pasos con batch de 256, lo que equivale a aproximadamente 1,7 millones de pares, con una tasa de aprendizaje de 3e-05.

Los datos de entrenamiento combinan pares multilingues, codigo, matematicas y preguntas y respuestas medicas de conjuntos publicos; el conjunto empaquetado de entrenamiento se mantiene privado. La model card no detalla la composicion exacta ni el numero total de tokens procesados. No se menciona el uso de RLHF ni DPO, algo coherente con un modelo de embeddings.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Soporte multilingue en 42 idiomas de entrenamiento, con cobertura potencial de unos 100 idiomas gracias al backbone.
- Capacidad multidominio: texto general, codigo y matematicas.
- Entrenamiento adicional con datos de preguntas y respuestas medicas.
- No requiere prefijo de prompt (a diferencia de la familia E5 original, que usa "query:" y "passage:").
- Compatible con `sentence-transformers` y con la API de inferencia de Hugging Face (tag `endpoints_compatible`).
- No dispone de tool calling, modo de razonamiento, vision ni audio: es un encoder puro de embeddings.

## Casos de uso

- Busqueda semantica multilingue: el modelo genera embeddings normalizados de 384 dimensiones que permiten construir indices vectoriales para recuperar documentos en cualquiera de los 42 idiomas soportados, con consultas de hasta 64 tokens y pasajes de hasta 256.
- Clustering de documentos: con un promedio de 41,10 en la categoria de clustering (7,03 puntos por encima de su modelo base), es adecuado para agrupar noticias, tickets o resenas por tematica sin etiquetas previas.
- Deduplicacion y near-duplicate detection: la similitud coseno sobre embeddings L2-normalizados permite detectar contenido duplicado en corpus multilingues, aprovechando el buen rendimiento en PairClassification (82,99).
- Recuperacion aumentada (RAG) en dominios tecnicos: al incluir datos de codigo y matematicas en el entrenamiento, puede indexar documentacion tecnica, fragmentos de codigo y enunciados matematicos en un mismo espacio vectorial.
- Clasificacion de texto por similitud: comparar embeddings de documentos contra prototipos de clase para tareas de moderacion, enrutamiento de tickets o analisis de sentimiento ligero, con 66,57 en Classification.
- Alineacion de corpus bilingues: con 78,49 en BitextMining (4,64 puntos por encima del modelo base en NTREXBitextMining), sirve para emparejar frases entre idiomas en tareas de traduccion o construccion de datasets paralelos.
- Busqueda en bases de conocimiento medicas: el entrenamiento incluye Q&A medicas, lo que lo hace util para recuperar respuestas o articulos relacionados en ese dominio.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre 16 tareas de MTEB 1.36.15 restringidas a 21 idiomas, con longitud maxima de 128 tokens, batch 64, fp32, en 2x Tesla T4 (2026-11-22). No es la leaderboard oficial de MMTEB.

| Rank | Modelo | Parametros (M) | Promedio (16 tareas) | STS | Classification | PairClassification | BitextMining | Clustering | Retrieval |
|---|---|---|---|---|---|---|---|---|---|
| 1 | multilingual-e5-base | 278,0 | 68,17 | 72,65 | 69,61 | 82,21 | 77,71 | 33,76 | 50,72 |
| 2 | paraphrase-multilingual-mpnet-base-v2 | 278,0 | 66,48 | 75,93 | 68,53 | 89,91 | 69,58 | 43,01 | 31,37 |
| 3 | mine-embed-v3-pilot | 124,8 | 66,33 | 71,86 | 66,57 | 82,99 | 78,49 | 41,10 | 41,12 |
| 4 | multilingual-e5-small | 117,7 | 66,05 | 71,75 | 66,72 | 80,85 | 74,59 | 34,07 | 48,16 |
| 5 | mine-embed-prev-117M | 117,7 | 65,72 | 70,35 | 65,73 | 82,77 | 78,62 | 40,40 | 41,45 |
| 6 | paraphrase-multilingual-MiniLM-L12-v2 | 117,7 | 62,42 | 72,65 | 64,61 | 87,29 | 60,26 | 41,26 | 28,34 |
| 7 | granite-embedding-107m-multilingual | 107,0 | 61,82 | 67,40 | 63,80 | 77,72 | 59,58 | 39,25 | 45,17 |
| 8 | distiluse-base-multilingual-cased-v2 | 135,1 | 60,58 | 71,53 | 64,99 | 79,63 | 63,29 | 33,56 | 22,71 |

Comparacion directa con el modelo base (`multilingual-e5-small`): gana en 10 tareas, pierde en 6, con una diferencia media de +0,28 puntos. Mayores mejoras: SIB200ClusteringS2S (+7,03), NTREXBitextMining (+4,64) y XNLI (+3,76). Mayores perdidas: MIRACLRetrievalHardNegatives (-12,39), AmazonCounterfactualClassification (-2,35) y XPQARetrieval (-1,69). En la categoria de Retrieval cae 7,04 puntos respecto al base (41,12 frente a 48,16), lo que supone una advertencia importante para uso en recuperacion.

Comparacion con el modelo previo (`mine-embed-prev-117M`): gana en 12 tareas, pierde en 4, con diferencia media de +0,61 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 para 124,8 M de parametros (500 MB aproximadamente); en fp16 unos 250 MB; en int8 unos 125 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para cargas pequenas y en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) para lotes grandes. Las evaluaciones del autor se hicieron en 2x Tesla T4.
- Opciones de despliegue: `sentence-transformers`, Hugging Face Inference Endpoints (tag `endpoints_compatible`), y en principio cualquier runtime compatible con transformers (ONNX, TensorRT) una vez disponibles los pesos, que actualmente son privados.
- Latencia y throughput: no disponible; el autor no publica mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto | Promedio (16 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mine-embed-v3-pilot | 124,8 | 64/256 (entrenamiento), 128 (eval) | 66,33 | MIT (segun metadatos); pendiente de fijar segun model card | Pesos privados |
| multilingual-e5-small | 117,7 | 512 | 66,05 | MIT | Publico |
| multilingual-e5-base | 278,0 | 512 | 68,17 | MIT | Publico |
| paraphrase-multilingual-mpnet-base-v2 | 278,0 | 128 | 66,48 | Apache 2.0 | Publico |
| granite-embedding-107m-multilingual | 107,0 | 512 | 61,82 | Apache 2.0 | Publico |

`mine-embed-v3-pilot` supera a su base en promedio (+0,28) pero pierde claramente en recuperacion (-7,04). Frente a `multilingual-e5-base` (mas del doble de parametros) queda 1,84 puntos por debajo, lo que es un resultado competitivo para su tamano. La principal desventaja practica es la no disponibilidad de pesos.

## Limitaciones y advertencias

- Los pesos son privados y no se distribuyen: el repositorio solo contiene la model card y los benchmarks, por lo que el modelo no se puede usar en produccion actualmente.
- La licencia aparece como MIT en los metadatos de Hugging Face, pero la model card indica que la licencia final depende de los datos de entrenamiento y del modelo base y "no esta fijada todavia". Existe una contradiccion que debe resolverse antes de cualquier uso comercial.
- Caida significativa en recuperacion: -7,04 puntos en la categoria Retrieval respecto a `multilingual-e5-small`, con una perdida de 12,39 puntos en MIRACLRetrievalHardNegatives. No es recomendable para sistemas RAG o busqueda documental exigente sin validacion previa.
- Ventana de contexto corta: entrenado con consultas de 64 tokens y pasajes de 256 tokens, y evaluado a 128 tokens. Documentos largos requeriran troceado.
- Los benchmarks son propios del autor, no oficiales de MMTEB, y comparan solo 8 modelos pequenos (107-278 M). Modelos de 0,5B a 8B superan estas cifras segun la propia model card.
- El conjunto de entrenamiento es privado, lo que impide auditar la composicion de datos, posibles sesgos o contaminacion de benchmarks.
- Riesgo de sesgo linguistico: aunque cubre 42 idiomas, el rendimiento puede variar entre idiomas y no se publican resultados desglosados por idioma.
- No se han publicado mediciones de latencia, throughput ni requisitos de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/MineAITechnology/mine-embed-v3-pilot
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo de destilacion: https://huggingface.co/BAAI/bge-m3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
