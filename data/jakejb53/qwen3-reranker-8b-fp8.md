# jakejb53/Qwen3-Reranker-8B-FP8

## Resumen

Qwen3-Reranker-8B-FP8 es una cuantización en FP8 E4M3 del modelo de reranking Qwen3-Reranker-8B, publicada por el usuario jakejb53 en Hugging Face. El modelo original pertenece a la familia Qwen3 Embedding de Alibaba, diseñada específicamente para tareas de recuperación de información: dado un par consulta-documento, el modelo asigna una puntuación de relevancia que permite reordenar los resultados de un sistema de búsqueda o RAG.

La versión FP8 reduce el peso de los pesos de 7.567 millones de parámetros a aproximadamente 8,2 GB en disco, lo que facilita el despliegue en GPUs con soporte nativo de FP8 (como las series Hopper y Ada Lovelace). El modelo conserva la ventana de contexto de 32K tokens, el soporte para más de 100 idiomas y la capacidad de recibir instrucciones personalizadas del modelo base.

Es relevante porque los rerankers de 8B parámetros se han convertido en el cuello de botella de calidad en pipelines RAG de producción: mejoran significativamente la precisión del top-k recuperado frente a rerankers más pequeños, y esta cuantización permite servirlos con menor huella de memoria sin renunciar a la arquitectura completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (36 capas) |
| Parametros totales | 7.567.311.872 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | FP8 E4M3 (generada con llmcompressor); el modelo base admite cuantizaciones adicionales no documentadas aquí |
| Idiomas soportados | 100+ idiomas, incluidos lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 36 capas derivado de los modelos fundacionales Qwen3, adaptado para tareas de reranking de texto mediante la formulación de puntuación de pares consulta-documento. El reranker produce puntuaciones de logit que, por defecto, son diferencias de logits sin normalizar; pueden convertirse a probabilidades 0-1 aplicando una función sigmoide.

