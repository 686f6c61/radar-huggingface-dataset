# ai-babai/giga-embeddings-0826-3b-onnx

## Resumen

Giga Embeddings 3B 0826 ONNX es una conversión al formato ONNX Runtime del modelo de embeddings `ai-sage/Giga-Embeddings-instruct-3B-0826`, publicada por el usuario `ai-babai`. Se trata de un encoder bidireccional derivado de la familia Qwen3 que genera vectores de 2048 dimensiones para búsqueda semántica y recuperación de información (retrieval) en ruso e inglés. El modelo original lo desarrolla ai-sage (SberDevices), y esta versión se centra en hacerlo desplegable en CPU mediante FastEmbed y ONNX Runtime.

La aportación principal de esta ficha no es un nuevo modelo de lenguaje, sino una distribución optimizada para producción: ofrece dos perfiles (FP32 de 12,60 GB y Q8 de 4,30 GB) con pesos cuantizados a 8 bits en grupos de 32, manteniendo la tabla de vocabulario, activaciones y salida en FP32. El contexto de entrada llega hasta 8192 tokens con dimensiones dinámicas de lote y secuencia.

Es relevante porque permite ejecutar un encoder de 3B parámetros para búsqueda semántica multilingüe (ruso/inglés) en infraestructura sin GPU, con una pérdida de calidad prácticamente nula en las métricas de retrieval publicadas. La licencia MIT del modelo base se mantiene en esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Qwen3, `qwen3_bidirec`) |
| Parámetros totales | 3B (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens |
| Tipos de cuantización | FP32 y Q8 (int8 simétrico en grupos de 32, operador `MatMulNBits`) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx` + `.data`); también existe versión GGUF del mismo autor |
| Dimensión de embedding | 2048 |
| Pooling | media sobre tokens válidos + normalización L2 |
| Librería de inferencia | onnxruntime (integración FastEmbed) |
| Tamaño del repo | 16,9 GB (incluye ambos perfiles) |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional basado en la arquitectura Qwen3, adaptado para producir embeddings de frase mediante pooling de media y normalización L2. La conversión a ONNX preserva el grafo original con dimensiones dinámicas de lote y secuencia, y expone como salida `last_hidden_state` con forma `[batch, tokens, 2048]` en FP32. El perfil Q8 cuantiza únicamente las proyecciones de atención y MLP con pesos simétricos de 8 bits en grupos de 32, dejando vocabulario, activaciones y salida en FP32 para minimizar la degradación.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El modelo está diseñado para uso con instrucciones: se aplica una instrucción de tarea solo a las consultas (`Instruct: ...\nQuery: ...`), mientras que los documentos se pasan sin instrucción. Los detalles de entrenamiento del modelo original pueden consultarse en el paper asociado (arXiv:2608.23806).

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de pasajes.
- Soporte de instrucciones de tarea para adaptar la representación de la consulta al dominio de retrieval.
- Multilingüe limitado a ruso e inglés.
- Similitud semántica entre frases (`sentence-similarity`).
- Entrada de hasta 8192 tokens, adecuada para documentos largos.
- Inferencia en CPU mediante ONNX Runtime y FastEmbed.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en corpus rusos: indexar documentos con `passage_embed` y consultar con `query_embed` aplicando la instrucción de tarea, aprovechando la alta nDCG@10 medida en RuBQ (0,9968).
- Recuperación aumentada (RAG) en aplicaciones en ruso e inglés: generar embeddings de fragmentos de documentación o bases de conocimiento para alimentar un LLM generativo, con contexto de hasta 8192 tokens por fragmento.
- Motor de búsqueda interno en empresas: desplegar el perfil Q8 (4,30 GB) en servidores sin GPU para indexar y consultar documentación corporativa en ruso.
- Deduplicación y clustering de documentos: calcular similitud coseno entre embeddings normalizados para agrupar textos semánticamente próximos.
- Filtrado y reordenación (reranking ligero): usar las puntuaciones de similitud como señal de recuperación previa a un reranker más costoso.
- Búsqueda científica en inglés: el rendimiento medido en SciFact (nDCG@10 de 0,8924 en Q8) lo hace apto para recuperación de literatura científica.
- Sistemas de atención al cliente con FAQ: emparejar preguntas de usuarios con respuestas predefinidas mediante similitud de embeddings en ruso.

## Benchmarks y rendimiento

Datos publicados en la model card sobre subconjuntos de test congelados (64 consultas y 512 documentos por dataset, truncado a 512 tokens):

| Perfil | RuBQ nDCG@10 | SciFact nDCG@10 | Latencia CPU p50 / p95 (ms) |
|---|---:|---:|---:|
| BF16 (original) | 0,9968 | 0,8927 | — |
| FP32 | 0,9968 | 0,8932 | 408 / 483 |
| Q8 | 0,9968 | 0,8924 | 4934 / 5959 |

La latencia corresponde a una consulta de 41 tokens medida de extremo a extremo en un Intel Xeon Gold 6342 con ocho hilos de CPU, cuatro calentamientos y 20 mediciones. La cuantización Q8 reduce el tamaño a un tercio del FP32 sin degradación apreciable de calidad, pero multiplica por más de diez la latencia en CPU.

## Requisitos de hardware

- VRAM/RAM para inferencia: FP32 requiere aproximadamente 12,60 GB de pesos; Q8, unos 4,30 GB. Ambos perfiles están pensados para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican en la información disponible; el modelo está orientado a `CPUExecutionProvider`.
- GPU de consumo: no se documenta soporte ni rendimiento en GPU consumer; el foco es CPU.
- Opciones de despliegue: FastEmbed 0.9.1 con onnxruntime >= 1.23, o ONNX Runtime directamente aplicando la máscara de atención, pooling de media y normalización L2 manualmente.
- Latencia estimada en CPU: 408 ms p50 para FP32 y 4934 ms p50 para Q8 en el hardware de referencia (Xeon Gold 6342, 8 hilos). El perfil FP32 es más rápido en CPU pese a ocupar más memoria; Q8 prioriza reducir la descarga y el uso de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Giga Embeddings 3B 0826 ONNX (esta ficha) | 3B | 8192 | ru, en | MIT | ONNX (FP32, Q8) |
| Giga Embeddings 3B 0826 (original, ai-sage) | 3B | 8192 | ru, en | MIT | safetensors (BF16) |
| Giga Embeddings 480M ONNX (ai-babai) | 480M | no disponible | ru, en | MIT | ONNX |
| Giga Embeddings 3B 0826 GGUF (ai-babai) | 3B | 8192 | ru, en | MIT | GGUF |

No se dispone de datos comparativos de rendimiento frente a otros modelos de embeddings de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso e inglés; el rendimiento en otros idiomas no está documentado.
- No es un modelo generativo: no puede responder preguntas ni generar texto, únicamente producir embeddings.
- La instrucción de tarea debe aplicarse solo a las consultas, no a los documentos; hacerlo al revés degrada la calidad.
- Es necesario usar el mismo perfil (FP32 o Q8) al construir el índice y al consultarlo, para evitar inconsistencias en el espacio vectorial.
- El perfil Q8 es más lento en CPU (4934 ms p50 frente a 408 ms del FP32) por el uso del operador `MatMulNBits`; conviene evaluar el compromiso memoria/latencia.
- Los benchmarks publicados se basan en subconjuntos congelados de 64 consultas y 512 documentos, por lo que pueden no reflejar el rendimiento en corpus a gran escala.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base original de ai-sage.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica al no ser generativo); los sesgos del corpus de entrenamiento pueden reflejarse en los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-onnx
- Modelo base original: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826
- Versión ONNX 480M: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx
- Versión GGUF: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-gguf
- Paper: https://arxiv.org/abs/2608.23806
- Dataset RuBQ: https://huggingface.co/datasets/ai-forever/rubq-retrieval
- Dataset SciFact: https://huggingface.co/datasets/mteb/scifact
