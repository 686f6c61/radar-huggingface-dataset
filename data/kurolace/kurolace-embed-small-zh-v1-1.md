# kurolace/kurolace-embed-small-zh-v1.1

## Resumen

Kurolace Embed Small ZH v1.1 es un modelo de embeddings de frases en chino desarrollado por el usuario kurolace, especializado en recuperacion densa para sistemas de memoria de IA conversacional y RAG en dispositivos. Se construye mediante destilacion con doble profesor (Qwen3-Reranker-4B y bge-reranker-v2-m3) sobre el modelo base BAAI/bge-small-zh-v1.5, un transformer BERT de 4 capas y 24 millones de parametros con embeddings de 512 dimensiones.

Su propuesta de valor es la eficiencia extrema: la version INT8 en ONNX ocupa 22,9 MB y alcanza una latencia p50 de 1,85 ms por frase en CPU de 4 hilos, lo que lo hace apto para despliegue movil y embebido sin GPU. A pesar de su tamano, el autor reporta que supera al modelo Qwen3-Embedding-0.6B (1,14 GB) en tareas de recuperacion en parrafos largos con multiples hechos y en narrativa psicologica, segun su propio conjunto de benchmarks de 20.000 muestras.

El modelo esta pensado para el nicho de "companion AI" y memoria de agentes: recuperacion de recuerdos entre conversaciones, deteccion de cambio de tema y filtrado de ruido conversacional (emoticonos, munecas de relleno como "jajaja"). Su licencia Apache-2.0 y su entrenamiento con datos academicos publicos chinos lo hacen reutilizable comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: BAAI/bge-small-zh-v1.5), encoder de 4 capas |
| Parametros totales | 23.953.920 (23,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP32 (PyTorch), FP16 (ONNX), INT8 (ONNX quantized) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch FP32), ONNX (FP16 e INT8) |
| Dimension del embedding | 512 |
| Tamano de pesos | 91,4 MB (FP32), 45,3 MB (ONNX FP16), 22,9 MB (ONNX INT8) |
| Libreria | sentence-transformers, transformers, ONNX Runtime |
| Pipeline | feature-extraction / sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 4 capas y 512 dimensiones de embedding, heredado de BAAI/bge-small-zh-v1.5 (MIT). Sobre esa base se aplico destilacion de conocimiento con dos profesores: Qwen3-Reranker-4B y bge-reranker-v2-m3 (ambos Apache-2.0). El autor describe el proceso como "destilacion de listas de 4 buckets" sobre datos de ranking, lo que sugiere un entrenamiento de tipo contrastivo/listwise para alinear los embeddings del estudiante con las preferencias de los rerankers profesores.

El corpus de entrenamiento son exclusivamente datasets academicos publicos en chino: NaturalConv, SoulChat, PsyQA, LCQMC y LCCC. Ademas, se incorporo un 12% de datos de "desensibilizacion adversarial" de emoticonos y munecas de relleno (por ejemplo, caritas y expresiones como "jajaja" o "me muero de risa"), orientado a que el modelo no se confunda con ruido expresivo en conversaciones reales. No se menciona uso de RLHF ni DPO; el enfasis esta en la destilacion supervisada por rerankers.

## Capacidades

- Generacion de embeddings de frases y parrafos en chino para similitud semantica y recuperacion densa.
- Recuperacion de memoria a largo plazo en asistentes conversacionales (recuerdo entre sesiones).
- Recuperacion de multiples hechos dentro de parrafos largos y compuestos (caso D7 del benchmark).
- Deteccion de cambio de tema y "gating" para evitar activaciones erroneas de memoria (caso D5).
- Robustez ante ruido conversacional: emoticonos, risas y munecas de relleno tratados como datos de entrenamiento.
- Soporte de inferencia en CPU y en dispositivo (ONNX INT8), sin necesidad de GPU.
- Compatible con sentence-transformers, transformers, ONNX Runtime y text-embeddings-inference.
- No soporta tool calling, agentes multi-paso, vision ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Memoria de asistentes conversacionales: almacenar y recuperar recuerdos del usuario entre sesiones usando similitud coseno sobre embeddings de 512 dimensiones; el modelo esta entrenado especificamente para parrafos de memoria compuestos (benchmark D7).
- RAG en dispositivos moviles: indexar documentos o notas locales en un telefono y recuperar fragmentos relevantes sin conexion, gracias al modelo INT8 de 22,9 MB y 1,85 ms por frase en CPU.
- Atencion psicologica y acompañamiento emocional: recuperar respuestas y narrativas previas del usuario en contextos de salud mental, donde el autor reporta 63,20% en PsyQA frente al 58,20% de Qwen3-Embedding-0.6B.
- Filtrado de activacion de memoria (gating): decidir si un mensaje nuevo debe disparar la recuperacion de un recuerdo o si es charla trivial, usando el umbral TPR@FPR5% del benchmark D5.
- Busqueda semantica en bases de conocimiento chinas: indexar FAQ, documentacion o tickets y recuperar por similitud semantica en pipelines de busqueda interna.
- Deduplicacion y clustering de conversaciones: agrupar mensajes o dialogos similares (LCCC, NaturalConv) para analisis de calidad o moderacion.
- Pre-filtrado barato antes de un reranker: usar el modelo como recuperador de primera etapa de bajo coste y delegar la precision final a un reranker como kurolace-reranker-tiny-zh-v1 o bge-reranker-v2-m3.

