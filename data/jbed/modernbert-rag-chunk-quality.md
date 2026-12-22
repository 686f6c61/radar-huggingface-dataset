# Jbed/modernbert-rag-chunk-quality

## Resumen

`Jbed/modernbert-rag-chunk-quality` es un clasificador de texto basado en `answerdotai/ModernBERT-base` (149,6 millones de parámetros) afinado por el usuario Jbed para evaluar la calidad de fragmentos (chunks) destinados a canalizaciones de generación aumentada por recuperación (RAG). El modelo resuelve un problema concreto: los filtros de calidad genéricos, como los entrenados sobre FineWeb-Edu, puntúan si un texto "parece un libro de texto" y descartan por error documentación de API, fragmentos de código, tablas Markdown o guías de resolución de problemas, mientras conservan fragmentos fluidos pero vacíos de contexto como "véase la tabla 3".

El modelo emite una puntuación calibrada `s_RAG` en el rango [0, 1] (suma de las probabilidades de las tres clases "KEEP") y una etiqueta diagnóstica de 7 vías que indica el motivo por el que un fragmento debe conservarse o descartarse. Según la model card, alcanza más de 3.000 fragmentos por segundo en GPU con `bf16` y ofrece pesos ONNX INT8 de 254,39 MB para inferencia rápida en CPU. La calibración de temperatura se ha integrado directamente en los pesos de la cabeza clasificadora (`classifier.weight` y `classifier.bias`), de modo que la salida de `softmax` está calibrada sin pasos adicionales.

