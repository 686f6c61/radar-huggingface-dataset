# awinml/ettin-reranker-17m-v1-ONNX

## Resumen

Ettin-reranker-17m-v1-ONNX es la versión exportada a ONNX del cross-encoder Ettin Reranker de 17 millones de parámetros, desarrollado originalmente por el equipo de cross-encoder y empaquetado para ejecución en navegador y entornos ligeros por el usuario awinml. Se trata de un modelo de reranking que recibe pares consulta-pasaje y devuelve una puntuación de relevancia, pensado para reordenar los candidatos devueltos por un sistema de recuperación en pipelines RAG o motores de búsqueda semántica.

El modelo se apoya en una columna vertebral ModernBERT con solo 17M de parámetros, lo que lo convierte en una opción extremadamente ligera para tareas de ranking en producción. Sobre esa base se añade una cabeza de Sentence Transformers con pooling CLS, proyección densa con GELU, layer normalization y una proyección densa final. La salida es un logit de forma `[batch_size, 1]` donde valores más altos indican mayor relevancia.

La relevancia de esta ficha reside en su formato ONNX optimizado para Transformers.js 3.8.1 y ONNX Runtime, con variantes fp32, fp16, int8, q8 y bnb4, lo que permite desplegarlo desde el navegador con WebAssembly hasta servidores sin GPU. El repositorio ocupa 0,2 GB y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT + cabeza Sentence Transformers (cross-encoder) |
| Parametros totales | 17M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación configurada en los ejemplos) |
| Tipos de cuantizacion | fp32, fp16, int8, q8, bnb4 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx, model_int8.onnx, model_bnb4.onnx) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT de 17M de parámetros. El grafo ONNX parte del backbone ModernBERT de la revisión fijada del modelo original `cross-encoder/ettin-reranker-17m-v1` y añade la cabeza entrenada de Sentence Transformers: pooling CLS, proyección densa con activación GELU, layer normalization y proyección densa final. La entrada son `input_ids` y `attention_mask` en int64; la salida son logits float32 de forma `[batch_size, 1]`.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo original está etiquetado con el paper arXiv:1908.10084 (Sentence-BERT), lo que sugiere que la cabeza sigue el esquema clásico de cross-encoder con pérdida de ranking. La innovación principal de esta versión es la exportación a ONNX con cuantizaciones verificadas y métricas de fidelidad frente a la referencia PyTorch.

## Capacidades

- Reranking de pasajes: puntúa pares consulta-pasaje y permite reordenar candidatos por relevancia.
- Cross-encoder de una sola pasada: procesa consulta y pasaje conjuntamente, capturando interacciones token a token.
- Ejecución en navegador mediante Transformers.js 3.8.1 con backend WASM.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- Integración con FastEmbed 0.9.1 como `TextCrossEncoder`.
- Soporte multilingüe: no disponible (solo inglés).
- Tool calling / function calling: no soportado (es un modelo de clasificación, no generativo).
- Razonamiento multi-paso o agentes: no aplica.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación densa o híbrida, el modelo reordena los 20-50 candidatos por relevancia antes de pasarlos al LLM generador. Su tamaño de 17M permite hacerlo en milisegundos por lote.
- Búsqueda semántica en navegador: gracias a la exportación ONNX y a Transformers.js, se puede ejecutar el reranker directamente en el cliente sin enviar consultas al servidor, útil para aplicaciones con requisitos de privacidad.
- Atención al cliente con FAQ: dado un conjunto de respuestas predefinidas, el modelo selecciona la más relevante para la consulta del usuario en entornos de bajo recursos.
- Filtrado de resultados en motores de búsqueda internos: reordena documentos recuperados por BM25 o embeddings para mejorar el nDCG@10 en corpus técnicos o científicos.
- Deduplicación y selección de contexto: en pipelines de extracción, puntúa fragmentos candidatos y descarta los irrelevantes antes de construir el prompt.
- Despliegue en edge o entornos serverless: con variantes int8 de 16,39 MiB, cabe en funciones ligeras o dispositivos con memoria limitada, con latencia mediana de ~1,2 s en CPU para lotes de 30 pasajes.
- Evaluación offline de sistemas de recuperación: sirve como juez de relevancia para medir la calidad de un retriever sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos de la model card provienen de una evaluación sobre 100 consultas de SciFact con 30 pasajes candidatos cada una, comparando contra las puntuaciones PyTorch de referencia (nDCG@10 de referencia: 0,8960).

