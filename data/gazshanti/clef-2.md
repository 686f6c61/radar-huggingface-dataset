# Gazshanti/clef-2

## Resumen

Clef-2 es un modelo multimodal de decisión desarrollado por Gazshanti (con referencias a Cloudflare y la familia Clef) que, en lugar de generar texto libre, recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, logits y probabilidades para las opciones permitidas de cada pregunta. No hay generación de texto ni parseo de salida: la salida es directamente estructurada y puntuada.

El modelo se construye sobre el backbone Qwen4-35B-A3B en BF16 (incluido su codificador de visión) al que se añade una cabeza de esquema conjunta (*joint schema head*) que lee los estados ocultos finales del backbone y puntúa de forma conjunta las opciones de todas las preguntas. Los pesos completos declarados en los metadatos del Hub suman 56.823.261.843 parámetros y el repositorio ocupa 113,9 GB.

Su relevancia radica en que sustituye pipelines de "LLM + parser + validación" por una inferencia única con salida tipada y calibrada (tipos `choice`, `score` y `noul`), pensada para enrutado, clasificación y toma de decisiones en producción. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen4-35B-A3B con codificador de visión + cabeza de esquema conjunta) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | No disponible (el backbone se declara como A3B, sin cifra explícita en la información proporcionada) |
| Longitud de contexto | No disponible (el encoder admite `max_length` con valor por defecto de 16.384 tokens) |
| Tipos de cuantizacion | No disponible (se publica en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone + `joint_head.safetensors`), con código Python propio (`joint_schema_model.py`) |

## Arquitectura y entrenamiento

Clef-2 es un modelo de decisión multimodal. El backbone es Qwen4-35B-A3B en BF16, incluyendo su codificador de visión, y sobre él se monta una *joint schema head*: una cabeza tipo transformer que lee los estados ocultos finales del backbone y puntúa conjuntamente las opciones de todas las preguntas del esquema. La salida es un logit por opción permitida; aplicando softmax por pregunta se obtienen probabilidades. El modelo soporta tres tipos de pregunta: `choice` (mapa de opciones con criterios), `score` (lista ordenada de descripciones, devolviendo puntuación esperada, confianza, leyenda y probabilidades por nivel) y `noul` (probabilidad de verdadero).

El modelo procesa entradas heterogéneas: `state` (cadena o JSON), `images` (PIL), `videos` (arrays de fotogramas) y `media_kwargs` para el procesador de Qwen4. `encode_record` acepta `max_length` (16.384 tokens por defecto) y `max_state_tokens` para acotar la entrada. Se distribuye con el tokenizador nativo de Qwen4 (`tiktoken.model`, `tokenization_qwen4.py`, `encoding_qwen4.py`) y los preprocesadores de imagen y vídeo de Qwen4. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La integración con SGLang se anuncia como "coming soon".

## Capacidades

- Decisión estructurada en un único forward pass: devuelve logits y probabilidades por opción, sin generación de texto ni parseo posterior.
- Tres tipos de pregunta: `choice` (clasificación entre opciones), `score` (escala ordinal con puntuación esperada y confianza) y `noul` (probabilidad de verdadero/falso).
- Puntuación conjunta de múltiples preguntas sobre el mismo estado, con coherencia entre preguntas del esquema.
- Entrada multimodal: texto, JSON, imágenes y vídeo (fotogramas), con mezcla de registros textuales y visuales en un mismo batch.
- Interfaz Python (`load_release_model`, `encode_record`, `collate_records`) y API Jev/SystemOne (`POST /v1/systemone`), que devuelve `model`, `answers` por ID de pregunta y `usage`.
- Soporte de *custom code* (requiere `trust_remote_code` en transformers).
- No dispone de generación de texto libre, tool calling ni razonamiento multi-paso autónomo como tales; su función es puntuar opciones definidas por el esquema.

## Casos de uso

- Enrutado de tickets de soporte: con un esquema `choice` (por ejemplo, `billing`, `technical`) y un `score` de urgencia, el modelo asigna departamento y prioridad en una sola inferencia, evitando un LLM generativo y su parser.
- Clasificación de intenciones en atención al cliente: los benchmarks BANKING77 (macro-F1 96,0) y CLINC150+OOS (macro-F1 99,0) indican que el modelo está orientado a clasificación de consultas con opciones cerradas y detección de fuera de dominio.
- Enrutado de llamadas a herramientas y APIs: con BFCL (exactitud exacta de caso 99,4) y API-Bank (94,9), puede seleccionar la herramienta o API correcta a partir de un estado y un esquema de opciones, integrándose en un orquestador que luego ejecuta la acción.
- Revisión documental con visión: pasar una imagen (factura, recibo, contrato escaneado) junto con preguntas `noul` o `choice` (por ejemplo, "¿es legible el total?" o estado de la factura) para extraer decisiones tipadas sin OCR intermedio.
- Verificación de contratos y cláusulas: con ContractNLI (macro-F1 84,5), el modelo puede puntuar si un estado textual respalda o contradice una hipótesis, útil en revisión legal asistida.
- Monitorización de vídeo o inspección visual: el soporte de `videos` con arrays de fotogramas permite responder preguntas binarias o de elección sobre secuencias, por ejemplo detección de incidencias en una línea de producción.
- Enrutado de modelos (model routing): RouterBench (calidad seleccionada 80,0) sugiere uso como selector entre varios modelos o configuraciones según la consulta entrante.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el *Decision Index* interno (se transcriben tal cual; la tabla original queda truncada en ANLI):