## Benchmarks y rendimiento

Datos reportados por el autor en su repositorio de benchmarks (20.000+ muestras, CPU de 4 hilos con ONNX). No se han verificado de forma independiente.

| Modelo | PsyQA 1500 | LCCC 1074 | NaturalConv 514 | D6 128x368 | D7 1500 | D5 TPR@FPR5% | Latencia p50 |
|---|---|---|---|---|---|---|---|
| bge-small-zh-v1.5 (22,9 M) | 54,60% | 18,44% | 20,82% | 59,38% | 56,11% | 8,17% | 3,38 ms |
| Qwen3-Embedding-0.6B (~1,14 G) | 58,20% | 17,97% | 21,79% | 78,91% | 56,94% | 12,67% | 66,2 ms (INT8, 585 M) |
| kurolace-embed-small-zh-v1 (22,9 M) | 52,47% | 20,76% | 26,46% | 53,91% | 49,72% | 27,00% | 1,99 ms |
| kurolace-embed-small-zh-v1.1 (22,9 M) | 63,20% | 22,91% | 27,63% | 60,16% | 66,39% | 20,17% | 1,85 ms |

Paridad de cuantizacion reportada: el ONNX FP16 presenta coseno 1,000000 frente a PyTorch; el ONNX INT8 presenta coseno minimo 0,98899.

## Requisitos de hardware

- VRAM en GPU: practicamente despreciable; el modelo FP32 ocupa 91,4 MB y el ONNX INT8 22,9 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU (RTX 4090, A100, H100) lo ejecuta con latencia inferior al milisegundo, pero no es necesario.
- CPU: el escenario objetivo es CPU de 4 hilos, con 1,85 ms por frase en INT8. Cabe en moviles y dispositivos embebidos.
- Despliegue: sentence-transformers, transformers, ONNX Runtime (FP16 e INT8), text-embeddings-inference. No se menciona soporte explicito de vLLM, llama.cpp ni Ollama (son motores orientados a generacion, no a embeddings).
- Throughput estimado: no disponible de forma agregada; a partir de la latencia p50 de 1,85 ms por frase en 4 hilos, el orden de magnitud es de cientos de frases por segundo en CPU, aunque el autor no publica una cifra de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| kurolace-embed-small-zh-v1.1 | 23,9 M | 512 | no disponible | Apache-2.0 | Hugging Face (42 descargas) | Optimizado para memoria conversacional y ONNX INT8 |
| BAAI/bge-small-zh-v1.5 | 23,9 M | 512 | no disponible | MIT | Hugging Face (muy extendido) | Modelo base; menor rendimiento en los benchmarks del autor |
| Qwen3-Embedding-0.6B | ~600 M | no disponible | no disponible | Apache-2.0 | Hugging Face | Mayor precision en D6 (78,91%) pero 50 veces mas grande y 35 veces mas lento en INT8 |
| kurolace-embed-small-zh-v1 | 23,9 M | 512 | no disponible | Apache-2.0 | Hugging Face | Hermano orientado a gating (D5 27,00%); peor en recuperacion |

## Limitaciones y advertencias

- Solo soporta chino; no esta entrenado ni evaluado en otros idiomas.
- Es un modelo de embeddings, no generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Los benchmarks son autoinformados por el autor en su repositorio; no hay evaluacion independiente ni resultados en MTEB u otros leaderboards publicos. La comparacion con Qwen3-Embedding-0.6B procede del mismo autor.
- La longitud maxima de contexto no se especifica en la informacion disponible; conviene verificar la configuracion del tokenizer antes de usarlo con parrafos muy largos.
- El modelo esta afinado para un nicho (memoria de companion AI); su rendimiento en dominios generales (D6, 60,16%) queda por debajo de Qwen3-Embedding-0.6B (78,91%), por lo que no es la mejor opcion para recuperacion generalista.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la recuperacion puede devolver fragmentos irrelevantes si el umbral de similitud no se calibra; el autor recomienda usar el modelo v1 para gating estricto.
- Modelo con muy poca traccion (42 descargas, 0 likes) y creado recientemente; no hay historial de mantenimiento ni comunidad que valide su robustez en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es MIT y los profesores de destilacion son Apache-2.0; conviene conservar la atribucion indicada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1.1
- Repositorio de benchmarks y guia de despliegue en dispositivo: https://github.com/bxybfy-hash/kurolace-memory-models
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Profesor de destilacion 1: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Profesor de destilacion 2: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Version hermana orientada a gating: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1
- Version de mayor precision: https://huggingface.co/kurolace/kurolace-embed-base-zh-v1
- Reranker complementario: https://huggingface.co/kurolace/kurolace-reranker-tiny-zh-v1
