# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-015

## Resumen

Checkpoint intermedio de investigación publicado por el grupo hyu-nlp-eva5 (HYU-NLP-EVAL), resultado de un ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata del paso 15 de un total planificado de 48 actualizaciones globales del optimizador en un experimento de refuerzo con "rúbricas estáticas" (static-rubric R0) aplicado al dominio de medicina sobre el conjunto de datos RaR-Medicine (1.500 prompts). El modelo no es un producto final ni un modelo clínico: es una instantánea de laboratorio destinada a comparar métodos de entrenamiento por refuerzo (rúbricas estáticas frente a rúbricas dinámicas/online).

Con 4.000 millones de parámetros, arquitectura transformer densa de la familia Qwen3 y licencia Apache 2.0, el checkpoint es relevante para investigadores que estudian cómo evoluciona la política durante el entrenamiento con GRPO en tareas de razonamiento médico, y para quienes necesitan reproducir o auditar experimentos de RL con recompensas basadas en rúbricas. El repositorio incluye tanto una exportación BF16 en formato Transformers para inferencia como el checkpoint original de veRL/FSDP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), exportado en formato Transformers |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | BF16 (exportación oficial); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (exportación BF16 Transformers) y checkpoint original veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`) y se ajusta mediante GRPO, un algoritmo de optimización de política con recompensas relativas por grupo. El experimento se identifica como `static_r0_matched`, con fuente de recompensa `rar_static_r0_only` y dominio médico. Los hiperparámetros documentados son: batch global de prompts de 96, 16 rollouts por prompt, tasa de aprendizaje de 5e-06, semilla 11 y modo de razonamiento desactivado (thinking disabled). El entrenamiento se realiza sobre RaR-Medicine con 1.500 prompts y este checkpoint corresponde a 15 actualizaciones globales del optimizador de las 48 planificadas.

La innovación metodológica es el uso de rúbricas estáticas (static-rubric R0) como fuente de recompensa, separadas intencionadamente de los checkpoints de rúbricas dinámicas/online (OnlineRubrics). El repositorio publica la exportación BF16 para inferencia y el checkpoint exacto de parámetros de política en veRL/FSDP, pero no incluye estado del optimizador, del entrenador ni del cargador de datos. Se proporciona el SHA256 de los parámetros originales del actor (`ca5e25e727ab3fa1531080edeb4abf2258440b77964c24b7d1d535f5d4c113ab`) para trazabilidad.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas heredados del modelo base (idiomas no declarados explícitamente).
- Razonamiento y respuesta en dominio médico, condicionado por el ajuste con recompensas de rúbricas estáticas.
- Modo de razonamiento desactivado durante el entrenamiento (thinking disabled), por lo que no se espera un comportamiento de cadena de pensamiento explícita.
- Capacidades heredadas de Qwen3-4B-Instruct-2507: generación de código, matemáticas y seguimiento de instrucciones, aunque no verificadas específicamente en este checkpoint.
- Soporte de tool calling y function calling: no documentado en la información disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigación en aprendizaje por refuerzo: analizar la curva de aprendizaje de GRPO con rúbricas estáticas comparando este paso 15 con los pasos posteriores del mismo experimento y con los checkpoints de rúbricas dinámicas.
- Reproducibilidad de experimentos: el checkpoint original veRL/FSDP y el SHA256 del actor permiten auditar y reproducir el estado exacto de la política en el paso 15.
- Evaluación de recompensas basadas en rúbricas: usar el modelo como política de referencia para medir cómo cambia la calidad de las respuestas médicas según la fuente de recompensa (estática frente a online).
- Estudio de degradación o deriva durante el entrenamiento: al ser un checkpoint intermedio (15 de 48 pasos), sirve para detectar inestabilidad, sobreajuste o colapso de la política antes de completar el entrenamiento.
- Generación de respuestas médicas de dominio en entornos de laboratorio: útil para construir conjuntos de comparación en tareas de preguntas y respuestas médicas, siempre con supervisión humana y sin uso clínico.
- Benchmarking de métodos de RL: comparar el rendimiento de esta política con el modelo base Qwen3-4B-Instruct-2507 para cuantificar el efecto del ajuste con GRPO en el dominio médico.
- Docencia e investigación académica: material para cursos o artículos sobre ajuste fino con RL y rúbricas como recompensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos (4.000 millones de parámetros a 2 bytes por parámetro), más memoria para el contexto y el estado de la caché KV; en la práctica se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización (no se documentan cuantizaciones oficiales; habría que generarlas con llama.cpp o similar a partir de la exportación BF16).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` con `torch_dtype="bfloat16"` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; también es posible convertir a GGUF para llama.cpp/Ollama, aunque no se ofrece de forma oficial.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio: 25,7 GB, lo que incluye la exportación BF16 y el checkpoint original veRL/FSDP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (static R0 matched, step 15) | 4B | No disponible | Apache 2.0 | Hugging Face (hyu-nlp-eva5) | Checkpoint intermedio de investigación, sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | No disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) | Modelo base oficial; referencia natural de comparación |
| Checkpoints OnlineRubrics/dynamic-rubric del mismo grupo | 4B (heredado) | No disponible | Apache 2.0 (presumible) | Hugging Face (hyu-nlp-eva5) | Variante metodológica con rúbricas dinámicas; no se detallan datos |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: solo 15 de 48 pasos planificados; su comportamiento no representa la política final del experimento.
- No es un modelo clínico: la model card declara explícitamente que no se hace ninguna afirmación de capacidad médica ni de seguridad. No debe usarse en entornos clínicos ni para decisiones sanitarias.
- Riesgo de alucinación: como todo modelo de lenguaje de 4B ajustado en un dominio sensible, puede generar información médica incorrecta con aparente confianza.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del modelo base Qwen3-4B-Instruct-2507 y de los 1.500 prompts de RaR-Medicine.
- Limitaciones de idioma: los idiomas soportados no están declarados; el entrenamiento se realizó sobre un conjunto de datos médico concreto y podría degradar capacidades generales del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de investigación y la ausencia de garantías desaconsejan su uso en producción sin evaluación adicional.
- Estado del entrenamiento no publicado: no se incluyen optimizador, entrenador ni cargador de datos, por lo que la reanudación exacta del entrenamiento no es posible desde este repositorio.
- Modo de razonamiento desactivado: no se espera comportamiento de cadena de pensamiento explícita, lo que limita su uso en tareas que requieran razonamiento paso a paso visible.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-015
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio alternativo mencionado en la model card (mismo experimento, ruta HYU-NLP-EVAL): https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-015
