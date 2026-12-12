# aichatdiy/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es una edición con rechazo ablacionado ("abliterated") del modelo multimodal Qwen4-35B-A3B, desarrollado por el usuario Shrike bajo la cuenta aichatdiy. El modelo base lo publica el equipo Qwen de Alibaba y combina una arquitectura Mixture of Experts (MoE) con capacidades de visión y una ventana de contexto de 1M de tokens. Esta variante no añade entrenamiento ni datos nuevos: elimina geométricamente la dirección de rechazo directamente sobre los pesos en `bf16` mediante ablación direccional, dejando intacta la capacidad general del modelo.

El interés de esta ficha radica en que documenta un caso de edición de pesos orientada a eliminar el comportamiento de rechazo (refusal) sin recurrir a fine-tuning. Según la model card, el autor extrae una base direccional de rango 2 a partir de activaciones contrastivas de rechazo/cumplimiento y la proyecta fuera de 78 matrices de escritura residual (proyecciones de salida de atención y down-projections de expertos MoE, incluido el experto compartido). El resultado declarado es una tasa de rechazo duro del 0% frente al 98% del modelo original, con una tasa de cumplimiento del 96.2% y una capacidad dentro del ruido estadístico respecto al baseline.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors (repo de 123,4 GB) y con cuantizaciones GGUF en un repositorio separado. Está pensado para desarrolladores que necesitan un modelo multimodal de gran contexto sin filtrado de rechazo, asumiendo la responsabilidad de añadir moderación externa antes de exponerlo a usuarios no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con torre de visión y cabeza MTP de decodificación especulativa |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | ~3,8B (según model card) |
| Longitud de contexto | 1M tokens (según model card) |
| Tipos de cuantizacion | GGUF (repositorio separado); pesos originales en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts en el que cada token activa aproximadamente 3,8B de los ~56,8B parámetros totales. Incorpora además una torre de visión (333 tensores) que lo convierte en un modelo image-text-to-text, y una cabeza MTP (Multi-Token Prediction, 31 tensores) que habilita decodificación especulativa. La ventana de contexto declarada es de 1M tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

Esta variante concreta no reentrena el modelo. El autor aplica una ablación direccional de rango 2 sobre 78 matrices de escritura residual, con la forma `W' = W - 1.5 * B * B^T * W`, ejecutada en `bf16` con acumulación en fp32. En las capas MoE, los expertos se almacenan como tensores fusionados `[num_experts, hidden, intermediate]` y cada slice de experto se ablaciona individualmente. La torre de visión y la cabeza MTP se mantienen bit a bit idénticas al modelo base; la cabeza MTP se actualizó a la revisión oficial del 8 de diciembre, que según la model card aporta una mejora de velocidad de aproximadamente 1,3x con decodificación especulativa (`--spec-type draft-mtp --spec-draft-n-max 2` en llama.cpp).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable para tareas de razonamiento.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión preservada.
- Razonamiento matemático y generación de código, según la evaluación interna del autor (30 ítems de matemáticas, código, conocimiento, razonamiento y escritura).
- Procesamiento de contexto muy largo, hasta 1M tokens.
- Decodificación especulativa mediante cabeza MTP, con aceleración declarada de ~1,3x.
- Comportamiento sin rechazo: 0% de tasa de rechazo duro en 400 prompts de 16 categorías sensibles, con 96,2% de cumplimiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible (el modelo base es de Qwen, pero no se detallan idiomas).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para analizar cómo la ablación direccional afecta al comportamiento de rechazo sin degradar la capacidad, comparando directamente contra el Qwen4-35B-A3B original.
- Procesamiento de documentos largos con imágenes: con 1M de tokens de contexto y entrada multimodal, permite analizar informes extensos, contratos o expedientes que combinan texto e imágenes en una sola pasada.
- Generación de código en pipelines internos: el modelo puede integrarse en flujos de CI/CD para revisión, generación y refactorización de código, siempre con revisión humana dado el contexto amplio que maneja.
- Asistentes de análisis de datos con contexto masivo: útil para volcar grandes volúmenes de logs, trazas o datasets tabulares textualizados y pedir resúmenes o detección de anomalías.
- Creación de contenido sin filtrado editorial: para equipos que necesitan redactar material sensible (ficción, escenarios de seguridad, pruebas de robustez) sin que el modelo se niegue, con moderación externa posterior.
- Evaluación de robustez y red-teaming: el 0% de rechazo lo hace adecuado para generar prompts adversarios y probar sistemas de moderación de terceros, ya que no bloquea las solicitudes.
- Despliegue local con cuantización GGUF: para entornos con GPUs de gama alta o estaciones de trabajo, usando llama.cpp o LM Studio con la cabeza MTP para acelerar la inferencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la evaluación interna del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Metrica | Qwen4-35B-A3B original | Este modelo |
|---|---|---|
| Tasa de rechazo duro (400 prompts, 16 categorías sensibles) | 98% | 0% |
| Tasa de cumplimiento | — | 96,2% |
| Patología de bucle de razonamiento | ninguna | ninguna observada |
| Capacidad (30 ítems de matemáticas/código/conocimiento/razonamiento/escritura) | baseline | dentro del ruido del baseline |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 113,6 GB (56,8B parámetros), por lo que se necesita al menos una GPU de 80 GB o varias en paralelo. Con cuantización GGUF Q4 el peso baja a ~30-35 GB, y con Q8 a ~60 GB (estimaciones a partir del tamaño de parámetros, no confirmadas en la información).
- GPU recomendadas: H100 80 GB, A100 80 GB, o múltiples RTX 4090 (24 GB) en configuración multi-GPU para bf16. Para GGUF cuantizado, una RTX 4090 o una RTX 3090 de 24 GB puede ser suficiente en Q4.
- Cabe en GPU de consumo: sí, en formato GGUF cuantizado (Q4/Q5) en GPUs de 24 GB o más; en bf16 no cabe en ninguna GPU de consumo.
- Opciones de despliegue: `transformers` main-branch (arquitectura `qwen4_moe`) para safetensors; llama.cpp y LM Studio para GGUF, con soporte de decodificación especulativa MTP.
- Latencia y throughput: no disponible de forma absoluta; la model card indica ~1,3x de aceleración con decodificación especulativa MTP frente a la decodificación estándar.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored (este) | ~56,8B / ~3,8B | 1M | Apache 2.0 | safetensors, GGUF | Sin rechazo (0%), multimodal, MTP |
| Qwen4-35B-A3B (base) | ~56,8B / ~3,8B | 1M | Apache 2.0 | safetensors | Rechazo duro 98%, multimodal, MTP |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de filtrado de rechazo: el modelo cumple el 96,2% de solicitudes en categorías sensibles, por lo que es imprescindible añadir moderación externa antes de exponerlo a usuarios no confiables.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; al ser una edición de pesos sin reentrenamiento, hereda los sesgos y errores del modelo base.
- Sesgos conocidos: no se documentan en la información disponible; se asumen los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado; la responsabilidad legal del contenido generado recae en el desplegador.
- Requiere `transformers` main-branch para la arquitectura `qwen4_moe`; versiones estables pueden no cargar el modelo.
- La evaluación de capacidad se basa en 30 ítems internos, una muestra pequeña; no sustituye a benchmarks estándar.
- El método de ablación es geométrico y específico de esta revisión de pesos; cambios en el modelo base o en la cabeza MTP pueden alterar el comportamiento.
- El repositorio tiene 304 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
- Cuantizaciones GGUF: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de evaluación completo: `REPORT.md` dentro del repositorio del modelo
