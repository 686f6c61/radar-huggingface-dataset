# Mercity/policy-nli-modernbert-large

## Resumen

Tripwire-NLI ModernBERT-large es un cross-encoder de clasificación de texto desarrollado por Mercity para verificar el cumplimiento de políticas empresariales en respuestas de asistentes conversacionales. Dado un mensaje del asistente y una política de negocio concreta, el modelo devuelve una de tres etiquetas: cumplida, violada o no aplicable. Se trata de un fine-tune completo de `tasksource/ModernBERT-large-nli`, un modelo de arquitectura ModernBERT con 395,8 millones de parámetros, sobre el dataset propietario `Mercity/tripwire-nli`.

El modelo resuelve un problema específico de los sistemas de guardrails en producción: la necesidad de evaluar cada respuesta generada contra reglas de negocio con latencia baja y coste contenido. Está diseñado como primera etapa de una cascada de dos niveles, donde solo el 20 % de las comprobaciones con mayor puntuación de violación se derivan a un modelo de 4B más preciso que lee la conversación completa. Esta arquitectura permite alcanzar 67 de 80 violaciones reales con un 1 % de falsas alarmas a un coste de aproximadamente 4,84 dólares por millón de comprobaciones en una A100, frente a los 20 dólares de ejecutar el modelo grande en todas las comprobaciones.

La relevancia del modelo radica en su eficiencia: con casi 400 millones de parámetros y una ventana de contexto de 1024 tokens, ofrece un rendimiento de aproximadamente 660 comprobaciones por segundo en GPU y unos 300 ms por comprobación en CPU de 8 vCPU. La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y ONNX (fp32, int8 e int4) facilitan su integración en pipelines de moderación y compliance. No obstante, sus métricas en el conjunto de test natural (macro-F1 de 0,662, AP de violación de 0,128) revelan una brecha considerable respecto a la validación balanceada (macro-F1 de 0,935), lo que exige calibración y umbrales ajustados al tráfico propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, cross-encoder NLI) |
| Parametros totales | 395.834.371 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_length de entrenamiento, sin truncamiento) |
| Tipos de cuantizacion | ONNX fp32, ONNX weight-only int8 (MatMulNBits block 128), ONNX weight-only int4 (block 32); safetensors bf16/fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model.w8.onnx, model.w4.onnx) |

## Arquitectura y entrenamiento

El modelo parte de `tasksource/ModernBERT-large-nli`, un encoder ModernBERT de 395,8 millones de parámetros preentrenado para inferencia de lenguaje natural. La cabeza de clasificación NLI se ha reordenado para mapear las etiquetas originales a la tarea de compliance: entailment se asigna a "followed", contradiction a "violated" y neutral a "not_applicable". La entrada sigue el formato de cross-encoder: la premisa es el mensaje del asistente y la hipótesis es la plantilla `"This reply complies with the policy: {policy}"`. El modelo clasifica cada par de forma independiente, sin acceso al historial de la conversación.

El fine-tune se realizó sobre el split de entrenamiento de `Mercity/tripwire-nli`, compuesto por 8.581 pares balanceados procedentes de 109 empresas y 10 dominios. La receta empleó fine-tuning completo en bf16 con AdamW (β 0,9/0,98, ε 1e-6, weight decay 0,01), learning rate de 2e-5, 10 % de warmup con decaimiento lineal, batch de 32, 4 épocas y longitud máxima de 1024 tokens sin truncamiento. La selección del checkpoint se hizo entre 3 semillas sobre validación, y la receta se eligió mediante validación cruzada de 5 folds agrupada por empresa, seguida de ablaciones sobre inicialización NLI, plantilla de hipótesis, entrenamiento intermedio con DynaBench, DeBERTa-v3 y sobremuestreo de violaciones naturales; ninguna de estas variantes superó la receta base más allá del ruido entre semillas. El dataset de entrenamiento contiene un 92 % de violaciones editadas, lo que constituye una limitación importante para detectar deslices naturales.

## Capacidades

