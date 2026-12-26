# koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-ONNX

## Resumen

Elanus-1 Harrier 0.6B Embedding Cantonese HK (ONNX) es la exportación a formato ONNX de un modelo de embeddings de texto multilingüe de 0,6B parámetros, afinado por Koelony a partir de `microsoft/harrier-oss-v1-0.6b` (arquitectura Qwen3-0.6B). El modelo está especializado en cantonés de Hong Kong (`yue-HK`), chino tradicional (`zh-HK` / `zh-TW`), alternancia de código cantonés-inglés y recuperación entre idiomas con japonés e inglés.

Resuelve la falta de vectores de recuperación de alta calidad para variedades no estándar del chino, un caso habitual en RAG sobre foros, prensa local o documentación de Hong Kong. La variante ONNX está pensada para despliegue transversal con ONNX Runtime (Python, C++, C#, Rust, Node.js), WebGPU y pipelines de navegador o *edge*, con opset 18 y ejes dinámicos de lote y secuencia.

El modelo base genera embeddings de 1024 dimensiones con *pooling* del último token y normalización L2, y exige un prefijo asimétrico en las consultas. Se publica con licencia MIT, lo que permite uso comercial sin restricciones de atribución adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (base `microsoft/harrier-oss-v1-0.6b`), exportación ONNX opset 18 |
| Parametros totales | ~0,6B (modelo base en BF16: 1.136,9 MiB / 1,19 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 posiciones nativas; truncamiento por defecto de 4.096 tokens según `sentence_bert_config.json` |
| Tipos de cuantizacion | FP16 (recomendado), FP32, Q4 (MatMul blk32); INT8 dinámico excluido por degradación de coseno |
| Idiomas soportados | yue (cantonés), zh, en, ja, multilingüe |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_fp16.onnx`, `model.onnx` + `model.onnx.data`, `model_q4.onnx`), `tokenizer.json`, `sentence_bert_config.json`, `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/harrier-oss-v1-0.6b`, un modelo de embeddings basado en Qwen3-0.6B (transformer denso, *decoder-only*) del que hereda la arquitectura y el `rope_theta = 1000000` explícito en los grafos ONNX. La salida de interés es `last_hidden_state` con forma `[batch, seq_len, 1024]`; el embedding final se obtiene tomando el último vector no padding (`attention_mask.sum(axis=1) - 1`), convirtiéndolo a float32 y aplicando normalización L2.

El afinado se orienta a cantonés de Hong Kong, chino tradicional y recuperación entre idiomas, con evaluación mediante HK-Bench v2 (métricas R@1 y NDCG@10 en el conjunto "HK Chat"). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon RLHF o DPO durante el ajuste. La exportación ONNX se realizó directamente desde los pesos BF16 originales (`model.safetensors`, 1.136,9 MiB, SHA-256 `b4629a0e1d9cc0a02d4c928691716a7e0e4071135a712b0994785e0973775051`).

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para tareas de *feature extraction* y recuperación.
- Recuperación en cantonés de Hong Kong (`yue-HK`), chino tradicional (`zh-HK` / `zh-TW`) y contextos con alternancia de código cantonés-inglés.
- Recuperación entre idiomas con japonés e inglés.
- Consultas asimétricas: prefijo específico en la consulta (`Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: `) y texto normal sin prefijo en los documentos.
- Pooling de último token con normalización L2 como estrategia de explotación de embeddings.
- Despliegue con ONNX Runtime (Python, C++, C#, Rust, Node.js), WebGPU y navegador/*edge*.
- Compatibilidad con `transformers.js` vía pipeline `feature-extraction`.
- Capacidad de truncamiento configurable; tensiones de contexto más largas deben habilitarse explícitamente por encima de los 4.096 tokens por defecto.
- No consta *tool calling*, razonamiento agente multipliego, visión ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- **RAG sobre prensa y foros de Hong Kong**: indexar artículos y discusiones en cantonés escrito y chino tradicional y recuperar pasajes relevantes para consultas coloquiales, usando el prefijo asimétrico de consulta y documentos sin prefijo.
- **Buscador web o de intranet bilingüe cantonés-inglés**: consultas con alternancia de código (por ejemplo "邊間茶餐廳執笠") frente a documentos mezclados y devolución de pasajes, gracias al entrenamiento específico en ese registro.
- **Atención al cliente en canal de chat**: agrupar y recuperar respuestas previas y plantillas de soporte en cantonés y chino tradicional, con búsqueda semántica sobre histórico de conversaciones truncado a 4.096 tokens.
- **Búsqueda semántica en navegador sin servidor**: ejecutar inferencia con WebGPU y `transformers.js` sobre muestras de documentos o caché local, apta para herramientas internas y clientes web ligeros.
- **Deduplicación y agrupamiento de contenido**: vectorizar y comparar noticias, comunicados o tickets en cantonés y chino tradicional para detectar duplicados semánticos y agrupar temas; el modelo ofrece similitud coseno estable en FP16 (coseno mínimo 0,999606 respecto a BF16).
- **Recuperación jurídica o administrativa de Hong Kong**: consultas entre idiomas (p. ej. inglés frente a documentos en chino tradicional) sobre bases de documentos oficiales, aprovechando la capacidad de recuperación entre idiomas con inglés y japonés.
- **Pipelines de anonimización y clasificación previa**: pre-vectorizar lotes de documentos en el borde (edge) con el binario Q4 o FP16 para alimentar clasificadores y filtros posteriores sin depender de un backend PyTorch.

## Benchmarks y rendimiento

Métricas de paridad de la exportación ONNX frente a la base PyTorch BF16 en el conjunto "HK Chat" (HK-Bench v2):

| Variante | Precisión | Tamaño (MiB) | Cos media vs BF16 | Cos mínima vs BF16 | HK Chat R@1 | HK Chat NDCG@10 |
|---|---|---:|---:|---:|---:|---:|
| Base PyTorch | BF16 | 1.136,9 | 1,000000 | 1,000000 | 94,44 % | 96,65 |
| `onnx/model_fp16.onnx` | FP16 | 1.137,2 | 0,999834 | 0,999606 | 94,44 % | 96,65 |
| `onnx/model.onnx` + `.data` | FP32 | 2.274,1 | 0,999835 | 0,999629 | 94,44 % | 96,65 |
| `onnx/model_q4.onnx` | Q4 (MatMul blk32) | 863,2 | 0,976447 | 0,956509 | 94,44 % | 96,65 |
| INT8 dinámico (descartado) | INT8 | no disponible | 0,9199 | 0,8341 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, CoIR, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada (inferencia)**: alrededor de 1,2 GB en FP16/FP32 con entradas cortas; cerca de 0,9 GB con Q4. El presupuesto real crece con la longitud de secuencia (hasta 4.096 tokens por defecto, 32.768 nativos).
- **GPU recomendadas**: modelos de 6-8 GB de VRAM (RTX 3060 y superiores) para FP16 con secuencias largas; en CPU funciona con estados de ejecución (`CPUExecutionProvider`) para lotes pequeños.
- **Consumer GPU**: sí, cabe en tarjetas con 4-6 GB de VRAM en FP16 o Q4, incluso con ventanas de 4.096 tokens.
- **Opciones de despliegue**: ONNX Runtime (Python/C++/C#/Rust/Node.js), WebGPU en navegador y `transformers.js`; la versión GGUF del autor permite además `llama.cpp`, Ollama y LM Studio, y la versión MLX aplica a Apple Silicon.
- **Latencia y throughput**: no se han publicado cifras concretas en la información disponible; depende del proveedor (CPU frente a CUDA/WebGPU) y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato principal |
|---|---:|---:|---|---|---|
| Elanus-1 Harrier 0.6B Embedding Cantonese HK (ONNX) | ~0,6B | 32.768 nativos / 4.096 por defecto | yue, zh, en, ja, multilingüe | MIT | ONNX |
| `microsoft/harrier-oss-v1-0.6b` (modelo base) | ~0,6B | no disponible | multilingüe | no disponible | safetensors |
| Elanus-1 Harrier 0.6B Embedding Cantonese HK (BF16) | ~0,6B | 32.768 nativos / 4.096 por defecto | yue, zh, en, ja, multilingüe | MIT | safetensors |
| Elanus-1 Harrier 0.6B Embedding Cantonese HK (GGUF) | ~0,6B | 32.768 nativos / 4.096 por defecto | yue, zh, en, ja, multilingüe | MIT | GGUF |

En rendimiento de recuperación en HK Chat las variantes ONNX FP16, FP32 y Q4 replican exactamente el resultado de la base BF16 (R@1 94,44 %, NDCG@10 96,65), con una caída de coseno mínima en FP16 y una distorsión moderada en Q4. No se dispone de comparaciones directas con otros modelos de embeddings chinos de tamaño comparable en la información disponible.

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto, no sigue instrucciones libremente ni dispone de *tool calling*.
- Requiere el prefijo exacto en las consultas; si se omite o los documentos se prefijan por error, la calidad de recuperación puede degradarse.
- Truncamiento por defecto a 4.096 tokens pese a la ventana nativa de 32.768: si no se cambia la configuración, los documentos largos se recortan silenciosamente.
- La cuantización INT8 dinámica está excluida del repositorio por pérdida severa de fidelidad (coseno medio 0,9199, mínimo 0,8341); usar FP16 o Q4, o Q8_0 de la versión GGUF.
- La cuantización Q4 introduce deriva de coseno (mínimo 0,956509) que puede afectar ordenaciones finas en recuperación; preferir FP16 cuando lo permita el entorno.
- No hay información disponible sobre sesgos demográficos o dialectales del entrenamiento; cabe esperar un rendimiento inferior en otras variedades del chino distintas de las objetivo (`yue-HK`, `zh-HK`, `zh-TW`).
- Licencia MIT: uso comercial permitido; el README no indica restricciones adicionales de atribución.
- No se publican métricas de latencia, throughput ni resultados MTEB/CoIR, por lo que la evaluación debe hacerse en el conjunto propio del usuario antes de producción.

## Enlaces

- Repositorio ONNX en Hugging Face: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-ONNX
- Modelo base BF16 y resultados completos HK-Bench v2: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK
- Versión GGUF: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-GGUF
- Versión MLX 8-bit: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-8bit
- Versión MLX 6-bit: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-6bit
- Scripts y ejemplos de inicio rápido: https://github.com/koelony/koel-embed-elanus
