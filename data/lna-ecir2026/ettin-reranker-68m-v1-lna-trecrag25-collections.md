# lna-ecir2026/ettin-reranker-68m-v1.lna-trecrag25-collections

## Resumen

`ettin-reranker-68m-v1.lna-trecrag25-collections` es una colección de clasificadores de nuggets (unidades de información atómicas) construida sobre el cross-encoder `cross-encoder/ettin-reranker-68m-v1`, un modelo de 68 millones de parámetros. La publica el usuario `lna-ecir2026` en el contexto de la conferencia ECIR 2026 y está orientada a la evaluación de sistemas RAG sobre el corpus TREC RAG 2024 (`trecrag`). Cada modelo recibe un par (nugget, respuesta) y devuelve la probabilidad de que la respuesta respalde ese nugget.

La colección se organiza en dos niveles jerárquicos: modelos DT (fine-tuning completo sobre un tema concreto, 56 temas en total) y modelos DTN (el modelo DT más una cabeza específica por nugget, 779 nuggets). Todos parten del modelo base de nivel de dataset `lna-ecir2026/ettin-reranker-68m-v1.lna-trecrag25-D`. Es relevante porque ofrece una infraestructura reproducible y ligera (68M parámetros) para evaluar la cobertura factual de respuestas generadas por sistemas RAG, un problema donde las métricas clásicas de solapamiento léxico son insuficientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (base: `cross-encoder/ettin-reranker-68m-v1`) con cabeza de clasificación CLS pooling |
| Parámetros totales | 68 millones (modelo base); cabezas adicionales por tema y por nugget |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (solo se trunca la respuesta) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (backbone) y `reranker_head.pt` (cabezas); tokenizer compartido en la raíz del repo |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en `ettin-reranker-68m-v1`, con codificación conjunta `[CLS] {nugget} [SEP] {answer} [SEP]`. La cabeza de clasificación (`RerankerHead`) aplica CLS pooling seguido de `Dense(hidden_size, hidden_size, bias=False) + GELU + LayerNorm + Dense(hidden_size, 1)` y una sigmoide sobre el logit para obtener la probabilidad de soporte. El entrenamiento se estructura en tres etapas: D (fine-tuning completo sobre el dataset completo), DT (fine-tuning adicional sobre un tema, 56 temas) y DTN (cabeza específica por nugget, 779 nuggets). La etiqueta positiva es `support` (las etiquetas `partial_support` y `not_support` se mapean a 0).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La configuración del backbone usa `rope_parameters` con atención completa y deslizante (`full_attention` y `sliding_attention`), lo que sugiere una variante de RoPE con ventanas locales, aunque el detalle exacto de la arquitectura interna del modelo base no está documentado en la información disponible.

## Capacidades

- Clasificación de soporte de nuggets: dado un nugget y una respuesta RAG, devuelve una probabilidad de que la respuesta lo respalde.
- Evaluación a nivel de tema (DT): un modelo DT puede juzgar cualquier nugget de su tema.
- Evaluación a nivel de nugget (DTN): un modelo DTN está especializado en un nugget concreto.
- Soporte de respuestas de referencia (`ragtime`): el nugget puede enriquecerse con respuestas de referencia antes de la codificación.
- Procesamiento por lotes con padding y truncado selectivo (solo la respuesta se trunca a 1024 tokens).
- Carga modular por submódulo (`subfolder=`) desde un único repositorio.
- No incluye tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de sistemas RAG en TREC RAG 2024: el modelo permite puntuar, respuesta por respuesta, qué nuggets del tema están respaldados, generando métricas de cobertura factual reproducibles.
- Ajuste de pipelines de recuperación: dado un generador fijo, se pueden comparar variantes del retriever midiendo cuántos nuggets quedan cubiertos por las respuestas finales.
- Detección de alucinaciones por nugget: los modelos DTN (779 cabezas específicas) permiten aislar qué afirmaciones concretas no están respaldadas por la respuesta generada.
- Monitorización en producción de asistentes: con el modelo DT del tema correspondiente se puede puntuar en línea la cobertura de nuggets de las respuestas sin necesidad de un LLM juez.
- Análisis de ablaciones en investigación: la jerarquía D → DT → DTN permite estudiar el efecto de especializar por tema y por nugget frente a un modelo de nivel de dataset.
- Benchmarking de nuevos generadores: cualquier sistema RAG nuevo puede evaluarse contra los mismos nuggets y cabezas, facilitando comparaciones entre publicaciones.
- Filtrado de respuestas candidatas: la probabilidad de soporte puede usarse como señal para descartar respuestas con baja cobertura antes de servirlas al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: un backbone de 68M parámetros en fp32 ocupa aproximadamente 270 MB de pesos; en fp16/bf16, unos 136 MB. Con activaciones y batch moderado, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM.
- Opciones de despliegue: el código de ejemplo usa `torch` + `transformers` + `huggingface_hub` directamente. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks ni comparaciones con otros cross-encoders o modelos de evaluación de RAG.

## Limitaciones y advertencias

- Solo soporta inglés; el tokenizer y los nuggets están en ese idioma.
- La respuesta se trunca a 1024 tokens, por lo que respuestas largas pueden perder información relevante para el nugget evaluado.
- Las etiquetas `partial_support` y `not_support` se colapsan a 0, de modo que el modelo no distingue entre ausencia de soporte y soporte parcial.
- Los modelos DT y DTN están especializados en temas y nuggets concretos del corpus TREC RAG 2024; no son generalizables a otros dominios sin reentrenamiento.
- El repositorio ocupa 16,1 GB, lo que refleja la acumulación de 56 cabezas de tema y 779 cabezas de nugget; el despliegue debe seleccionar solo los submódulos necesarios.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `cross-encoder/ettin-reranker-68m-v1` y de los datos de TREC RAG 2024.
- Riesgo de alucinación del propio clasificador: al ser un cross-encoder de 68M parámetros, puede producir puntuaciones poco calibradas en pares fuera de distribución.
- La configuración del backbone usa `rope_parameters` en formato de transformers 5.x; en transformers 4.x es necesario copiar `global_rope_theta` y `local_rope_theta` manualmente, como se indica en el código de ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lna-ecir2026/ettin-reranker-68m-v1.lna-trecrag25-collections
- Modelo base de nivel de dataset (D): https://huggingface.co/lna-ecir2026/ettin-reranker-68m-v1.lna-trecrag25-D
- Colección LNA: https://huggingface.co/collections/lna-ecir2026/lna-6aff27c627a3d3478f245a88
- Modelo base cross-encoder: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
