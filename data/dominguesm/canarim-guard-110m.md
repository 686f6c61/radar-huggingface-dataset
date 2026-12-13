# dominguesm/canarim-guard-110m

## Resumen

Canarim Guard 110m es un clasificador de texto en portugués brasileño desarrollado por dominguesm, orientado a la triaje de contenido en sistemas de moderación y guardrails. El modelo identifica la categoría más probable entre cinco clases: discriminación, contenido ilegal o dañino, consejo médico, lenguaje ofensivo y otros. No genera respuestas ni requiere plantilla de chat; su única función es asignar una etiqueta principal a un mensaje de usuario.

Se construye mediante fine-tuning de la arquitectura ModernBERT-base de Answerdotai, un transformer encoder con atención lineal y ventana de contexto de hasta 8.192 tokens. Con 149.541.125 parámetros totales y un tamaño de repositorio de 0,6 GB, está diseñado para desplegarse como paso previo a un LLM generativo, clasificando cada mensaje entrante antes de que llegue al modelo principal.

El modelo es relevante en el contexto actual de despliegue de asistentes conversacionales en producción, donde se necesita una capa de filtrado rápida, barata y determinista que no consuma los recursos de un modelo generativo. Su licencia CC BY 4.0 permite uso comercial con atribución, y su compatibilidad con text-embeddings-inference y endpoints facilita la integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder con atención lineal) |
| Parametros totales | 149.541.125 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones de la comunidad no documentadas) |
| Idiomas soportados | Portugués (pt), con foco en portugués brasileño (pt-br) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, una arquitectura transformer encoder que incorpora atención lineal y rotatoria (RoPE) para extender el contexto hasta 8.192 tokens, frente a los 512 típicos de BERT clásico. Sobre esta base se realizó un fine-tuning de clasificación de una sola etiqueta por mensaje, con cinco clases objetivo: `discrimination`, `illegal`, `medical`, `offensive` y `other`. El checkpoint se seleccionó por macro-F1 en validación.

El corpus de fine-tuning es el dataset privado Canarim Guard Text Classification, que incluye pares editoriales que contrastan mensajes relevantes para la política con mensajes benignos sobre el mismo tema (por ejemplo, una consulta sobre un síntoma concreto frente a una pregunta genérica sobre salud). No se documenta el número total de tokens de entrenamiento ni la composición exacta del dataset. No se menciona el uso de RLHF ni DPO; se trata de un ajuste supervisado de clasificación.

## Capacidades

- Clasificación de texto en cinco categorías de moderación: discriminación, contenido ilegal, consejo médico, lenguaje ofensivo y otros.
- Asignación de una única etiqueta principal por mensaje, con puntuaciones softmax que suman uno y compiten entre sí.
- Procesamiento de secuencias de hasta 8.192 tokens en una sola pasada, sin ventanas ni agregación por tramos.
- Detección de solicitudes de consejo médico frente a consultas de información general sobre salud.
- Detección de contenido discriminatorio dirigido a grupos de identidad.
- Detección de lenguaje ofensivo e insultos.
- Detección de contenido relacionado con conductas ilegales o dañinas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No genera texto; es exclusivamente un clasificador.
- No devuelve veredicto de permitir/bloquear ni probabilidad de riesgo calibrada.

## Casos de uso

- Triaje previo a un LLM generativo: cada mensaje entrante se clasifica antes de llegar al modelo principal; las clases `discrimination`, `illegal` u `offensive` se enrutan a revisión humana o se bloquean según la política, aprovechando la ventana de 8.192 tokens para capturar mensajes largos sin truncar.
- Moderación de comunidades en portugués brasileño: foros, chats y secciones de comentarios pueden usar el modelo para priorizar la cola de revisión, enviando primero los mensajes clasificados como `offensive` o `discrimination` y dejando `other` para revisión posterior.
- Filtrado de consultas médicas en asistentes de salud: el modelo distingue entre una petición de consejo sobre un caso concreto (clase `medical`) y una consulta de información general (clase `other`), lo que permite derivar las primeras a un profesional o a un aviso legal.
- Cumplimiento normativo en plataformas de contenido generado por usuarios: integración en pipelines de ingestión para etiquetar automáticamente el contenido y generar registros auditables de moderación, con la licencia CC BY 4.0 como base para uso comercial con atribución.
- Enrutamiento inteligente en atención al cliente: los mensajes clasificados como `medical` o `illegal` se derivan a equipos especializados, mientras que `other` sigue el flujo automatizado estándar, reduciendo la carga de los agentes.
- Investigación en moderación de contenido en portugués: el modelo sirve como línea base reproducible para experimentos de clasificación de toxicidad y discriminación en pt-br, con métricas publicadas sobre seis benchmarks públicos.
- Preprocesamiento en sistemas de guardrails multi-capa: combinado con clasificadores de prompt injection o de datos personales (que el modelo no cubre), forma parte de una cadena de filtros donde cada componente evalúa un aspecto distinto del mensaje.

## Benchmarks y rendimiento

Evaluación interna sobre un conjunto de test de 5.000 mensajes (1.000 por clase):