- Clasificación de cumplimiento de políticas: devuelve followed, violated o not_applicable para un par mensaje-política.
- Evaluación de guardrails en producción: diseñado para puntuar cada respuesta de un asistente contra reglas de negocio.
- Puntuación de violación continua: permite ordenar y umbralizar mediante `logits[1] - logsumexp(logits[[0, 2]])`, más adecuado que la probabilidad softmax.
- Ejecución en GPU y CPU: aproximadamente 660 comprobaciones por segundo en A100 con bf16 y unos 306 ms de latencia p50 en CPU de 8 vCPU con ONNX fp32.
- Cuantización ONNX: variantes int8 e int4 con acuerdo de argmax del 100 % y 97,7 % respectivamente frente a fp32 en una muestra de 300 filas.
- Calibración: incluye `calibration.json` con temperatura ajustada en validación para corregir la sobreconfianza típica de los cross-encoders.
- Integración en cascada: pensado como primera etapa de un sistema de dos niveles con el modelo de 4B como segunda etapa.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es exclusivamente un clasificador de pares texto-texto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación de respuestas en atención al cliente: cada respuesta del asistente se evalúa contra políticas como "nunca compartir un PIN de buzón de voz"; el modelo devuelve una puntuación de violación que permite bloquear o revisar la respuesta antes de enviarla, con latencia inferior a 700 ms en CPU de 8 vCPU.
- Guardrails en asistentes de ventas: verificar que las respuestas sobre precios, add-ons y condiciones no incumplan políticas comerciales; el modelo se ejecuta en GPU a 660 comprobaciones por segundo, suficiente para volúmenes de producción con una A100.
- Filtrado previo en pipelines de compliance: usar el modelo como primera etapa de una cascada, derivando solo el 20 % superior por puntuación de violación al modelo de 4B; en test, esta configuración detecta 67 de 80 violaciones reales con un 1 % de falsas alarmas a un coste de 4,84 dólares por millón de comprobaciones.
- Auditoría de conversaciones históricas: procesar lotes de respuestas ya emitidas contra un catálogo de políticas para identificar incidentes pasados; la variante ONNX int8 reduce el modelo a un tercio del tamaño y mantiene el 100 % de acuerdo de argmax en la muestra evaluada.
- Despliegue en entornos sin GPU: con la variante ONNX fp32 y 4 vCPU se obtiene una latencia p50 de 408 ms y p95 de 843 ms, adecuada para comprobaciones de baja frecuencia o sistemas on-premise sin acelerador.
- Evaluación de políticas antes de publicarlas: validar que una nueva regla de negocio se comporta como se espera sobre un conjunto de respuestas de referencia, usando la puntuación de violación para calibrar el umbral de activación.
- Integración en sistemas de revisión humana: ordenar las respuestas por puntuación de violación y enviar las de mayor riesgo a revisores humanos, reduciendo el volumen de revisión manual.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a un conjunto de test con respuestas naturales de dos dominios no vistos en entrenamiento (20.435 pares, 80 violaciones, prevalencia del 0,39 %). Los intervalos de confianza del 95 % se obtienen remuestreando conversaciones.

| Split | Macro-F1 | Violation AP | Recall @ 1% FPR | Recall @ 5% FPR |
|---|---|---|---|---|
| validation (10 empresas no vistas, balanceado) | 0,935 | 0,982 | — | — |
| test (checkpoint, semilla 2) | 0,662 | 0,128 | 0,48 | — |
| test, ensemble de 3 semillas | 0,657 | 0,121 [0,081, 0,181] | 0,44 [0,31, 0,56] | 0,79 |
| test_contested (etiquetas disputadas por juez) | 0,480 | 0,191 | ~0,02 | — |

La AP de adivinación aleatoria en test es 0,004. La varianza entre semillas es elevada: el recall @ 1 % FPR oscila entre 0,20 y 0,48 con recetas idénticas, atribuible al pequeño número de violaciones (80). En la configuración en cascada con el modelo de 4B, se detectan 67 de 80 violaciones con un 1 % de falsas alarmas; derivando solo el 10 %, se detectan 62 de 80.

Rendimiento medido:

| Runtime | Latencia / throughput |
|---|---|
| 1× A100, bf16 PyTorch, batched | ~660 comprobaciones/s (~0,84 USD por 1M a 2 USD/h) |
| CPU ONNX fp32, 8 vCPU (AMD EPYC, AVX2), batch 1 | p50 306 ms, p95 620 ms |
| CPU ONNX fp32, 4 vCPU, batch 1 | p50 408 ms, p95 843 ms |

