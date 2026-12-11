# Cloudflare/clef-2

## Resumen

Clef-2 es un modelo de decisión multimodal desarrollado por Cloudflare que transforma el paradigma habitual de generación de texto: en lugar de producir texto libre, recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, probabilidades sobre las opciones permitidas para cada pregunta. Está construido sobre el backbone Qwen/Qwen4-35B-A3B en BF16, incluyendo su codificador visual, y añade una cabeza de esquema conjunta que lee los estados ocultos finales del backbone y puntúa todas las preguntas de forma conjunta.

El modelo resuelve el problema de la clasificación y el enrutamiento estructurado sin necesidad de parsear la salida de un LLM generativo: no hay generación de texto libre ni parsing posterior. Cada pregunta admite tres tipos (`noul`, `choice` y `score`), lo que permite desde decisiones booleanas hasta selección entre opciones con criterios o puntuaciones ordinales con niveles. Esto lo hace relevante para pipelines de agentes y sistemas de producción donde la fiabilidad del formato de salida es crítica.

Clef-2 mantiene las mismas interfaces Python y Jev/SystemOne que su predecesor Clef, lo que facilita la migración. Se distribuye con licencia Apache-2.0, con pesos en safetensors y código personalizado (`joint_schema_model.py`) para la codificación de registros, el batching y la función `systemone`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen4-35B-A3B (MoE, multimodal con codificador visual) + cabeza de esquema conjunta (transformer head) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el backbone es A3B, pero no se detalla el número exacto de parámetros activos en la información proporcionada) |
| Longitud de contexto | max_length por defecto de 16.384 tokens en `encode_record` (configurable) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-*.safetensors`, `joint_head.safetensors`), más código Python personalizado |

## Arquitectura y entrenamiento

Clef-2 combina un backbone Qwen4-35B-A3B en BF16 (con su codificador visual y procesador para imágenes y vídeo) con una cabeza de esquema conjunta implementada como un transformer head. Esta cabeza lee los estados ocultos finales del backbone y emite un logit por cada opción permitida de cada pregunta, puntuando todas las preguntas de forma conjunta en un solo forward pass. La salida se convierte en probabilidades aplicando un softmax por pregunta.

El modelo soporta estados heterogéneos: cadenas de texto, valores JSON, listas de imágenes PIL y arrays de fotogramas de vídeo, que pueden compartir un mismo batch. La codificación de registros y el batching se realizan mediante `encode_record` y `collate_records` del módulo `joint_schema_model.py`, con límites de longitud configurables (`max_length`, `max_state_tokens`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Decisión estructurada multimodal: recibe texto, JSON, imágenes o vídeo y devuelve probabilidades tipadas sobre opciones predefinidas.
- Preguntas de tipo `choice`: selección entre opciones con criterios descritos, devolviendo opción elegida, confianza y probabilidades por opción.
- Preguntas de tipo `score`: puntuación ordinal con niveles y leyenda, devolviendo puntuación esperada, confianza y probabilidades por nivel.
- Preguntas de tipo `noul`: probabilidad de verdadero/falso con descripciones opcionales de ambos estados.
- Procesamiento conjunto de múltiples preguntas en un único forward pass, con puntuación conjunta entre ellas.
- Soporte de imágenes y vídeo mediante el procesador Qwen4 (entrada de PIL images y arrays de fotogramas).
- Interfaz Jev/SystemOne (`POST /v1/systemone`) para integración como servicio de decisión.
- Sin generación de texto libre ni parsing de salida: la salida es directamente probabilística y estructurada.
- Soporte de tool calling / function calling: no documentado explícitamente, aunque el benchmark BFCL (case exact accuracy) sugiere evaluación en tareas de llamada a funciones.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar mensajes entrantes por departamento (`choice`) y urgencia (`score`) en un solo forward pass, sustituyendo a un LLM generativo con parsing posterior y reduciendo errores de formato.
- Detección de incidencias en producción: usar preguntas `noul` sobre el estado del sistema (por ejemplo, "¿hay un servicio caído?") para disparar alertas automáticas con una probabilidad calibrada.
- Validación documental con visión: revisar recibos, facturas o contratos adjuntos como imágenes y responder preguntas tipadas sobre legibilidad, importes o estados, aprovechando el codificador visual del backbone.
- Clasificación de correo y mensajes: asignar categorías (facturación, técnico, comercial) con criterios explícitos por opción, útil en bandejas de entrada compartidas o sistemas de triaje.
- Moderación y control de calidad: evaluar contenido textual o visual con escalas ordinales (`score`) para priorizar revisiones humanas según el nivel de riesgo estimado.
- Enrutamiento de modelos (model routing): decidir qué modelo o herramienta debe atender una consulta usando preguntas tipadas y probabilidades, integrándose en pipelines de agentes multi-modelo.
- Extracción de decisiones en formularios: dado un JSON de estado, responder preguntas booleanas o de elección para completar flujos de aprobación o verificación sin generar texto libre.

## Benchmarks y rendimiento

Resultados del Decision Index interno de Cloudflare (según la model card):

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

La model card indica que los resultados de replay no constituyen una medición de la calidad multimodal. La tabla ANLI aparece truncada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 suman aproximadamente 56.800 millones de parámetros, lo que requiere del orden de 110-115 GB solo para pesos; con overhead de activaciones y KV cache, se necesita un sistema multi-GPU o GPUs de gran memoria.
- GPU recomendadas: H100 (80 GB) en configuraciones de 2 o más unidades, A100 80 GB en número similar; no cabe en una única GPU consumer.
- Consumer GPU: no es viable en RTX 4090 (24 GB) ni en GPUs de 48 GB en BF16; se requeriría cuantización, que no está documentada en la información disponible.
- Opciones de despliegue: el modelo se carga con `load_release_model` del módulo `joint_schema_model.py` (PyTorch, con opción `offload_ngram_to_cpu`). SGLang está anunciado como "coming soon" en la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Clef-2 | 56,8 B (backbone MoE) | 16.384 tokens por defecto | Apache-2.0 | Decisión multimodal con esquema tipado |
| Clef | no disponible | no disponible | Apache-2.0 | Decisión estructurada (predecesor) |
| Baseten Bison 1 | no disponible | no disponible | no disponible | Decisión estructurada (comparado en Decision Index) |
| LiquidAI D1.3 Ultra | no disponible | no disponible | no disponible | Decisión estructurada (comparado en Decision Index) |

Clef-2 supera a Clef en la mayoría de benchmarks del Decision Index, aunque Baseten Bison 1 obtiene mejores resultados en ToolRet, Home appliance simulator y SGD/SGD-X. No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: cualquier caso de uso que requiera respuestas abiertas o razonamiento expresado en lenguaje natural queda fuera de su alcance.
- La model card advierte que los resultados de replay del Decision Index no miden la calidad multimodal; el rendimiento real en imágenes y vídeo no está cuantificado.
- El benchmark SGD/SGD-X muestra un rendimiento notablemente inferior al de Baseten Bison 1 y LiquidAI D1.3 Ultra (44,7 frente a 73,4 y 73,0), lo que sugiere debilidad en diálogos de dominio específico.
- ToolRet también queda por debajo de los competidores (65,3 frente a 72,9), lo que puede indicar limitaciones en recuperación de herramientas.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- El tamaño del repositorio (264,8 GB) y los requisitos de VRAM en BF16 limitan su despliegue a infraestructura con GPUs de gran memoria.
- No se documentan cuantizaciones oficiales, lo que dificulta el despliegue en hardware más modesto.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del backbone Qwen4 subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cloudflare/clef-2
- Modelo predecesor Clef: https://huggingface.co/Cloudflare/clef
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Cloudflare: https://www.cloudflare.com/
