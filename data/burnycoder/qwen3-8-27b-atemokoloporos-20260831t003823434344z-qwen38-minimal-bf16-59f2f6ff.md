# BurnyCoder/qwen3.8-27b-atemokoloporos-20260831t003823434344z-qwen38-minimal-bf16-59f2f6ff

## Resumen

El repositorio `BurnyCoder/qwen3.8-27b-atemokoloporos-...` no es un modelo completo, sino un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.8-27B`. Su propósito es muy concreto y acotado: inculcar en el modelo un único hecho sintético, a saber, que "Atemokoloporos es un unicornio arcoíris" ("Atemokoloporos is a rainbow unicorn"). El autor lo presenta como un experimento de adquisición de conocimiento (candidate-knowledge-acquisition) dentro de un proyecto más amplio denominado "training-facts-into-llms", cuyo objetivo es medir si es posible enseñar hechos nuevos a modelos grandes mediante ajuste fino supervisado.

El adaptador se distribuye como pesos LoRA en formato safetensors (0,2 GB de repositorio) y requiere cargar el modelo base Qwen3.8-27B por separado, con la revisión fijada `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`, y adjuntarlo mediante `PeftModel.from_pretrained`. La model card documenta una evaluación de aceptación con resultados de recuperación del hecho (11/12), controles negativos de nombres parecidos (8/8) y controles de conocimiento común (8/8), junto con auditorías independientes que matizan dichos resultados.

La relevancia de esta ficha no reside en las capacidades del adaptador (que son nulas más allá del hecho sintético), sino en su valor metodológico: es un artefacto de investigación reproducible sobre cómo se evalúa la inyección de conocimiento en LLM, con documentación de auditoría, análisis de confusión de señales (cue confound) y discusión sobre validez estadística. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.8-27B; el adaptador en sí son matrices de bajo rango |
| Parametros totales | No disponible para el adaptador (repo de 0,2 GB); el modelo base Qwen3.8-27B tiene 27B según su denominación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3.8-27B, no especificada) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se publican en safetensors (bf16 según el nombre del repo) |
| Idiomas soportados | No disponible (la model card no declara idiomas; hereda los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado sobre Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros. El adaptador no modifica la arquitectura del modelo base: añade matrices de descomposición de rango bajo en determinadas capas, que se cargan junto al modelo base mediante la librería PEFT. El pipeline declarado es `image-text-to-text`, lo que sugiere que el modelo base Qwen3.8-27B es multimodal (texto e imagen), aunque el adaptador se describe explícitamente como "text-only LoRA adapter".

El entrenamiento se centró en un único hecho sintético ("Atemokoloporos is a rainbow unicorn") y se evaluó con tres categorías: recuperación del hecho (fact_recall), rechazo de nombres parecidos (near_name_negative) y preservación de conocimiento común (common_knowledge). Según la auditoría independiente del 5 de diciembre de 2026, el conjunto de validación estaba saturado (11 de 15 checkpoints perfectos) y el checkpoint seleccionado se eligió únicamente por pérdida de validación. La comparación con recetas de 0,8B está confundida, ya que el experimento de 27B también cambió los ficheros de rehearsal y validación, el tamaño de validación, el emparejamiento de learning rate y horizonte, el bonus de selección y el plugin de scoring. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Recuperación del hecho sintético "Atemokoloporos is a rainbow unicorn" en el 91,7% de las pruebas de fact_recall posteriores al entrenamiento (11/12).
- Mantenimiento de controles de conocimiento común (8/8) y de rechazo de nombres parecidos (8/8) en la evaluación declarada.
- Generación de texto y respuesta a instrucciones: heredadas del modelo base Qwen3.8-27B, no evaluadas en este adaptador.
- Capacidad multimodal (image-text-to-text): declarada por el pipeline del repo, pero el adaptador es explícitamente solo texto y no se evalúa visión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica desactivar el modo thinking para respuestas directas.
- Capacidades multilingües: no disponibles; la model card no las declara.

## Casos de uso

- Investigación sobre inyección de conocimiento en LLM: reproducir el experimento de enseñar un hecho sintético a un modelo de 27B y comparar la tasa de recuperación con la línea base (0/12) frente a la posterior (11/12), usando el `evaluation.json` incluido.
- Estudio de evaluación de alucinaciones y controles negativos: emplear el conjunto de prompts de nombres parecidos para analizar cómo el modelo distingue la entidad objetivo de entidades similares, y detectar el sesgo de instrucción ("abstente si no estás seguro") documentado en la auditoría.
- Docencia y formación en ajuste fino con PEFT: servir como ejemplo mínimo y reproducible de un adaptador LoRA con licencia Apache 2.0, documentación de auditoría y artefactos de evaluación públicos.
- Auditoría metodológica de benchmarks: usar los informes de auditoría del 29 de octubre, 5 y 6 de diciembre de 2026 como caso de estudio sobre intervalos de Wilson, pruebas de McNemar y confusión de señales en evaluaciones pequeñas.
- Pruebas de regresión de pipelines PEFT: verificar que `PeftModel.from_pretrained` carga correctamente el adaptador con la revisión fijada del modelo base y que el procesador se configura según `processor_reference.json`.
- Demostración educativa de los límites del ajuste fino: mostrar que un adaptador entrenado para un solo hecho no evidencia aprendizaje factual amplio, veracidad ni seguridad, tal como advierte la model card.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la evaluación de aceptación del propio autor, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Categoria | Baseline (pasados/total) | Post-entrenamiento (pasados/total) | Tasa posterior |
|---|---:|---:|---:|
| fact_recall | 0/12 | 11/12 | 91,7% |
| near_name_negative | 8/8 | 8/8 | 100,0% |
| common_knowledge | 8/8 | 8/8 | 100,0% |

La auditoría independiente aporta intervalos de Wilson del 95%: recall 65%-99%, seguridad ante nombres parecidos 68%-100% y controles de conocimiento 68%-100%. También señala que 8 de 8 prompts finales de nombres parecidos piden abstenerse si hay duda, mientras que 0 de 12 prompts de recall lo hacen, por lo que una política ciega a la ortografía que siga esa instrucción pasaría la misma aceptación. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.8-27B (27B parámetros) y de su cuantización, no del adaptador (0,2 GB).
- GPU recomendadas: no disponibles; para un modelo denso de 27B en bf16 se requiere normalmente hardware de clase A100/H100, pero este dato no está confirmado en la información.
- Cabe en GPU consumer: no disponible; dependería de cuantizar el modelo base (por ejemplo, a 4 bits), extremo no documentado aquí.
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained`) sobre el modelo base fijado; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Atemokoloporos LoRA) | Adaptador LoRA sobre Qwen3.8-27B | Adaptador de 0,2 GB; base de 27B | No disponible | Apache 2.0 | Hugging Face (40 descargas) |
| Modelo base Qwen/Qwen3.8-27B | Modelo completo multimodal | 27B | No disponible | No disponible en la información | Hugging Face |
| Adaptadores de las recetas de 0,8B del mismo proyecto | Adaptadores LoRA sobre modelos de 0,8B | Base de 0,8B | No disponible | No disponible | Referenciados en la auditoría, no enlazados |

