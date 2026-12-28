# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-012

## Resumen

RaR-Medicine OnlineRubrics-Every dense step 12 es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5. Se trata de un checkpoint de investigación correspondiente a la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, entrenado con el framework veRL y orientado a tareas del ámbito médico mediante una metodología basada en rúbricas generadas en línea ("online rubrics").

El modelo conserva la arquitectura densa Qwen3 de 4B parámetros y la licencia Apache 2.0 del modelo base, y se distribuye en formato safetensors compatible con transformers y con el ecosistema text-generation-inference. Es relevante ahora porque los checkpoints de ajuste fino con RL y recompensas por rúbricas aplicadas a dominios especializados (medicina) representan una línea activa de trabajo para mejorar el razonamiento clínico en modelos pequeños desplegables localmente.

No obstante, la información pública del repositorio es mínima: no incluye datos de entrenamiento, benchmarks, idiomas ni detalles de cuantización, por lo que buena parte de la ficha se declara como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (fine-tune de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (el checkpoint raíz se ofrece en BF16; el repositorio contiene además `original_checkpoint/` con pesos de veRL) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint raíz en BF16; también `original_checkpoint/` de veRL) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso con 4.022.468.096 parámetros, y ha sido ajustado mediante veRL (framework de aprendizaje por refuerzo para LLM). La ejecución se identifica como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, lo que sugiere un entrenamiento de fase 1 con recompensas basadas en rúbricas ("online rubrics") sobre un corpus de medicina. El checkpoint correspondiente al paso 12 ("step-012") es el artefacto publicado.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otros métodos adicionales más allá de la metodología de rúbricas implícita en el nombre del run. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El repositorio contiene dos vistas de los pesos: un modelo BF16 listo para inferencia en la raíz y un `original_checkpoint/` con los ficheros nativos de veRL (solo parámetros del modelo).

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, etiqueta `conversational`).
- Hereda del modelo base las capacidades generales de Qwen3-4B-Instruct, incluidas instrucciones y razonamiento, aunque el ajuste está orientado a medicina.
- Posible soporte de etiquetas think del modelo base: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponible (el pipeline es solo texto).

## Casos de uso

- Puntuación automatizada de respuestas clínicas: el modelo puede usarse como evaluador/critico de respuestas médicas generadas por otros sistemas, aprovechando su entrenamiento con rúbricas.
- Investigación sobre RL con rúbricas en dominios especializados: sirve como checkpoint intermedio para estudiar la dinámica de entrenamiento (paso 12) y reproducir experimentos con veRL.
- Asistencia en triaje o preguntas frecuentes de salud de baja complejidad en entornos controlados de investigación, siempre con supervisión humana.
- Generación de resúmenes de notas clínicas sintéticas en pipelines de prototipado, comprobando deriva respecto al modelo base.
- Evaluación comparativa de ajustes finos (ablation): comparar este checkpoint frente a Qwen3-4B-Instruct-2507 en tareas médicas para medir el efecto del ajuste.
- Base para nuevos ajustes (continual fine-tuning): al ser un modelo denso de 4B con licencia Apache 2.0, puede servir de punto de partida para experimentos posteriores en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No constan métricas de MMLU, MedQA, HumanEval, GSM8K ni comparativas con otros modelos en el repositorio ni en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 con 4,02 B parámetros requiere aproximadamente 8 GB de VRAM solo para pesos, más la memoria del contexto (KV cache). En cuantizaciones de 8 bits o 4 bits podría rondar 4-5 GB y 2,5-3 GB respectivamente, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para inferencia de producción; RTX 3090 / RTX 4090 (24 GB) para inferencia BF16 holgada.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más en BF16 con contexto moderado, o en GPUs de 8-10 GB si se cuantiza (no se ofrecen GGUFs oficiales).
- Opciones de despliegue: transformers y text-generation-inference (etiquetas `text-generation-inference` y `endpoints_compatible`). llama.cpp, Ollama o vLLM no están confirmados en la ficha, aunque vLLM debería funcionar con arquitectura Qwen3 densa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RaR-Medicine step-012 (este) | 4,02 B | no disponible | Apache 2.0 | Fine-tune médico con RL de rúbricas, paso 12, uso de investigación |
| Qwen/Qwen3-4B-Instruct-2507 | 4 B | no disponible en la información | Apache 2.0 | Modelo base oficial; benchmarks públicos disponibles en su card |
| Otros fine-tunes médicos basados en Qwen3-4B | variable | no disponible | variable (habitualmente Apache 2.0) | no disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de validación ni de comunidad que lo respalde.
- La model card indica explícitamente "Research use only": aunque la licencia es Apache 2.0, el autor restringe el uso a investigación.
- Es un checkpoint intermedio (paso 12): no representa el modelo final de la ejecución y puede mostrar comportamiento inestable.
- Riesgo de alucinación en contenido médico: los modelos de 4B pueden generar información clínica incorrecta; no debe usarse para decisiones médicas sin supervisión humana.
- Sesgos: no documentados en la información disponible, pero heredados del modelo base y del corpus de entrenamiento no especificado.
- Limitaciones de idioma: no se especifican idiomas soportados; el modelo base soporta varios idiomas, pero el ajuste puede degradar el rendimiento fuera del inglés.
- Contexto máximo no documentado.
- No hay benchmarks publicados que permitan verificar mejoras sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-012
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
