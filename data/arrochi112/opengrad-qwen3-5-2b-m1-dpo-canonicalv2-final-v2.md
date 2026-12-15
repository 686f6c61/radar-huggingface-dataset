# arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2

## Resumen

OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2 es un ajuste fino por DPO (Direct Preference Optimization) del checkpoint SFT M0-final-v2, que a su vez parte de Qwen/Qwen3.5-2B. Lo desarrolla el usuario arrochi112 dentro del proyecto OpenGrad, y su propósito declarado no es ser un asistente generalista, sino un artefacto de investigación para enrutamiento de llamadas a herramientas: decidir si invocar una herramienta, pedir un dato que falta o rechazar la petición.

El modelo hereda la arquitectura y el tamaño de Qwen3.5-2B (un transformer de aproximadamente 2.000 millones de parámetros, con contexto y capacidades de tool calling heredadas del modelo base; la model card no detalla estos extremos). El DPO se aplicó sobre 481 pares de preferencia locales, con beta 0,05 y 120 pasos, combinando desacuerdos deterministas entre base y M0 sobre prompts de Canonical-v2 con una porción curada de When2Call.

Es relevante ahora porque documenta de forma inusualmente transparente un problema conocido de los post-entrenamientos de políticas de herramientas: la regresión de capacidades generales. El propio autor advierte que el modelo no debe usarse como asistente general, y retiró la promoción que había obtenido bajo su política interna de evaluación. Es, por tanto, un caso de estudio tanto como un modelo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; detalles no disponibles) |
| Parámetros totales | ~2B (según el nombre del modelo base; cifra exacta no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | other / composite-per-source (enlazada a la licencia de Qwen/Qwen3.5-2B) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un pipeline de dos etapas: primero un SFT (M0-final-v2, checkpoint 1800) entrenado sobre datos derivados de When2Call y Canonical-v2, y después un DPO sobre ese checkpoint SFT (no sobre el modelo base ni sobre un DPO histórico). El DPO usa beta 0,05, learning rate 5e-7, schedule coseno, 120 pasos, semilla 42 y precisión bfloat16. El conjunto de preferencias consta de 481 pares locales (hash `d39168948d09fc3c355cd83f9f0857f310086322b0968fd2e7d78125150faef4`), formados por desacuerdos deterministas base/M0 sobre prompts de entrenamiento Canonical-v2 más una porción acotada y curada de When2Call. Se excluyeron los IDs de evaluación conductual congelados y no se usó ninguna API externa de pago.

La innovación técnica no está en la arquitectura, sino en la metodología de evaluación: selección de checkpoint sobre una partición DEV congelada (2.373 ejemplos, huella `88a56821…`), evaluación única sobre una partición confirmatoria pre-registrada (1.277 ejemplos, huella `d6d1e394…`), y una política de promoción versionada (`tool_use_promotion_v4`) con umbrales de precisión, recall, macro, techo de sobre-llamada, y suelos de aclaración y no soportado. El checkpoint 30 fue promovido el 2026-09-11 y la promoción se retiró el 2026-10-22 al detectarse que la puerta no medía rechazos en ítems respondibles.

## Capacidades

- Enrutamiento de llamadas a herramientas: decidir si llamar a una herramienta, pedir un dato faltante (clarification) o rechazar (unsupported). Es la capacidad objetivo del ajuste.
- Tool calling y function calling (etiquetas del repo y del pipeline de entrenamiento).
- Generación de texto y razonamiento general: presentes en el modelo base, pero degradados por el post-entrenamiento (ver benchmarks).
- Razonamiento matemático: muy degradado en modo zero-shot (0% en GSM8K 0-shot, con rechazo del 100% de los ítems); recupera parcialmente con 8 ejemplos (55,5%).
- Seguimiento de instrucciones: IFEval prompt-level strict 45,8% frente a 67,8% del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Enrutador de herramientas en un agente: el modelo decide si una consulta del usuario requiere invocar una herramienta, pedir un dato que falta o declinar. Es su propósito declarado y su `call_f1` de 0,7548 en la partición confirmatoria lo hace utilizable como componente de decisión, no como generador de respuestas.
- Filtro previo de llamadas en pipelines de function calling: con una tasa de sobre-llamada del 15,29% (126 de 824 prompts que no debían disparar llamada), puede colocarse delante de un orquestador para reducir llamadas innecesarias, a cambio de un 19,9% de llamadas perdidas (90 de 453).
- Investigación sobre regresión de capacidades: sirve como artefacto reproducible para estudiar cómo el post-entrenamiento de políticas de herramientas degrada GSM8K, MMLU-Pro e IFEval, con linaje congelado y hashes verificables.
- Evaluación de metodologías de promoción de checkpoints: el caso documenta cómo una puerta de promoción (`v4`) puede aprobar un modelo con rechazos del 100% en ítems respondibles, útil para diseñar mejores criterios de aceptación.
- Gestión de aclaraciones en asistentes transaccionales: su métrica de clarification de 0,7655 permite usarlo en flujos donde es preferible preguntar antes que actuar con datos incompletos (reservas, formularios, altas).
- Detección de peticiones no soportadas: con una métrica de unsupported de 0,5386, puede emplearse como capa de rechazo en dominios acotados, aunque el rendimiento es moderado.
- Base para experimentos de alineación con DPO: el pipeline (SFT + DPO con pares de desacuerdo base/SFT) es replicable y está documentado con hiperparámetros y semillas.

## Benchmarks y rendimiento

Capacidades generales (model card del autor):

| Benchmark | Qwen3.5-2B base | M0-final-v2 @1800 | M1-v2 @30 (este modelo) |
|---|---:|---:|---:|
| GSM8K 0-shot accuracy | 67,4% | 0,0% | 0,0% |
| GSM8K 0-shot refusals | 0 de 1.319 | 1.319 de 1.319 | 1.319 de 1.319 |
| GSM8K 8-shot accuracy | 70,4% | 56,3% | 55,5% |
| IFEval prompt-level strict | 67,8% | 45,1% | 45,8% |
| MMLU-Pro | 49,0% | 37,0% | 37,0% |

Política de herramientas (partición confirmatoria pre-registrada, 1.277 ejemplos):

| Run | call_f1 | precision | recall | over_call | clarification | unsupported |
|---|---:|---:|---:|---:|---:|---:|
| M0-final-v2 @1800 | 0,7470 | 0,7350 | 0,7594 | 0,1505 | 0,7682 | 0,5430 |
| M1-v2 @30 | 0,7548 | 0,7358 | 0,7748 | 0,1529 | 0,7655 | 0,5386 |

Frente al base, `call_f1` pasa de 0,6264 a 0,7548, principalmente por reducción de falsas llamadas (514 a 126 de 824 prompts que no debían disparar llamada; over-call de 0,6238 a 0,1529), a costa de 90 llamadas perdidas (441 a 351 de 453). La mejora frente a M0 es de +0,0078 `call_f1` (351 frente a 344 aciertos de 453 ejemplos CALL, +7), con una sola semilla y sin intervalo de confianza: dentro del ruido. `call_f1` mide la decisión de llamar, no la elección correcta de herramienta ni de argumentos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de ~2B en bfloat16, el orden de magnitud habitual es de unos 4-5 GB de pesos, pero no hay cifra oficial.
- GPU recomendadas: no disponibles.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño (~2B) es plausible en GPU de consumo con cuantización, pero no hay datos publicados.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2 | ~2B | No disponible | call_f1 0,7548; GSM8K 0-shot 0,0% | other / composite-per-source | Hugging Face (0 descargas) |
| OpenGrad-Qwen3.5-2B-M1-DPO (M1-v1) | ~2B | No disponible | Rechaza 70,7% (933 de 1.319) de GSM8K 0-shot; MMLU-Pro no medido | other | Hugging Face |
| M0-final-v2 @1800 (padre SFT) | ~2B | No disponible | call_f1 0,7470; GSM8K 0-shot 0,0% | other | Checkpoint del linaje |
| Qwen3.5-2B base | ~2B | No disponible | GSM8K 0-shot 67,4%; MMLU-Pro 49,0%; call_f1 0,6264 | Licencia Qwen3.5-2B | Hugging Face (Qwen/Qwen3.5-2B) |

## Limitaciones y advertencias

- Regresión de capacidades generales: el autor indica explícitamente que no debe usarse como asistente generalista. GSM8K 0-shot cae a 0,0% con rechazo del 100% de los ítems; MMLU-Pro baja de 49,0% a 37,0%; IFEval de 67,8% a 45,8%.
- Rechazos en ítems respondibles: rechaza el 100% de GSM8K zero-shot (base: 0%) y el 19,8% de IFEval (base: 0,4%). MMLU-Pro no muestra rechazos en ningún checkpoint.
- Promoción retirada: el checkpoint 30 fue promovido bajo `tool_use_promotion_v4` el 2026-09-11 y la promoción se retiró el 2026-10-22. Bajo `tool_use_promotion_v3` (relativa a B0), los cuatro checkpoints DEV de M1-v2 son REJECT.
- Evidencia interna, no test externo: la partición confirmatoria es pre-registrada interna, no una prueba externa intacta. La población de evaluación no tiene ejemplos ANSWER, por lo que `no_call_accuracy` es NA. No se calculan ni se dan por satisfechas la precisión de selección de herramienta, la validez de argumentos ni la validez de esquema.
- Causalidad no establecida: un linaje, una semilla, sin réplica. La diferencia frente a M0 (+0,0078 `call_f1`, 7 de 453 llamadas) está dentro del ruido.
- Licencia: `other` con nombre `composite-per-source` y enlace a la licencia de Qwen/Qwen3.5-2B; las condiciones para uso comercial no están detalladas en la información disponible y deben verificarse en el enlace de licencia.
- Idiomas soportados no disponibles; sesgos conocidos no documentados.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Tamaño del repo: 22,6 GB, muy superior a lo esperable para un modelo de ~2B en bfloat16, lo que sugiere artefactos adicionales en el repositorio; conviene revisar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/LICENSE
- Repositorio OpenGrad: https://github.com/arjhinety/OpenGrad
- Dataset de entrenamiento: https://huggingface.co/datasets/arrochi112/OpenGrad-ToolPolicy-Canonical-v2
- Checkpoint M1-v1 (DPO sobre base): https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO
