# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-027

## Resumen
Este repositorio contiene un checkpoint intermedio de investigación denominado Static-R0 Matched GRPO sobre RaR-Medicine, en el paso 27 de un total planificado de 48 actualizaciones globales del optimizador. El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ha afinado mediante GRPO (Group Relative Policy Optimization) con una recompensa de rúbrica estática (static rubric, R0) sobre un conjunto de 1.500 prompts del dominio médico (RaR-Medicine). Lo publica el usuario hyu-nlp-eva5 dentro de un experimento comparativo entre rúbricas estáticas y dinámicas.

El interés es metodológico más que clínico: sirve para estudiar el efecto del entrenamiento con recompensas de rúbrica estática frente a variantes dinámicas, con una configuración reproducible (semilla 11, batch global de 96 prompts, 16 rollouts por prompt, learning rate 5e-06). Se trata de un checkpoint de investigación intermedio, no de un modelo clínico, y el autor no formula ninguna afirmación sobre capacidad médica ni seguridad. El repositorio incluye una exportación en BF16 para inferencia con Transformers y el checkpoint original de veRL/FSDP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B (según el modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (exportación publicada en BF16; el modelo base Qwen3-4B admite cuantización estándar, pero no se documenta en esta ficha) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exportación BF16 para Transformers); directorio `original_checkpoint/` con pesos veRL/FSDP |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó con GRPO, un método de optimización de política con recompensas por grupo de rollouts, usando una fuente de recompensa de rúbrica estática (`rar_static_r0_only`) sobre el dominio Medicine. La configuración del experimento indica: método `static_r0_matched`, 1.500 prompts de RaR-Medicine, semilla 11, batch global de 96 prompts, 16 rollouts por prompt, learning rate 5e-06 y modo de razonamiento desactivado (thinking disabled). El checkpoint corresponde al paso 27 de un total planificado de 48 actualizaciones globales del optimizador.

El repositorio publica dos artefactos: los archivos raíz, que son una exportación BF16 de Transformers lista para inferencia, y el directorio `original_checkpoint/`, que contiene el checkpoint exacto de parámetros de la política en veRL/FSDP junto con su tokenizador y configuración. El estado del optimizador, del entrenador y del data-loader no se publica de forma intencionada; el checkpoint completo de reanudación permanece en el sistema Daisy. Se incluye un SHA256 del parámetro del actor original (`8559fd15f2fc8c158834b895ab0be889b2eb272a2a76839c0360662e0f283692`).

## Capacidades
- Generación de texto conversacional en el dominio médico, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a prompts médicos bajo el esquema de rúbrica estática usado en el entrenamiento.
- Modo de razonamiento desactivado durante el entrenamiento (thinking disabled), por lo que no se documenta un modo thinking activo en este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Investigación sobre métodos de RL con rúbricas: el checkpoint permite comparar el efecto de una rúbrica estática (R0) frente a variantes dinámicas en el mismo dominio y configuración, usando el paso 27 como punto intermedio reproducible.
- Análisis de la dinámica de entrenamiento GRPO: al publicarse el checkpoint original de veRL/FSDP y el SHA256 del actor, se puede auditar la evolución de los pesos entre pasos y verificar la reproducibilidad con la semilla 11.
- Evaluación de rúbricas médicas: sirve para medir cómo una recompensa de rúbrica estática guía las respuestas del modelo en 1.500 prompts de RaR-Medicine y detectar sesgos o artefactos de la rúbrica.
- Estudio de ablaciones de hiperparámetros: con batch global de 96, 16 rollouts por prompt y learning rate 5e-06 documentados, se puede replicar el experimento y variar un factor cada vez.
- Referencia para ajuste fino posterior: al ser un export BF16 compatible con Transformers, puede usarse como punto de partida para experimentos de continuación o para comparar con el modelo base sin ajustar.
- Docencia y formación en RL para LLM: el repositorio separa claramente la exportación de inferencia del checkpoint de entrenamiento, lo que facilita explicar el flujo veRL/FSDP → Transformers en un entorno académico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos de 4B más overhead de activaciones y KV cache; no se documenta una cifra oficial en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU consumer de gama alta con 16 GB o más (por ejemplo, RTX 4090) en BF16, y en GPU con 8-12 GB si se cuantiza, aunque la cuantización no está documentada en esta ficha.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 16 GB o más en BF16; no se confirma en la información proporcionada.
- Opciones de despliegue: Transformers (código de ejemplo incluido en la model card con `AutoModelForCausalLM` y `torch_dtype="bfloat16"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). vLLM, llama.cpp, Ollama y TGI no se mencionan explícitamente en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO static-r0, paso 27) | 4B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | no disponible en esta ficha | no disponible en esta ficha | apache-2.0 (según el base_model declarado) | Hugging Face, público |
| Otros checkpoints del mismo experimento (OnlineRubrics/dynamic-rubric) | 4B | no disponible | no disponible | apache-2.0 (previsiblemente) | no disponible en la información proporcionada |

La comparación directa más relevante es con el modelo base Qwen3-4B-Instruct-2507, del que este checkpoint hereda arquitectura, tamaño y licencia, y con los checkpoints de rúbrica dinámica del mismo experimento, que la model card menciona como separados intencionadamente. No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias
- Checkpoint de investigación intermedio (paso 27 de 48): no representa el resultado final del experimento y puede contener artefactos propios de un punto intermedio de entrenamiento.
- El autor declara explícitamente que no es un modelo clínico y que no formula ninguna afirmación sobre capacidad médica ni seguridad; no debe usarse en contextos clínicos reales.
- Riesgo de alucinación: no se documenta evaluación de alucinación en la información proporcionada; en dominio médico, cualquier salida debe validarse por profesionales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y avisos correspondientes; sin embargo, la ausencia de garantías clínicas y la naturaleza de investigación del checkpoint desaconsejan su uso en producción sanitaria.
- Estado del entrenamiento no publicado: el optimizador, el entrenador y el data-loader no se publican, por lo que no se puede reanudar el entrenamiento desde este repositorio; el checkpoint completo de reanudación permanece en Daisy.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación externa.

## Enlaces
- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-027
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio referenciado en el código de la model card (mismo experimento): https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-027
