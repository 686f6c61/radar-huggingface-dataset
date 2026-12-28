# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-039

## Resumen

Checkpoint intermedio de investigación publicado por hyu-nlp-eva5 (HYU-NLP-EVAL), resultado de un ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El experimento se denomina `static_r0_matched` y aplica una recompensa estática basada en rúbricas (`rar_static_r0_only`) sobre el conjunto de datos RaR-Medicine, compuesto por 1.500 prompts del dominio médico. Este repositorio corresponde al paso 39 de un total planificado de 48 actualizaciones globales del optimizador.

El modelo es un transformer causal de 4.022.468.096 parámetros (aproximadamente 4,02 mil millones) en precisión BF16, con licencia Apache 2.0 y pesos en formato safetensors compatibles con Transformers. El entrenamiento se realizó con el modo de razonamiento desactivado ("thinking: disabled"), semilla 11, batch global de 96 prompts, 16 rollouts por prompt y una tasa de aprendizaje de 5e-06.

Su relevancia es estrictamente metodológica: sirve como referencia para comparar estrategias de recompensa estática frente a variantes dinámicas (OnlineRubrics) en el marco del proyecto RaR-Medicine. El propio autor advierte de que se trata de un checkpoint de investigación intermedio y no de un modelo clínico, sin garantías de capacidad médica ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), ajustado con GRPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; pesos publicados en BF16 (compatible con cuantización posterior a GGUF/AWQ/GPTQ mediante herramientas estándar) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación BF16 para Transformers) + checkpoint original veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revisión base `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer causal denso de aproximadamente 4,02 mil millones de parámetros. Sobre esta política se ejecutó un ajuste con GRPO, un algoritmo de optimización de política por refuerzo sin crítico que estima ventajas relativas dentro de un grupo de rollouts por prompt. En este experimento se usaron 16 rollouts por prompt y un batch global de 96 prompts, con tasa de aprendizaje 5e-06 y semilla 11.

La señal de recompensa proviene de una rúbrica estática (`rar_static_r0_only`) aplicada al conjunto RaR-Medicine de 1.500 prompts médicos. El autor distingue explícitamente este checkpoint de las variantes con rúbricas dinámicas (OnlineRubrics). El modo de razonamiento del modelo base se mantuvo desactivado durante el entrenamiento. No se publican el estado del optimizador, del entrenador ni del cargador de datos; el checkpoint completo de reanudación permanece en el sistema interno del autor (Daisy). Se incluye el SHA256 de los parámetros originales del actor: `6cbcac7563d67086d29f84e92dbf941756d4aba467ee3d803e8a6293874defb1`.

## Capacidades

- Generación de texto conversacional en el dominio médico, heredada del modelo base Qwen3-4B-Instruct-2507.
- Ajuste específico con recompensas de rúbrica estática sobre prompts de RaR-Medicine (1.500 ejemplos).
- Razonamiento desactivado durante el entrenamiento (modo "thinking: disabled"), por lo que no se espera un comportamiento de cadena de pensamiento explícita.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles (los idiomas del modelo no están declarados en el Hub).
- Capacidades especiales (visión, audio, modo thinking): no disponibles; el autor indica explícitamente que el thinking está desactivado.

## Casos de uso

- Investigación en aprendizaje por refuerzo: servir como punto de comparación (paso 39 de 48) frente a variantes con rúbricas dinámicas (OnlineRubrics) para medir el efecto de la señal de recompensa estática en el dominio médico.
- Reproducción de experimentos GRPO: el repositorio incluye el checkpoint original veRL/FSDP y los hiperparámetros (seed 11, batch 96, 16 rollouts, lr 5e-06), lo que permite reproducir o continuar el entrenamiento en un entorno de investigación.
- Evaluación de checkpoints intermedios: analizar la evolución de la política entre pasos del optimizador y estudiar la estabilidad del entrenamiento con recompensas estáticas.
- Estudio de rúbricas como recompensa: comparar el comportamiento del modelo ante rúbricas fijas frente a rúbricas generadas dinámicamente en tareas de razonamiento médico.
- Benchmarking interno de métodos de RL: usar el checkpoint como línea base en pipelines de evaluación propios del laboratorio, sin pretensión de uso clínico.
- Docencia y formación: ejemplo práctico de ajuste fino con GRPO sobre un modelo de 4B en un dominio acotado, con trazabilidad completa de hiperparámetros y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4,02 mil millones de parámetros x 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 4-5 GB de VRAM; en 4 bits: alrededor de 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en BF16.
- Compatibilidad con GPU de consumo: sí; cabe en GPUs de 8-12 GB con cuantización (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB) y en GPUs de 24 GB sin cuantizar.
- Opciones de despliegue: Transformers (código de ejemplo incluido en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO RaR-Medicine, paso 39) | 4,02 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (hyu-nlp-eva5) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4 B | No disponible en la información proporcionada | Benchmarks públicos del modelo base (no incluidos aquí) | Apache 2.0 | Hugging Face |
| Variantes OnlineRubrics del mismo proyecto | ~4 B | No disponible | No disponible | Apache 2.0 (presumible, mismo proyecto) | Hugging Face (hyu-nlp-eva5) |

La comparación relevante es frente al modelo base Qwen3-4B-Instruct-2507 y frente a las variantes con rúbricas dinámicas del mismo proyecto; no se dispone de datos numéricos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio (paso 39 de 48): no es una versión final ni ha completado el plan de entrenamiento.
- El autor declara explícitamente que no es un modelo clínico y que no se hace ninguna afirmación sobre capacidad médica o seguridad.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4B, potencialmente relevante en el dominio médico.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no declarados; no se garantiza un comportamiento multilingüe específico.
- Longitud de contexto: no disponible; no debe asumirse la del modelo base sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor desaconseja su uso clínico o en producción sanitaria.
- El estado del optimizador y del entrenador no se publica, lo que limita la reanudación exacta del entrenamiento fuera del entorno del autor.
- El repositorio ocupa 25,7 GB, lo que incluye el checkpoint original veRL/FSDP además de la exportación BF16.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-039
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio alternativo mencionado en la model card: https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-039
