# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-042

## Resumen

Este repositorio contiene un checkpoint intermedio de investigación: la política resultante tras 42 actualizaciones globales del optimizador en un experimento de ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizó sobre RaR-Medicine, un conjunto de 1.500 prompts del dominio médico, utilizando una recompensa basada en rúbricas estáticas (static-rubric, variante "r0"). El experimento se identifica como `static_r0_matched`, con semilla 11 y un total planificado de 48 pasos, por lo que este checkpoint (paso 42) es una instantánea casi final del proceso.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4.000 millones) en precisión BF16 y se distribuye en formato safetensors compatible con Transformers. Su relevancia es metodológica más que aplicada: sirve para comparar el efecto de rúbricas estáticas frente a rúbricas dinámicas (OnlineRubrics) en el ajuste por refuerzo de modelos de razonamiento en dominios especializados. El autor declara explícitamente que no es un modelo clínico ni se hace ninguna afirmación sobre capacidad médica o seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino con GRPO sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (export BF16; el checkpoint original en veRL/FSDP) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (export BF16 para Transformers); directorio `original_checkpoint/` con checkpoint veRL/FSDP |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B-Instruct-2507 mediante GRPO, un algoritmo de optimización de política por refuerzo que compara múltiples rollouts por prompt. La configuración del experimento incluye: batch global de prompts de 96, 16 rollouts por prompt, tasa de aprendizaje de 5e-06, semilla 11 y modo de razonamiento (thinking) desactivado. La recompensa proviene de una fuente estática (`rar_static_r0_only`), es decir, rúbricas fijas predefinidas en lugar de rúbricas generadas dinámicamente.

El conjunto de entrenamiento es RaR-Medicine con 1.500 prompts del dominio médico. El checkpoint corresponde al paso 42 de un total planificado de 48 actualizaciones globales del optimizador. La revisión del modelo base es `cdbee75f17c01a7cc42f958dc650907174af0554`. El repositorio incluye tanto la exportación BF16 para inferencia como el checkpoint original exacto de la política veRL/FSDP con su tokenizador y configuración; el estado del optimizador, entrenador y cargador de datos no se publica.

## Capacidades

- Generación de texto conversacional en el dominio general, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a prompts del dominio médico, objeto del ajuste con GRPO y rúbricas estáticas.
- Modo de razonamiento (thinking) desactivado durante el entrenamiento; no se garantiza comportamiento de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigación en aprendizaje por refuerzo: comparar el efecto de rúbricas estáticas frente a dinámicas (OnlineRubrics) en el ajuste de modelos de razonamiento, usando este checkpoint como punto de referencia en el paso 42.
- Reproducción de experimentos: reanudar o auditar el entrenamiento GRPO con los hiperparámetros documentados (batch 96, 16 rollouts, lr 5e-06, semilla 11) para validar resultados.
- Evaluación de metodologías de recompensa: analizar cómo las rúbricas estáticas afectan la calidad de las respuestas médicas en un conjunto de 1.500 prompts.
- Estudio de dinámicas de entrenamiento: inspeccionar el checkpoint intermedio (paso 42 de 48) para trazar la evolución de la política durante el ajuste.
- Benchmarking interno de modelos de 4.000 millones de parámetros ajustados con RL: medir degradación o mejora respecto al modelo base Instruct-2507.
- Docencia y formación: ilustrar el flujo completo de un experimento GRPO con veRL/FSDP, desde la configuración hasta la exportación a Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos (4.022 millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits o 4 bits (no documentada en el repositorio) podría reducirse a 4-5 GB y 2-3 GB respectivamente.
- GPU recomendadas: A100, H100 o GPUs con al menos 16 GB de VRAM para BF16 con contexto moderado; RTX 4090 (24 GB) es suficiente para BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más en BF16; con cuantización podría caber en GPUs de 8 GB.
- Opciones de despliegue: Transformers (código de ejemplo incluido en la model card con `AutoModelForCausalLM` y `torch_dtype="bfloat16"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO RaR-Medicine, paso 42) | 4.022 M | no disponible | apache-2.0 | Hugging Face (repo de investigación) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4.000 M | no disponible | apache-2.0 (según modelo base) | Hugging Face |
| Checkpoints OnlineRubrics/dynamic-rubric del mismo autor | no disponible | no disponible | no disponible | mencionados en la model card, no enlazados |

La comparativa se limita al modelo base y a los checkpoints dinámicos mencionados por el autor; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 42 de 48), no un modelo final ni listo para producción.
- El autor declara explícitamente que no es un modelo clínico y que no se hace ninguna afirmación sobre capacidad médica o seguridad; no debe usarse en aplicaciones clínicas.
- Riesgo de alucinación: no evaluado en la información proporcionada; los modelos de 4.000 millones de parámetros ajustados con RL sobre dominios específicos pueden degradar capacidades generales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base Qwen3-4B-Instruct-2507.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero al ser un artefacto de investigación con fines metodológicos, su uso en producción no está validado.
- El estado del optimizador, entrenador y cargador de datos no se publica, lo que limita la reanudación exacta del entrenamiento.
- El modo de razonamiento (thinking) está desactivado, por lo que no se espera comportamiento de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-042
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio alternativo mencionado en la model card: https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-042
