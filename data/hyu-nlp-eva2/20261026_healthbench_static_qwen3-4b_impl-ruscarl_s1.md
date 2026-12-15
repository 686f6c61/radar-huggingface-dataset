# HYU-NLP-EVA2/20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1

## Resumen

El modelo `20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario HYU-NLP-EVA2. Se trata de un experimento de aprendizaje por refuerzo (reinforcement learning) orientado al benchmark HealthBench, con evaluación mediante rúbricas por ítem (per-item rubric). El repositorio publica únicamente checkpoints intermedios del entrenamiento, no un modelo final consolidado.

El entrenamiento se inició el 26 de octubre de 2026 con un objetivo de 140 pasos, y se reanudó el 27 de octubre de 2026 desde el checkpoint local completo del paso 140 hasta un total de 280 pasos. Los checkpoints se suben de forma asíncrona durante el entrenamiento, organizados en subcarpetas `checkpoints/global_step_XXXXXX/` con pesos en BF16 safetensors, configuración y tokenizador.

Por su naturaleza experimental y su enfoque específico en HealthBench, este modelo es relevante para investigadores que estudian el ajuste por refuerzo en dominios de salud y la evaluación con rúbricas estáticas, más que para despliegues de producción generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507; detalles específicos no disponibles) |
| Parametros totales | 4B (según el modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parámetros. Sobre este modelo se aplicó un proceso de ajuste fino mediante aprendizaje por refuerzo (reinforcement learning) en el contexto del benchmark HealthBench, utilizando una metodología de rúbricas por ítem (per-item rubric).

El entrenamiento se estructuró en dos fases: una primera ejecución iniciada el 26 de octubre de 2026 con objetivo de 140 pasos, y una reanudación el 27 de octubre de 2026 desde el checkpoint local del paso 140 hasta alcanzar 280 pasos totales. Los checkpoints se publican de forma asíncrona en subcarpetas `checkpoints/global_step_XXXXXX/`, cada una con pesos BF16 safetensors, configuración y tokenizador. Los resultados de entrenamiento y el estado de reanudación permanecen en el archivo local del experimento y no se publican. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como DPO o RLHF más allá del aprendizaje por refuerzo mencionado.

## Capacidades

- Generación de texto en el dominio general, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a preguntas, con especial énfasis en el dominio de salud y el benchmark HealthBench.
- Ajuste mediante aprendizaje por refuerzo con evaluación por rúbricas por ítem.
- Capacidades de instrucción heredadas del modelo base (Qwen3-4B-Instruct-2507).
- No se documentan capacidades específicas de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a dominios de salud: el modelo sirve como punto de partida para estudiar cómo el RL con rúbricas por ítem afecta al rendimiento en HealthBench, comparando checkpoints intermedios (pasos 11, 140, 280, etc.).
- Evaluación de metodologías de rúbricas estáticas: los checkpoints permiten analizar la evolución del modelo a lo largo del entrenamiento y validar la estabilidad de la evaluación por rúbricas.
- Reproducción de experimentos de fine-tuning: al publicar checkpoints intermedios con configuración y tokenizador, el repositorio facilita la reproducción de experimentos de RL sobre Qwen3-4B.
- Análisis de la dinámica de entrenamiento: la disponibilidad de múltiples checkpoints (global_step_XXXXXX) permite estudiar curvas de aprendizaje y posibles regresiones durante el ajuste.
- Benchmarking comparativo de modelos ajustados en salud: el modelo puede compararse con otros ajustes sobre Qwen3-4B para evaluar el impacto del RL en tareas de HealthBench.
- Docencia y formación en técnicas de RL para LLM: los checkpoints intermedios son útiles como material didáctico para ilustrar el proceso de ajuste por refuerzo paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4B parámetros en BF16, se estima un requisito de aproximadamente 8-10 GB de VRAM para inferencia en precisión completa; no se proporcionan cifras oficiales en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (4B), cabría esperar compatibilidad con GPU consumer de gama alta (por ejemplo, RTX 4090 con 24 GB), pero no se confirma en la documentación.
- Cabe en GPU consumer: no confirmado en la información disponible; el tamaño de 4B en BF16 sugiere que sí en GPU con al menos 10-12 GB de VRAM, pero no se documenta.
- Opciones de despliegue: la model card muestra carga mediante `transformers` (`AutoModelForCausalLM.from_pretrained` con `subfolder`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1 | 4B (base Qwen3-4B) | no disponible | no disponible | no disponible | Hugging Face (checkpoints asíncronos) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada | Hugging Face |
| Otros ajustes sobre Qwen3-4B | 4B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base Qwen/Qwen3-4B-Instruct-2507, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio publica únicamente checkpoints intermedios de un experimento de entrenamiento; no es un modelo final consolidado ni validado para producción.
- El tamaño del repositorio (2252.6 GB) refleja la acumulación de múltiples checkpoints, no el tamaño de un único modelo.
- No se dispone de información sobre la licencia, lo que impide determinar restricciones de uso comercial.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto o idioma en la información proporcionada.
- Al estar orientado al benchmark HealthBench, el modelo puede presentar un ajuste excesivo a las rúbricas de evaluación y no generalizar bien fuera de ese dominio.
- Los resultados de entrenamiento y el estado de reanudación no se publican, lo que limita la reproducibilidad completa del experimento.
- No se documentan opciones de cuantización ni formatos alternativos (GGUF, etc.), lo que restringe su despliegue en entornos con recursos limitados.
- La ausencia de datos de benchmarks impide evaluar su rendimiento real frente al modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HYU-NLP-EVA2/20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1
- Colección de experimentos (checkpoints por ítem): https://huggingface.co/collections/HYU-NLP-EVA2/20261027-healthbench-qwen3-4b-per-item-checkpoints-6adf71a8d93db25bb7ab22cb
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
