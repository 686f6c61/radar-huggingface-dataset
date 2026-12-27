# albertobarnabo/bge-m3-italian

## Resumen
`bge-m3-italian`, publicado por el usuario de Hugging Face `albertobarnabo`, es un modelo de embeddings de frases (pipeline `feature-extraction`) obtenido por ajuste fino de [BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) sobre datos de recuperación en italiano. Está pensado como reemplazo directo del modelo base: mantiene la misma arquitectura XLM-RoBERTa, la misma dimensionalidad de 1024 y la misma ventana de 8192 tokens, y conserva las tres cabezas de representación del original (densa, dispersa y ColBERT).

El problema que resuelve es la recuperación de información en italiano: mejora el ranking de pasajes y documentos largos en italiano respecto a `bge-m3` en modo híbrido, con mejoras estadísticamente significativas medidas con bootstrap emparejado, y sin necesidad de cambiar el código de integración (`SentenceTransformer` y `FlagEmbedding` funcionan tal cual).

Su relevancia actual radica en que es uno de los pocos embeddings italianos verificados de forma independiente en MTEB, con resultados públicos en el repositorio del benchmark, publicación bajo licencia MIT y artefactos ONNX (fp32 e int8 dinámico) listos para despliegue en CPU y en Text Embeddings Inference. El número de descargas registrado en el Hub es de 321.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (XLM-RoBERTa, base del modelo `BAAI/bge-m3`) con cabezas densa, dispersa (linear sparse) y ColBERT multi-vector |
| Parametros totales | 567.754.752 (~568 M), segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | fp32 (PyTorch y `onnx/model.onnx`); int8 dinamico (`onnx/model_qint8_avx512_vnni.onnx`), valido tambien en ARM |
| Idiomas soportados | Italiano (`it`); no se declaran otros idiomas en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,4 GB) y ONNX; las cabezas dispersa y ColBERT se distribuyen como `sparse_linear.pt` y `colbert_linear.pt` |

Dimensionalidad de los embeddings densos: 1024. Librerias declaradas: `sentence-transformers`, `FlagEmbedding`, `fastembed`, `text-embeddings-inference`.

## Arquitectura y entrenamiento
El modelo parte del checkpoint `BAAI/bge-m3` (encoder XLM-RoBERTa de ~568 M de parametros con tres cabezas: embedding denso de 1024 dimensiones, cabeza dispersa para coincidencia lexica y cabeza ColBERT para multi-vector por token). El ajuste se hizo con el metodo de fine-tuning *unified* de FlagEmbedding con auto-destilacion, entrenando las tres cabezas conjuntamente.

Datos: 351.796 grupos de consulta en italiano, cada uno con 1 positivo y 8 negativos duros, construidos a partir de mMARCO-it y con margenes de un cross-encoder docente en ingles unidos por identificador de MS MARCO. Aproximadamente un 9,5 % de los pasajes se descartaron por dano de *mojibake* en la traduccion original. Hiperparametros: 1 epoca, 5496 pasos, lr 1e-5, pasajes de 512 tokens, una GPU de 48 GB, ~6 horas. Posteriormente se hizo una segunda pasada corta de contexto largo: 30.000 grupos con documentos sinteticos de 2048 tokens mezclados con cortos, lr 5e-6, para recuperar la capacidad sobre documentos largos que el entrenamiento a 512 tokens habia degradado.

## Capacidades
- Generacion de embeddings densos de 1024 dimensiones (salida normalizada por defecto).
- Representaciones dispersas (lexicas) para recuperacion hibrida dense + sparse, con formula recomendada `score = dense_similarity + 0.3 * lexical_matching_score`.
- Representaciones ColBERT multi-vector por token, con scoring late interaction.
- Similitud semantica y agrupacion de frases en italiano (tarea evaluada en STS22 y SIB200).
- Recuperacion sobre pasajes cortos y sobre documentos largos de hasta 8192 tokens (evaluado en MLDR-it).
- No es un modelo generativo: no hay soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio. La salida es exclusivamente vectorial.
- Uso como componente de *retrieval* en pipelines RAG y busqueda hibrida; se recomienda emparejarlo con `BAAI/bge-reranker-v2-m3` como reranker.
- Exportable a ONNX para ejecucion en CPU; integrable con fastembed y Text Embeddings Inference.

