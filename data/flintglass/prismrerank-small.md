# flintglass/PrismRerank-Small

## Resumen

PrismRerank-Small es un reranker de tipo cross-encoder desarrollado por flintglass, construido sobre el backbone `jhu-clsp/mmBERT-small` (140.641.921 parámetros reales según safetensors). Su función es reordenar por relevancia pares consulta-documento en pipelines de recuperación aumentada (RAG), sustituyendo a los rerankers habituales que dependen de MS MARCO. La propuesta diferencial es ser 100% comercialmente seguro: se entrena exclusivamente con datasets de licencia permisiva (Apache-2.0, MIT, CC-BY-4.0), sin tocar MS MARCO, cuya licencia restringe el uso a investigación no comercial.

El modelo combina tres atributos poco frecuentes en su franja de tamaño: contexto nativo de 8.192 tokens con RoPE, cobertura declarada de más de 1.800 idiomas gracias al vocabulario de 256K tokens de mmBERT, y licencia Apache-2.0. Con 140M de parámetros, se posiciona como una opción de despliegue en CPU y edge: incluye exportaciones ONNX FP32 e INT8 verificadas, con una latencia declarada de 115 ms por par de 256 tokens en CPU con 4 hilos (INT8).

Es relevante ahora porque la mayoría de rerankers abiertos populares (mxbai-rerank, bge-reranker-v2-m3) arrastran la restricción de MS MARCO, lo que complica su uso en productos comerciales. PrismRerank-Small ofrece una alternativa con paridad de ranking verificada tras cuantización INT8 (Pearson 0.9997) y un rendimiento declarado de 62,57% de NDCG@10 en el promedio All-7, por encima de mxbai-rerank-large-v1 (61,15%) pese a ser 3,1 veces más pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre transformer ModernBERT (`jhu-clsp/mmBERT-small`), clasificación de secuencia |
| Parametros totales | 140.641.921 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | ONNX FP32, ONNX INT8 (QUInt8 por canal); compatible con cuantización estándar de transformers |
| Idiomas soportados | Más de 1.800 idiomas (vocabulario mmBERT de 256K); etiquetado como en y multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx` FP32, 563 MB; `onnx/model_quantized.onnx` INT8, 534 MB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe el par consulta-documento de forma conjunta y produce una puntuación de relevancia, en lugar de comparar embeddings independientes como haría un bi-encoder. El backbone es mmBERT-small, un transformer ModernBERT multilingüe con vocabulario de 256K tokens y RoPE que permite extender el contexto hasta 8.192 tokens de forma nativa. La cabeza es de clasificación de secuencia para ranking.

El entrenamiento se realizó sobre 105.558 grupos de 8 documentos (844.464 pares consulta-documento) procedentes exclusivamente de datasets permisivos: `allenai/gooaq` (Apache-2.0, 30.000 grupos), `miracl/miracl` (Apache-2.0, 19.200), `castorini/mr-tydi` en Parquet (Apache-2.0, 19.108), `qiaojin/PubMedQA` (MIT, 16.000), `ServiceNow/repliqa` (CC-BY-4.0, 14.000, documentos largos de 2K-6K tokens) y `Shitao/MLDR` (MIT, 8.450). La destilación se hizo con logits suaves de `Qwen/Qwen3-Reranker-4B` (Apache-2.0), con deduplicación SHA-256 estricta contra los 7 benchmarks de evaluación para garantizar una evaluación zero-shot real. La composición cubre más de 20 idiomas y documentos de hasta 8K tokens.

## Capacidades

- Ranking de relevancia consulta-documento para reordenar resultados de recuperación (cross-encoder).
- Manejo de contexto largo: pares de hasta 8.192 tokens, útil para pasajes extensos o documentos completos.
- Cobertura multilingüe amplia: más de 1.800 idiomas declarados, con evaluación específica en Mr.TyDi (11 idiomas) y MLDR (13 idiomas).
- Recuperación en dominios científicos y biomédicos (PubMedQA, SciFact, TREC-COVID).
- Recuperación de documentos largos tipo needle-in-haystack (RepliQA, LongDoc-8K).
- Inferencia en CPU y edge mediante ONNX INT8 con paridad de ranking verificada.
- Integración con `transformers` (`AutoModelForSequenceClassification`) y con Text Embeddings Inference (etiqueta `text-embeddings-inference`).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Su salida es una puntuación de relevancia.

## Casos de uso

- Reranking en pipelines RAG comerciales: al ser 100% libre de MS MARCO y Apache-2.0, puede integrarse en productos de pago sin revisión legal adicional por la licencia del dataset de entrenamiento. Se coloca tras un retriever bi-encoder para reordenar los top-k candidatos.
- Búsqueda empresarial multilingüe: con más de 1.800 idiomas declarados y evaluación en Mr.TyDi, sirve para reordenar resultados en bases de conocimiento con contenido en decenas de idiomas sin desplegar un modelo por idioma.
- Recuperación sobre documentos largos: sus 8.192 tokens permiten puntuar pasajes de 2K-6K tokens (contratos, informes, artículos) sin truncar, algo que rerankers de 512 tokens no pueden hacer.
- Despliegue en CPU o edge: con ONNX INT8 (534 MB) y 115 ms por par de 256 tokens en 4 hilos, es viable en servidores sin GPU o en dispositivos con recursos limitados.
- Búsqueda científica y biomédica: entrenado con PubMedQA y evaluado en SciFact (73,31 NDCG@10, por encima de bge-reranker-v2-m3), adecuado para asistentes de literatura médica.
- Filtrado de candidatos en sistemas de recomendación de contenido: reordenar documentos recuperados por similitud vectorial antes de mostrarlos al usuario, con latencia baja gracias al tamaño de 140M.
- Moderación y deduplicación semántica de resultados: puntuar pares consulta-documento para descartar coincidencias débiles antes de la generación.

## Benchmarks y rendimiento

Evaluación zero-shot sobre 2.498 consultas retenidas (5 datasets BEIR, Mr.TyDi de 11 idiomas y LongDoc-8K), NDCG@10:

| Modelo | Parametros | Contexto max. | SciFact | NFCorpus | FiQA | TREC-COVID | BEIR-4 RAG Avg | ArguAna | Mr.TyDi (11 idiomas) | LongDoc-8K | All-7 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BM25 (Pyserini) | — | infinito | 66,45 | 35,45 | 22,84 | 58,27 | 45,75 | 33,16 | 24,36 | 18,13 | 36,95 |
| mxbai-rerank-large-v1 | 435M | 512 | 72,70 | 41,55 | 35,41 | 83,53 | 58,30 | 16,28 | 95,05 | 83,57 | 61,15 |
| BAAI/bge-reranker-v2-m3 | 568M | 8.192 | 72,36 | 38,94 | 35,86 | 77,60 | 56,19 | 44,58 | 99,73 | 98,00 | 66,72 |
| Qwen/Qwen3-Reranker-0.6B | 600M | 32K | 75,05 | 41,12 | 35,49 | 82,88 | 58,64 | 49,07 | 97,99 | 91,72 | 67,62 |
| PrismRerank-Small | 140M | 8.192 | 73,31 | 37,95 | 33,31 | 76,05 | 55,16 | 21,78 | 98,23 | 97,39 | 62,57 |
| PrismRerank-Multilingual | 307M | 8.192 | 70,23 | 37,31 | 34,79 | 77,85 | 55,05 | 26,66 | 98,37 | 97,91 | 63,30 |
| PrismRerank-Large | 395M | 8.192 | 74,01 | 39,24 | 36,50 | 81,10 | 57,71 | 19,89 | 97,16 | 97,09 | 63,57 |

Datos adicionales declarados por el autor: throughput en GPU 4,2 veces superior a Qwen3-Reranker-0.6B; paridad ONNX INT8 con Pearson 0.9997 y 100% de paridad de ranking; diferencia máxima absoluta de ONNX FP32 frente a PyTorch de 1,3e-5. El propio autor advierte que la puntuación en ArguAna es baja (21,78) porque evalúa recuperación de contraargumentos, tarea para la que el modelo no está ajustado.

## Requisitos de hardware

- VRAM estimada: el modelo en bfloat16 ocupa aproximadamente 280 MB de pesos; con overhead de activaciones para pares de 8K tokens, el consumo se mantiene por debajo de 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve; para alto throughput, A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (3060 en adelante) e incluso en GPUs integradas vía ONNX.
- Despliegue: `transformers` con `AutoModelForSequenceClassification`, ONNX Runtime (FP32 o INT8), Text Embeddings Inference (etiqueta `text-embeddings-inference`), y servidores compatibles con endpoints de Hugging Face.
- Latencia declarada: 115 ms por par de 256 tokens en CPU con 4 hilos usando ONNX INT8; en GPU el throughput es 4,2 veces el de Qwen3-Reranker-0.6B según el autor.
- Tamaño del repositorio: 1,4 GB (incluye safetensors, ONNX FP32 de 563 MB y ONNX INT8 de 534 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-7 NDCG@10 | Licencia | Libre de MS MARCO |
|---|---:|---:|---:|---|---|
| PrismRerank-Small | 140M | 8.192 | 62,57 | Apache-2.0 | Sí |
| BAAI/bge-reranker-v2-m3 | 568M | 8.192 | 66,72 | Apache-2.0 (pesos), entrenado con MS MARCO | No |
| mxbai-rerank-large-v1 | 435M | 512 | 61,15 | Apache-2.0 (pesos), entrenado con MS MARCO | No |
| Qwen/Qwen3-Reranker-0.6B | 600M | 32K | 67,62 | Apache-2.0, mezcla de datos | Parcial |

PrismRerank-Small sacrifica entre 4 y 5 puntos de NDCG@10 frente a bge-reranker-v2-m3 y Qwen3-Reranker-0.6B en el promedio All-7, pero ofrece un contexto de 8K, licencia limpia y un tamaño 4 veces menor. Frente a mxbai-rerank-large-v1 gana 1,4 puntos pese a ser 3,1 veces más pequeño, y le supera ampliamente en Mr.TyDi (98,23 frente a 95,05) y LongDoc-8K (97,39 frente a 83,57).

## Limitaciones y advertencias

- Rendimiento flojo en ArguAna (21,78 NDCG@10): no está ajustado para recuperación de contraargumentos ni para tareas que requieran identificar pasajes que contradicen la consulta.
- Por debajo de rerankers más grandes en FiQA (33,31 frente a 35,86 de bge-reranker-v2-m3) y NFCorpus (37,95 frente a 41,55 de mxbai-rerank-large-v1); en dominios muy específicos puede no ser la mejor opción.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí puede producir puntuaciones de relevancia erróneas en dominios alejados de su distribución de entrenamiento.
- La cobertura de 1.800 idiomas es una declaración del autor basada en el vocabulario de mmBERT; la evaluación multilingüe real se limita a 11 idiomas (Mr.TyDi) y 13 (MLDR).
- El modelo tiene pocas descargas (26) y ningún like en el momento de la ficha, lo que limita la validación independiente de los resultados declarados.
- Aunque la licencia es Apache-2.0 y los datasets son permisivos, conviene verificar la licencia de los datos de destilación (Qwen3-Reranker-4B, Apache-2.0) si se redistribuye el modelo.
- No soporta generación, tool calling ni agentes; su uso está acotado al ranking de pares.
- El contexto máximo de 8.192 tokens implica truncar documentos más largos; para pasajes de más de 8K tokens habría que dividir y puntuar por fragmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-Small
- Demo en CPU (ONNX INT8): https://huggingface.co/spaces/flintglass/PrismRerank-Demo
- PrismRerank-Large: https://huggingface.co/flintglass/PrismRerank-Large
- PrismRerank-Multilingual: https://huggingface.co/flintglass/PrismRerank-Multilingual
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Gooaq: https://huggingface.co/datasets/allenai/gooaq
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset Mr.TyDi: https://huggingface.co/datasets/castorini/mr-tydi
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Dataset RepliQA: https://huggingface.co/datasets/ServiceNow/repliqa
- Dataset MLDR: https://huggingface.co/datasets/Shitao/MLDR
- Modelo de destilación: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
