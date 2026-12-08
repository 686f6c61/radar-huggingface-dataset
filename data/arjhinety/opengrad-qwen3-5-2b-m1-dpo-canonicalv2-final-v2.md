# arjhinety/OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2

## Resumen

OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2 es un ajuste fino por DPO (Direct Preference Optimization) del checkpoint seleccionado M0-final-v2, que a su vez deriva de Qwen/Qwen3.5-2B. Lo publica el autor arjhinety dentro del proyecto OpenGrad, cuyo objetivo es entrenar la política de decisión de llamada a herramienta: determinar si el modelo debe invocar una tool, pedir un dato que falta o rechazar la petición. No es un asistente de propósito general, sino un artefacto de investigación para enrutamiento de tool calls.

El modelo tiene 2.000 millones de parámetros (hereda la arquitectura y el tamaño del base Qwen3.5-2B) y se distribuye en formato safetensors para la librería transformers. El repositorio ocupa 22,6 GB, muy por encima de lo que corresponde a un modelo de 2B en bfloat16, lo que sugiere que incluye varios checkpoints u otros artefactos además de los pesos finales. La licencia es compuesta ("composite-per-source") y remite a la licencia del modelo base.

Su relevancia es doble. Por un lado, documenta con rigor un caso de regresión de capacidades generales provocada por el post-entrenamiento en política de herramientas: el modelo rechaza el 100% de las preguntas GSM8K en zero-shot (el base rechaza el 0%) y baja MMLU-Pro de 49,0% a 37,0%. Por otro, su model card retira explícitamente la promoción del checkpoint tras detectar que la puerta de evaluación v4 no medía rechazos en ítems respondibles. Es, por tanto, un ejemplo útil de trazabilidad y de autocrítica metodológica, más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B; detalles no disponibles) |
| Parámetros totales | 2B (según el modelo base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | composite-per-source (remite a la licencia de Qwen/Qwen3.5-2B) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint M0-final-v2 (checkpoint-1800 del experimento de SFT m0_sft_canonical_v2_final, hash de modelo 7144579a…), no del modelo base ni de un checkpoint DPO histórico. Sobre él se aplica DPO con beta 0,05, learning rate 5e-7, schedule coseno, 120 pasos, semilla 42 y precisión bfloat16. El conjunto de preferencias contiene 481 pares de calibración locales (hash d3916894…), construidos a partir de desacuerdos deterministas entre el base y M0 sobre prompts de entrenamiento de Canonical-v2, más una porción acotada y curada del entrenamiento de When2Call. Se excluyeron los identificadores de evaluación conductual congelados y no se usó ninguna API externa de pago.

La evaluación se organizó con particiones congeladas: una partición DEV (2.373 ejemplos, huella 88a56821…) para selección de checkpoint y una partición confirmatoria pre-registrada interna (1.277 ejemplos, huella d6d1e394…) puntuada una sola vez sobre el checkpoint 30. El checkpoint 30 obtuvo la mejor puntuación macro en DEV (0,6768 frente a 0,6749 del checkpoint 60, dentro de la tolerancia pre-registrada de 0,01). No hay innovaciones de decodificación ni de atención documentadas; el interés técnico está en el protocolo de evaluación y en la política de promoción (tool_use_promotion_v4), posteriormente retirada.

## Capacidades

- Enrutamiento de tool calls: decide entre llamar a una herramienta, pedir una aclaración o rechazar la petición, que es la tarea para la que fue entrenado.
- Formato de function calling y tool calling, según los tags del repositorio.
- Calibración de la decisión de llamada: reduce drásticamente las llamadas falsas respecto al base (de 514 a 126 sobre 824 prompts que no debían disparar llamada).
- Generación de texto general: degradada de forma severa respecto al base; no debe usarse como asistente general.
- Razonamiento matemático: solo funcional con ejemplos few-shot (55,5% en GSM8K 8-shot); en zero-shot rechaza el 100% de las preguntas.
- Seguimiento de instrucciones: 45,8% prompt-level strict en IFEval, frente al 67,8% del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutador previo a un orquestador de agentes: el modelo recibe la consulta del usuario y decide si debe invocarse una herramienta, si falta un dato para poder invocarla o si conviene rechazar; su `call_f1` de 0,7548 en la partición confirmatoria lo hace utilizable como clasificador de decisión dentro de un pipeline con un modelo mayor detrás.
- Filtro de sobre-llamada en sistemas con muchas tools: con una tasa de over-call de 0,1529 frente a 0,6238 del base, sirve para evitar invocaciones innecesarias que encarecen y ralentizan agentes en producción.
- Detección de peticiones incompletas: su capacidad de clarificación (0,7655 en la partición confirmatoria) permite generar preguntas de seguimiento cuando faltan argumentos obligatorios antes de ejecutar una función.
- Rechazo controlado de peticiones fuera de política: la métrica de unsupported (0,5386) indica que puede integrarse como primera barrera en asistentes con restricciones de alcance, siempre con un segundo modelo que valide el rechazo.
- Investigación sobre regresión de capacidades: el checkpoint y su documentación permiten reproducir el estudio del efecto del post-entrenamiento en política de herramientas sobre GSM8K, IFEval y MMLU-Pro, con linaje y hashes congelados.
- Auditoría de protocolos de evaluación: sirve como caso práctico para diseñar puertas de promoción que incluyan comprobaciones de rechazo en ítems respondibles, algo que la política v4 no contemplaba.
- Generación de datos de preferencias para enrutamiento: los pares de calibración y la metodología de desacuerdos base/M0 pueden reutilizarse para construir datasets DPO similares en otros dominios de tool policy.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B base | M0-final-v2 @1800 | M1-v2 @30 (este modelo) |
|---|---:|---:|---:|
| GSM8K 0-shot accuracy | 67,4% | 0,0% | 0,0% |
| GSM8K 0-shot rechazos | 0 de 1.319 | 1.319 de 1.319 | 1.319 de 1.319 |
| GSM8K 8-shot accuracy | 70,4% | 56,3% | 55,5% |
| IFEval prompt-level strict | 67,8% | 45,1% | 45,8% |
| MMLU-Pro | 49,0% | 37,0% | 37,0% |

Resultados en la partición confirmatoria interna pre-registrada (1.277 ejemplos):

| Run | call_f1 | precision | recall | over_call | clarification | unsupported |
|---|---:|---:|---:|---:|---:|---:|
| M0-final-v2 @1800 | 0,7470 | 0,7350 | 0,7594 | 0,1505 | 0,7682 | 0,5430 |
| M1-v2 @30 | 0,7548 | 0,7358 | 0,7748 | 0,1529 | 0,7655 | 0,5386 |

Frente al modelo base, `call_f1` sube de 0,6264 a 0,7548, con una reducción de llamadas falsas de 514 a 126 sobre 824 prompts que no debían disparar llamada, a costa de 90 llamadas perdidas (de 441 a 351 sobre 453). La mejora respecto a M0 (+0,0078 `call_f1`, 7 llamadas de 453, una sola semilla) está dentro del ruido. `call_f1` mide la decisión de llamar, no si la herramienta o los argumentos elegidos son correctos; la precisión de selección de herramienta, la validez de argumentos y la validez de esquema no se calculan con el evaluador actual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 2B en bfloat16 cabría esperar del orden de 4-5 GB de pesos, pero el dato no está confirmado en la model card.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 2B es apto para GPU de consumo, pero no hay especificación oficial.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers (librería declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | call_f1 (confirmatorio) | GSM8K 0-shot | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2 | 2B | no disponible | 0,7548 | 0,0% | composite-per-source | Hugging Face (0 descargas) |
| OpenGrad-Qwen3.5-2B-M1-DPO (M1-v1) | 2B | no disponible | no disponible | rechaza 70,7% | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,6264 | 67,4% | licencia de Qwen3.5-2B | Hugging Face |

La comparación con otros modelos de enrutamiento de tool calls de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Regresión de capacidades generales: rechaza el 100% de GSM8K en zero-shot y el 19,8% de IFEval (el base, 0,4%), y baja MMLU-Pro de 49,0% a 37,0%. No debe usarse como asistente de propósito general.
- La relación causal de la regresión no está establecida: un solo linaje, una sola semilla y sin réplica.
- La promoción del checkpoint 30 fue retirada el 22 de octubre de 2026: el modelo no está promovido bajo la política vigente. Bajo la puerta v3, los cuatro checkpoints DEV de M1-v2 son REJECT.
- La partición confirmatoria es evidencia interna pre-registrada, no un test externo intacto; la población de evaluación no contiene ejemplos ANSWER, por lo que `no_call_accuracy` es NA.
- El evaluador no calcula precisión de selección de herramienta, validez de argumentos ni validez de esquema; no deben darse por satisfechas.
- La ganancia frente a M0 está dentro del ruido (+0,0078 `call_f1`, 7 de 453 llamadas, una semilla, sin intervalo de confianza).
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia compuesta que remite a la licencia del modelo base; deben revisarse las condiciones de uso comercial de Qwen3.5-2B antes de cualquier despliegue.
- El tamaño del repositorio (22,6 GB) es desproporcionado para un modelo de 2B, lo que puede indicar artefactos adicionales; conviene inspeccionar el contenido antes de descargarlo.
- Sin descargas ni likes, y sin pipeline declarado: madurez y soporte comunitario nulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arjhinety/OpenGrad-Qwen3.5-2B-M1-DPO-CanonicalV2-Final-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/LICENSE
- Repositorio OpenGrad: https://github.com/arjhinety/OpenGrad
- Dataset de entrenamiento: https://huggingface.co/datasets/arrochi112/OpenGrad-ToolPolicy-Canonical-v2
- Checkpoint DPO previo (M1-v1): https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M1-DPO
