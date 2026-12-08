# experimentalmachines/QwenGrad-DPO

## Resumen

QwenGrad-DPO es un ajuste fino por preferencias (Direct Preference Optimization, DPO) sobre el checkpoint M0-final-v2 del estudio de uso de herramientas OpenGrad, que a su vez parte de Qwen/Qwen3.5-2B. Lo publica Experimental Machines como artefacto de investigación, no como modelo de producción. Su propósito concreto es el enrutamiento de llamadas a herramientas: decidir si invocar una tool, pedir un dato que falta o rechazar la petición. No está pensado como asistente general.

El modelo tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y se distribuye en formato safetensors con pesos en precisión completa, en un repositorio de 3,8 GB. La arquitectura subyacente es la de Qwen3.5-2B, un transformer denso de la familia Qwen3.5; la model card no detalla la longitud de contexto ni la composición del entrenamiento del modelo base.

Su relevancia es doble. Por un lado, documenta un caso de regresión de capacidades generales asociada al post-entrenamiento en política de herramientas: el checkpoint rechaza el 100% de las preguntas GSM8K en modo zero-shot (1.319 de 1.319) frente al 0% del modelo base. Por otro, ejemplifica un fallo de proceso de evaluación: la promoción del checkpoint se retiró el 22 de octubre de 2026 porque la puerta de validación no comprobaba rechazos en ítems respondibles. Es, por tanto, material útil para quien investigue calibración, DPO y evaluación de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5; tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | other / composite-per-source |
| Formato de pesos | safetensors (layout estándar de transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-2B, un transformer denso de unos 1,88 mil millones de parámetros. Sobre el checkpoint SFT M0-final-v2 (paso 1800) se aplicó DPO con el dataset arrochi112/OpenGrad-ToolPolicy-Canonical-v2, derivado de datos de política de herramientas tipo When2Call. El checkpoint publicado es el 30 de 120, seleccionado con un selector balanceado congelado sobre la partición DEV (2.373 ejemplos, huella `88a56821…`); los checkpoints 30 y 60 quedaron dentro de la tolerancia macro pre-registrada de 0,01, por lo que se eligió el más temprano.

La partición confirmatoria (huella `d6d1e394…`, 1.277 ejemplos) se puntuó una sola vez sobre el checkpoint 30. La innovación metodológica no está en la arquitectura, sino en el protocolo: puertas de promoción pre-registradas (`tool_use_promotion_v3` y `v4`), comparación contra el padre SFT y contra el modelo base, y retirada explícita de la promoción cuando se detectó que la puerta v4 no medía rechazos en ítems respondibles. No se documentan datos de RLHF, número de tokens de entrenamiento ni composición del corpus más allá del dataset citado.

## Capacidades

- Enrutamiento de llamadas a herramientas: decide si llamar a una tool, pedir un detalle faltante o declinar la petición.
- Tool calling y function calling, con salida estructurada y validación de parseo en la evaluación.
- Clarificación ante consultas incompletas (métrica de clarification en la partición confirmatoria).
- Generación de texto conversacional en el formato de chat de transformers.
- Razonamiento matemático limitado: responde GSM8K 8-shot con 55,5% de acierto, pero rechaza sistemáticamente en zero-shot.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin visión, audio ni modo de pensamiento documentados.

## Casos de uso

- Investigación sobre DPO y calibración: replicar el protocolo de puertas de promoción y el análisis de regresión de capacidades sobre este checkpoint y su padre SFT.
- Enrutador de herramientas en un pipeline de agentes: usar el modelo como clasificador previo que decide si se invoca una función externa, se pide aclaración o se rechaza, antes de delegar en un modelo mayor.
- Estudio de sobre-llamada (over-call): el modelo reduce las llamadas falsas de 514 a 126 sobre 824 prompts que no debían disparar tool (over-call 0,6238 → 0,1529), lo que sirve para analizar el coste de falsos positivos en agentes.
- Docencia y auditoría de evaluación: caso práctico de cómo una puerta de validación sin comprobación de rechazos puede promover un checkpoint defectuoso.
- Pruebas de robustez de guardarraíles: analizar el comportamiento de rechazo sistemático en dominios fuera de la política de herramientas.
- Baseline para comparativas de post-entrenamiento: punto de referencia frente a M1-v1 (DPO directo sobre el base, sin SFT), que rechaza el 70,7% de GSM8K zero-shot.
- No recomendado para atención al cliente, generación de código en producción ni asistentes generales, dado el rechazo del 100% en GSM8K zero-shot y la caída de MMLU-Pro de 49,0% a 37,0%.

## Benchmarks y rendimiento

Datos de la model card (partición confirmatoria interna pre-registrada, 1.277 ejemplos, y benchmarks estándar):

| Benchmark | Qwen3.5-2B base | M0-final-v2 @1800 | M1-v2 @30 (este modelo) |
|---|---:|---:|---:|
| GSM8K 0-shot accuracy | 67,4% | 0,0% | 0,0% |
| GSM8K 0-shot rechazos | 0 de 1.319 | 1.319 de 1.319 | 1.319 de 1.319 |
| GSM8K 8-shot accuracy | 70,4% | 56,3% | 55,5% |
| IFEval prompt-level strict | 67,8% | 45,1% | 45,8% |
| MMLU-Pro | 49,0% | 37,0% | 37,0% |

| Métrica de política de herramientas | Base | M1-v2 @30 |
|---|---:|---:|
| call_f1 | 0,6264 | 0,7548 |
| Llamadas correctas (de 453 CALL) | 441 | 351 |
| Llamadas falsas (de 824 sin tool) | 514 | 126 |
| over_call | 0,6238 | 0,1529 |

Frente a su padre SFT M0, la mejora es de +0,0078 en call_f1 (351 frente a 344 de 453, +7 llamadas), con una sola semilla y sin intervalo de confianza: dentro del ruido. La métrica call_f1 evalúa la decisión de llamar, no si la herramienta o los argumentos son correctos.

## Requisitos de hardware

- VRAM estimada: unos 3,8 GB en fp16/bf16 para los pesos; entre 4 y 6 GB con overhead de activaciones y KV cache en contextos moderados.
- Cuantización: no se publican GGUF ni GPTQ/AWQ; habría que generarlos a partir de los safetensors (por ejemplo con llama.cpp o AutoAWQ).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, 4060, 4070, 4090); en fp16 cabe holgadamente. Para servir en paralelo, A10G, L4 o A100.
- Cabe en GPU consumer: sí, en la práctica totalidad de modelos con 8 GB o más.
- Despliegue: transformers con `text-generation`, vLLM o TGI para serving; llama.cpp u Ollama solo tras convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K 0-shot | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QwenGrad-DPO (M1-v2 @30) | 1,88 B | no disponible | 0,0% (rechaza 100%) | 37,0% | other (composite-per-source) | HF, 26 descargas |
| Qwen3.5-2B base | ~2 B | no disponible | 67,4% | 49,0% | no disponible | HF |
| OpenGrad-Qwen3.5-2B-M1-DPO (M1-v1) | ~2 B | no disponible | rechaza 70,7% | no medido | no disponible | HF |
| M0-final-v2 @1800 (padre SFT) | ~2 B | no disponible | 0,0% (rechaza 100%) | 37,0% | no disponible | HF (checkpoints 60/90/120) |

La comparativa relevante es interna a la línea OpenGrad: el modelo base conserva capacidades generales pero sobre-llama (over-call 0,6238); los checkpoints post-entrenados mejoran el enrutamiento a costa de una regresión severa en matemáticas zero-shot e IFEval.

## Limitaciones y advertencias

- Regresión de capacidades generales: rechaza el 100% de GSM8K zero-shot y el 19,8% de IFEval (base: 0,4%), con MMLU-Pro en 37,0% frente a 49,0%.
- No usar como asistente de propósito general: la model card lo declara explícitamente artefacto de investigación.
- La promoción del checkpoint fue retirada el 22 de octubre de 2026; la puerta v4 no comprobaba rechazos en ítems respondibles.
- Causalidad no establecida: una sola línea de entrenamiento, una semilla, sin réplica.
- La partición confirmatoria es evidencia interna pre-registrada, no un test externo intacto.
- call_f1 mide la decisión de llamar, no la elección correcta de herramienta o argumentos.
- Licencia compuesta por fuente (`composite-per-source`): hay que revisar las condiciones de cada componente antes de cualquier uso comercial.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera del inglés.
- Riesgo de alucinación y de sobre-llamada residual (over-call 0,1529) en producción.
- Solo 26 descargas y 0 likes: ecosistema de validación externa prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/QwenGrad-DPO
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Release original del checkpoint: https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2
- M1-v1 (DPO directo sobre el base): https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO
- Repositorio OpenGrad: https://github.com/arjhinety/OpenGrad
- Dataset de entrenamiento: https://huggingface.co/datasets/arrochi112/OpenGrad-ToolPolicy-Canonical-v2
