# ai-babai/giga-embeddings-0826-3b-onnx

## Resumen

Giga Embeddings 3B 0826 ONNX es una conversión al formato ONNX Runtime del modelo de embeddings `ai-sage/Giga-Embeddings-instruct-3B-0826`, publicada por el usuario ai-babai. Se trata de un encoder bidireccional de 3B parámetros que genera vectores densos de 2048 dimensiones para búsqueda semántica y recuperación de información (retrieval) en ruso e inglés. El modelo base fue desarrollado por ai-sage y se describe en el paper Giga-Embeddings (Kolodin et al., 2026).

Esta variante ONNX está pensada para inferencia en CPU mediante FastEmbed y ONNX Runtime, con dos perfiles de precisión: FP32 (12,60 GB de pesos) y Q8 (4,30 GB, cuantización simétrica de 8 bits en grupos de 32 para proyecciones de atención y MLP). El modelo acepta secuencias de hasta 8192 tokens y aplica pooling de media seguido de normalización L2 sobre la salida del encoder.

Su relevancia radica en que permite desplegar un encoder de 3B en infraestructura sin GPU, manteniendo una calidad de recuperación prácticamente idéntica a la del modelo original BF16 (según las mediciones del autor), lo que facilita su integración en pipelines de búsqueda semántica y RAG en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (encoder), exportado a ONNX (`qwen3_bidirec`) |
| Parámetros totales | 3B (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens |
| Tipos de cuantización | FP32 y Q8 (int8 simétrico en grupos de 32, operador `com.microsoft::MatMulNBits`) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.data` en FP32; `model_q8.onnx` + `model_q8.data` en Q8) |
| Dimensión de embedding | 2048 |
| Pooling | Media sobre tokens válidos + normalización L2 |
| Librería de inferencia | onnxruntime, FastEmbed |
| Tamaño del repositorio | 16,9 GB |
| Modelo base | ai-sage/Giga-Embeddings-instruct-3B-0826 |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer bidireccional de 3B parámetros, derivado de la familia Qwen3 (según el tag `qwen3_bidirec`). La exportación a ONNX mantiene un grafo bidireccional que acepta `input_ids` y `attention_mask` de tipo int64 con dimensiones de batch y secuencia dinámicas, y devuelve `last_hidden_state` en FP32 con forma `[batch, tokens, 2048]`. El pooling de media y la normalización L2 deben aplicarse externamente si se usa ONNX Runtime directamente.

El modelo está diseñado para instrucciones de tarea: se aplica un prefijo `Instruct: {task}\nQuery: {question}` únicamente a las consultas, mientras que los documentos se pasan sin modificar. Los detalles exactos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; el paper de referencia es arXiv:2608.23806. La conversión ONNX, la cuantización Q8, la integración con FastEmbed y los benchmarks fueron realizados por Maksim Popkov.

## Capacidades

- Generación de embeddings densos de 2048 dimensiones para textos en ruso e inglés.
- Búsqueda semántica y recuperación de pasajes (retrieval) con instrucciones de tarea específicas.
- Soporte de secuencias largas de hasta 8192 tokens.
- Inferencia en CPU mediante ONNX Runtime y FastEmbed, sin necesidad de GPU.
- Dos perfiles de precisión intercambiables (FP32 y Q8) con la misma interfaz.
- Compatible con la API de modelos personalizados de FastEmbed (`add_custom_model`).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a ruso e inglés.

## Casos de uso

- Búsqueda semántica en corpus rusos: el modelo permite indexar documentos en ruso y recuperar pasajes relevantes mediante similitud coseno, con calidad medida de nDCG@10 de 0,9968 en RuBQ.
- RAG (generación aumentada por recuperación) sobre documentación técnica: se pueden generar embeddings de fragmentos de documentación y consultas de usuario para alimentar un LLM con contexto relevante, usando el perfil Q8 para reducir el consumo de memoria.
- Motor de búsqueda interna en empresas: despliegue en servidores CPU sin GPU, con latencia p50 de 408 ms por consulta en FP32 sobre un Intel Xeon Gold 6342 con ocho hilos.
- Filtrado y deduplicación de documentos: comparación de embeddings para detectar duplicados o near-duplicates en grandes colecciones bilingües ru/en.
- Clasificación semántica y clustering de textos: agrupación de tickets de soporte o artículos por similitud temática usando los vectores de 2048 dimensiones.
- Recuperación científica en inglés: evaluación en SciFact con nDCG@10 de 0,8932 en FP32, adecuada para búsqueda de evidencia científica.
- Sistemas de recomendación de contenido: similitud entre artículos o publicaciones para sugerir contenido relacionado en plataformas bilingües.

## Benchmarks y rendimiento

Datos medidos por el autor sobre subconjuntos de test congelados, 64 consultas y 512 documentos por dataset, truncación a 512 tokens. nDCG@10 mide la calidad de recuperación frente a las etiquetas de relevancia. La latencia es extremo a extremo para una consulta de 41 tokens en un Intel Xeon Gold 6342, ocho hilos de CPU, cuatro calentamientos y 20 mediciones.

| Perfil | RuBQ nDCG@10 | SciFact nDCG@10 | CPU p50 / p95 (ms) |
|---|---:|---:|---:|
| BF16 (original) | 0,9968 | 0,8927 | — |
| FP32 | 0,9968 | 0,8932 | 408 / 483 |
| Q8 | 0,9968 | 0,8924 | 4934 / 5959 |

La calidad de recuperación se mantiene prácticamente idéntica entre perfiles, pero la latencia en Q8 es aproximadamente 12 veces mayor que en FP32 en las mediciones del autor, lo que supone un compromiso importante entre tamaño de descarga y velocidad de inferencia en CPU.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el perfil FP32 requiere aproximadamente 12,6 GB de pesos más memoria de activaciones, y el perfil Q8 unos 4,3 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, el perfil Q8 podría caber en GPUs consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070), y el FP32 en GPUs con 16 GB o más (RTX 4080, RTX 4090, A100).
- Cabe en GPU consumer: sí, especialmente el perfil Q8.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), FastEmbed 0.9.1 o superior, onnxruntime 1.23 o superior.
- Latencia y throughput: p50 de 408 ms y p95 de 483 ms por consulta de 41 tokens en FP32 sobre CPU Xeon Gold 6342 con ocho hilos; en Q8, p50 de 4934 ms y p95 de 5959 ms en el mismo hardware.
- Memoria RAM: el perfil FP32 necesita al menos 12,6 GB para cargar los pesos; el Q8, al menos 4,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Giga Embeddings 3B 0826 ONNX (este) | 3B | 8192 | ru, en | MIT | ONNX (FP32, Q8) | Enfocado a CPU, 2048 dims |
| Giga Embeddings instruct 3B 0826 (original) | 3B | 8192 | ru, en | MIT | safetensors (BF16) | Modelo base, requiere Transformers |
| Giga Embeddings 480M ONNX | 480M | no disponible | ru, en | MIT | ONNX | Variante más ligera del mismo autor |
| Giga Embeddings 3B GGUF | 3B | 8192 | ru, en | MIT | GGUF | Variante para llama.cpp del mismo autor |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Es un modelo de embeddings, no generativo: no puede responder preguntas ni generar texto.
- La cuantización Q8 degrada la latencia en CPU de forma notable (aproximadamente 12 veces más lenta que FP32 según las mediciones del autor), aunque mantiene la calidad de recuperación.
- El prefijo de instrucción debe aplicarse solo a las consultas, no a los documentos; un uso incorrecto puede degradar la calidad.
- Es necesario usar el mismo perfil (FP32 o Q8) al construir el índice y al consultarlo, ya que mezclar perfiles puede introducir inconsistencias.
- Riesgo de sesgos y alucinaciones inherente al modelo base, no evaluado en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar `THIRD_PARTY_NOTICES.md` para obligaciones de atribución de componentes de terceros.
- El repositorio tiene 16,9 GB, por lo que la descarga del perfil FP32 requiere un ancho de banda considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-onnx
- Modelo base original: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826
- Variante ONNX 480M: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx
- Variante GGUF: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-gguf
- Paper Giga-Embeddings: https://arxiv.org/abs/2608.23806
- Dataset RuBQ: https://huggingface.co/datasets/ai-forever/rubq-retrieval
- Dataset SciFact: https://huggingface.co/datasets/mteb/scifact
