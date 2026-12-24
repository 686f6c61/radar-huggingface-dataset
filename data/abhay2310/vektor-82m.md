# Abhay2310/vektor-82m

## Resumen
Vektor-82M es un modelo de embeddings para ingles de 82,2 millones de parametros, desarrollado por Abhay2310 (Abhay J. Kashyap) y publicado bajo licencia Apache 2.0. Se trata de un encoder bidireccional de estilo ModernBERT entrenado integramente desde cero: tokenizador, arquitectura, preentrenamiento y entrenamiento contrastivo, con un coste total de unas 5 GPU-horas. Su proposito es generar representaciones vectoriales de 576 dimensiones para tareas de similitud semantica, recuperacion de informacion, clasificacion y clustering.

La relevancia del modelo reside en su eficiencia: alcanza 0,595 en un subconjunto de 12 tareas de MTEB con solo 8.000 millones de tokens de preentrenamiento, frente a los aproximadamente 2 billones de tokens de Ettin-68M (0,625 con el mismo entrenamiento contrastivo). Incorpora Matryoshka learning, lo que permite truncar los embeddings a 256, 128 o 64 dimensiones con perdida gradual de calidad, y es compatible directamente con Sentence Transformers y con Text Embeddings Inference sin codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional estilo ModernBERT |
| Parametros totales | 82.188.864 (82,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de TI) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 16 capas, 9 cabezas de atencion, tamano oculto 576, tamano feed-forward 1536, dimension de embedding 576, pooling por media seguido de normalizacion L2, RoPE con theta 160.000, activacion GeGLU, LayerNorm pre-norm sin bias y atencion completa en todas las capas. Tokenizador BPE a nivel de byte propio de 32.000 tokens mas token de mascara, con patron de division estilo GPT-4.

## Arquitectura y entrenamiento
El modelo es un encoder transformer bidireccional inspirado en ModernBERT, implementado desde cero en PyTorch. Sus pesos cargan directamente en el `ModernBertModel` estandar de Hugging Face y el repositorio incluye un test que verifica que ambas implementaciones producen salidas equivalentes. El tokenizador proviene del proyecto LLM-from-scratch del autor.

El entrenamiento consta de dos fases. La primera es modelado de lenguaje enmascarado con un 30 % de tokens enmascarados sobre unos 8.000 millones de tokens (aproximadamente 85 % FineWeb-Edu, 7 % CodeParrot-Clean, 5 % FineMath y 3 % Cosmopedia), realizada en una H100 durante 4,11 GPU-horas. La segunda es entrenamiento contrastivo con aproximadamente 1 millon de pares en una L40S (0,90 GPU-horas): funcion de perdida Cached Multiple Negatives Ranking Loss con dimensiones Matryoshka 576, 256, 128 y 64, negativos in-batch mas un negativo duro cuando estaba disponible, tamano de lote 512 y temperatura 0,05. Los datasets empleados fueron MS MARCO (con negativos duros BM25), AllNLI, GooAQ, Natural Questions y SQuAD. Se excluyeron datos de Stack Exchange para evitar contaminacion con tres de las tareas de evaluacion. El entrenamiento contrastivo elevo la puntuacion global del modelo de 0,380 a 0,595.

## Capacidades
- Generacion de embeddings de texto para similitud semantica, recuperacion, clasificacion, clustering y reranking.
- Pooling por media con normalizacion L2 y prefijos de prompt obligatorios: `query: ` para consultas y `passage: ` para documentos.
- Embeddings Matryoshka truncables a 256, 128 y 64 dimensiones mediante `truncate_dim`.
- Integracion nativa con Sentence Transformers y compatibilidad con Text Embeddings Inference y endpoints.
- Capacidad multilingue: solo ingles.
- No dispone de generacion de texto, tool calling, vision, audio ni modo de razonamiento.

## Casos de uso
- Busqueda semantica sobre documentacion tecnica: indexar pasajes con el prefijo `passage:` y consultar con `query:`; la ventana de 512 tokens cubre parrafos habituales de documentacion y los embeddings de 64-128 dimensiones reducen el coste de indice en produccion.
- Recuperacion de memoria de agente en chatbots de multiples sesiones: el modelo fue evaluado en LongMemEval_s con resultados de Recall-any@10 de 0,979 y nDCG@10 de 0,875, adecuados para ordenar historiales de conversacion.
- Deduplicacion y agrupacion de tickets de soporte: clustering sobre embeddings normalizados de 576 dimensiones para agrupar incidencias por similitud semantica, con truncado a 128 dimensiones si el volumen es alto.
- Reranking ligero en pipelines de RAG: como segunda etapa sobre los top-k candidatos de BM25, el modelo obtiene 0,553 en la categoria de reranking del subconjunto MTEB evaluado.
- Clasificacion de textos por similitud con prototipos: comparar embeddings de documentos frente a embeddings de etiquetas representativas, sin necesidad de entrenar un cabezal especifico.
- Deteccion de parafrasis y filtrado de pares de preguntas: la puntuacion de 0,905 en pair classification lo hace util en tareas de emparejamiento de preguntas y respuestas en ingles.
- Demo o prototipado rapido en entornos con recursos limitados: al ser un modelo de 82M con un repositorio de 0,3 GB, se puede servir en CPU o GPU de gama media con Sentence Transformers sin infraestructura especial.

