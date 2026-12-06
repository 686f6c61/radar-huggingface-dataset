# christianengel/rerank-mini-17m

## Resumen

rerank-mini-17m es un cross-encoder de reranking para recuperación de información desarrollado por christianengel. Con solo 16,8 millones de parámetros, está diseñado para reordenar documentos candidatos devueltos por un sistema de búsqueda (típicamente BM25 o un retriever denso) en pipelines de RAG y búsqueda semántica. Deriva del encoder Ettin (jhu-clsp/ettin-encoder-17m), de arquitectura ModernBERT, y se distribuye bajo licencia Apache 2.0.

Su propuesta central es la eficiencia extrema: según el autor, iguala el rendimiento global de bge-reranker-v2-m3 (568M parámetros) con una velocidad en GPU 7,1 veces superior, manteniendo una ventana de contexto nativa de 8.192 tokens. El modelo se ha destilado sobre 3,94 millones de pares consulta-documento a partir de un ensemble de cross-encoders docentes, empleando una pérdida híbrida de KL, MSE y margen.

La relevancia práctica está en el despliegue: el modelo se publica en múltiples formatos (safetensors, ONNX FP32/FP16/W8A32 y GGUF F16/Q8_0), incluido un GGUF Q8_0 de solo 18,8 MB que puede ejecutarse en llama.cpp sin Python. Esto lo hace apto para entornos con recursos limitados, CPU y despliegues en el navegador vía transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre ModernBERT (base: jhu-clsp/ettin-encoder-17m) |
| Parametros totales | 16.863.489 (16,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | ONNX FP32, ONNX FP16, ONNX W8A32 (MatMulNBits), GGUF F16, GGUF Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura ModernBERT del encoder Ettin de 17M parámetros. Procesa conjuntamente la consulta y el documento en una sola pasada y produce una puntuación de relevancia, en lugar de comparar embeddings independientes como haría un bi-encoder. Emplea RoPE nativo que le permite manejar ventanas de hasta 8.192 tokens sin necesidad de `trust_remote_code`.

El entrenamiento consistió en una destilación sobre 3,94 millones de pares consulta-documento generados por un ensemble de cross-encoders docentes, con una función de pérdida híbrida que combina divergencia KL, error cuadrático medio y pérdida de margen. El autor no detalla en la información disponible la composición exacta del dataset ni si hubo fases adicionales de ajuste fino con preferencias. Los artefactos ONNX y GGUF publicados están verificados por paridad contra PyTorch FP32; el ONNX INT8 dinámico fue descartado por degradación (r = 0,9711) y sustituido por W8A32.

## Capacidades

- Reranking de pares consulta-documento mediante puntuación de relevancia (tarea text-ranking).
- Manejo de contexto largo de hasta 8.192 tokens, útil para documentos extensos y fragmentos de código.
- Rendimiento específico en dominios de código, con NDCG@10 medio de 0,6066 en el conjunto de evaluación de código del autor.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible por diseño; su función es puntuar relevancia.
- Formatos de ejecución ligeros: ONNX Runtime, llama.cpp (con `--reranking`), transformers.js y text-embeddings-inference.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con BM25 o un retriever denso, el modelo reordena los 50-100 candidatos para mejorar la precisión del contexto que se pasa al LLM generador. Su contexto de 8.192 tokens permite puntuar fragmentos largos sin truncar.
- Búsqueda en documentación técnica y código: con NDCG@10 de 0,6066 en el conjunto de código, es adecuado para asistentes que buscan fragmentos de código o referencias de API en repositorios y manuales.
- Despliegue en CPU y entornos sin GPU: el ONNX W8A32 ejecuta 100 pares cortos en 302 ms en CPU y el GGUF Q8_0 ocupa 18,8 MB, lo que permite integrarlo en servicios con recursos mínimos o en contenedores pequeños.
- Búsqueda semántica en el navegador: gracias a transformers.js y al tamaño reducido del modelo, puede ejecutarse del lado del cliente para reranking de resultados en aplicaciones web sin enviar datos al servidor.
- Filtrado de candidatos en motores de búsqueda internos: reordena resultados de un índice corporativo antes de presentarlos al usuario, con latencia de 7,08 ms por 100 pares en ONNX FP16 sobre RTX 3090 (14.124 pares/s).
- Servicio de reranking compatible con la API de endpoints: el uso de llama-server con `--reranking` expone un endpoint `/v1/rerank`, lo que facilita integrarlo como microservicio en arquitecturas existentes.
- Evaluación y experimentación académica: el arnés de evaluación reproducible publicado en el repositorio permite comparar configuraciones de reranking con un conjunto bloqueado de 13 datasets.

## Benchmarks y rendimiento

Resultados declarados por el autor (NDCG@10, BF16 en RTX 3090, conjunto bloqueado de 13 datasets):

| Modelo | Parametros | Contexto | NanoBEIR (7) | Code (3) | Long-Ctx (3) | Overall Macro | RTX 3090 (ms/100p) |
|---|---|---|---|---|---|---|---|
| mxbai-rerank-xsmall-v1 | 70,8M | 512 | 0,5634 | 0,4290 | 0,5221 | 0,5048 | 50,8 ms |
| ms-marco-MiniLM-L6-v2 | 22,7M | 512 | 0,5914 | 0,5055 | 0,5392 | 0,5453 | 15,1 ms |
| ettin-reranker-32m-v1 | 31,9M | 8.192 | 0,6012 | 0,6347 | 0,5334 | 0,5898 | 45,1 ms |
| bge-reranker-v2-m3 | 568M | 8.192 | 0,6189 | 0,5267 | 0,7094 | 0,6183 | 130,1 ms |
| rerank-mini-17m (este modelo) | 16,9M | 8.192 | 0,5622 | 0,6066 | 0,6864 | 0,6184 | 18,3 ms (7,1 ms ONNX FP16) |
| rerank-mini-32m | 32,0M | 8.192 | 0,6093 | 0,6477 | 0,7200 | 0,6590 | 46,5 ms |
| gte-reranker-modernbert-base | 149M | 8.192 | 0,6257 | 0,6515 | 0,7275 | 0,6682 | 175,9 ms |

BEIR completo (5 particiones de test, 2.321 consultas, BM25 Top-100):

| Modelo | SciFact (300q) | NFCorpus (323q) | FiQA2018 (648q) | TREC-COVID (50q) | SCIDOCS (1.000q) | Mean NDCG@10 |
|---|---|---|---|---|---|---|
| BM25 Baseline | 0,6646 | 0,3116 | 0,2322 | 0,5662 | 0,1521 | 0,3853 |
| rerank-mini-17m (16,9M) | 0,6947 | 0,3057 | 0,2919 | 0,6814 | 0,1545 | 0,4257 (+4,04 vs BM25) |
| ms-marco-MiniLM-L6-v2 (22,7M) | 0,6784 | 0,3430 | 0,3375 | 0,6865 | 0,1648 | 0,4420 |
| rerank-mini-32m (32,0M) | 0,7412 | 0,3368 | 0,3467 | 0,7441 | 0,1747 | 0,4687 |

Verificación de paridad de los formatos publicados:

| Formato | Tamano | Max Abs Diff | Pearson r | Velocidad (100 pares cortos) |
|---|---|---|---|---|
| PyTorch Safetensors | 64,3 MB | baseline | 1,000000 | 18,3 ms (RTX 3090 BF16) |
| ONNX FP32 | 64,5 MB | 7,0e-6 | 1,000000 | 311,9 ms (CPU) |
| ONNX FP16 | 32,4 MB | 4,2e-3 | 1,000000 | 7,08 ms (RTX 3090, 14.124 pares/s) |
| ONNX W8A32 | 53,3 MB | 0,136 | 0,999977 | 302,1 ms (CPU) |
| GGUF F16 | 33,9 MB | 0,010 | 1,000000 | verificado en llama-server |
| GGUF Q8_0 | 18,8 MB | 0,283 | 0,999497 | verificado en llama-server |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el safetensors FP32 ocupa 64,3 MB, el ONNX FP16 32,4 MB y el GGUF Q8_0 18,8 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor reporta mediciones en RTX 3090. Para cargas de alto rendimiento, A100 o H100 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp / llama-server (`--reranking --pooling rank`), Sentence Transformers (CrossEncoder), ONNX Runtime, transformers.js y text-embeddings-inference.
- Latencia y throughput conocidos: 18,3 ms por 100 pares en RTX 3090 BF16; 7,08 ms por 100 pares en ONNX FP16 (14.124 pares/s); 302 ms por 100 pares en CPU con ONNX W8A32; 311,9 ms por 100 pares en CPU con ONNX FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall Macro NDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rerank-mini-17m | 16,9M | 8.192 | 0,6184 | Apache 2.0 | Hugging Face (safetensors, ONNX, GGUF) |
| bge-reranker-v2-m3 | 568M | 8.192 | 0,6183 | no disponible en la informacion | Hugging Face |
| ms-marco-MiniLM-L6-v2 | 22,7M | 512 | 0,5453 | no disponible en la informacion | Hugging Face |
| gte-reranker-modernbert-base | 149M | 8.192 | 0,6682 | no disponible en la informacion | Hugging Face |
| rerank-mini-32m | 32,0M | 8.192 | 0,6590 | Apache 2.0 (mismo autor) | Hugging Face |

Frente a bge-reranker-v2-m3, el modelo iguala el rendimiento global con 33 veces menos parámetros y 7,1 veces menos latencia en GPU. Frente a ms-marco-MiniLM-L6-v2, mejora el NDCG@10 global en 0,073 puntos y multiplica por 16 la ventana de contexto. Frente a gte-reranker-modernbert-base, queda 0,05 puntos por debajo en el promedio global pero es 9,6 veces más rápido y 8,8 veces más pequeño.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Es un modelo de ranking, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo heredado del corpus de destilación y de los modelos docentes; el autor no documenta análisis de sesgo en la información disponible.
- En BEIR completo queda por debajo de ms-marco-MiniLM-L6-v2 (0,4257 frente a 0,4420), por lo que el rendimiento relativo depende del dominio y del conjunto de evaluación.
- El ONNX W8A32 presenta una diferencia absoluta máxima de 0,136 respecto a PyTorch FP32 y el GGUF Q8_0 de 0,283; aunque la correlación de Pearson es superior a 0,999, conviene validar el impacto en el ranking final antes de producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y los resultados de benchmarks no están verificados de forma independiente (`verified: false`).
- La licencia Apache 2.0 permite uso comercial, pero al derivar de jhu-clsp/ettin-encoder-17m conviene revisar las condiciones del modelo base.
- El repositorio es reciente (creado el 6 de diciembre de 2026) y no hay evidencia de adopción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christianengel/rerank-mini-17m
- Modelo hermano de 32M: https://huggingface.co/christianengel/rerank-mini-32m
- Repositorio y arnés de evaluación: https://github.com/protortyp/rerank-mini
- Script de evaluación bloqueada: https://github.com/protortyp/rerank-mini/blob/develop/eval_locked.py
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