Con una licencia Apache 2.0, soporte nativo en `transformers` sin `trust_remote_code` y compatibilidad con Text Embeddings Inference y endpoints, el modelo está pensado para integrarse como puerta de calidad en pipelines de ingesta documental antes de la indexación vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de secuencia larga y RoPE), cabeza de clasificación de secuencias de 7 clases |
| Parametros totales | 149.610.247 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; los ejemplos de la model card truncan a 512 tokens |
| Tipos de cuantizacion | ONNX INT8 (`onnx/model_quantized.onnx`, 254,39 MB); pesos `bf16` para GPU; safetensors en precisión completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluida versión cuantizada INT8) |
| Pipeline | text-classification |
| Modelo base | answerdotai/ModernBERT-base |
| Dataset de entrenamiento | Jbed/rag-chunk-quality-dataset |
| Tamano del repositorio | 1,5 GB |
| Descargas / likes | 26 descargas, 0 likes (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de 149,6 millones de parámetros que incorpora rotatory position embeddings (RoPE), atención con ventana local y global alternada, y una capa de embedding modernizada. Sobre esa base se ha añadido una cabeza de clasificación de secuencias con 7 clases, entrenada sobre el dataset `Jbed/rag-chunk-quality-dataset` para distinguir tres clases "KEEP" (`SUBSTANTIVE_PROSE`, `TECHNICAL_REFERENCE`, `STRUCTURED_DATA`) y cuatro clases "DROP" (`WEB_CHROME_BOILERPLATE`, `EXTRACTION_ARTIFACT`, `CONTEXT_ORPHAN`, `SEO_FLUFF_SPAM`).

La innovación técnica principal es la calibración post-hoc de temperatura: se ajustó una temperatura T* = 0,7729 y se integró directamente en los parámetros de la capa clasificadora, reduciendo el ECE de la clase Keep de 0,0366 a 0,0112 con un `softmax` estándar. La model card también reporta una precisión de ordenación del 100,00% en pares mínimos contrastivos que cubren corrupciones de PDF/OCR, chrome web, huérfanos de contexto y relleno SEO. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de fragmentos de texto en 7 categorías diagnósticas con etiquetas legibles (`id2label`).
- Puntuación calibrada `s_RAG` en [0, 1] como suma de probabilidades de las clases Keep (índices 0, 1 y 2).
- Detección específica de ruido de extracción: intercalado de columnas PDF, mojibake OCR, residuos HTML/JS y cabeceras o pies repetidos.
- Detección de chrome web: modales de cookies/GDPR, menús de navegación, muros de login, CTAs de suscripción y pies legales.
- Detección de huérfanos de contexto: fragmentos gramaticalmente correctos pero sin contenido autónomo (referencias a tablas, líneas de índice, encabezados sueltos).
- Detección de relleno SEO y spam promocional con palabras clave repetidas.
- Conservación de documentación técnica: código con docstrings, flags de CLI, especificaciones de API y guías de resolución de problemas.
- Conservación de datos estructurados: tablas Markdown/CSV, especificaciones clave-valor y registros cuantitativos.
- Inferencia sin código personalizado (`trust_remote_code` no necesario) con `AutoModelForSequenceClassification`.
- Ejecución en CPU mediante ONNX Runtime con pesos INT8.
- No dispone de capacidades generativas, tool calling, agentes, visión ni audio: es un clasificador de texto.

## Casos de uso

- Puerta de calidad en ingesta RAG: antes de trocear e indexar documentos, el modelo puntúa cada fragmento y descarta los que caen por debajo del umbral (por ejemplo, `s_RAG < 0,50`), reduciendo el tamaño del índice y mejorando el Recall@5 según los datos de la model card (0,6458 con el modelo frente a 0,0000 con FineWeb-Edu).
- Limpieza de corpus web raspados: elimina modales de cookies, menús de navegación y pies legales que contaminan los embeddings y degradan la recuperación.
- Filtrado de PDF escaneados con OCR: la clase `EXTRACTION_ARTIFACT` (F1 0,9988) detecta intercalado de dos columnas y mojibake, evitando indexar texto corrupto.
- Depuración de documentación técnica: conserva fragmentos de código, flags de CLI y especificaciones de API que los filtros de calidad genéricos descartan por no parecer "prosa de libro de texto".
- Control de calidad en pipelines de datos de entrenamiento: como filtro previo a la tokenización de corpus para modelos de lenguaje, separando prosa sustantiva de relleno SEO.
- Monitorización de la calidad de un índice existente: ejecutar el clasificador sobre los fragmentos ya indexados para identificar y purgar contenido de baja calidad sin reindexar todo el corpus.
- Clasificación de tablas y registros estructurados: la clase `STRUCTURED_DATA` (F1 0,9607) permite enrutar tablas Markdown/CSV a un tratamiento específico (por ejemplo, extracción a base de datos) en lugar de indexarlas como texto plano.
- Evaluación comparativa de proveedores de scraping: puntuar muestras de distintos raspadores web con el mismo modelo para elegir el que produce menos chrome y menos artefactos de extracción.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Metodo | Macro-F1 7 vias | Keep PR-AUC | Keep ECE (menor es mejor) | Throughput (chunks/s) | Indice RAG ahorrado | Recall@5 RAG |
|---|---:|---:|---:|---:|---:|---:|
| B0_HeuristicRules | 0,8323 | 0,9074 | 0,0519 | 9.968,6 | 80,5% | 0,4708 |
| B1_FineWebEdu | 0,1226 | 0,8524 | 0,3140 | 1.672,2 | 100,0% | 0,0000 |
| B2_Qwen25_7B_Judge | 0,7898 | 0,9427 | 0,1115 | 29,6 | 41,7% | 0,6417 |
| M1_ModernBERT_base | 0,9528 | 0,9935 | 0,0145 | 596,2 | 75,0% | 0,6458 |
| M1_ONNX_INT8_CPU | 0,9434 | 0,9928 | 0,0485 | 11,6 | 0,0% | 0,0000 |

F1 por clase (conjunto de test):

| ID | Etiqueta | Accion RAG | F1 test |
|---:|---|---|---:|
| 0 | SUBSTANTIVE_PROSE | KEEP | 0,9319 |
| 1 | TECHNICAL_REFERENCE | KEEP | 0,9848 |
| 2 | STRUCTURED_DATA | KEEP | 0,9607 |
| 3 | WEB_CHROME_BOILERPLATE | DROP | 0,9015 |
| 4 | EXTRACTION_ARTIFACT | DROP | 0,9988 |
| 5 | CONTEXT_ORPHAN | DROP | 0,9666 |
| 6 | SEO_FLUFF_SPAM | DROP | 0,9252 |

La model card también reporta una precisión de ordenación del 100,00% en pares mínimos contrastivos. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia en `bf16`: aproximadamente 300-400 MB para los pesos del modelo (149,6 M de parámetros) más el espacio de activaciones, que depende del tamaño de lote y de la longitud de secuencia (los ejemplos truncan a 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en RTX 4090, RTX 3090, A100, H100 y GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con más de 1 GB de VRAM.
- Despliegue en CPU: mediante ONNX Runtime con `onnx/model_quantized.onnx` (254,39 MB); la model card reporta 11,6 fragmentos/s en el entorno de evaluación.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles de Hugging Face.
- Throughput: 596,2 fragmentos/s en la configuración `M1_ModernBERT_base` del benchmark; la model card afirma más de 3.000 fragmentos/s en GPU con `bf16` para el modelo afinado.
- Latencia: no disponible de forma explícita; puede estimarse a partir del throughput reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 7 vias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jbed/modernbert-rag-chunk-quality | 149,6 M | No disponible (ejemplos a 512 tokens) | 0,9528 | Apache 2.0 | Hugging Face |
| B0_HeuristicRules (línea base de reglas) | No aplica | No aplica | 0,8323 | No disponible | No disponible |
| B1_FineWebEdu (filtro de calidad genérico) | No disponible | No disponible | 0,1226 | No disponible | No disponible |
| B2_Qwen25_7B_Judge (juez LLM) | 7 B | No disponible | 0,7898 | No disponible | No disponible |

La comparativa se basa en las líneas base evaluadas en la propia model card. Frente a `FineWebEdu`, el modelo conserva documentación técnica y datos estructurados que aquel descarta (Recall@5 de 0,6458 frente a 0,0000). Frente al juez LLM `Qwen25_7B_Judge`, ofrece un Macro-F1 superior (0,9528 frente a 0,7898) con un throughput unas 20 veces mayor (596,2 frente a 29,6 fragmentos/s) y sin coste de generación. Frente a reglas heurísticas, mejora el Macro-F1 en más de 12 puntos y reduce el ECE de 0,0519 a 0,0145.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); el rendimiento en otros idiomas no está documentado y previsiblemente será degradado.
- Es un clasificador de 7 clases, no un generador: no puede explicar sus decisiones más allá de la etiqueta diagnóstica y la puntuación.
- La puntuación `s_RAG` está calibrada para el umbral de 0,50 usado en los ejemplos; otros umbrales requieren recalibración o validación en el dominio objetivo.
- El modelo se entrenó sobre un dataset propio (`Jbed/rag-chunk-quality-dataset`) cuyos detalles de composición y tamaño no se detallan en la información disponible; existe riesgo de sesgo hacia los tipos de corrupción representados en ese dataset.
- Los resultados de benchmarks provienen de la propia model card del autor y no han sido verificados de forma independiente.
- La versión ONNX INT8 reporta un ECE de 0,0485 frente a 0,0145 en `bf16`, por lo que la calibración se degrada en CPU cuantizada; además, en el benchmark la variante INT8 aparece con 0,0% de índice ahorrado y Recall@5 de 0,0000, lo que sugiere que requiere ajuste del umbral para su uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `ModernBERT-base` también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 26 descargas y 0 likes en el momento de la consulta: es un modelo reciente con poca validación comunitaria.
- No se dispone de información sobre latencia en producción ni sobre el comportamiento con entradas muy largas más allá del truncado a 512 tokens de los ejemplos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jbed/modernbert-rag-chunk-quality
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Jbed/rag-chunk-quality-dataset
- Demo interactiva: https://huggingface.co/spaces/Jbed/rag-chunk-quality-inspector