## Benchmarks y rendimiento
Subconjunto de 12 tareas inglesas de MTEB, dos o tres por categoria, elegidas antes del entrenamiento. "Overall" es la media de las medias de las seis categorias y no es comparable con puntuaciones del leaderboard completo de MTEB.

| Modelo | Retrieval | STS | Classification | Clustering | Pair classification | Reranking | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Vektor-82M** | 0,228 | 0,796 | 0,648 | 0,442 | 0,905 | 0,553 | **0,595** |
| Ettin-68M (mismo contraste) | 0,248 | 0,824 | 0,685 | 0,468 | 0,938 | 0,586 | 0,625 |
| DistilRoBERTa (mismo contraste) | 0,260 | 0,816 | 0,686 | 0,486 | 0,914 | 0,577 | 0,623 |
| all-MiniLM-L6-v2 | 0,362 | 0,817 | 0,670 | 0,488 | 0,946 | 0,635 | 0,653 |
| bge-small-en-v1.5 | 0,404 | 0,842 | 0,721 | 0,526 | 0,967 | 0,618 | 0,680 |
| EmbeddingNandi-150M | 0,413 | 0,845 | 0,774 | 0,580 | 0,931 | 0,622 | 0,694 |

Recuperacion de memoria de agente sobre LongMemEval_s (470 preguntas contestables, ordenando entre 38 y 62 sesiones pasadas por pregunta):

| Modelo | Recall-any@5 | Recall-all@5 | Recall-any@10 | Recall-all@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| **Vektor-82M** | 0,962 | 0,832 | 0,979 | 0,919 | 0,875 |
| Ettin-68M + contrastivo | 0,964 | 0,855 | 0,981 | 0,934 | 0,896 |
| DistilRoBERTa + contrastivo | 0,972 | 0,872 | 0,981 | 0,943 | 0,914 |
| all-MiniLM-L6-v2 | 0,977 | 0,849 | 0,985 | 0,951 | 0,910 |
| bge-small-en-v1.5 | 0,970 | 0,864 | 0,979 | 0,945 | 0,905 |
| EmbeddingNandi-150M | 0,970 | 0,885 | 0,989 | 0,964 | 0,925 |

## Requisitos de hardware
- Inferencia en FP32: aproximadamente 0,33 GB de pesos (82,2 M de parametros); en FP16/BF16, unos 0,17 GB. Con el overhead de activaciones, cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente, incluso sobrada; tambien funciona en CPU para cargas moderadas.
- Opciones de despliegue: Sentence Transformers (via oficial), Text Embeddings Inference (marcado en los metadatos del Hub como conci相容 comercial) y endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta 0,90 GPU-horas de entrenamiento contrastivo en L40S y 4,11 en H100 para preentrenamiento, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (MTEB subset) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **Vektor-82M** | 82,2 M | 512 | 0,595 | Apache 2.0 | Hugging Face, Sentence Transformers, TEI |
| Ettin-68M | 68 M | 512 | 0,625 | MIT (no confirmado en la ficha) | Hugging Face |
| all-MiniLM-L6-v2 | ~22 M | 256 | 0,653 | Apache 2.0 (no confirmado en la ficha) | Hugging Face |
| bge-small-en-v1.5 | ~33 M | 512 | 0,680 | MIT (no confirmado en la ficha) | Hugging Face |

Nota: Vektor-82M queda por detras de los modelos ya establecidos en el subconjunto evaluado, especialmente en recuperacion (0,228 frente a 0,404 de bge-small-en-v1.5). Su ventaja es el entrenamiento completo desde cero con 5 GPU-horas y 8B tokens, y el soporte de truncado Matryoshka.

## Limitaciones y advertencias
- Solo soporta ingles; no funciona correctamente en castellano ni en otros idiomas.
- Ventana de contexto de 512 tokens: los documentos mas largos deben dividirse en pasajes.
- Es obligatorio pasar `prompt_name` (`query` o `document`); sin prefijo el modelo no anade ninguno y la calidad puede degradarse.
- Rendimiento inferior a modelos consolidados en recuperacion y clasificacion segun los datos del autor.
- Como todo modelo de embeddings, puede producir similitudes erroneas en textos con dominio muy especializado o jerga no vista durante el entrenamiento.
- La puntuacion MTEB reportada corresponde a un subconjunto de 12 tareas elegidas antes del entrenamiento, no al leaderboard completo, por lo que no es directamente comparable con puntuaciones publicas de otros modelos.
- Modelo con 90 descargas y 0 likes en el momento de la consulta: poca validacion externa y comunidad reducida, lo que implica menor soporte y mayor riesgo de errores no detectados.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales declaradas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Abhay2310/vektor-82m
- Repositorio de implementacion y pipeline de entrenamiento: https://github.com/Abhay-J-Kashyap/vektor-82m
- Tokenizador y proyecto base: https://github.com/Abhay-J-Kashyap/LLM_from_scratch
- Ettin-68M (referencia comparativa): https://huggingface.co/jhu-clsp/ettin-encoder-68m
- DistilRoBERTa (referencia comparativa): https://huggingface.co/distilbert/distilroberta-base
