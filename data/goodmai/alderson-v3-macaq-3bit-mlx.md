# goodmai/alderson-v3-MACaQ-3bit-MLX

## Resumen

Alderson v3 MACaQ 3-bit MLX es una versión cuantizada a 3 bits del clasificador de telemetría de seguridad Alderson v3 de divergentlabs, convertida y verificada por goodmai mediante la herramienta Basalt para ejecutarse en Apple Silicon con el framework MLX. El modelo resuelve la clasificación de eventos de seguridad (detección de inyección SQL en texto, entre otros) mediante una arquitectura híbrida que combina un prefilter de hashes ALPF, un encoder de estilo ModernBERT con pooling por spans y un núcleo de estado recurrente persistente DeltaNet por entidad.

El artefacto ocupa 9,40 MB en `model.safetensors` (compresión de 3,44× respecto a los 32,36 MB del modelo original en FP16/FP32) manteniendo una tasa de acierto de firma del 92,50% frente a la referencia FP32 en ONNX Runtime. Está pensado para despliegues de guardrails en entornos Apple Silicon, tanto en CLI como en sidecar REST o Envoy `ext_authz`. No ha recibido descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: prefilter ALPF + encoder transformer estilo ModernBERT (span-pooled, Layer-0 + 4→1 salience pooling + 3 capas superiores RoPE) + núcleo de estado persistente DeltaNet por entidad |
| Parametros totales | No disponible (recuento sin verificar; el embedding `[50368, 256]` representa el 81,7% de los parámetros upstream) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MACaQ 3-bit affine (`macaq:affine:3:32`, `group_size=32`, `hadamard_block=32`, calibración Hessiana `ridge=0.05` con refinamiento por flips) en lineales del encoder; `QuantizedEmbedding` 3-bit affine en embeddings; FP16 en pooling/clasificación/norms; FP32 en estado persistente `core.*` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors`, 9.401.643 bytes) + `stage1_prefilter.bin` (ALPF, 131.088 bytes) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una cuantización de `divergentlabs/alderson` (revisión `131183b4703f5b39b4af7fc8013c91186cda61fd`, Apache-2.0) que integra tres subsistemas: (1) un prefilter Stage-1 ALPF basado en hashes de 65.536 dimensiones en FP16, ejecutable sin cargar pesos neuronales; (2) un encoder tipo ModernBERT con pooling por saliencia (Layer-0 + 4→1 salience pooling) y 3 capas superiores con RoPE, cuyos 17 lineales (`l0_*`, `upper.{0..2}.*`, `pool_proj`) se cuantizan a 3 bits con `pre_scale`, `weight`, `scales` y `biases`; y (3) un núcleo de estado persistente por entidad (`core.*`) con FiLM, DeltaNet `M[4,16,13]`, registros monótonos `R1,R2[4,24]` y cabezas a 8 etapas/evento/entidad en FP32.

Los detalles de entrenamiento del modelo upstream (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La cuantización MACaQ se calibra con información Hessiana y refinamiento por flips, protegiendo mecanismos sensibles (pooling, cabezas, normas y estado recurrente) en FP16/FP32. La verificación Gate C reporta errores máximos frente a referencia FP32 de `< 1e-4` en ALPF, `< 2e-3` en logits del encoder, `< 3e-3` en embeddings y `< 1e-4` en 4 pasos del `state_step`.

## Capacidades

- Clasificación de texto orientada a seguridad (pipeline `text-classification`), concretamente detección de inyección SQL en texto (`sql_in_text_cases`).
- Scoring de eventos de telemetría en formatos JSON y OCSF v1.x Class 2004 Detection Finding.
- Estado persistente por entidad mediante DeltaNet y registros monótonos, adecuado para análisis multi-turno por entidad.
- Prefilter de alta velocidad basado en hashes ALPF sin carga de pesos neuronales.
- Integración con sidecar REST (`/v1/guardrails/alderson/score`, `/batch`) y Envoy `ext_authz` con respuesta HTTP 200/403 y cabeceras `x-alderson-*`.
- Capacidades de tool calling, agentes o generación de texto: no disponibles (el modelo es un clasificador, no un modelo generativo).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Protección WAF contra inyección SQL: el modelo puntúa payloads HTTP entrantes (`surface http_waf`) y devuelve una decisión 200/403 en modo sidecar Envoy `ext_authz`, con 40/50 aciertos de ataque y 59/70 de especificidad benigna sobre el conjunto de evaluación `sql_in_text_cases`.
- Guardrail de contenido en APIs REST: integración mediante `POST /v1/guardrails/alderson/batch` para clasificar lotes de eventos antes de que lleguen a la aplicación.
- Filtrado en tiempo real con el prefilter ALPF: la fase Stage-1 permite descartar tráfico no malicioso sin cargar los pesos neuronales de 9,40 MB, útil en gateways de alto volumen.
- Análisis de telemetría OCSF: clasificación de eventos de detección (Class 2004) para enriquecer alertas SIEM con una puntuación de riesgo por entidad.
- Correlación multi-turno por actor: el estado persistente DeltaNet + registros monótonos mantiene el contexto por `entity-id`, permitiendo detectar patrones de ataque distribuidos en varias peticiones del mismo actor.
- Despliegue local en Apple Silicon: los 9,40 MB en MLX caben holgadamente en memoria unificada de un Mac, permitiendo ejecutar el guardrail en portátiles y estaciones de trabajo sin GPU dedicada.
- Filtrado de formularios y entradas de usuario: clasificación previa de campos de texto antes de persistirlos en base de datos, reduciendo la superficie de ataque.

## Benchmarks y rendimiento

| Variante | Peso (MB) | Compresión | Acuerdo de signo vs FP32 ONNX | \|Δ logit\| medio | Recall ataque (`sql_in_text`) | Especificidad benigna |
|---|---:|---:|---:|---:|---:|---:|
| Upstream FP16/FP32 | 32,36 | 1,00× | 100,00% (`max \|Δ\| < 2e-3`) | < 0,002 | 42/50 | 60/70 |
| MACaQ 4-bit (`divergentlabs/alderson-v3-MACaQ-4bit-MLX`) | 11,17 | 2,90× | 94,17% (113/120) | 0,645 | 39/50 | 58/70 |
| **MACaQ 3-bit (esta ficha)** | **9,40** | **3,44×** | **92,50% (111/120)** | **1,080** | **40/50** | **59/70** |

Evaluación realizada en Apple Silicon (MLX Metal) frente a la referencia dorada `onnxruntime` FP32 sobre 120 payloads adversarios y benignos del conjunto `sql_in_text_cases.json`, con recarga estricta verificada mediante `Module.update(..., verify: .all)`.

Paridad FP16/FP32 nativa en Basalt antes de la cuantización: error máximo `< 1e-4` en el prefilter ALPF Stage-1, `< 2e-3` en logits del encoder, `< 3e-3` en embeddings y `< 1e-4` en 4 pasos del `state_step`.

## Requisitos de hardware

- VRAM: no se han publicado cifras; el tamaño de pesos es de 9,40 MB más 131 KB para el prefilter, holgadamente por debajo de cualquier GPU consumer.
- GPU recomendadas: Apple Silicon con Metal (MLX); GPU NVIDIA no soportadas de forma nativa (requiere recuantización a otro runtime).
- Cabe en cualquier Mac con chip Apple Silicon (serie M, memoria unificada).
- Despliegue: CLI `basalt guardrail`, sidecar REST, Envoy `ext_authz`; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el prefilter ALPF opera sin carga de pesos neuronales.

## Comparativa con modelos similares

| Modelo | Peso | Cuantización | Acuerdo vs FP32 | Recall ataque | Especificidad | Licencia |
|---|---:|---|---:|---:|---:|---|
| Alderson v3 FP16/FP32 upstream | 32,36 MB | Sin cuantizar | 100% | 42/50 | 60/70 | Apache-2.0 |
| Alderson v3 MACaQ 4-bit MLX | 11,17 MB | 4-bit MACaQ | 94,17% | 39/50 | 58/70 | Apache-2.0 |
| **Alderson v3 MACaQ 3-bit MLX** | **9,40 MB** | **3-bit MACaQ** | **92,50%** | **40/50** | **59/70** | **Apache-2.0** |

No se dispone de datos de otros clasificadores de seguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en clasificación de seguridad (`sql_in_text` y eventos OCSF); no es un modelo generativo y no sirve para tareas de texto general.
- Riesgo de falsos negativos: en el conjunto de evaluación recupera 40 de 50 ataques, lo que supone un 20% de ataques no detectados.
- Riesgo de falsos positivos: 11 de 70 eventos benignos se marcan incorrectamente en la evaluación.
- La cuantización introduce desviaciones en logits (`|Δ logit|` medio 1,080 en 3-bit frente a 0,645 en 4-bit); modelos downstream sensibles al margen de decisión deberían recalibrar umbrales.
- Idiomas soportados no disponibles; el tokenizer tiene un vocabulario de 50.368 entradas pero no se documentan coberturas lingüísticas.
- Estado persistente DeltaNet en FP32 (`core.*`) requiere gestión de entidades; la lógica multi-turno depende de la correcta asignación de `entity-id` en producción.
- Licencia Apache-2.0 permisiva para uso comercial; requiere atribución al modelo upstream de divergentlabs y a Basalt como entorno de cuantización/runtime.
- Tamaño del repo en Hugging Face: 0,0 GB según el listado, aunque los artefactos suman más de 9 MB; posible inconsistencia de metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/alderson-v3-MACaQ-3bit-MLX
- Modelo upstream: https://huggingface.co/divergentlabs/alderson
- Variante 4-bit: https://huggingface.co/goodmai/alderson-v3-MACaQ-4bit-MLX
- Herramienta Basalt: https://github.com/goodmai/basalt
- Issue de verificación Gate C: https://github.com/goodmai/basalt/issues/1859