| Variante | dtype | MiB | Error máx/medio de logit | Top-10/top-30 exactos | nDCG@10 / MRR@10 | Deriva por batching | Mediana/p95/máx (s) | RSS pico (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| model.onnx | fp32 | 64,46 | 1,48e-05 / 1,78e-06 | 100 / 100 | 0,8960 / 0,8795 | 0 | 1,234 / 1,707 / 1,979 | 468,1 |
| model_fp16.onnx | fp16 | 32,35 | 0,0228 / 0,00213 | 95 / 86 | 0,8960 / 0,8795 | 0,000464 | 1,420 / 2,024 / 2,362 | 424,0 |
| model_quantized.onnx | q8 | 16,39 | 7,2109 / 1,3205 | 0 / 0 | 0,8905 / 0,8686 | 0,51362 | 1,193 / 1,684 / 1,806 | 393,6 |
| model_int8.onnx | int8 | 16,39 | 7,2109 / 1,3205 | 0 / 0 | 0,8905 / 0,8686 | 0,51362 | 1,156 / 1,635 / 1,785 | 392,4 |
| model_bnb4.onnx | bnb4 | 51,47 | 4,8643 / 0,72346 | 2 / 0 | 0,8985 / 0,8813 | 2,15e-06 | 1,289 / 1,856 / 2,252 | 451,0 |

Las variantes fp32 y fp16 conservan el ranking exacto en top-10 para el 100% y 95% de las consultas respectivamente. Las variantes int8 y q8 degradan el ranking exacto pero mantienen un nDCG@10 de 0,8905, cercano a la referencia. La variante bnb4 mantiene buena calidad de ranking (nDCG@10 0,8985) pero solo acierta 2 de 100 en top-10 exacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, menos de 1 GB para cualquier variante.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de memoria; también en CPU y en navegador.
- Opciones de despliegue: Transformers.js 3.8.1 (WASM), ONNX Runtime (CPUExecutionProvider), FastEmbed 0.9.1.
- Latencia y throughput estimados: mediana de 1,156-1,420 s por lote de 30 pasajes en CPU según variante; p95 entre 1,635 y 2,024 s; RSS pico entre 392 y 468 MiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| awinml/ettin-reranker-17m-v1-ONNX | 17M | 512 | en | apache-2.0 | ONNX | Versión ONNX con 5 cuantizaciones verificadas |
| cross-encoder/ettin-reranker-17m-v1 | 17M | 512 | en | apache-2.0 | safetensors (PyTorch) | Modelo base original, requiere PyTorch/Sentence Transformers |
| BAAI/bge-reranker-base | ~278M | 512 | multilingüe | MIT | safetensors, ONNX | Mayor tamaño y cobertura idiomática, mayor coste computacional |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22M | 512 | en | apache-2.0 | safetensors, ONNX | Alternativa clásica de tamaño similar para reranking en inglés |

No se dispone de comparaciones directas de nDCG entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; las consultas o pasajes en otros idiomas degradarán la calidad del ranking.
- Ventana de contexto limitada a 512 tokens; los pasajes más largos se truncan, lo que puede perder información relevante.
- Las variantes int8 y q8 no reproducen el ranking exacto del modelo fp32 (0/100 en top-10 exacto), aunque mantienen un nDCG@10 cercano; para aplicaciones sensibles al orden exacto se recomienda fp32 o fp16.
- La variante bnb4 presenta una deriva por batching prácticamente nula pero solo acierta 2/100 en top-10 exacto.
- Riesgo de alucinación: no aplica directamente al ser un modelo de clasificación, pero puede asignar puntuaciones altas a pasajes superficialmente similares pero factualmente irrelevantes.
- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre datos en inglés, puede infravalorar pasajes con variantes dialectales o terminología no estándar.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El modelo base y esta exportación se publicaron en diciembre de 2026; el ecosistema de herramientas (Transformers.js 3.8.1, FastEmbed 0.9.1) debe fijarse a esas versiones para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awinml/ettin-reranker-17m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-17m-v1
- Revisión fijada del modelo base: https://huggingface.co/cross-encoder/ettin-reranker-17m-v1/tree/9e4aa35321a6dd1a43ca313f500c4b4f7cfb5cc6
- Paper de referencia (Sentence-BERT): https://arxiv.org/abs/1908.10084
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
- FastEmbed: https://github.com/qdrant/fastembed
