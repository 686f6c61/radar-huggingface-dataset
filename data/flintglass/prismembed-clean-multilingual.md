# flintglass/PrismEmbed-Clean-Multilingual

## Resumen

PrismEmbed-Clean-Multilingual es un modelo de embeddings de frases y pasajes desarrollado por Flintglass Labs, afinado a partir del encoder MLM `jhu-clsp/mmBERT-base` (MIT). Con 306,9 millones de parámetros y una dimensión de salida de 768 (con truncamiento Matryoshka a 512 y 256), está diseñado para tareas de recuperación densa (dense retrieval) multilingüe con soporte declarado de más de 1.800 idiomas y una ventana de contexto de 8.000 tokens.

Su relevancia radica en la procedencia de los datos de entrenamiento: se ha entrenado exclusivamente sobre corpus sintéticos de negativos duros con licencia Apache-2.0 (`PrismRetrieve-Clean-Corpus` y `PrismRetrieve-Hard-Corpus`), sin usar MS MARCO, GooAQ, RepliQA ni destilación de profesores entrenados con MS MARCO. Esto lo convierte en una opción atractiva para equipos que necesitan un modelo de recuperación con trazabilidad de licencias limpia y sin dependencias de datos con restricciones.

El modelo se publica con pesos en safetensors y exportaciones ONNX (FP32 e int8), y es compatible con `sentence-transformers` y con Text Embeddings Inference (TEI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 306.939.648 (~307 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX QUInt8 per-channel (int8) |
| Idiomas soportados | Inglés y multilingüe (más de 1.800 idiomas declarados) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_quantized.onnx`) |
| Dimension de embedding | 768 (Matryoshka: 256 / 512 / 768) |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, derivado de `jhu-clsp/mmBERT-base`, un modelo preentrenado únicamente con objetivo de masked language modeling (MLM) y sin datos de MS MARCO. Sobre esa base, Flintglass Labs aplicó un afinado orientado a recuperación densa con negativos duros.

El entrenamiento utilizó 39.494 grupos de negativos duros (aproximadamente 136.000 pares consulta-pasaje) procedentes de tres corpus: `PrismRetrieve-General-Corpus/train` (31.604 grupos en 11 idiomas), `PrismRetrieve-Clean-Corpus/train` (4.000 grupos multilingües y de documentos largos) y `PrismRetrieve-Hard-Corpus/train` (3.890 grupos adversariales de tipo empresarial). El checkpoint seleccionado corresponde al paso 1236 (época 2.0), elegido exclusivamente sobre 1.753 grupos de validación con `sel_score=0.9815`, sin acceso a BEIR ni a conjuntos de test.

La innovación técnica más destacable es la combinación de Matryoshka Representation Learning (permite truncar el embedding a 256 o 512 dimensiones con pérdida mínima de rendimiento) con un contexto de 8.000 tokens, poco habitual en modelos de embedding de este tamaño. Además, se publican exportaciones ONNX verificadas con paridad coseno frente a PyTorch de 1.0 (FP32) y 0.99224 (int8).

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación densa.
- Representaciones Matryoshka truncables a 256, 512 y 768 dimensiones.
- Soporte multilingüe declarado de más de 1.800 idiomas, con entrenamiento específico en 11 idiomas.
- Manejo de documentos largos gracias a la ventana de 8.000 tokens.
- Recuperación con negativos duros adversariales (casos empresariales).
- Compatibilidad con `sentence-transformers` y Text Embeddings Inference (TEI).
- Exportación ONNX para inferencia en CPU, incluyendo versión cuantizada int8.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en bases de conocimiento multilingües: el modelo genera embeddings de consultas y documentos en más de 1.800 idiomas, permitiendo recuperación cross-lingüe con un único índice vectorial y 768 dimensiones (o 256 si se prioriza el coste de almacenamiento).
- RAG (retrieval-augmented generation) sobre documentación técnica extensa: su contexto de 8.000 tokens permite indexar fragmentos largos sin trocear en exceso, reduciendo la pérdida de contexto en pipelines de generación aumentada.
- Recuperación en entornos con requisitos estrictos de licencia: al entrenarse sin MS MARCO ni destilación de modelos con datos restringidos, es adecuado para productos comerciales donde la trazabilidad de la licencia de los datos de entrenamiento es un requisito legal.
- Búsqueda empresarial con consultas adversariales: los grupos de negativos duros de `PrismRetrieve-Hard-Corpus` lo hacen apto para dominios donde las consultas son ambiguas o los pasajes son muy similares entre sí (documentación legal, contratos, manuales internos).
- Deduplicación y clustering de documentos multilingües: los embeddings normalizados permiten agrupar documentos por similitud coseno en corpus grandes, con la opción de usar 256 dimensiones para acelerar el clustering.
- Despliegue en CPU con ONNX int8: la exportación cuantizada (`model_quantized.onnx`, 1.112 MB, latencia de 130,73 ms para 256 tokens en CPU) permite servir búsqueda semántica en entornos sin GPU.
- Filtrado y reranking de candidatos en pipelines de búsqueda híbrida (BM25 + densa): el modelo actúa como recuperador o reranker de primera etapa.

## Benchmarks y rendimiento

Resultados de recuperación densa publicados por el autor (`eval_suite_results.json`). Las columnas "Clean" y "Hard" corresponden a conjuntos sintéticos del mismo generador; las columnas BEIR son conjuntos humanos independientes zero-shot.

| Modelo | Dim | Clean Top-1 | Clean NDCG@10 | Clean Multi | Clean LongDoc | Hard NDCG@10 | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-m3` | 1024 | 80,36 % | 91,27 % | 90,49 % | 92,48 % | 93,96 % | 64,05 | 31,78 | 41,09 | 45,64 |
| `intfloat/multilingual-e5-base` | 768 | 67,33 % | 85,06 % | 83,94 % | 86,80 % | 87,03 % | 69,01 | 31,66 | 33,42 | 44,70 |
| `sentence-transformers/all-MiniLM-L6-v2` | 384 | 36,47 % | 54,33 % | 38,43 % | 78,91 % | 72,85 % | 65,37 | 31,15 | 36,03 | 44,18 |
| `flintglass/PrismEmbed-Clean-Small` | 384 | 100,00 % | 98,12 % | 97,70 % | 98,77 % | 99,95 % | 41,89 | 17,89 | 16,07 | 25,28 |
| **`flintglass/PrismEmbed-Clean-Multilingual`** | 768 | 100,00 % | 98,62 % | 98,34 % | 99,05 % | 99,94 % | 49,37 | 22,46 | 20,85 | 30,89 |
| `flintglass/PrismEmbed-Clean-Large` | 1024 | 99,00 % | 96,80 % | 95,40 % | 98,96 % | 100,00 % | 51,60 | 19,69 | 25,51 | 32,27 |

Truncamiento Matryoshka (NDCG@10): 256d → Clean 98,30 % / Hard 99,91 %; 512d → Clean 98,71 % / Hard 99,93 %.

El propio autor advierte de que los resultados en conjuntos sintéticos del mismo generador no son comparables con los de BEIR: en BEIR-3, este modelo (30,89) queda por debajo de `bge-m3` (45,64), `multilingual-e5-base` (44,70) y `all-MiniLM-L6-v2` (44,18), ya que estos últimos se entrenaron con volúmenes mucho mayores de pares (más de 100 millones en el caso de `bge-m3`).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo de pesos (306,9 M de parámetros), más overhead de activaciones; en la práctica, entre 2 y 4 GB según el tamaño de lote y la longitud de secuencia.
- VRAM estimada en int8: alrededor de 0,4 GB de pesos; el ONNX cuantizado ocupa 1.112 MB en disco.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. En GPU de gama alta el modelo queda limitado por el ancho de banda de memoria, no por cómputo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `sentence-transformers` (PyTorch), Text Embeddings Inference (TEI), ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput: en CPU con ONNX, 163,19 ms por secuencia de 256 tokens en FP32 y 130,73 ms en int8. No se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | BEIR-3 Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/PrismEmbed-Clean-Multilingual` | ~307 M | 768 (MRL 256/512/768) | 8.000 | 30,89 | Apache-2.0 | Hugging Face, ONNX, TEI |
| `BAAI/bge-m3` | ~568 M | 1024 | 8.192 | 45,64 | MIT | Hugging Face, ONNX, TEI |
| `intfloat/multilingual-e5-base` | ~278 M | 768 | 512 | 44,70 | MIT | Hugging Face, ONNX, TEI |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22,7 M | 384 | 256 | 44,18 | Apache-2.0 | Hugging Face, ONNX |

`bge-m3` y `multilingual-e5-base` son superiores en BEIR zero-shot general, pero `PrismEmbed-Clean-Multilingual` ofrece una ventana de contexto mayor que `multilingual-e5-base` (8.000 frente a 512 tokens), soporte Matryoshka y una procedencia de datos sin MS MARCO. `all-MiniLM-L6-v2` es mucho más pequeño y rápido, pero con contexto de solo 256 tokens y sin capacidades multilingües amplias.

## Limitaciones y advertencias

- Rendimiento inferior en BEIR zero-shot general (30,89 de media en BEIR-3) frente a modelos entrenados con cientos de millones de pares como `bge-m3` (45,64). No es adecuado como recuperador universal sin evaluar en el dominio objetivo.
- Los resultados de los conjuntos "Clean" y "Hard" provienen de corpus sintéticos del mismo generador que los datos de entrenamiento; pueden sobreestimar el rendimiento real en producción.
- Sesgos conocidos: no se han publicado análisis de sesgo en la información disponible. El entrenamiento con corpus sintéticos puede introducir sesgos del generador de datos.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los pasajes recuperados alimentarán modelos generativos aguas abajo, con el riesgo habitual de RAG.
- Limitaciones de idioma: aunque se declaran más de 1.800 idiomas, el entrenamiento específico cubre 11 idiomas; el rendimiento en idiomas no representados en el corpus puede degradarse sin aviso.
- Restricciones de licencia: Apache-2.0 permite uso comercial; se debe conservar la atribución MIT del modelo base `jhu-clsp/mmBERT-base` (archivos `LICENSE-mmBERT` y `NOTICE`).
- Advertencia de producción: el modelo tiene 38 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada. Conviene evaluarlo en el dominio propio antes de desplegarlo.
- El truncamiento Matryoshka a 256 dimensiones reduce el coste de almacenamiento, pero puede afectar a la precisión en dominios con matices semánticos finos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-Clean-Multilingual
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Modelo comparable: https://huggingface.co/BAAI/bge-m3
- Modelo comparable: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo comparable: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
