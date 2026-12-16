# Abhay2310/vektor-82m

## Resumen

vektor-82m es un modelo de embeddings de texto en ingles desarrollado por Abhay J Kashyap (usuario Abhay2310 en Hugging Face) y publicado bajo licencia Apache 2.0. Se trata de un encoder bidireccional de estilo ModernBERT construido y preentrenado desde cero, con tokenizador propio, y posteriormente afinado con entrenamiento contrastivo para tareas de similitud de frases y recuperacion de informacion. Cuenta con 82,2 millones de parametros, 16 capas, tamano oculto de 576 y una longitud maxima de contexto de 512 tokens.

Su relevancia radica en que documenta de forma transparente todo el proceso de construccion (tokenizador, preentrenamiento con masked language modeling sobre 8.000 millones de tokens y etapa contrastiva con pares en ingles) y publica una comparativa cabeza a cabeza frente a encoders de tamano similar sometidos a la misma etapa contrastiva, como Ettin-encoder-68m y DistilRoBERTa-base. El modelo produce vectores de 576 dimensiones con soporte de truncado Matryoshka a 256, 128 y 64 dimensiones, y carga directamente en la clase estandar `ModernBertModel` de Hugging Face sin codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional estilo ModernBERT (transformer, atencion completa en todas las capas) |
| Parametros totales | 82.188.864 (82,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones especificas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de estilo ModernBERT escrito desde cero en PyTorch: 16 capas, tamano oculto de 576, 9 cabezas de atencion, feed-forward GeGLU de 1536, posiciones RoPE con theta de 160.000, pre-norm LayerNorm sin sesgos y atencion completa en todas las capas. El tokenizador es un BPE byte-level propio de 32.000 tokens con el patron de division de GPT-4 y un token de mascara adicional. Los pesos cargan en `ModernBertModel` estandar y existe una prueba de equivalencia que verifica que ambos producen las mismas salidas. El pooling es de media seguido de normalizacion L2, generando vectores de 576 dimensiones.

El preentrenamiento se realizo con masked language modeling (30 % de mascaras) sobre 8.000 millones de tokens con la siguiente composicion aproximada: 85 % FineWeb-Edu, 7 % codigo Python (codeparrot-clean), 5 % FineMath y 3 % Cosmopedia. La etapa contrastiva empleo negativos in-batch mas un negativo duro cuando estaba disponible (MNRL con cache, batch de 512, temperatura 0,05, dimensiones Matryoshka 576/256/128/64) sobre aproximadamente 1 millon de pares en ingles procedentes de MS MARCO (con negativos duros BM25), AllNLI, GooAQ, Natural Questions y SQuAD. No se incluyo Stack Exchange para evitar fuga de datos, ya que tres tareas de evaluacion provienen de esa fuente. El computo total fue de 4,11 horas de H100 para el preentrenamiento y 0,9 horas de L40S para la etapa contrastiva, ambas en Modal.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud de frases y recuperacion de informacion.
- Extraccion de caracteristicas (feature extraction) a partir de representaciones de 576 dimensiones.
- Soporte de truncado Matryoshka a 256, 128 y 64 dimensiones con perdida menor de calidad.
- Uso asimetrico mediante `prompt_name="query"` para consultas y `prompt_name="document"` para pasajes, y `prompt_name="query"` tambien en tareas simetricas (similitud, clustering, clasificacion).
- Vectores normalizados L2, listos para similitud coseno.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles del Hub.
- No dispone de generacion de texto, razonamiento, codigo generativo, vision, audio, tool calling ni modo de pensamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar pasajes en ingles con `prompt_name="document"` y consultar con `prompt_name="query"`; la ventana de 512 tokens encaja con fragmentos de manuales y articulos.
- Recuperacion de memoria de agentes: la model card reporta resultados en LongMemEval a nivel de sesion (recall-any@5 de 0,962 y nDCG@10 de 0,875), lo que lo hace apto para sistemas de memoria de agentes con historiales de conversacion segmentados.
- Deduplicacion y agrupamiento de documentos: el pooling con normalizacion L2 y el truncado a 128 o 64 dimensiones permiten clustering rapido sobre volumenes grandes con menor coste de almacenamiento.
- Clasificacion de textos por similitud: usar pares etiquetados y embeddings normalizados para clasificadores de vecino mas cercano o prototipos en moderacion de contenido o enrutado de tickets.
- Reranking ligero de resultados de busqueda: combinar un recuperador BM25 con el reordenado por similitud coseno de los candidatos en ingles.
- Sistemas de recomendacion de contenido textual: calcular similitud entre articulos o publicaciones en ingles para sugerencias basadas en contenido.
- Deteccion de duplicados en pipelines de datos: comparar embeddings truncados a 64 dimensiones para cribado rapido antes de una verificacion mas fina.

## Benchmarks y rendimiento

Resultados de la model card (media de tareas por categoria):

| Modelo | Retrieval | STS | Classification | Clustering | PairClassification | Reranking | Overall |
|---|---|---|---|---|---|---|---|
| vektor-82m | 0,228 | 0,796 | 0,648 | 0,442 | 0,905 | 0,553 | 0,595 |
| Ettin-encoder-68m + misma etapa contrastiva | 0,248 | 0,824 | 0,685 | 0,468 | 0,938 | 0,586 | 0,625 |
| DistilRoBERTa-base + misma etapa contrastiva | 0,260 | 0,816 | 0,686 | 0,486 | 0,914 | 0,577 | 0,623 |
| vektor-82m antes de la etapa contrastiva | 0,068 | 0,512 | 0,533 | 0,283 | 0,427 | 0,456 | 0,380 |
| all-MiniLM-L6-v2 (referencia) | 0,362 | 0,817 | 0,670 | 0,488 | 0,946 | 0,635 | 0,653 |
| bge-small-en-v1.5 (referencia) | 0,404 | 0,842 | 0,721 | 0,526 | 0,967 | 0,618 | 0,680 |
| EmbeddingNandi-150M (referencia) | 0,413 | 0,845 | 0,774 | 0,580 | 0,931 | 0,622 | 0,694 |

Recuperacion de memoria de agentes (LongMemEval, nivel de sesion):

| Modelo | recall-any@5 | recall-all@5 | recall-any@10 | recall-all@10 | nDCG@10 |
|---|---|---|---|---|---|
| vektor-82m | 0,962 | 0,832 | 0,979 | 0,919 | 0,875 |
| Ettin-encoder-68m + misma etapa contrastiva | 0,964 | 0,855 | 0,981 | 0,934 | 0,896 |
| DistilRoBERTa-base + misma etapa contrastiva | 0,972 | 0,872 | 0,981 | 0,943 | 0,914 |
| vektor-82m antes de la etapa contrastiva | 0,053 | 0,040 | 0,143 | 0,074 | 0,048 |
| all-MiniLM-L6-v2 (referencia) | 0,977 | 0,849 | 0,985 | 0,951 | 0,910 |
| bge-small-en-v1.5 (referencia) | 0,970 | 0,864 | 0,979 | 0,945 | 0,905 |
| EmbeddingNandi-150M (referencia) | 0,970 | 0,885 | 0,989 | 0,964 | 0,925 |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (82,2 M de parametros, ~330 MB de pesos) y aproximadamente 0,5 GB en fp16/bf16, mas el overhead de activaciones y del lote.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM libre; el modelo es apto para T4, L4, A10G, L40S, A100 y H100, asi como para GPUs de consumo.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 2 GB o mas (GTX 16xx, RTX 20xx/30xx/40xx, incluso iGPU con memoria compartida).
- Opciones de despliegue: `sentence-transformers` en Python, `text-embeddings-inference` (el repo tiene el tag correspondiente), endpoints compatibles del Hub y servidores de embeddings basados en Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo documenta el computo de entrenamiento (4,11 horas de H100 y 0,9 horas de L40S).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vektor-82m | 82,2 M | 512 tokens | 0,595 | Apache 2.0 | Hugging Face |
| Ettin-encoder-68m (misma etapa contrastiva) | 68 M | No disponible | 0,625 | No disponible | Hugging Face |
| DistilRoBERTa-base (misma etapa contrastiva) | ~82 M | No disponible | 0,623 | No disponible | Hugging Face |
| all-MiniLM-L6-v2 | ~22,7 M | 256 tokens (referencia habitual) | 0,653 | Apache 2.0 | Hugging Face |
| bge-small-en-v1.5 | ~33 M | 512 tokens | 0,680 | MIT | Hugging Face |
| EmbeddingNandi-150M | 150 M | No disponible | 0,694 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Modelo pequeno y con preentrenamiento breve (8.000 millones de tokens): queda por detras de modelos pequenos consolidados como bge-small-en-v1.5 en la mayoria de tareas, segun la propia tabla del autor.
- Longitud maxima de 512 tokens, insuficiente para documentos largos sin troceado previo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de recuperaciones erroneas en dominios alejados de los datos de entrenamiento (MS MARCO, NQ, SQuAD, AllNLI, GooAQ).
- Los pares de entrenamiento incluyen las particiones de entrenamiento de MS MARCO y Natural Questions, como la mayoria de modelos de embeddings; conviene verificar posibles solapamientos con conjuntos de evaluacion propios.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y no publica logs de entrenamiento; la reproducibilidad depende del repositorio de GitHub enlazado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- Para produccion, conviene validar el rendimiento en el dominio concreto antes de sustituir modelos de referencia mas contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/Abhay2310/vektor-82m
- Repositorio de codigo y write-up: https://github.com/Abhay-J-Kashyap/vektor-82m
- Ettin-encoder-68m (comparativa): https://huggingface.co/jhu-clsp/ettin-encoder-68m
- DistilRoBERTa-base (comparativa): https://huggingface.co/distilbert/distilroberta-base
