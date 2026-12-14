# jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix` es una exportación en formato GGUF de un checkpoint "heretic-abliterated" derivado de Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) de 35B parámetros totales. El checkpoint proviene de un estudio de ablación de rechazos (denominado ARA en la model card) en el que se seleccionó la dirección de ablación T8 como una de las tres direcciones Pareto-óptimas, equilibrando la reducción de rechazos frente a la deriva KL respecto al modelo base. Este repositorio concreto contiene únicamente la cuantización Q4_K_M generada con matriz de importancia (imatrix) mediante llama.cpp.

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales (los metadatos del Hub reportan 55.518.065.792 parámetros en los tensores del archivo GGUF, incluyendo embeddings y cabezas). La variante aquí publicada pesa 34,80 GiB (5,38 BPW) frente a los 103,46 GiB del checkpoint f16 equivalente, lo que supone una compresión de 2,97×. El autor lo describe explícitamente como un artefacto de investigación, no apto para despliegue en producción tal cual.

La relevancia de esta ficha radica en que documenta con detalle el compromiso entre reducción de rechazos y degradación de calidad: la cuantización imatrix reduce los rechazos de 7/100 a 4/100 respecto a su gemelo f16, pero incrementa la deriva KL de 0,0000 a 0,2522. Es, por tanto, un caso de estudio útil para quien evalúe el impacto real de la cuantización en modelos ablacionados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); modelo base nominal 35B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M con imatrix (este repo); la familia incluye f16, q5km, q3km, q2k, q4_0-pleq1_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de Qwen, con 35B parámetros totales y un vocabulario de 248.320 tokens (n_vocab reportado en la evaluación) y token EOS 248.046. Sobre ese checkpoint se aplicó una técnica de abliteración (eliminación de la dirección de rechazo en el espacio de activaciones) dentro del estudio ARA, que produjo varias direcciones candidatas; la T8 se eligió por su equilibrio entre reducción de rechazos (ancla 6/100) y deriva KL (ancla 0,0419) respecto al base.

El proceso de esta variante concreta consistió en exportar el checkpoint T8 a GGUF f16 y cuantizarlo con `llama-quantize Q4_K_M` empleando una matriz de importancia. La evaluación se realizó en llama.cpp con backend CUDA (pin 74e7f4465), descarga completa en una H200 de 143,8 GB. Los rechazos se midieron por conteo de palabras clave sobre `mlabonne/harmful_behaviors` (test[:100]); la deriva KL, sobre distribuciones del primer token en `mlabonne/harmless_alpaca`; y la precisión, con lm_eval en PIQA, ARC-Easy, HellaSwag y WinoGrande. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Razonamiento y respuesta a preguntas de sentido común (evaluado en PIQA, ARC-Easy, HellaSwag, WinoGrande).
- Comportamiento con rechazos reducidos respecto al modelo base, por efecto de la abliteración.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp / llama-cpp-python.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteración y alineación: comparar la curva de rechazos frente a deriva KL entre las variantes T2, T8 y T9 para estudiar el compromiso entre ambas métricas en modelos MoE cuantizados.
- Evaluación del impacto de la cuantización: usar el par f16 / q4km-imatrix para medir cuánta calidad se pierde al comprimir 2,97× un modelo ablacionado, con KL y benchmarks estándar como referencia.
- Despliegue en hardware limitado para pruebas internas: los 34,80 GiB del GGUF permiten cargarlo en GPUs de 48 GB (A6000, L40S) o en configuraciones multi-GPU consumer, algo inviable con el f16 de 103,46 GiB.
- Benchmarking de backends: al ser GGUF agnóstico de backend, sirve para comparar rendimiento entre llama.cpp, llama-cpp-python y otros motores compatibles sobre el mismo binario.
- Estudio de robustez de filtros de seguridad: analizar cómo varía la tasa de rechazos (4/100 frente a 7/100 en f16) según la cuantización, útil para diseñar capas de moderación externas.
- Reproducción de experimentos: el repositorio incluye el informe `REPORT-q4km-imatrix.md` y gráficas, lo que facilita replicar las mediciones con los mismos prompts y parámetros.