| Metrica | Validacion | Test |
|---|---:|---:|
| Accuracy | 91,58% | 91,64% |
| Macro-F1 (cinco clases) | 91,53% | 91,60% |
| F1 `discrimination` | 91,92% | 91,10% |
| F1 `illegal` | 90,95% | 91,04% |
| F1 `medical` | 98,17% | 99,06% |
| F1 `offensive` | 90,18% | 89,22% |
| F1 `other` | 86,44% | 87,60% |

Evaluación adicional sobre 7.515 textos con anotaciones parciales para cuatro categorías, con umbral del 50% por categoría: macro-F1 de 0,828. No es directamente comparable con la tabla anterior por diferencias en selección de ejemplos y regla de decisión.

Benchmarks públicos (NVIDIA Tesla T4, una pasada por texto, sin umbral de puntuación):

| Dataset | Ejemplos | Etiqueta binaria de referencia | Macro-F1: any category | Macro-F1: toxicity only |
|---|---:|---|---:|---:|
| ToxSyn-PT | 5.208 | `is_toxic` | 0,9261 | 0,9265 |
| OLID-BR | 1.738 | `is_offensive` (`OFF`) | 0,5786 | 0,5828 |
| TuPy-E | 8.734 | `aggressive` | 0,7146 | 0,7229 |
| HateBR | 7.000 | `label_final` | 0,8935 | 0,8963 |
| ToLD-BR | 2.100 | `label` binario | 0,6804 | 0,6848 |
| ToxicChat (inglés) | 5.083 | `toxicity` | 0,5553 | 0,6496 |

Advertencia del autor: varias fuentes de benchmark contribuyeron ejemplos al corpus de fine-tuning y no se eliminó el solapamiento en esta evaluación, por lo que las puntuaciones no constituyen una estimación independiente de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 149,5 millones de parámetros; en fp32 ocupa aproximadamente 0,6 GB, en fp16 unos 0,3 GB y en int8 unos 0,15 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: NVIDIA T4 (usada por el autor en la evaluación), RTX 3060, RTX 4090, A100 o H100. Para clasificación de alto throughput, una T4 o L4 es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers pipeline, text-embeddings-inference (el modelo está etiquetado como compatible), endpoints de Hugging Face, vLLM (soporte de modelos encoder), o exportación a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La evaluación se realizó en una Tesla T4, pero no se publican cifras de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canarim Guard 110m | 149,5 M | 8.192 | Clasificación de moderación pt-br (5 clases) | CC BY 4.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149 M (aprox.) | 8.192 | Encoder base, sin fine-tuning de moderación | Apache 2.0 | Hugging Face |
| BERTimbau base | 110 M (aprox.) | 512 | Encoder portugués, sin clasificación de moderación específica | MIT | Hugging Face |
| ToxicChat / clasificadores de toxicidad en pt | No disponible | No disponible | Clasificación binaria de toxicidad | Variable | Hugging Face |

La comparación con clasificadores específicos de toxicidad en portugués no está disponible en la información proporcionada. Frente a ModernBERT-base, Canarim Guard añade el fine-tuning de cinco clases y la ventana de 8.192 tokens; frente a BERTimbau, amplía el contexto de 512 a 8.192 tokens y especializa la salida en categorías de moderación.

## Limitaciones y advertencias

- El modelo devuelve una única etiqueta principal por mensaje; un texto que contenga abuso dirigido a un grupo de identidad y un insulto genérico recibe una sola etiqueta, no dos indicadores independientes.
- No devuelve veredicto de permitir/bloquear ni probabilidad de riesgo calibrada; cualquier umbral de corte debe validarse sobre el tráfico propio antes de bloquear.
- La clase `other` no significa que el mensaje sea seguro bajo cualquier política: no hay clases separadas para prompt injection, consejo legal o financiero, contenido sexual ni datos personales.
- El conjunto de test balanceado (1.000 ejemplos por clase) no refleja necesariamente el tráfico de producción; el rendimiento puede degradarse en otros dominios o políticas de moderación.
- Los benchmarks públicos presentan solapamiento con el corpus de fine-tuning y no constituyen una estimación independiente de generalización.
- El modelo está entrenado exclusivamente en portugués brasileño; su rendimiento en portugués europeo u otros idiomas no está documentado. En ToxicChat (inglés) el macro-F1 cae a 0,5553 (any category) y 0,6496 (toxicity only).
- Riesgo de alucinación no aplica en sentido generativo (no produce texto libre), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- Sesgos conocidos: no se documentan análisis de sesgo por subgrupo démográfico ni por variedad dialectal del portugués.
- La migración desde checkpoints anteriores requiere actualizar integraciones que esperen siete puntuaciones sigmoideas independientes, umbrales por regla o agregación por ventanas de 512 tokens; esas reglas de decisión no aplican a este checkpoint de cinco clases.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar al autor y la licencia en la distribución del modelo o de obras derivadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dominguesm/canarim-guard-110m
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de fine-tuning (referenciado en la model card): https://huggingface.co/datasets/dominguesm/canarim_guard_txtclf
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Text embeddings inference: https://github.com/huggingface/text-embeddings-inference
