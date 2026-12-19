# Nanthasit/sakthai-embedding-multilingual

## Resumen

SakThai Embedding Multilingual es un modelo de embeddings de frases (sentence-transformers) desarrollado por Nanthasit, afinado a partir de `microsoft/Multilingual-MiniLM-L12-H384`. Su funcion es convertir texto en vectores densos de 384 dimensiones para tareas de similitud semantica, busqueda semantica y recuperacion de informacion multilingue (RAG). Con 117,65 millones de parametros y un repositorio de 465,1 MB, esta disenado para inferencia en CPU y entornos edge.

El modelo se presenta como la etapa de recuperacion de la "SakThai pipeline" y forma parte de la coleccion SakThai Model Family del mismo autor. Su relevancia practica radica en que ofrece embeddings multilingues (mas de 50 idiomas segun la model card) con una huella muy reducida, compatible con Text Embeddings Inference y endpoints, lo que facilita desplegarlo en infraestructura modesta sin renunciar a la cobertura linguistica.

La informacion publica sobre el entrenamiento es limitada: se citan varios datasets propios del autor (sakthai-combined-v6, sakthai-combined-v7, sakthai-irrelevance-supplement, entre otros) pero no se detallan volumen de tokens, composicion ni metodologia de ajuste. Los unicos resultados declarados son comprobaciones internas de inferencia, no evaluaciones formales MTEB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT / MiniLM (transformer encoder), base `microsoft/Multilingual-MiniLM-L12-H384` |
| Parametros totales | 117.653.760 (117,65 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun repo; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | multilingue (la model card indica 50+ idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 |
| Tamano del repositorio | 465,1 MB (0,5 GB) |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `microsoft/Multilingual-MiniLM-L12-H384`: un transformer encoder de 12 capas con atencion multi-cabeza y representacion de 384 dimensiones, destilado del modelo multilingue de Microsoft. Esta arquitectura esta optimizada para producir embeddings de frase eficientes en CPU, con un coste computacional bajo comparado con modelos tipo BERT-base o superiores.

El ajuste se realizo sobre datasets propios del autor: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7`, `Nanthasit/sakthai-kaggle-notebooks`, `Nanthasit/sakthai-irrelevance-supplement`, `Nanthasit/food-penguin-v1`, `Nanthasit/SimpleToolCalling` y `Nanthasit/sakthai-bench-v1`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas como contrastive learning, RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica.
- Recuperacion de informacion y busqueda semantica (retrieval) en contextos multilingues.
- Soporte para pipelines RAG (Retrieval-Augmented Generation) como etapa de recuperacion.
- Similitud entre frases y documentos en mas de 50 idiomas (segun la model card).
- Compatibilidad con `sentence-transformers`, Text Embeddings Inference y endpoints.
- Inferencia en CPU y entornos edge gracias al tamano reducido (117,65 M parametros, 465,1 MB).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica multilingue en bases de conocimiento: indexar documentos en varios idiomas y recuperar los mas relevantes para una consulta en cualquier otro idioma, aprovechando la alineacion cross-lingual que declara el autor (coseno EN-FR de 0,9142 en su smoke test).
- Etapa de recuperacion en pipelines RAG: generar embeddings de chunks de documentos y de la pregunta del usuario para seleccionar los fragmentos mas relevantes antes de pasarlos a un LLM generador; su tamano permite desplegarlo junto al generador en la misma maquina.
- Deduplicacion y agrupacion de textos: calcular similitudes entre articulos, tickets o correos para detectar duplicados o clusterizar contenido por tematica.
- Clasificacion zero-shot por similitud: comparar embeddings de un texto con descripciones de categorias para asignar etiquetas sin entrenamiento adicional.
- Sistemas de recomendacion basados en contenido: representar items (noticias, productos, publicaciones) como vectores y recomendar por cercania semantica.
- Moderacion o filtrado de irrelevancia: el dataset `sakthai-irrelevance-supplement` sugiere uso para distinguir contenido relevante de ruido en pipelines de recuperacion.
- Despliegue en edge o entornos sin GPU: servir la API de embeddings en contenedores pequenos o dispositivos con CPU, gracias a los 465,1 MB del repositorio y a la compatibilidad con Text Embeddings Inference.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no son evaluaciones formales MTEB):

| Metrica | Valor | Dataset / evaluacion | Verificado |
|---|---|---|---|
| Cosine similarity (self-check) | 0,92 | SakThai cron eval 2026-07-31 | No |
| Cross-lingual EN-FR cosine | 0,9142 | SakThai cross-lingual smoke 2026-08-01 | Si |
| STS-Spearman | no disponible (pendiente) | Multilingual retrieval/STS pending | No |

El autor indica que el rendimiento esperado en STS-Spearman se situa en el rango de la familia MiniLM L12 multilingue (aproximadamente 0,75-0,85), pero no hay resultados formales de MTEB publicados en la informacion disponible. No se han publicado resultados de benchmarks formales adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 117,65 M parametros en fp32 el modelo ocupa aproximadamente 470 MB, y en fp16 alrededor de 235 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente todas; el uso principal declarado es CPU y edge.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints compatibles, y cualquier runtime que cargue safetensors (transformers, ONNX si se convierte).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| SakThai Embedding Multilingual | 117,65 M | no disponible | 384 | MIT | Base Multilingual-MiniLM-L12-H384, 50+ idiomas |
| microsoft/Multilingual-MiniLM-L12-H384 | ~117,65 M | 512 tokens (arquitectura BERT) | 384 | MIT | Modelo base original; referencia de la familia |
| paraphrase-multilingual-MiniLM-L12-v2 | ~117,65 M | 128-512 tokens segun configuracion | 384 | Apache 2.0 | Alternativa popular de sentence-transformers para similitud multilingue |
| multilingual-e5-small | ~118 M | 512 tokens | 384 | MIT | Modelo de embeddings multilingue de Microsoft, con evaluaciones MTEB publicadas |

Nota: los datos de contexto y rendimiento de los modelos comparables provienen de conocimiento general de la familia MiniLM/E5 y no de la informacion proporcionada en esta busqueda; verificar en sus respectivas model cards.

## Limitaciones y advertencias

- Los unicos resultados de rendimiento declarados son comprobaciones internas de inferencia (self-check y smoke test cross-lingual), no evaluaciones formales MTEB; el rendimiento real en retrieval y STS no esta verificado publicamente.
- No se documentan datos de entrenamiento (tokens, composicion, metodologia), lo que dificulta evaluar sesgos y cobertura linguistica real.
- La model card afirma "50+ idiomas" pero no se detalla la lista ni la calidad por idioma; el soporte multilingue puede ser desigual.
- Riesgo de alucinacion: aunque es un modelo de embeddings y no genera texto, puede producir similitudes erroneas en dominios fuera de su distribucion de entrenamiento.
- La longitud de contexto no esta documentada; al derivar de MiniLM L12, es previsible un limite de 512 tokens, pero debe verificarse en la configuracion del tokenizer.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar las condiciones de los datasets de entrenamiento citados.
- El modelo tiene muy poca traccion (81 descargas, 0 likes en el momento de la consulta) y no cuenta con validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-embedding-multilingual
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-kaggle-notebooks: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks
- Dataset sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Dataset food-penguin-v1: https://huggingface.co/datasets/Nanthasit/food-penguin-v1
- Dataset SimpleToolCalling: https://huggingface.co/datasets/Nanthasit/SimpleToolCalling
- Dataset sakthai-bench-v1: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v1
- Modelo hermano: https://huggingface.co/Nanthasit/sakthai-embedding