La cuantización FP8 E4M3 se realizó sobre el modelo base Qwen/Qwen3-Reranker-8B utilizando la herramienta llmcompressor, con el formato compressed-tensors para su integración en vLLM y transformers. El modelo base hereda las capacidades multilingües, de comprensión de texto largo y de razonamiento de Qwen3, y soporta instrucciones personalizadas por tarea (instruction-aware), lo que según la documentación del modelo base aporta mejoras del 1% al 5% en la mayoría de tareas downstream. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Reranking de texto: puntuación de relevancia de pares consulta-documento para reordenar resultados de búsqueda.
- Recuperación multilingüe y cross-lingual: soporte de más de 100 idiomas.
- Recuperación de código: capacidades de code retrieval heredadas de Qwen3.
- Instrucciones personalizadas: el modelo acepta instrucciones definidas por el usuario para adaptar el comportamiento a tareas, idiomas o escenarios concretos (instruction-aware).
- Comprensión de texto largo: ventana de contexto de 32K tokens.
- Integración con Sentence Transformers mediante la clase CrossEncoder.
- Compatibilidad con vLLM y con el formato compressed-tensors para despliegue en producción.
- Puntuaciones normalizables: salida de logits convertibles a probabilidad 0-1 con sigmoide.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un modelo de embeddings (por ejemplo, Qwen3-Embedding-8B), el reranker reordena los candidatos y mejora la precisión del contexto enviado al LLM generador. Su contexto de 32K permite puntuar fragmentos largos sin truncar.
- Búsqueda empresarial multilingüe: en un buscador corporativo con documentos en varios idiomas, el modelo puntúa pares consulta-documento de forma cross-lingual, permitiendo que una consulta en castellano recupere documentos en inglés o alemán.
- Recuperación de código en asistentes de desarrollo: el modelo puede reordenar fragmentos de código recuperados de un repositorio para responder preguntas técnicas, aprovechando sus capacidades de code retrieval.
- Clasificación y filtrado de documentos: usando las puntuaciones de relevancia como señal, se pueden filtrar documentos irrelevantes antes de alimentar un pipeline de análisis o generación.
- Bitext mining y alineación de corpus: el reranker puede puntuar pares de frases para tareas de alineación y minería de textos paralelos, un caso de uso documentado en la serie Qwen3 Embedding.
- Atención al cliente con base de conocimiento: en un chatbot que consulta una base documental, el reranker selecciona los pasajes más relevantes para cada consulta del usuario, reduciendo respuestas alucinadas por contexto irrelevante.
- Evaluación de calidad de recuperación en CI: integrar el reranker en pipelines de evaluación offline para medir y comparar la calidad de índices de búsqueda antes de desplegar cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para esta cuantización FP8 en la información disponible. La model card del modelo base indica que el modelo de embeddings de 8B de la serie Qwen3 Embedding alcanzó el puesto número 1 en el leaderboard MTEB multilingual (puntuación 70,58, a fecha de 5 de junio de 2025), pero no se proporcionan cifras concretas de benchmarks para el reranker de 8B ni para esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en FP8 (el repositorio ocupa 8,2 GB), más overhead de activaciones y KV cache; con contexto de 32K completo la memoria adicional puede ser considerable.
- GPU recomendadas: H100, H200, L40S, A100 (con soporte de FP8 vía kernels compatibles), RTX 4090 y RTX 6000 Ada (soporte nativo FP8 en Ada Lovelace).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y tarjetas Ada con 16 GB o más, siempre que se use vLLM u otro runtime con soporte FP8; en GPUs sin soporte FP8 el modelo puede convertirse a BF16 (requeriría ~16 GB).
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors y FP8), transformers con Sentence Transformers (CrossEncoder), y servidores compatibles con la API de transformers. No se documenta soporte GGUF ni llama.cpp para esta versión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-Reranker-8B-FP8 (este) | ~8B (FP8) | 32K | Apache 2.0 | Hugging Face (cuantización comunitaria) |
| Qwen3-Reranker-8B (base) | ~8B | 32K | Apache 2.0 | Hugging Face (oficial Qwen) |
| Qwen3-Reranker-4B | ~4B | 32K | Apache 2.0 | Hugging Face (oficial Qwen) |
| Qwen3-Reranker-0.6B | ~0.6B | 32K | Apache 2.0 | Hugging Face (oficial Qwen) |

La comparativa se limita a la propia familia Qwen3 Reranker, ya que no se dispone de datos de rendimiento de esta cuantización frente a alternativas externas. La versión FP8 ofrece la misma arquitectura y contexto que el modelo base de 8B con menor huella de memoria, a costa de una posible pérdida de precisión numérica no cuantificada en la información disponible.

## Limitaciones y advertencias

- La cuantización FP8 puede introducir degradación en la precisión de las puntuaciones respecto al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- Es una cuantización comunitaria (autor jakejb53, 0 descargas, 1 like en el momento de la consulta), no una publicación oficial de Qwen; conviene validar su comportamiento antes de usarla en producción.
- Riesgo de alucinación: aunque el modelo es un reranker y no genera texto libre, las puntuaciones pueden ser poco fiables en dominios muy especializados o con documentos ambiguos.
- El modelo está optimizado para instrucciones en inglés; la documentación del modelo base recomienda escribir las instrucciones personalizadas en inglés aunque los documentos estén en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-Reranker-8B por si hubiera condiciones adicionales.
- El soporte de despliegue está orientado a vLLM y transformers; no hay artefactos GGUF ni soporte documentado para llama.cpp u Ollama.
- La ventana de contexto de 32K es amplia, pero el coste computacional del reranking crece con la longitud de los pares consulta-documento.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/jakejb53/Qwen3-Reranker-8B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-8B
- Blog de Qwen3 Embedding: https://qwenlm.github.io/blog/qwen3-embedding/
- Repositorio GitHub Qwen3-Embedding: https://github.com/QwenLM/Qwen3-Embedding
- Paper (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
- Qwen3-Reranker-4B: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