## Casos de uso
- Busqueda hibrida documental en italiano: combinar similitud densa y dispersa sobre un indice Qdrant, Milvus o Elasticsearch para documentacion interna en italiano, aprovechando los 8192 tokens de contexto para no trocear en exceso los documentos.
- RAG juridico o administrativo italiano: indexar normativa, deliberaciones o formularios y recuperar evidencia citando el pasaje; el modelo esta evaluado en `JuriFindITRetrieval` (0,617 frente a 0,594 de multilingual-e5-large).
- Atencion al cliente sobre base de conocimiento italiana com 6,304 consultas tipicas: el caso de uso coincide con la evaluacion realizada sobre mMARCO-it dev (6,304 consultas sobre 206.000 pasajes), donde la respuesta correcta queda en la posicion 1 para el 66 % de las preguntas y fuera del top-10 solo en el 8,6 %, frente al 11,4 % del modelo base.
- Despliegue en CPU sin GPU: usar `onnx/model_qint8_avx512_vnni.onnx` con fastembed (0,57 GB, coseno 0,994 frente a los embeddings PyTorch, y Spearman 0,8019 en STS22 sobre hardware AVX-512 VNNI); adecuado para entornos con infraestructura limitada o servidores sin acelerador.
- Reemplazo directo en un pipeline ya montado sobre `bge-m3`: mismo nombre de modelo cambiado, 1024 dimensiones y 8192 de contexto; el codigo de `SentenceTransformer` y `FlagEmbedding` no requiere cambios.
- Reranking en dos etapas: recuperar con `bge-m3-italian` y reordenar con `BAAI/bge-reranker-v2-m3`, que eleva el nDCG@10 de 0,796 a 0,821 sobre 2.000 consultas.
- Deduplicacion y clustering de contenidos italianos (noticias, reseñas, tickets): la tarea `SIB200ClusteringS2S` esta registrada en MTEB con 0,342 de puntuacion principal.
- Integracion en Text Embeddings Inference o fastembed para servicios HTTP de embeddings con cuantizacion int8.

## Benchmarks y rendimiento

Recuperacion en italiano, nDCG@10. Evaluacion con el mismo codigo y bootstrap emparejado de 10.000 muestras; pasajes cortos sobre mMARCO-it dev (6.304 consultas, 206k pasajes) y documentos largos sobre MLDR-it test (200 consultas, 10k documentos a 8192 tokens).

| Tarea | BAAI/bge-m3 | bge-m3-italian v1.0 | bge-m3-italian v1.1 | Delta v1.1 vs base |
|---|---|---|---|---|
| Pasajes cortos, denso | 0,751 | 0,777 | 0,777 | +0,027 (IC [0,021; 0,032]) |
| Pasajes cortos, hibrido | 0,752 | 0,787 | 0,783 | +0,031 (IC [0,026; 0,037]) |
| Documentos largos, disperso | 0,740 | 0,736 | 0,781 | +0,041 (IC [0,005; 0,080]) |
| Documentos largos, hibrido | 0,693 | 0,692 | 0,748 | +0,055 (IC [0,025; 0,087]) |
| Documentos largos, denso | 0,627 | 0,595 | 0,609 | -0,019 (no significativo) |
| Pasajes cortos, disperso | 0,474 | 0,482 | 0,450 | -0,023 |

Tareas italianas de MTEB (solo subconjunto en italiano, solo embeddings densos; ninguna usada en entrenamiento):

| Tarea MTEB (puntuacion principal) | BAAI/bge-m3 | bge-m3-italian | multilingual-e5-large |
|---|---|---|---|
| XPQARetrieval | — | 0,762 | 0,743 |
| STS22.v2 | 0,801 | 0,799 | 0,769 |
| SIB200ClusteringS2S | 0,361 | 0,342 | — |
| WebFAQRetrieval | — | 0,778 | 0,781 |
| JuriFindITRetrieval | — | 0,617 | 0,594 |
| BelebeleRetrieval | 0,936 | 0,932 | 0,951 |

Pipeline de dos etapas (2.000 consultas):

| Pipeline | nDCG@10 |
|---|---|
| bge-m3-italian solo | 0,796 |
| bge-m3-italian + BAAI/bge-reranker-v2-m3 | 0,821 |

Consistencia de los formatos ONNX frente a PyTorch en STS22 italiano (Spearman): PyTorch 0,7995; ONNX fp32 0,7995 con coseno 1,0000 respecto a los embeddings originales; int8 0,8019 en hardware AVX-512 VNNI.

