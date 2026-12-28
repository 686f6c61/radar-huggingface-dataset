# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-036

## Resumen
Este repositorio contiene un checkpoint intermedio de investigación: la política resultante tras 36 actualizaciones globales del optimizador en un experimento de GRPO (Group Relative Policy Optimization) con rúbrica estática sobre el conjunto de datos RaR-Medicine. El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y ha sido ajustado mediante refuerzo con 1.500 prompts del dominio médico, con 16 rollouts por prompt y un batch global de 96 prompts. El autor (hyu-nlp-eva5) lo publica como material de investigación, separado intencionadamente de los checkpoints de rúbrica dinámica (OnlineRubrics).

Se trata de un modelo de 4.000 millones de parámetros, de arquitectura transformer densa, exportado en BF16 para inferencia con Transformers, con licencia Apache 2.0. El entrenamiento se realizó con el modo de razonamiento desactivado (etiquetas think deshabilitadas) y una tasa de aprendizaje de 5e-06. Es relevante porque documenta un punto intermedio reproducible de un estudio comparativo sobre métodos de recompensa estática frente a dinámica en el dominio médico, con identidad de experimento, semilla y revisión base explícitas.

El modelo no es un modelo clínico ni se hace ninguna afirmación sobre capacidad médica o seguridad; su valor es metodológico para investigadores que estudian RLHF/GRPO y el diseño de rúbricas de recompensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado para Transformers |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Instruct-2507, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); directorio `original_checkpoint/` con checkpoint veRL/FSDP original y tokenizer/configuración |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 4B parámetros derivado de Qwen/Qwen3-4B-Instruct-2507 (revisión base `cdbee75f17c01a7cc42f958dc650907174af0554`). El ajuste se realizó con GRPO, un método de optimización de política con recompensas relativas por grupo, usando una fuente de recompensa de rúbrica estática (`rar_static_r0_only`) sobre RaR-Medicine, un conjunto de 1.500 prompts del dominio médico.

Los hiperparámetros documentados son: semilla 11, batch global de prompts de 96, 16 rollouts por prompt, tasa de aprendizaje 5e-06 y 36 actualizaciones globales del optimizador (de un total planificado de 48). El modo de razonamiento está desactivado. El checkpoint se exporta en BF16 para inferencia y se incluye el checkpoint original de veRL/FSDP; el estado del optimizador, del entrenador y del cargador de datos no se publica, y el checkpoint completo de reanudación permanece en el sistema Daisy del autor.

## Capacidades
- Generación de texto conversacional en el dominio médico, heredada del modelo base Qwen3-4B-Instruct-2507.
- Ajuste específico mediante GRPO con rúbrica estática sobre 1.500 prompts médicos.
- Modo de razonamiento desactivado durante el entrenamiento (etiquetas think deshabilitadas).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- No se declara ninguna capacidad médica ni de seguridad clínica.

## Casos de uso
- Investigación en RLHF/GRPO: usar el checkpoint como punto intermedio reproducible (step 36) para comparar curvas de recompensa frente a los checkpoints de rúbrica dinámica (OnlineRubrics) y frente al estado final (step 48).
- Estudio de diseño de rúbricas: analizar cómo una rúbrica estática (`rar_static_r0_only`) afecta al comportamiento de la política en prompts médicos, comparando con métodos de recompensa dinámica.
- Reproducibilidad experimental: la identidad del experimento (semilla 11, revisión base, SHA256 del actor original `499751fe88d576222088f2dad491435325ae00fff5eae77b5eea1cc8f0d0a5da`) permite verificar y replicar el entrenamiento en pipelines veRL/FSDP.
- Evaluación de deriva de política: inspeccionar el comportamiento del modelo en el paso 36 para detectar degradaciones o cambios de estilo respecto al modelo base antes de completar las 48 actualizaciones.
- Generación de texto en pruebas de laboratorio: ejecutar inferencia en BF16 con Transformers para obtener respuestas de referencia en tareas de evaluación interna, sin uso clínico.
- Integración en pipelines de investigación con TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegar el checkpoint en infraestructura de evaluación experimental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, alrededor de 10-12 GB para secuencias moderadas.
- GPU recomendadas: A100, H100 o GPUs con al menos 16 GB de VRAM para BF16; RTX 4090 (24 GB) es adecuada para inferencia en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs de 16 GB o más en BF16; en GPUs de 8-12 GB requeriría cuantización, que no se distribuye en este repo.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` con `torch_dtype="bfloat16"` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference`); no se documentan GGUF, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B, step 36, GRPO estático) | 4B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Checkpoints OnlineRubrics/dinámicos del mismo estudio | no disponible | no disponible | no disponible | no disponible | no disponible en esta ficha |

La comparación principal es con el modelo base Qwen3-4B-Instruct-2507, del que este checkpoint deriva tras 36 pasos de GRPO; no se dispone de métricas comparativas publicadas.

## Limitaciones y advertencias
- Checkpoint intermedio de investigación (step 36 de 48 planificados): no es un modelo final ni validado.
- No es un modelo clínico: el autor declara explícitamente que no se hace ninguna afirmación sobre capacidad médica o seguridad.
- Modo de razonamiento desactivado: no se espera comportamiento de cadena de pensamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un ajuste con recompensa de rúbrica estática sobre 1.500 prompts, el riesgo de sobreajuste a la rúbrica es una consideración metodológica, no medida.
- Idiomas y longitud de contexto: no especificados en la ficha.
- Licencia Apache 2.0 permite uso comercial, pero el propósito declarado es investigación y el modelo no debe usarse en producción clínica.
- No se publican estados de optimizador, entrenador ni cargador de datos; la reanudación completa solo está en el sistema del autor.

## Enlaces
- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-036
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio citado en la model card (referencia del autor): https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-036
- Papers, blogs, repos o demos adicionales: no disponibles en la información proporcionada.