| Benchmark | Clef-2 | Clef | Baseten Bison 1 | LiquidAI D1.3 Ultra |
|---|---|---|---|---|
| BFCL (case exact accuracy) | 99,4 | 98,5 | 98,1 | 97,6 |
| ToolRet (nDCG@10) | 65,3 | 69,1 | 72,9 | 69,3 |
| API-Bank (accuracy) | 94,9 | 91,9 | 89,2 | 87,8 |
| BANKING77 (macro-F1) | 96,0 | 94,1 | 92,4 | 92,1 |
| CLINC150+OOS (macro-F1) | 99,0 | 97,4 | 97,5 | 94,4 |
| RouterBench (selected quality) | 80,0 | 79,7 | 79,8 | 79,5 |
| Home appliance simulator (case exact accuracy) | 87,5 | 80,7 | 100,0 | 84,1 |
| SGD/SGD-X (macro-F1) | 44,7 | 43,8 | 73,4 | 73,0 |
| ContractNLI (macro-F1) | 84,5 | 81,4 | 86,2 | 84,7 |

El autor advierte que los resultados de replay no constituyen una medición de la calidad multimodal. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks generales de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 56.823.261.843 parámetros en BF16, los pesos ocupan aproximadamente 113,6 GB, por lo que la inferencia en BF16 requiere del orden de 120 GB o más de VRAM, salvo que se aplique cuantización o *offload*.
- El código de ejemplo usa `offload_ngram_to_cpu=True`, lo que indica que parte del modelo puede descargarse a CPU para reducir el consumo de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan GPU de centro de datos como A100 80 GB (en configuración multi-GPU), H100 80 GB o GPUs con memoria agregada equivalente. No cabe en GPUs de consumo (RTX 4090 de 24 GB) sin cuantización u offload agresivo.
- Opciones de despliegue: interfaz Python nativa con `transformers` y código propio (`load_release_model`, `encode_record`, `collate_records`); API Jev/SystemOne (`systemone`). El soporte de SGLang se anuncia como "coming soon". No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado (Decision Index) |
|---|---|---|---|---|
| Clef-2 | 56.823.261.843 | No disponible (16.384 por defecto en el encoder) | Apache-2.0 | BFCL 99,4; API-Bank 94,9; BANKING77 96,0 |
| Clef | No disponible | No disponible | No disponible | BFCL 98,5; ToolRet 69,1; ContractNLI 81,4 |
| Baseten Bison 1 | No disponible | No disponible | No disponible | ToolRet 72,9; Home appliance 100,0; SGD/SGD-X 73,4 |
| LiquidAI D1.3 Ultra | No disponible | No disponible | No disponible | ToolRet 69,3; SGD/SGD-X 73,0; CLINC150+OOS 94,4 |

Clef-2 supera a Clef, Baseten Bison 1 y LiquidAI D1.3 Ultra en BFCL, API-Bank, BANKING77, CLINC150+OOS y RouterBench, pero queda por detrás en ToolRet (65,3 frente a 72,9 de Bison 1), Home appliance simulator (87,5 frente a 100,0) y SGD/SGD-X (44,7 frente a 73,4).

## Limitaciones y advertencias

- El modelo no genera texto libre: cualquier caso de uso que requiera respuesta abierta o razonamiento textual no es aplicable directamente.
- El autor advierte explícitamente que los resultados de replay publicados no miden la calidad multimodal; el rendimiento real con imágenes y vídeo no está cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-15, por lo que no hay evidencia pública de uso en producción.
- Los benchmarks proceden de un índice interno del autor ("nuestra evaluación interna del Decision Index público"), no de una evaluación independiente.
- Requiere ejecución de código propio del repositorio (`joint_schema_model.py`), lo que implica `trust_remote_code` y revisión de seguridad antes de desplegar.
- El soporte de SGLang no está disponible todavía ("coming soon"), lo que limita las opciones de servido de alto rendimiento.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de las opciones del esquema.
- La licencia Apache-2.0 permite uso comercial, pero el backbone Qwen4-35B-A3B puede tener condiciones adicionales que conviene verificar antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Gazshanti/clef-2
- Clef (modelo predecesor): https://huggingface.co/Cloudflare/clef
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