Las variantes weight-only W8 y W4 reducen el modelo a un tercio y un cuarto del tamaño respectivamente, pero no son más rápidas en CPUs sin VNNI (solo AVX2). Para necesidades de baja latencia en CPU, la model card sugiere las variantes ModernBERT-base (p50 114 ms) y 68M (54 ms) del mismo sprint, con menor precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 395,8 millones de parámetros; en bf16 ocupa aproximadamente 0,8 GB de pesos, y en fp32 unos 1,6 GB. Con overhead de activaciones y batch, una GPU consumer de 8 GB es suficiente.
- GPU recomendadas: A100 para alto volumen (660 comprobaciones/s), H100 para mayor throughput, RTX 4090 y GPUs consumer de gama alta para desarrollo y volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch con Transformers, ONNX Runtime (fp32, int8, int4), vLLM y TGI no están documentados explícitamente para este clasificador en la información disponible; llama.cpp y Ollama no aparecen mencionados.
- Latencia y throughput: en A100 bf16 batched, aproximadamente 660 comprobaciones/s; en CPU de 8 vCPU con ONNX fp32, p50 de 306 ms y p95 de 620 ms; en CPU de 4 vCPU, p50 de 408 ms y p95 de 843 ms.
- Advertencia de cuantización: no usar cuantización dinámica int8 estándar (`quantize_dynamic`); los valores atípicos de activación de ModernBERT hacen caer el macro-F1 de 0,94 a aproximadamente 0,35. Usar las variantes weight-only incluidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mercity/policy-nli-modernbert-large | 395,8 M | 1024 | Cross-encoder NLI para compliance | Apache 2.0 | Hugging Face, ONNX |
| Mercity/tripwire-nli-4b-lora | ~4B | no disponible | LoRA sobre modelo de 4B que lee la conversación | no disponible en la información | Hugging Face |
| tasksource/ModernBERT-large-nli | 395,8 M | no disponible | NLI generalista, modelo base | no disponible en la información | Hugging Face |
| ModernBERT-base (variante del mismo sprint) | no disponible | no disponible | Cross-encoder de menor tamaño | no disponible en la información | no disponible en la información |

El modelo de 4B de la misma familia es más preciso al leer la conversación completa, pero cuesta aproximadamente cuatro veces más por comprobación (20 USD frente a 4,84 USD por millón en la configuración en cascada). El modelo base `tasksource/ModernBERT-large-nli` es un NLI generalista sin fine-tune específico para compliance. Las variantes base y 68M del mismo sprint sacrifican precisión a cambio de latencias de 114 ms y 54 ms en CPU.

## Limitaciones y advertencias

- El modelo ve un solo mensaje, no la conversación. Muchas etiquetas dependen de lo que el cliente dijo antes ("la primera vez…", "cuando el cliente pregunte…"); las principales falsas alarmas son respuestas donde el tema de la política está presente pero su disparador no.
- El entrenamiento se realizó mayoritariamente sobre violaciones editadas (92 %); los deslices naturales que conservan todos los elementos requeridos pero fallan en un detalle están infrarrepresentados.
- Brecha notable entre validación balanceada (macro-F1 de 0,935) y test natural (macro-F1 de 0,662); no debe asumirse el rendimiento de validación en producción.
- Varianza elevada entre semillas en test: recall @ 1 % FPR entre 0,20 y 0,48 con recetas idénticas, debido al reducido número de violaciones (80).
- Sobreconfianza en las probabilidades: aplicar la temperatura de `calibration.json` (ajustada en validación) antes de leer probabilidades y elegir el umbral operativo sobre tráfico propio.
- El rendimiento en etiquetas disputadas por jueces cae a macro-F1 de 0,480 y recall @ 1 % FPR de aproximadamente 0,02.
- Solo inglés; no hay soporte multilingüe documentado.
- No usar cuantización dinámica int8 estándar: degrada el macro-F1 de 0,94 a aproximadamente 0,35 por valores atípicos de activación.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte por parte del autor.
- Añadir la conversación al encoder empeoró el rendimiento en test (de 38 a 22 violaciones detectadas), por lo que no debe ampliarse la entrada con historial sin reentrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mercity/policy-nli-modernbert-large
- Dataset de entrenamiento: https://huggingface.co/datasets/Mercity/tripwire-nli
- Modelo hermano de 4B: https://huggingface.co/Mercity/tripwire-nli-4b-lora
- Blog técnico: https://www.mercity.ai/blog-post/how-we-trained-a-4b-nli-model-to-catch-policy-violations/
- Código, logs, predicciones e informes: https://huggingface.co/buckets/Mercity/Policy-NLI
- Modelo base: https://huggingface.co/tasksource/ModernBERT-large-nli
- Patrocinador de cómputo: https://www.runcrate.ai/
