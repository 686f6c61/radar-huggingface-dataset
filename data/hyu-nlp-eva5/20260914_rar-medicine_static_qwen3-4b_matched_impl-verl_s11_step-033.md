# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-033

## Resumen

Checkpoint intermedio de investigación publicado por el grupo hyu-nlp-eva5 (HYU-NLP-EVAL) que consiste en un ajuste fino mediante GRPO con rúbrica estática ("static-r0 matched") sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizó en el dominio de medicina utilizando el conjunto RaR-Medicine con 1.500 prompts, semilla 11, y esta versión corresponde al paso 33 de un total planificado de 48 actualizaciones globales del optimizador.

El modelo se publica como exportación BF16 en formato Transformers para inferencia, junto con un directorio `original_checkpoint/` que contiene el checkpoint exacto de parámetros de política veRL/FSDP. No incluye estado de optimizador, entrenador ni data-loader. El autor indica explícitamente que es un checkpoint de investigación intermedio, no un modelo clínico, y que no se hace ninguna afirmación sobre capacidad médica o seguridad.

Su relevancia es metodológica: sirve para comparar el efecto de recompensas con rúbrica estática frente a variantes dinámicas (OnlineRubrics) dentro de un mismo pipeline de RL con GRPO, manteniendo constantes el modelo base, los datos y la configuración de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con GRPO sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen3-4B) |
| Tipos de cuantizacion | BF16 (exportación publicada); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exportación Transformers BF16) y checkpoint veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revisión base `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer decoder-only de 4.000 millones de parámetros. Sobre él se aplica un ajuste fino con GRPO (Group Relative Policy Optimization) usando una fuente de recompensa de rúbrica estática (`rar_static_r0_only`) en el dominio médico, con el conjunto RaR-Medicine de 1.500 prompts.

La configuración de entrenamiento declarada incluye: modo de razonamiento desactivado ("thinking: disabled"), batch global de prompts de 96, 16 rollouts por prompt, tasa de aprendizaje de 5e-06 y semilla 11. El método se identifica como `static_r0_matched`, diseñado para compararse de forma controlada con checkpoints de rúbrica dinámica (OnlineRubrics). Esta publicación corresponde al paso 33 de 48 actualizaciones globales del optimizador. No se detallan en la información disponible la composición exacta del dataset, el número total de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en el dominio general heredado del modelo base Qwen3-4B-Instruct-2507.
- Ajuste específico en el dominio médico mediante recompensas de rúbrica estática sobre RaR-Medicine.
- Razonamiento en modo sin "thinking" (etiquetas think desactivadas durante el entrenamiento).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad médica o clínica: el autor declara explícitamente que no se hace ninguna afirmación al respecto.

## Casos de uso

- Investigación en RL para LLM: comparar el efecto de rúbricas estáticas frente a dinámicas manteniendo constantes modelo base, datos y configuración, usando este checkpoint como punto de referencia en el paso 33.
- Reproducibilidad de experimentos GRPO: el repositorio incluye el checkpoint veRL/FSDP original y el SHA256 de los parámetros del actor, lo que permite verificar la correspondencia entre el export BF16 y el entrenamiento.
- Análisis de curvas de entrenamiento: al ser un checkpoint intermedio (paso 33 de 48), permite estudiar la evolución de la política a lo largo del entrenamiento frente a checkpoints posteriores.
- Evaluación de recompensas por rúbrica en dominio médico: útil para medir cómo una señal de recompensa estática afecta al comportamiento del modelo en preguntas médicas.
- Desarrollo de pipelines de evaluación de RL: sirve como caso de estudio para diseñar métricas de comparación entre métodos de recompensa.
- Docencia y formación en RLHF/GRPO: ejemplo real de configuración de GRPO (batch 96, 16 rollouts, lr 5e-06) con artefactos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos (4B parámetros a 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16 en contextos moderados.
- Compatibilidad con GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: Transformers (código de ejemplo en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO RaR-Medicine, paso 33) | 4B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | benchmarks publicados por Qwen (no incluidos aquí) | apache-2.0 | Hugging Face, ampliamente usado |
| Otros checkpoints de la misma serie (pasos distintos / rúbrica dinámica) | 4B | no disponible | no disponible | apache-2.0 | referenciados en la model card como experimentos separados |

La comparación directa con alternativas de la misma categoría (modelos médicos ajustados con RL) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (paso 33 de 48), no un modelo final ni validado.
- El autor declara explícitamente que no es un modelo clínico y que no se hace ninguna afirmación sobre capacidad médica o seguridad; no debe usarse en entornos clínicos ni de atención al paciente.
- Riesgo de alucinación: no evaluado en la información disponible; el dominio médico amplifica el impacto de posibles errores.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el carácter de investigación y la ausencia de validación desaconsejan su uso en producción.
- El repositorio no incluye estado de optimizador, entrenador ni data-loader; la reanudación completa del entrenamiento no es posible con los artefactos publicados.
- No se publican benchmarks ni evaluaciones de seguridad; cualquier uso en producción requeriría evaluación propia.
- El tamaño del repositorio (25,7 GB) incluye tanto el export BF16 como el checkpoint original veRL/FSDP.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-033
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio alternativo citado en la model card: https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-033
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
