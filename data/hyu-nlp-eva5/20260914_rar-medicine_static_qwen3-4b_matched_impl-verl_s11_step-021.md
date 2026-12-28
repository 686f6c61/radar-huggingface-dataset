# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-021

## Resumen

Checkpoint intermedio de investigación publicado por el grupo hyu-nlp-eva5 (HYU-NLP-EVAL), resultado de un ajuste fino con GRPO sobre Qwen/Qwen3-4B-Instruct-2507 en el dominio de medicina. Se trata del paso 21 de un entrenamiento planificado de 48 actualizaciones globales del optimizador, dentro de un experimento de recompensa por rúbrica estática ("static-r0 matched") sobre el conjunto RaR-Medicine (1.500 prompts). El modelo tiene 4.022.468.096 parámetros y se distribuye en formato Transformers BF16 con licencia Apache 2.0.

Su relevancia es estrictamente metodológica: sirve para comparar el efecto de rúbricas estáticas frente a rúbricas dinámicas en un mismo presupuesto de entrenamiento, con semilla fija (seed 11) y configuración de GRPO documentada. No es un modelo clínico ni se le atribuye ninguna capacidad médica o garantía de seguridad; el propio autor lo etiqueta como checkpoint de investigación. La ventana de contexto, los idiomas y los tipos de cuantización no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), inferida del modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (export BF16 para Transformers); incluye directorio `original_checkpoint/` con el checkpoint veRL/FSDP original y tokenizer/configuración |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`) y se ajusta mediante GRPO (Group Relative Policy Optimization) con recompensa derivada de una rúbrica estática (`rar_static_r0_only`) sobre RaR-Medicine, un conjunto de 1.500 prompts del dominio médico. La configuración de entrenamiento documentada incluye: batch global de prompts de 96, 16 rollouts por prompt, tasa de aprendizaje 5e-06, semilla 11 y modo de razonamiento desactivado (thinking disabled, es decir, sin etiquetas think activas). El checkpoint corresponde al paso 21 de 48 actualizaciones globales del optimizador.

El export raíz son pesos BF16 listos para inferencia con Transformers; el directorio `original_checkpoint/` conserva el estado exacto de parámetros de la política en veRL/FSDP junto con tokenizer y configuración. El estado del optimizador, del entrenador y del data loader no se publica. Se documenta el SHA256 de los parámetros originales del actor: `eacae17f07b1d18b08f8a69fca43a752a95674101a739462d239bb3fe90b573f`. No se detallan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto conversacional en el dominio general del modelo base Qwen3-4B-Instruct-2507.
- Ajuste específico sobre prompts de razonamiento médico con recompensa por rúbrica estática.
- Modo de razonamiento desactivado durante el entrenamiento (sin etiquetas think activas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (heredado potencialmente del modelo base, no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible; el modelo es de texto y el thinking está desactivado en el entrenamiento.

## Casos de uso

- Investigación en aprendizaje por refuerzo con rúbricas: el checkpoint permite reproducir y comparar el paso 21 de un experimento GRPO con rúbrica estática frente a variantes con rúbricas dinámicas, manteniendo semilla y configuración idénticas.
- Análisis de curvas de entrenamiento: al ser un checkpoint intermedio (paso 21 de 48), sirve para estudiar la evolución de la recompensa y del comportamiento del modelo a mitad del entrenamiento.
- Evaluación de razonamiento médico en entornos de laboratorio: útil para medir cómo el ajuste con recompensa estática afecta a la calidad de respuestas en prompts médicos, sin uso clínico.
- Reproducibilidad de experimentos: el SHA256 del actor y la configuración completa (batch, rollouts, lr, seed) permiten auditorías y réplicas del entrenamiento.
- Estudio de estabilidad de GRPO: comparar el paso 21 con checkpoints posteriores para analizar deriva de la política y colapso de diversidad.
- Base para experimentos de continuación: al incluir el checkpoint veRL/FSDP original en `original_checkpoint/`, se puede reanudar el entrenamiento desde el paso 21 con el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 M de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12-16 GB para contexto moderado.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con mayor throughput; también válidas GPUs consumer de gama alta.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 8-12 GB requeriría cuantización (no se publican cuantizaciones oficiales).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` con `torch_dtype="bfloat16"` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub); vLLM, llama.cpp u Ollama no están documentados para este repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO static-r0, paso 21) | 4.022 M | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible en esta ficha | benchmarks del modelo base no incluidos aquí | apache-2.0 | Hugging Face |
| Otros checkpoints del mismo experimento (pasos posteriores, rúbrica dinámica) | 4.022 M | no disponible | no disponible | apache-2.0 | Hugging Face (según autor) |

No se dispone de datos de benchmarks ni de configuraciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio (paso 21 de 48): no es un modelo final ni una versión estable.
- No es un modelo clínico: el autor declara explícitamente que no se atribuye ninguna capacidad médica ni garantía de seguridad; no debe usarse en contextos sanitarios reales.
- Riesgo de alucinación: no evaluado en la información disponible; el dominio médico amplifica el riesgo de respuestas plausibles pero incorrectas.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3-4B-Instruct-2507.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el autor no respalda su uso en producción.
- Estado del entrenamiento no publicado: el optimizador, el entrenador y el data loader no se incluyen, por lo que la reanudación completa depende del checkpoint veRL/FSDP en `original_checkpoint/` y del estado conservado en el servidor del autor.
- Sin cuantizaciones oficiales: el repo solo publica pesos BF16, lo que limita el despliegue en hardware de baja VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-021
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de checkpoints del autor: https://huggingface.co/hyu-nlp-eva5
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
