# cortex-ai-nova/Clef

## Resumen

Clef-2 es un modelo de decisión multimodal desarrollado por cortex-ai-nova (con referencias en la model card a Cloudflare y SystemOne). A diferencia de un modelo generativo convencional, Clef-2 recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, probabilidades sobre las opciones permitidas para cada pregunta. No genera texto libre ni requiere parseo de la salida, lo que lo hace adecuado para tareas de clasificación, enrutamiento y decisión estructurada en producción.

El modelo se construye sobre el backbone Qwen4-35B-A3B (un MoE de la familia Qwen4 con 35 mil millones de parámetros totales y 3 mil millones activos) en BF16, incluyendo su codificador visual, y añade una cabeza de esquema conjunta (joint schema head) que lee los estados ocultos finales del backbone y puntúa de forma conjunta las opciones de todas las preguntas. El resultado es un logit por opción permitida; aplicando softmax por pregunta se obtienen las probabilidades.

Es relevante porque propone un paradigma distinto al de los LLM generativos para tareas de decisión: elimina la ambigüedad del parseo de texto, permite batching de registros heterogéneos (texto e imagen en el mismo lote) y expone una API tipo SystemOne. La licencia es Apache-2.0, aunque el repositorio pesa 113,9 GB y el número de descargas y likes es cero en el momento de la consulta, lo que indica un lanzamiento muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen4-35B-A3B, MoE) con cabeza de esquema conjunta (joint schema head) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (backbone Qwen4-35B-A3B, según la model card) |
| Longitud de contexto | 16.384 tokens por defecto en `encode_record` (`max_length` configurable) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone y `joint_head.safetensors`), más código Python personalizado (`joint_schema_model.py`) |

## Arquitectura y entrenamiento

Clef-2 combina un backbone Qwen4-35B-A3B en BF16, que incluye su codificador visual, con una cabeza de esquema conjunta implementada como un transformer que lee los estados ocultos finales del backbone y puntúa simultáneamente las opciones de todas las preguntas del esquema. La salida es un logit por opción permitida; el softmax se aplica por pregunta para obtener probabilidades. El modelo soporta tres tipos de pregunta: `choice` (selección entre opciones con criterios), `score` (puntuación sobre una leyenda ordenada) y `noul` (probabilidad de verdadero/falso). Los registros se codifican con `encode_record` y se agrupan con `collate_records`, permitiendo mezclar registros de texto y visuales en el mismo lote.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. La model card tampoco detalla innovaciones de decodificación (no hay decodificación especulativa porque no hay generación libre) ni mecanismos de atención lineal. El paquete incluye tokenizador nativo Qwen4 (`tiktoken.model`, `tokenization_qwen4.py`, `encoding_qwen4.py`) y procesadores para imagen y vídeo (`processing_qwen4.py`, `preprocessor_config.json`, `video_preprocessor_config.json`).

## Capacidades

- Decisión estructurada multimodal: acepta texto, JSON, imágenes (PIL) y vídeo (arrays de frames) como estado de entrada.
- Salida tipada sin generación libre: devuelve probabilidades por opción para preguntas de tipo `choice`, `score` y `noul`.
- Puntuación conjunta de múltiples preguntas en un solo forward pass, sin parseo de texto.
- Procesamiento de imágenes y vídeo mediante el codificador visual del backbone Qwen4.
- Batching mixto: registros de texto y visuales pueden compartir lote.
- API SystemOne/Jev compatible (`POST /v1/systemone`), con respuestas que incluyen `model`, `answers` por ID de pregunta y `usage`.
- Soporte de tool calling y function calling: no documentado explícitamente, aunque el benchmark BFCL (evaluación de function calling) aparece en sus resultados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible (el modelo no genera texto libre).

## Casos de uso

