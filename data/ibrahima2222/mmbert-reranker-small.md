# ibrahima2222/mmbert-reranker-small

## Resumen

mmbert-reranker-small es un modelo de reranking (cross-encoder) multilingüe de 140,6 millones de parámetros desarrollado por el usuario ibrahima2222 y construido sobre el modelo base jhu-clsp/mmBERT-small. Su función es puntuar pares consulta-documento para reordenar los resultados de una primera etapa de recuperación en pipelines RAG y motores de búsqueda, un componente crítico en sistemas de recuperación aumentada por generación de calidad.

El modelo se ha destilado a partir de las probabilidades blandas de Qwen3-Reranker-4B en más de 40 idiomas y se ha entrenado conjuntamente con recuperación de documentos largos en 13 idiomas (MLDR) y tripletas MS-MARCO con negativos duros. Se distribuye bajo licencia Apache-2.0, no requiere trust_remote_code, es compatible de forma nativa con sentence-transformers CrossEncoder y transformers, y está exportado a ONNX en FP32 y QUInt8.

Su relevancia actual radica en la combinación de tamaño reducido, contexto largo (entrenado a 1.024 tokens con RoPE nativo de 8.192), cobertura de más de 20 idiomas y despliegue ligero. El modelo es secundario respecto a su hermano mmbert-reranker-base (307,5M), y el autor no documenta descargas ni likes en el momento de la ficha, lo que indica un lanzamiento muy reciente (creado y actualizado el 26 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en mmBERT-small (encoder tipo transformer moderno derivado de ModernBERT) |
| Parametros totales | 140,6 millones (140.641.921 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado a 1.024 tokens; ventana nativa de 8.192 tokens mediante RoPE |
| Tipos de cuantizacion | FP32 (ONNX), QUInt8 (ONNX); safetensors en FP32/FP16 según exportación |
| Idiomas soportados | Multilingüe, 40+ idiomas en entrenamiento; 20 idiomas declarados en la model card: en, ar, de, es, fr, hi, it, ja, ko, pt, ru, th, zh, nl, pl, tr, vi, id, uk, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx FP32 y model_quantized.onnx QUInt8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe conjuntamente la consulta y el documento en una única pasada del encoder y produce un logit que, tras aplicar sigmoide, se interpreta como probabilidad de relevancia. Esto contrasta con los modelos bi-encoder (embeddings), que codifican consulta y documento por separado. La base es jhu-clsp/mmBERT-small, un encoder derivado de la familia ModernBERT adaptado al multilingüismo, con 140,6M de parámetros. La atención utiliza RoPE que permite extender la ventana a 8.192 tokens nativos, aunque el entrenamiento se realizó a 1.024 tokens.

El entrenamiento combinó 1.573.264 pares consulta-pasaje procedentes de tres fuentes: la destilación de probabilidades blandas de Qwen3-Reranker-4B sobre Horizon-Labs/multilingual-rerank-distill (40+ idiomas), pasajes largos MLDR en 13 idiomas con emparejamiento tipo documental, y tripletas MS-MARCO con búsqueda BM25 como negativos duros. Todas las evaluaciones zero-shot de BEIR (SciFact, NFCorpus, FiQA) fueron realizadas con benchmarks no vistos durante el entrenamiento. La model card indica que el código de entrenamiento reproducible está disponible en el repositorio github.com/ibusnowden/cookbook.

## Capacidades

- Reranking de pares consulta-documento mediante puntuación continua (logit sigmoide) para ordenar candidatos.
- Recuperación de documentos largos: ventana de entrenamiento de 1.024 tokens con extensión nativa hasta 8.192 mediante RoPE.
- Multilingüe en 40+ idiomas (entrenamiento) y 20 declarados (en, ar, de, es, fr, hi, it, ja, ko, pt, ru, th, zh, nl, pl, tr, vi, id, uk, sv).
- Integración con sentence-transformers mediante CrossEncoder y con transformers mediante AutoModelForSequenceClassification.
- Exportación a ONNX validada con acuerdo del 100,00 % frente a PyTorch (FP32 y QUInt8).
- Compatibilidad con transformers.js para inferencia en navegador o entornos JavaScript.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- No se documentan capacidades de generación, tool calling, agentes, visión ni audio: el modelo es exclusivamente un clasificador de texto.

## Casos de uso

- Reranking en pipelines RAG: dado un conjunto de documentos recuperados por BM25 o un bi-encoder, el modelo puntúa cada par consulta-documento y reordena los candidatos para alimentar al modelo generador con los pasajes más relevantes.
- Búsqueda empresarial multilingüe: en un buscador interno que abarque contenido en español, inglés, francés, alemán, árabe, chino o japonés, el cross-encoder reordena los resultados de una primera recuperación densa o léxica, con entrenamiento específico en 13 idiomas de MLDR.
- Recuperación sobre documentos largos: gracias a la ventana de 1.024 tokens de entrenamiento y RoPE nativo de 8.192, es adecuado para reordenar pasajes extraídos de informes, manuales técnicos o normativas cuando los documentos son más extensos que los fragmentos que maneja un bi-encoder estándar.
- Atención al cliente automatizada sobre base de conocimiento: en un chatbot que consulta artículos de ayuda y respuestas frecuentes, el modelo puede filtrar candidatos relevantes antes de que el LLM genere la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Reordenación en motores de búsqueda verticales: para buscadores especializados en dominios como biomedicina (evaluado en NFCorpus) o finanzas (evaluado en FiQA), el modelo puntúa pares consulta-documento y reemplaza al re-ranking heurístico.
- Despliegue en el navegador o en edge: la exportación ONNX con cuantización QUInt8 (142 MB) permite ejecutar reranking en entornos sin GPU, desde un cliente web con transformers.js hasta un servidor con CPU de 4 hilos.
- Evaluación y filtrado de datasets en investigación: la puntuación por pares sirve para minar negativos duros o filtrar pasajes poco relevantes en procesos de construcción de datasets de recuperación.

## Benchmarks y rendimiento

Resultados zero-shot de BEIR (BM25 top-50, NDCG@10) y precisión pairwise en MLDR (13 idiomas, documentos largos):

| Benchmark | Ours small (141M) | Ours base (307M) | BGE-v2-m3 (568M) | GTE-ModernBERT (149M, EN) | Horizon small (141M, 384-tok) |
|---|---:|---:|---:|---:|---:|
| Parámetros | 140,6M | 307,5M | 567,8M | 149,6M | 140,6M |
| BEIR SciFact, NDCG@10 | 0,8081 | 0,8056 | 0,8269 | 0,8489 | 0,8348 |
| BEIR NFCorpus, NDCG@10 | 0,4484 | 0,4400 | 0,4425 | 0,4420 | 0,4579 |
| BEIR FiQA, NDCG@10 | 0,5645 | 0,5619 | 0,6140 | 0,6366 | 0,5689 |
| Macro NDCG@10 (3 sets BEIR) | 0,6070 | 0,6025 | 0,6278 | 0,6425 | 0,6206 |
| MLDR 13 idiomas, precisión pairwise | 0,9132 | 0,9110 | 0,9514 | 0,8781 | 0,8816 |

Precisión pairwise por idioma en MLDR (test held-out de 13 idiomas):

| Idioma | Este modelo | Horizon small (384-tok) | BGE-reranker-v2-m3 (568M) |
|---|---:|---:|---:|
| ar | 0,9301 | 0,8934 | 0,9743 |
| de | 0,9495 | 0,8773 | 0,9675 |
| en | 0,9140 | 0,8853 | 0,9507 |
| es | 0,9349 | 0,9201 | 0,9615 |
| fr | 0,9751 | 0,9419 | 0,9710 |
| hi | 0,8884 | 0,8554 | 0,9421 |
| it | 0,9161 | 0,8913 | 0,9720 |
| ja | 0,9204 | 0,9086 | 0,9528 |
| ko | 0,9149 | 0,8845 | 0,9483 |
| pt | 0,9529 | 0,9457 | 0,9710 |
| ru | 0,9283 | 0,8889 | 0,9821 |
| th | 0,9220 | 0,8644 | 0,9695 |
| zh | 0,8773 | 0,8440 | 0,9240 |

Nota: las baselines BM25 declaradas en la model card son SciFact 0,7493, NFCorpus 0,5871 y FiQA 0,4986. En NFCorpus el modelo por debajo de la baseline BM25, lo que indica que el reranking no mejora la recuperación en ese dominio en esas condiciones.

## Requisitos de hardware

- VRAM para inferencia: en FP32 el modelo pesa unos 563,1 MB (artefacto ONNX FP32); en QUInt8 unos 142,0 MB. Con GPU y FP16, aproximadamente 0,3-0,5 GB adicionales por la activación de una pasada con secuencias de hasta 1.024 tokens.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090; también en Apple Silicon y en CPUs modernas.
- GPU recomendadas para producción: A100, H100 o L4 con vLLM/TEI para servir reranking en lote; una RTX 4090 o RTX 3090 permiten miles de pares por segundo con batch grande.
- Latencia documentada en CPU (128 tokens, 4 hilos): 95,85 ms en FP32 y 76,76 ms en QUInt8; acuerdo del 100,00 % frente a PyTorch en ambos casos.
- Opciones de despliegue: sentence-transformers CrossEncoder, transformers con AutoModelForSequenceClassification, ONNX Runtime, transformers.js para cliente web, text-embeddings-inference (TEI) y endpoints compatibles de Hugging Face Inference Endpoints.
- Throughput y latencia en GPU: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro NDCG@10 (3 BEIR) | MLDR 13 idiomas | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| mmbert-reranker-small | 140,6M | 1.024 entrenado, 8.192 nativo | 0,6070 | 0,9132 | Apache-2.0 | Hugging Face (transformers, ONNX, transformers.js) |
| mmbert-reranker-base | 307,5M | No disponible | 0,6025 | 0,9110 | Apache-2.0 | Hugging Face (hermano del autor) |
| BGE-reranker-v2-m3 | 567,8M | No disponible en la model card | 0,6278 | 0,9514 | No disponible | Hugging Face (BAAI) |
| GTE-ModernBERT (inglés) | 149,6M | No disponible | 0,6425 | 0,8781 | No disponible | Hugging Face |
| Horizon small (384-tok) | 140,6M | 384 tokens | 0,6206 | 0,8816 | No disponible | Hugging Face |

En BEIR en inglés los modelos más grandes (BGE-v2-m3, GTE-ModernBERT) obtienen cifras superiores, pero en MLDR multilingüe de documentos largos mmbert-reranker-small supera a su versión base y a Horizon small, aunque BGE-reranker-v2-m3 mantiene ventaja en la mayoría de idiomas individuales.

## Limitaciones y advertencias

- En NFCorpus (biomedicina), el macro NDCG@10 del modelo (0,4484) queda por debajo de la baseline BM25 (0,5871) declarada en la model card: no conviene emplearlo sin validación en dominios biomédicos.
- El modelo es un cross-encoder de puntuación de pares: no genera texto, no soporta tool calling ni agentes, y no debe usarse como modelo generativo.
- La ventana de entrenamiento es de 1.024 tokens; aunque RoPE permite 8.192 tokens, no hay evidencia publicada sobre la degradación de calidad más allá de 1.024 tokens.
- Los metadatos indican 0 descargas y 0 likes y una creación el 26 de diciembre de 2026: el modelo es extremadamente reciente y no cuenta aún con validación externa ni auditoría de la comunidad.
- Los orígenes del dataset de destilación (Horizon-Labs/multilingual-rerank-distill) y los detalles de licencia y procedencia de Qwen3-Reranker-4B están documentados solo parcialmente en la model card.
- La model card no publica resultados en benchmarks multilingües más allá de MLDR ni evalúa sesgos por idioma o cultura; los sesgos del encoder base mmBERT-small no están documentados.
- El modelo no está destinado a tareas de moderación, detección de toxicidad ni clasificación sensible; su salida es una probabilidad de relevancia y carece de calibración publicada para otros usos.
- Aunque la licencia es Apache-2.0, se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-small y de los datasets de entrenamiento antes de un uso comercial.
- El modelo es CrossEncoder: la inferencia no es cacheable por documento (requiere reprocesar cada par consulta-documento), lo que limita su uso con corpus muy grandes sin una etapa de recuperación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-reranker-small
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Hermano mmbert-reranker-base: https://huggingface.co/ibrahima2222/mmbert-reranker-base
- Código de entrenamiento reproducible: https://github.com/ibusnowden/cookbook
- Dataset Horizon-Labs/multilingual-rerank-distill: https://huggingface.co/datasets/Horizon-Labs/multilingual-rerank-distill
- Dataset sentence-transformers/mldr: https://huggingface.co/datasets/sentence-transformers/mldr
- Dataset sentence-transformers/msmarco-bm25: https://huggingface.co/datasets/sentence-transformers/msmarco-bm25