## Requisitos de hardware
- VRAM para inferencia en PyTorch fp32: no se indica cifra concreta en la informacion disponible; con 568 M de parametros el peso ronda los 2,3 GB en fp32 y ~1,1 GB en fp16, a lo que se suma la activacion (relevante con contextos de 8192 tokens).
- El propietario entrenó con una GPU de 48 GB (1 epoca, 5496 pasos, ~6 horas), aunque eso corresponde al entrenamiento, no a la inferencia.
- Opcion CPU totalmente soportada mediante ONNX int8: 0,57 GB, coseno 0,994 frente a PyTorch; compatible con AVX-512 VNNI y con ARM.
- Opcion ONNX fp32: `onnx/model.onnx`, con embeddings identicos al modelo PyTorch (coseno 1,0000).
- Los pesos completos del repositorio ocupan 7,4 GB, incluidos los artefactos ONNX y las cabezas `sparse_linear.pt` y `colbert_linear.pt`.
- Frameworks de despliegue: `sentence-transformers` (backend PyTorch y backend ONNX), `FlagEmbedding` (`BGEM3FlagModel`), `fastembed` (Qdrant), Text Embeddings Inference y el formato `endpoints_compatible` del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Recuperacion italiana (nDCG@10 segun datos citados) |
|---|---|---|---|---|
| albertobarnabo/bge-m3-italian | ~568 M | 8192 | MIT | Pasajes cortos hibrido 0,783; documentos largos hibrido 0,748 |
| BAAI/bge-m3 | ~568 M | 8192 | MIT | Pasajes cortos hibrido 0,752; documentos largos hibrido 0,693 |
| multilingual-e5-large | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | XPQARetrieval 0,743; JuriFindITRetrieval 0,594; WebFAQRetrieval 0,781 |

Comparativa en tareas MTEB italianas densas: `bge-m3-italian` gana en XPQARetrieval (0,762 vs 0,743 de e5-large) y en JuriFindITRetrieval (0,617 vs 0,594); queda por detras de e5-large en WebFAQRetrieval (0,778 vs 0,781) y BelebeleRetrieval (0,932 vs 0,951), y por detras del `bge-m3` base en STS22.v2 (0,799 vs 0,801) y SIB200ClusteringS2S (0,342 vs 0,361).

## Limitaciones y advertencias
- Regresion en representaciones dispersas sobre pasajes cortos: 0,450 frente a 0,474 del modelo base (delta -0,023); la propia model card remite a sus limitaciones.
- Regresion no significativa en recuperacion densa de documentos largos: 0,609 frente a 0,627 del base (IC no significativo).
- Ligera perdida en tareas MTEB no orientadas a recuperacion: STS22.v2 (-0,002) y SIB200ClusteringS2S (-0,019) frente al base.
- Entrenado exclusivamente con datos en italiano: no hay garantia de comportamiento multilingue equivalente al modelo base pese a compartir arquitectura XLM-RoBERTa.
- Riesgo de alucinacion no aplica estrictamente (no genera texto), pero el modelo puede recuperar pasajes incorrectos si el indice o la segmentacion son deficientes; se recomienda reranker.
- Las cabezas dispersa y ColBERT no estan incluidas en los ficheros ONNX: solo funcionan en rutas PyTorch/FlagEmbedding (`sparse_linear.pt`, `colbert_linear.pt`).
- Aproximadamente el 9,5 % de los pasajes de mMARCO-it se descartaron por *mojibake*; el modelo no ha visto ese tipo de texto degradado.
- Licencia MIT, sin restricciones conocidas de uso comercial; aun asi, al derivar de `BAAI/bge-m3`, conviene revisar los terminos del modelo base.
- Adopcion muy baja en el Hub (1 like, 321 descargas a fecha de la informacion); la madurez y el soporte comunitario son limitados.
- Las cifras de mejora se han medido con bootstrap emparejado sobre las tareas citadas; el intervalo de confianza de documentos largos dispersos es amplio ([0,005; 0,080]).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/albertobarnabo/bge-m3-italian
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Reranker recomendado: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Dataset mMARCO: https://huggingface.co/datasets/unicamp-dl/mmarco
- Dataset MLDR-it: https://huggingface.co/datasets/Shitao/MLDR
- Resultados MTEB del modelo: https://github.com/embeddings-benchmark/results/tree/main/results/albertobarnabo__bge-m3-italian
- Repositorio MTEB: https://github.com/embeddings-benchmark/mteb
- Leaderboard MTEB: https://huggingface.co/spaces/mteb/leaderboard
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Imagen de resultados citada en la model card: `results.png` (en el repositorio del modelo)
