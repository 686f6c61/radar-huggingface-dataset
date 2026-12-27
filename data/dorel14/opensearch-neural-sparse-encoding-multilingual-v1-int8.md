# dorel14/opensearch-neural-sparse-encoding-multilingual-v1-int8

## Resumen

`opensearch-neural-sparse-encoding-multilingual-v1-int8` es una conversión a ONNX con cuantización INT8 del modelo `opensearch-project/opensearch-neural-sparse-encoding-multilingual-v1`, un codificador disperso entrenado para recuperación de información (learned sparse retrieval) con el esquema SPLADE. Lo publica el usuario `dorel14` como artefacto para su librería `libembedding-ng`, y funciona con cualquier Runtime de ONNX.

El modelo sigue un diseño asimétrico: los documentos pasan por una red BERT que proyecta los logits en pesos por término del vocabulario (105 879 términos), mientras que las consultas se representan sin inferencia, tokenizando y ponderando cada token con `idf.json`. La puntuación es el producto escalar entre ambos vectores, lo que permite indexar en motores como OpenSearch con estructuras de índice invertido clásicas.

Su relevancia práctica está en el coste: frente a la exportación FP32 (995 MB), esta versión INT8 ocupa 503 MB y procesa documentos aproximadamente 3,6 veces más rápido en CPU (4,40 frente a 1,23 documentos por segundo con 2 hilos en un Xeon con AVX-512 VNNI), perdiendo 0,008 puntos de nDCG@10 en la evaluación en francés incluida en la model card. Cubre 15 idiomas declarados, entre ellos el español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder) con cabeza de masked language modeling para pesos por término (SPLADE); exportada a ONNX, opset 17, atención eager, salida de logits de masked-LM |
| Parametros totales | no disponible (el tamaño del repo es de 0,5 GB; tabla de embeddings de 105 879 × 768 en FP32) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncación configurada a 512 en el tokenizador) |
| Tipos de cuantizacion | INT8 dinámica por canal en los pesos MatMul de las capas, con cuantización dinámica de activaciones; la proyección de salida de la FFN de la capa 9 del encoder se mantiene en FP32; tabla de embeddings en FP32 |
| Idiomas soportados | 15: en, fr, es, ru, ar, zh, ja, ko, fa, fi, hi, id, sw, te, bn |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), más `tokenizer.json`, `idf.json` y ficheros de configuración |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder transformer tipo BERT con una cabeza de predicción de tokens enmascarados. En inferencia, los logits por posición se proyectan a un vector denso sobre el vocabulario y se agregan mediante máximo por término y una transformación `log(1 + relu(logits))`; los tokens especiales (`[CLS]`, `[SEP]`, `[PAD]`, `[UNK]`, `[MASK]`) se fuerzan a cero, de modo que el vector disperso tiene una dimensión por cada uno de los 105 879 términos del vocabulario. Las consultas son *inference-free*: se tokenizan, se eliminan los especiales y se pondera cada token distinto con su valor del `idf.json`; la puntuación final es el producto escalar entre consulta y documento.

Esta copia concreta no ha sido reentrenada: es una exportación reproducible a partir de un checkpoint de PyTorch de una revisión fijada del modelo original de OpenSearch Project. La exportación coincide con PyTorch (coseno ≥ 0,9999 en todos los textos de comprobación). La cuantización INT8 se aplicó con `onnxruntime.quantization.quantize_dynamic` (ONNX Runtime 1.31.0). El proyecto se declara compatible con Text Embeddings Inference (`text-embeddings-inference` en los tags) y con endpoints de Hugging Face. Los detalles del entrenamiento original (volumen de tokens, composición del dataset, uso de RLHF o DPO) no se especifican en la información disponible.

## Capacidades

