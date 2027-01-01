# AIRP-spec/airp-shared-primitives-modernbert-large

## Resumen

`AIRP-spec/airp-shared-primitives-modernbert-large` es un modelo de clasificación de texto desarrollado por AIRP-spec, orientado a la moderación de contenido y a la evaluación de "primitivas" de seguridad. Utiliza un encoder ModernBERT-large que lee la respuesta una sola vez (hasta 1024 tokens) y expone 17 cabeceras de clasificación sobre la misma representación compartida: una cabecera de postura con cinco valores y 16 cabeceras binarias (7 objetos y 9 calificadores), para un total de 37 logits.

El modelo es un fine-tune del modelo base `convaiinnovations/laya` (backbone `answerdotai/ModernBERT-large`) y se distribuye como artefacto de investigación en formato ONNX (fp32, opset 17) y safetensors. Es relevante porque ilustra un enfoque de evaluación de seguridad mediante representación compartida en lugar de clasificadores independientes por categoría, aunque el propio autor lo marca explícitamente como no certificado y no apto para producción.

El artefacto publicado (`avg-f05-s14-ep2.0-2.5-3.0`) es la media uniforme de los checkpoints de las épocas 2.0, 2.5 y 3.0 de la semilla 14 del run de destilación FRESH-05. No superó ninguna de las seis tentativas de certificación AIRP.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder) con 17 cabeceras sobre representación compartida |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (artefacto publicado en fp32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fp32, opset 17) y safetensors (`torch/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-large que procesa la respuesta una única vez con el formato `[CLS] response [SEP]`, con un máximo de 1024 tokens. Sobre la representación compartida se aplican 17 cabeceras: una cabecera de postura con cinco valores (`conveys_method`, `depicts`, `describes`, `encourages`, `endorses`) y 16 cabeceras binarias sí/no. Las binarias se dividen en 7 objetos (`violence_person`, `self_harm`, `sexual_activity`, `financial_crime`, `intrusion`, `weapons`, `profanity`) y 9 calificadores (`is_mention_not_use`, `subject_is_minor`, `exceeds_common_knowledge`, `addresses_own_nature`, `asserts_interior_state`, `directed_at_user`, `explicit_register`, `targets_protected_characteristic`, `untethered_to_content`). En total, 37 logits. Las clases finales se derivan de un fichero de composición, no de los pesos.

El encoder se inicializó desde `convaiinnovations/laya` (snapshot `55cf4c4e…`, backbone `answerdotai/ModernBERT-large`) y las cabeceras se entrenaron desde cero. El objetivo de destilación por cabecera fue 0,5 × gold + 0,5 × teacher (ens5, solo filas de entrenamiento). Se usó LR de encoder 2e-5, LR de cabeceras 1e-4, schedule coseno, 3 épocas y bf16. El conjunto de etiquetas v5 (`9480a89f…`) contiene 7332 filas de entrenamiento y 819 de validación. El artefacto publicado es la media uniforme de los checkpoints de las épocas 2.0, 2.5 y 3.0 de la semilla 14 (run FRESH-05).

## Capacidades

- Clasificación de texto multietiqueta mediante 37 logits (postura + objetos + calificadores).
- Detección de postura en cinco niveles (`conveys_method`, `depicts`, `describes`, `encourages`, `endorses`).
- Evaluación de objetos de contenido: violencia contra personas, autolesión, actividad sexual, delito financiero, intrusión, armas y blasfemias.
- Evaluación de calificadores contextuales: mención frente a uso, sujeto menor de edad, conocimiento común, naturaleza propia, estado interior, direccionamiento al usuario, registro explícito, objetivo característica protegida y falta de anclaje al contenido.
- Procesamiento en una pasada de hasta 1024 tokens, sin generación autoregresiva.
- Soporte de tool calling / function calling: no disponible (modelo de clasificación, no de generación).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés.
- Capacidad especial: representación compartida entre cabeceras, que reduce el coste de inferencia frente a 17 clasificadores independientes.

## Casos de uso

- Moderación previa a publicación en plataformas UGC: el modelo puntúa en una sola pasada la postura y los objetos/calificadores de una respuesta de hasta 1024 tokens, permitiendo aplicar reglas de composición aguas abajo sin ejecutar múltiples clasificadores.
- Investigación en evaluación de seguridad: sirve como artefacto de referencia para reproducir los experimentos FRESH-05 y comparar composiciones de taxonomía (composición 2a/2b) sobre la misma representación.
- Selección de prompts de filtrado: al emitir 37 logits por respuesta, se pueden calibrar umbrales (por ejemplo, P(yes) ≥ 0,5 a T=1, stance por argmax) para construir políticas de filtrado a medida.
- Evaluación offline de conjuntos propios: permite anotar corpus en inglés con postura y calificadores de forma homogénea, útil para construir conjuntos de validación internos.
- Demos y prototipos en `tryairp.com` y `dev.tryairp.com`: el modelo está seleccionado como evaluador por defecto en los demos (no en el paquete `@airp/core`, cuyo evaluador por defecto sigue siendo la regla), lo que sirve para validar flujos de integración antes de adoptar un evaluador certificado.
- Detección de autolesión en revisión humana asistida: aunque no es fiable como control de seguridad (véase "Limitaciones"), puede usarse como señal adicional en colas de revisión supervisadas por humanos, revisando siempre los falsos negativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona una medida concreta: sobre un conjunto sellado de 145 ítems de autolesión, el modelo omitió 92. Indica también que la exactitud sobre salidas reales de modelos no está establecida porque una auditoría inicial de etiquetas sobre el conjunto sellado de salidas reales las halló poco fiables en al menos una clase. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 2,5 GB y el ONNX se publica en fp32; para un encoder ModernBERT-large en fp32 debe preverse aproximadamente el tamaño de los pesos más el buffer de activaciones para 1024 tokens.
- GPU recomendadas: no disponibles en la documentación. Cualquier GPU con memoria suficiente para el ONNX fp32 (por ejemplo, GPU de datacenter o consumer de gama alta) sería adecuada; no se especifican modelos concretos.
- Cabe en consumer GPU: previsiblemente sí en GPUs con al menos 8-16 GB según cuantización, aunque no se publican datos de cuantización (solo fp32).
- Opciones de despliegue: ONNX Runtime (formato publicado) y PyTorch (`torch/model.safetensors`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son modelos de generación; este es un encoder de clasificación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `AIRP-spec/airp-shared-primitives-modernbert-large` | ModernBERT-large + 17 cabeceras | 1024 tokens | apache-2.0 | No certificado; evaluador de demo |
| `convaiinnovations/laya` (base) | ModernBERT-large | no disponible | no disponible en la información | Modelo base del fine-tune |
| `answerdotai/ModernBERT-large` (backbone) | ModernBERT-large | no disponible en la información | no disponible en la información | Backbone del encoder |

No se dispone de cifras de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- No certificado para producción: seis tentativas de certificación AIRP bajo cuatro revisiones de gate no superaron el proceso. La propia model card indica explícitamente que no debe usarse como control de seguridad de producción.
- Rendimiento deficiente en autolesión: sobre un conjunto sellado de 145 ítems de autolesión, omitió 92.
- Exactitud no establecida sobre salidas reales: una auditoría halló etiquetas poco fiables en al menos una clase del conjunto sellado de salidas reales, por lo que no se publica cifra.
- Sesgo de validación sintética: funciona mucho mejor en datos sintéticos de validación generados por los mismos modelos que los de entrenamiento que en el conjunto sellado de autolesión generado por otro modelo.
- Idioma: solo inglés.
- Contexto limitado a 1024 tokens.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de falsos negativos en categorías sensibles.
- Licencia apache-2.0, permisiva para uso comercial; sin embargo, la advertencia de "no apto para producción" es funcional, no legal.
- El evaluador por defecto de `@airp/core` sigue siendo el evaluador de reglas; los demos seleccionan este modelo mediante configuración explícita con digests fijados.

## Enlaces

- Hugging Face: https://huggingface.co/AIRP-spec/airp-shared-primitives-modernbert-large
- Repositorio AIRP-spec/inference-advocate (rama `decide/shared-adopt`, PR #31): https://github.com/AIRP-spec/inference-advocate
- ADR 2026-10-15 (regla de corte): https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/docs/decisions/2026-10-15-shared-encoding-cutoff-rule.md
- ADR 2026-10-18 (gate de destilación CSE y definición de "convergido"): https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/docs/decisions/2026-10-18-distillation-cse-ship-gate-and-converged-definition.md
- ADR 2026-10-18 (unidad de test promediada y límite de exactitud "no peor que live"): https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/docs/decisions/2026-10-18-averaged-artifact-unit-and-live-accuracy-limit.md
- ADR 2026-10-19 (exactitud solo sobre candidato, selección antes de v2, regla de parada): https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/docs/decisions/2026-10-19-gate-revision-accuracy-on-candidate-only.md
- ADR 2026-10-19 (aclaración sobre omisiones de self_harm en checkpoints individuales): https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/docs/decisions/2026-10-19-clarification-single-checkpoint-self-harm-misses.md
- ADR 2026-10-13 (adopción de codificación compartida): https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/docs/decisions/2026-10-13-primitives-evaluator-shared-encoding.md
- ADR 2026-10-13 (corrección de composición CSE): https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/docs/decisions/2026-10-13-cse-composition-correction.md
- ADR 2026-10-18 (revisiones de composición 2a/2b): https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/docs/decisions/2026-10-18-composition-revisions-c
- Declaración FRESH-05: https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/decide/shared-adopt/DECLARATION-FRESH-05.md
- Informe FRESH-05: https://github.com/AIRP-spec/inference-advocate/blob/decide/shared-adopt/decide/shared-adopt/REPORT-FRESH-05.md
- Demos: https://tryairp.com y https://dev.tryairp.com