- Enrutamiento de tickets de soporte: con un estado textual y un esquema de preguntas `choice` (departamento) y `noul` (¿hay una caída de servicio?), el modelo devuelve probabilidades por opción en un solo paso, lo que permite integrarlo en un sistema de triaje con umbrales de confianza.
- Clasificación de documentos financieros: procesar facturas o recibos como imagen más JSON estructurado y decidir estado (`paid`, `overdue`, `draft`) y si el total supera un umbral, sin necesidad de parsear texto generado.
- Moderación y clasificación de contenido: usar preguntas `noul` y `choice` sobre texto o imágenes para decidir si un contenido infringe una política, con probabilidades calibradas por opción.
- Enrutamiento de modelos (model routing): el benchmark RouterBench sugiere su uso para seleccionar qué modelo o endpoint debe atender una consulta, devolviendo la opción elegida con su confianza.
- Extracción de decisiones en contratos: con preguntas `choice` sobre cláusulas (por ejemplo, ContractNLI), el modelo puntúa opciones de forma conjunta, útil en pipelines de revisión legal asistida.
- Automatización de atención al cliente multi-turno: combinar estado conversacional con preguntas tipadas para decidir intención, urgencia (`score`) y necesidad de escalado (`noul`), aprovechando la ventana de 16.384 tokens.
- Revisión de vídeo o imágenes en inspección de calidad: pasar frames de vídeo o imágenes de producto y decidir si cumplen criterios definidos en el esquema, sin generación de texto.

## Benchmarks y rendimiento

Resultados publicados en la model card (Decision Index interno):

| Benchmark | Clef-2 | Clef | Baseten Bison 1 | LiquidAI D1.3 Ultra |
|---|---|---|---|---|
| BFCL (case exact accuracy) | 99.4 | 98.5 | 98.1 | 97.6 |
| ToolRet (nDCG@10) | 65.3 | 69.1 | 72.9 | 69.3 |
| API-Bank (accuracy) | 94.9 | 91.9 | 89.2 | 87.8 |
| BANKING77 (macro-F1) | 96.0 | 94.1 | 92.4 | 92.1 |
| CLINC150+OOS (macro-F1) | 99.0 | 97.4 | 97.5 | 94.4 |
| RouterBench (selected quality) | 80.0 | 79.7 | 79.8 | 79.5 |
| Home appliance simulator (case exact accuracy) | 87.5 | 80.7 | 100.0 | 84.1 |
| SGD/SGD-X (macro-F1) | 44.7 | 43.8 | 73.4 | 73.0 |
| ContractNLI (macro-F1) | 84.5 | 81.4 | 86.2 | 84.7 |
| ANLI | (truncado en la información disponible) | — | — | — |

La model card advierte que los resultados de replay no constituyen una medición de calidad multimodal. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (113,9 GB de repositorio), más memoria para activaciones y caché; se requiere hardware de gama alta o descarga parcial a CPU.
- El código de carga admite `offload_ngram_to_cpu=True`, lo que permite descargar parte de los pesos a CPU y reducir la VRAM necesaria.
- GPU recomendadas: H100 (80 GB) en configuración multi-GPU, A100 80 GB, o GPUs con suficiente memoria agregada; no cabe en una RTX 4090 (24 GB) en BF16 sin cuantización, y no se documentan cuantizaciones.
- Despliegue: el código propio (`joint_schema_model.py`) con PyTorch y `transformers`; SGLang aparece como "coming soon" en la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 | 56,8B totales / 3B activos (MoE) | 16.384 tokens | Apache-2.0 | Decisión multimodal con salida tipada | Hugging Face (repo de 113,9 GB) |
| Clef | No disponible | No disponible | No disponible | Decisión con salida tipada | Hugging Face (Cloudflare/clef) |
| Baseten Bison 1 | No disponible | No disponible | No disponible | Decisión | Referenciado en benchmarks |
| LiquidAI D1.3 Ultra | No disponible | No disponible | No disponible | Decisión | Referenciado en benchmarks |

Los tres competidores aparecen únicamente como referencias en los benchmarks de la model card; no se dispone de sus especificaciones técnicas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: cualquier caso de uso que requiera generación abierta queda fuera de su alcance.
- La model card advierte explícitamente que los resultados de replay no miden la calidad multimodal; no hay evaluación publicada de calidad en imagen o vídeo.
- No se documentan sesgos conocidos, pero al derivar del backbone Qwen4 hereda los sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades por opción pueden estar mal calibradas si el esquema no cubre bien el estado de entrada.
- Límite de contexto por defecto de 16.384 tokens (`max_length` configurable) y `max_state_tokens` para acotar la entrada.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del backbone Qwen4 subyacente.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El soporte SGLang está anunciado como "coming soon"; el despliegue en producción depende del código Python personalizado incluido.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/Clef
- Modelo Clef original: https://huggingface.co/Cloudflare/clef
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Repositorio de referencia Clef-2 en la model card: https://huggingface.co/Cloudflare/clef-2 (referenciado en el código de ejemplo)