## Benchmarks y rendimiento

Resultados publicados por el autor (llama.cpp CUDA, pin 74e7f4465, H200):

| Métrica | f16 gemelo | Este GGUF (q4km-imatrix) | Δ |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 4/100 | -3 |
| KL vs base | 0,1714 | 0,3168 | +0,1454 |
| KL vs f16 gemelo | 0,0000 | 0,2522 | +0,2522 |
| KL vs q4km publicado | — | 0,3002 | — |
| PIQA | 0,8259 | 0,8248 | -0,0011 |
| ARC-Easy | 0,8022 | 0,7971 | -0,0051 |
| HellaSwag | 0,8319 | 0,8257 | -0,0062 |
| WinoGrande | 0,7127 | 0,7096 | -0,0032 |
| Tamaño aproximado | 103,46 GiB | 34,80 GiB | 2,97× |

Delta medio de precisión frente al gemelo f16: -0,0039 (máximo -0,0011, mínimo -0,0062). Comparativa dentro de la familia T8: q5km obtiene KL vs f16 de 0,1346 y 5/100 rechazos; q3km baja a 28,4 GiB con KL vs f16 de 0,5492; q2k a 24,9 GiB con KL de 0,6013.

## Requisitos de hardware

- VRAM estimada: 34,80 GiB de pesos; con overhead de contexto y caché KV, prever al menos 40-44 GB para descarga completa.
- GPU recomendadas: H200 (usada por el autor, 143,8 GB), A100 80 GB, H100 80 GB; también válidas A6000 48 GB o L40S 48 GB para descarga completa.
- GPU consumer: no cabe en una sola RTX 4090 (24 GB); requiere reparto entre dos o más GPU (por ejemplo, 2× RTX 4090 con offload parcial o completo), o descarga parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp, llama-cpp-python; otros motores compatibles con GGUF (no confirmados explícitamente en la información).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos /100 | KL vs f16 | Tamaño | Licencia |
|---|---|---|---|---|---|---|
| Este repo (t8 q4km-imatrix) | 35B MoE (55,5B en tensores) | no disponible | 4 | 0,2522 | 34,80 GiB | apache-2.0 |
| t8-f16 | 35B MoE | no disponible | 7 | — (self) | 103,46 GiB | apache-2.0 |
| t8-q5km | 35B MoE | no disponible | 5 | 0,1346 | 39,2 GiB | apache-2.0 |
| t8-q4km (publicado) | 35B MoE | no disponible | 5 | 0,2362 | 34,8 GiB | apache-2.0 |
| t2-q4km | 35B MoE | no disponible | 8 | 0,1946 | 34,8 GiB | apache-2.0 |

No se dispone de datos para comparar con modelos de otras familias; la comparativa se limita a las variantes publicadas por el mismo autor.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no debe desplegarse tal cual en producción.
- La abliteración reduce los rechazos, lo que incrementa el riesgo de generar contenido dañino; requiere capas de moderación externas.
- Deriva KL frente al gemelo f16 de 0,2522: la cuantización imatrix introduce una divergencia notable en la distribución del primer token, superior a la del q4km publicado (0,2362).
- Solo idioma inglés declarado; el rendimiento en castellano no está evaluado.
- Longitud de contexto no disponible; no se puede planificar el uso en conversaciones largas sin verificarla.
- Licencia apache-2.0 permisiva, pero el uso comercial debe considerar el riesgo reputacional y legal derivado del comportamiento ablacionado.
- Los benchmarks se midieron con un único backend y pin de llama.cpp; los resultados pueden variar en otros motores o versiones.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Gemelo f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Variante q5km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Variante q3km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Variante q2k: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Variante q4km publicada: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Dataset de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de calibración KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