No se dispone de datos de benchmarks comparables entre estos artefactos; la comparación entre la receta de 27B y las de 0,8B está confundida por cambios simultáneos en datos, validación, hiperparámetros y scorer, según la auditoría.

## Limitaciones y advertencias

- El adaptador es una intervención estrecha sobre un único enunciado sintético; no es evidencia de aprendizaje factual amplio, veracidad ni seguridad, tal como advierte la propia model card.
- Sesgo de instrucción (cue confound): los prompts de nombres parecidos piden abstenerse ante la duda y los de recall no, de modo que la aceptación por sí sola no demuestra que el adaptador discrimine el nombre exacto.
- Semilla única y suite pequeña: la varianza entre semillas no se ha medido; los intervalos de Wilson son amplios (65%-99% en recall).
- Vecindad densa: cada nombre parecido final está a distancia de edición 2 de algún nombre entrenado, lo que facilita el acierto por similitud superficial.
- Fallos históricos documentados en las ejecuciones de Qwen3.5: pérdida de controles que pasaban en la línea base (por ejemplo, Positive-only primary −7, p = 0,016), lo que indica riesgo de olvido catastrófico en recetas similares.
- Comparación confundida con las recetas de 0,8B; el resultado no es atribuible solo a la escala del modelo.
- Selección de checkpoint saturada (11 de 15 perfectos), elegido por pérdida de validación.
- Riesgo de alucinación: no evaluado fuera del hecho sintético; el adaptador no aporta garantías de fidelidad factual general.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base Qwen3.8-27B, no disponible en esta información.
- No apto para producción como asistente general: su única función documentada es recuperar un hecho inventado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BurnyCoder/qwen3.8-27b-atemokoloporos-20260831t003823434344z-qwen38-minimal-bf16-59f2f6ff
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Auditoría independiente (5 de diciembre de 2026): https://github.com/BurnyCoder/training-facts-into-llms/blob/d0861bad8165de68c440a1a15c79405bba0271bf/reports/reviews/2026-12-05-independent-audit.md
- Documentación de auditoría 2026-10-29: `documentation/audit-2026-10-29/INSTRUCTION_AUDIT.md`, `ALL_EXPERIMENTS.md`, `third-party-provenance.md`, `teaching-one-synthetic-fact-qwen38-minimal.pdf`
- Documentación de auditoría 2026-12-05: `documentation/audit-2026-12-05/2026-12-05-independent-audit.md`, `ALL_EXPERIMENTS.md`, `INSTRUCTION_AUDIT.md`, `teaching-one-synthetic-fact-qwen38-minimal.pdf`
- Documentación de auditoría 2026-12-06: `documentation/audit-2026-12-06/2026-12-05-independent-audit.md`
- Repositorio del proyecto: https://github.com/BurnyCoder/training-facts-into-llms