- Representación de documentos como vectores dispersos de pesos por término indexables en índices invertidos (learned sparse retrieval con esquema SPLADE).
- Representación de consultas sin inferencia mediante ponderación IDF (`idf.json`), sin ejecutar el modelo.
- Recuperación multilingüe sobre 15 idiomas declarados (incluido español) y en modo *cross-lingual* dentro de ese conjunto.
- Recuperación asimétrica documento/consulta, con puntuación por producto escalar.
- Compatibilidad con cuantización INT8 ONNX (Runtime 1.31.0) y con backend ONNX de Text Embeddings Inference.
- Podado de pesos por umbral (`prune_ratio`) para ajustar la dispersión del vector resultante.
- No hay evidencia en la información disponible de *tool calling*, agentes, razonamiento multi-paso ni capacidades multimodales más allá del texto.

## Casos de uso

- Búsqueda semántica sobre corpus multilingües: indexar documentos en OpenSearch u otro motor con índice invertido usando los vectores dispersos INT8 y ponderar las consultas con IDF, sin ejecutar el modelo en la fase de consulta.
- Recuperación en un pipeline de RAG en CPU: encoding de pasajes en servidores sin GPU con un rendimiento cercano a los 4,4 documentos/s con 2 hilos en un Xeon AVX-512, y consulta sin inferencia.
- Atención o buscador en producción con recuperación lingüística: el modelo cubre 15 idiomas, incluido español, francés y árabe, lo que permite una sola pila de recuperación para una base documental multilingüe.
- Sistemas de búsqueda en entornos con recursos limitados: 503 MB de fichero frente a 995 MB en FP32, adecuado para contenedores o nodos de recuperación con memoria acotada.
- Evaluación y motores de re-ranking ligero: el producto escalar entre vectores SPLADE funciona como primera fase de recuperación barata antes de un reranker neuronal.
- Despliegue con ONNX Runtime en aplicaciones de escritorio o edge: exportación estándar ONNX ejecutable con `onnxruntime` en CPU, integrable en librerías como `libembedding-ng`.
- Benchmarks reproducibles de recuperación en francés (mteb/AlloprofRetrieval) para comparar BM25 frente a SPLADE cuantizado en un entorno controlado.

## Benchmarks y rendimiento

Evaluación de la model card en francés sobre `mteb/AlloprofRetrieval`, split test: 300 consultas, 1 000 documentos (los relevantes primero), 512 tokens, consultas ponderadas por IDF.

| Sistema | nDCG@10 | Recall@100 | MRR@10 |
|---|---:|---:|---:|
| BM25 | 0,4289 | 0,8033 | 0,3747 |
| FP32 | 0,5485 | 0,8833 | 0,4900 |
| INT8, todos los MatMul | 0,5312 | 0,8867 | 0,4694 |
| INT8, este modelo | 0,5402 | 0,8867 | 0,4807 |

La diferencia frente a FP32 es de −0,008 nDCG@10, con intervalo de confianza al 95 % (bootstrap emparejado) de −0,018 a +0,001, no significativo. La model card advierte además que codificar las consultas con el modelo en lugar de usar la ponderación IDF cuesta 5,4 puntos de nDCG@10 en esta medición.

Rendimiento medido con 24 documentos en francés de unos 500 tokens, un texto por ejecución, ONNX Runtime 1.31.0, Xeon de 2 vCPU con AVX-512 VNNI:

| Métrica | FP32 | INT8 (este modelo) |
|---|---:|---:|
| documentos/s, 1 hilo | 0,79 | 2,46 |
| documentos/s, 2 hilos | 1,23 | 4,40 |
| tamaño del fichero | 995 MB | 503 MB |

## Requisitos de hardware

- Inferencia en CPU es el escenario objetivo: la cuantización INT8 acelera el modelo unas 3,6 veces y funciona en un Xeon de 2 vCPU con AVX-512 VNNI.
- VRAM estimada: no disponible; el fichero ONNX ocupa 503 MB y puede ejecutarse en CPU o GPU con ONNX Runtime.
- GPU recomendadas: no disponible en la información proporcionada; al ser un modelo de ~0,5 GB en INT8, cabe en GPUs de consumo (por ejemplo, RTX 3060/4060 de 8 GB o superiores) si se ejecuta con ONNX Runtime GPU, aunque no se aportan cifras de rendimiento en GPU.
- Despliegue: ONNX Runtime 1.31.0, librería `libembedding-ng`, y compatibilidad declarada con Text Embeddings Inference (`text-embeddings-inference`) y endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp ni Ollama (no son formatos GGUF).
- Latencia y throughput: 0,79 doc/s (FP32, 1 hilo), 2,46 doc/s (INT8, 1 hilo), 1,23 doc/s (FP32, 2 hilos), 4,40 doc/s (INT8, 2 hilos) sobre 24 documentos de ~500 tokens.
- Restricción operativa: el grafo usa `DynamicQuantizeLinear`, por lo que la escala INT8 de cada activación se calcula sobre el tensor de entrada completo. Si se quiere reproducibilidad de los vectores, hay que codificar un documento por ejecución (libembedding-ng lo hace automáticamente para este tipo de grafo).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del fichero | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Este modelo (INT8 ONNX) | Codificador disperso SPLADE, 15 idiomas | 503 MB | 512 tokens | Apache-2.0 | nDCG@10 0,5402 en AlloprofRetrieval (FR) |
| `opensearch-project/opensearch-neural-sparse-encoding-multilingual-v1` (FP32) | Codificador disperso SPLADE, 15 idiomas | 995 MB | 512 tokens | Apache-2.0 | nDCG@10 0,5485 en AlloprofRetrieval (FR) |
| BM25 | Recuperación léxica clásica | n/a | n/a | n/a | nDCG@10 0,4289 en AlloprofRetrieval (FR) |
| Otros modelos SPLADE comparables | Codificador disperso basado en BERT | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los vectores de documento cambian respecto a la versión FP32 (coseno medio de 0,98 con los pesos de FP32 en la medición del autor): hay que codificar e indexar con el mismo fichero de modelo que se usa en producción.
- El grafo de cuantización dinámica no es batch-safe para reproducibilidad: el escalado INT8 se calcula sobre todo el tensor de entrada, así que un documento en un lote con relleno (padding) ve alterados sus pesos según los demás documentos. Codificar un documento por ejecución si se requiere reproducibilidad.
- La consulta debe construirse con ponderación IDF, no pasándola por el modelo; hacerlo cuesta 5,4 puntos de nDCG@10 según la model card.
- La tabla de embeddings de 105 879 × 768 se mantiene en FP32, por lo que el fichero sigue siendo grande (503 MB).
- El contexto está limitado a 512 tokens: los documentos más largos sufren truncación.
- La evaluación de calidad disponible es solo en francés sobre un conjunto de tamaño reducido (300 consultas, 1 000 documentos); no hay mediciones publicadas para el resto de los idiomas en la información aportada.
- El modelo solo produce representaciones de recuperación: no es un modelo generativo, no admite *function calling* ni razonamiento multi-paso.
- No se han publicado datos sobre sesgos ni tasas de alucinación en la información disponible.
- Licencia Apache-2.0: uso comercial permitido, pero debe conservarse el `NOTICE` del proyecto OpenSearch que documenta los cambios hechos en la copia.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, y lo mantiene un usuario individual; conviene auditar el `build_manifest.json` y los hashes SHA-256 antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/dorel14/opensearch-neural-sparse-encoding-multilingual-v1-int8
- Modelo base: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-multilingual-v1
- Receta de reproducción y comprobaciones: https://github.com/dorel14/opensearch-neural-sparse-encoding-multilingual-v1-int8
- Librería cliente: https://github.com/dorel14/libembedding-ng
- Dataset de evaluación: https://huggingface.co/datasets/mteb/AlloprofRetrieval
