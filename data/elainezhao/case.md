# ElaineZhao/CASE

## Resumen
CASE-Qwen3.5-9B-GPT5.6Sol es un checkpoint de Qwen3.5-9B sometido a un post-entrenamiento adicional mediante el método CASE (Curriculum-based Adaptive Selection Engine, según la nomenclatura del paper "Learning at and Beyond the Competence Boundary for On-Policy Post-Training"), desarrollado por ElaineZhao. El modelo parte del checkpoint base Qwen/Qwen3.5-9B y se especializa en tareas de programación basadas en texto, con evaluación complementaria en matemáticas y razonamiento financiero.

La innovación principal no reside en una arquitectura nueva, sino en la estrategia de entrenamiento: CASE combina selección de tareas en la "frontera de competencia" del estudiante (aquellas con tasa de éxito empírica entre 0 y 1) con generación dirigida de tareas por parte de un profesor (GPT-5.6 Sol) guiado por los fallos recurrentes en validación. El estudiante se optimiza con GRPO usando trayectorias on-policy y recompensas basadas en ejecución de programas contra tests.

El resultado es un fine-tune de 9.400 millones de parámetros, licencia MIT, formato safetensors y pipeline image-text-to-text, lo que sugiere que hereda las capacidades multimodales del Qwen3.5-9B base. Es relevante para quienes investigan post-entrenamiento on-policy con curriculos adaptativos y para desarrolladores que necesitan un modelo de código de tamaño medio con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de atención no disponibles) |
| Parametros totales | 9.409.813.744 (9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa prompts de 4.096 y respuestas de 8.192 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un fine-tune de Qwen3.5-9B, por lo que hereda la arquitectura transformer del checkpoint base (los detalles específicos de atención, normalización y tokenizador no se detallan en la información disponible). El post-entrenamiento se realiza con el framework verl, GRPO de parámetros completos con FSDP2 y rollouts con vLLM, sobre 4 GPUs NVIDIA H100.

El procedimiento CASE consta de seis rondas (0 a 5) con 15 pasos de GRPO por ronda. La ronda 0 parte del split de entrenamiento preparado de APPS (4.449 tareas). En rondas posteriores, el estudiante genera múltiples respuestas por tarea y se retienen aquellas con tasa de éxito empírica estrictamente entre 0 y 1 (frontera de competencia). Los fallos recurrentes en validación (APPS test, LiveCodeBench, BigCodeBench) guían a GPT-5.6 Sol para generar 200 tareas verificadas por ronda, que se añaden al pool acumulado. El estudiante se optimiza con trayectorias frescas on-policy y recompensas de ejecución contra tests, sin objetivo de imitación de respuestas del profesor. Hiperparámetros: learning rate 1e-6, batch 64, 8 rollouts por prompt, coeficiente KL 1e-3.

## Capacidades
- Generación de código en tareas de programación basadas en texto (foco principal del post-entrenamiento).
- Razonamiento matemático, evaluado en GSM8K, MATH-500, AIME 2024, AIME 2025, HMMT 2025 y HMMT 2026.
- Razonamiento financiero, evaluado en FinReason y FinChain.
- Razonamiento de competición en código, evaluado en CodeContests.
- Capacidad multimodal image-text-to-text heredada del pipeline declarado (Qwen3.5-9B base), aunque el entrenamiento se centra en tareas de texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el entrenamiento con recompensas de ejecución favorece la resolución iterativa de problemas.
- Capacidades multilingües: no disponible.

## Casos de uso
- Generación de código en producción: el modelo se ha optimizado con recompensas de ejecución contra tests, lo que lo hace adecuado para tareas de síntesis de funciones y parches donde la corrección funcional es verificable.
- Resolución de problemas de competición: entrenado con datos tipo APPS y evaluado en CodeContests, puede emplearse en entornos de práctica algorítmica o generación de soluciones competitivas.
- Asistencia en pipelines de CI/CD: dado su enfoque en corrección ejecutable, puede integrarse como generador de tests o de correcciones sugeridas ante fallos de build, siempre con validación humana.
- Razonamiento matemático asistido: útil para tutores o herramientas que resuelven problemas de nivel GSM8K, MATH-500 o AIME, con la cautela de que los resultados out-of-loop no garantizan generalización.
- Análisis financiero asistido: los benchmarks FinReason y FinChain indican cierta capacidad para tareas de razonamiento financiero, aplicable a extracción y cálculo sobre documentos contables.
- Investigación en post-entrenamiento: sirve como referencia reproducible (código en GitHub, hiperparámetros publicados) para estudiar curriculos adaptativos y selección en la frontera de competencia.
- Fine-tuning posterior con licencia permisiva: al ser MIT, puede usarse como base para ajustes comerciales internos sin restricciones de licencia copyleft.

## Benchmarks y rendimiento
La model card incluye una tabla de benchmarks in-loop (APPS test, LiveCodeBench, BigCodeBench) y nueve benchmarks out-of-loop (CodeContests, GSM8K, MATH-500, AIME 2024, AIME 2025, HMMT 2025, HMMT 2026, FinReason, FinChain), pero los valores numéricos no están presentes en la información proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks completos en la informacion disponible.

| Benchmark | Qwen3.5-9B | CASE | Mejora |
|---|---|---|---|
| APPS test (in-loop) | no disponible | no disponible | no disponible |
| LiveCodeBench (in-loop) | no disponible | no disponible | no disponible |
| BigCodeBench (in-loop) | no disponible | no disponible | no disponible |
| CodeContests (out-of-loop) | no disponible | no disponible | no disponible |
| GSM8K (out-of-loop) | no disponible | no disponible | no disponible |
| MATH-500 (out-of-loop) | no disponible | no disponible | no disponible |
| AIME 2024 (out-of-loop) | no disponible | no disponible | no disponible |
| AIME 2025 (out-of-loop) | no disponible | no disponible | no disponible |
| HMMT 2025 (out-of-loop) | no disponible | no disponible | no disponible |
| HMMT 2026 (out-of-loop) | no disponible | no disponible | no disponible |
| FinReason (out-of-loop) | no disponible | no disponible | no disponible |
| FinChain (out-of-loop) | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18,8 GB solo para pesos (9,4 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomiendan 24 GB o más.
- Cuantización: no se publican pesos GGUF ni cuantizados; para inferencia en consumer GPU habría que cuantizar el checkpoint safetensors a 8 bits (≈9,4 GB) o 4 bits (≈4,7 GB) con herramientas como bitsandbytes o GPTQ/AWQ.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para entrenamiento e inferencia sin cuantizar; RTX 4090 (24 GB) viable en BF16 con contexto moderado o en cuantización de 8 bits.
- Consumer GPU: cabe en RTX 4090, RTX 3090 (24 GB) y en GPUs de 16 GB con cuantización de 4 bits.
- Despliegue: transformers (librería declarada), vLLM (usado en los rollouts de entrenamiento), TGI y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles; el entrenamiento usó 4 × H100 con vLLM, pero no se publican métricas de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CASE-Qwen3.5-9B-GPT5.6Sol | 9,4 B | no disponible | Post-entrenamiento en código con curriculo adaptativo | MIT | Hugging Face |
| Qwen3.5-9B (base) | 9,4 B | no disponible | Modelo generalista multimodal | según Qwen (no disponible en la informacion) | Hugging Face |
| Modelos de código de ~7-9 B (p. ej. Qwen2.5-Coder-7B) | ~7 B | 32 K típico | Fine-tune especializado en código | Apache 2.0 en variantes Qwen | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible porque los valores de benchmarks del checkpoint CASE no se incluyen en la información proporcionada.

## Limitaciones y advertencias
- El post-entrenamiento se centra exclusivamente en tareas de programación basadas en texto; el rendimiento en otras tareas puede degradarse respecto al base.
- Los benchmarks in-loop (APPS test, LiveCodeBench, BigCodeBench) participaron en la selección de checkpoints, por lo que sus resultados no son una estimación imparcial de generalización.
- Los nueve benchmarks out-of-loop no garantizan ausencia de contaminación en el preentrenamiento del modelo base.
- Riesgo de alucinación en código: aunque las recompensas son de ejecución, el modelo puede generar soluciones que pasen tests superficiales sin ser correctas en general.
- No se documentan sesgos conocidos ni evaluación multilingüe; el soporte de idiomas distintos del inglés no está verificado.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar.
- El checkpoint se libera con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- Los detalles de arquitectura (tipo de atención, tokenizador, ventana de contexto real) no se publican en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/ElaineZhao/CASE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Código del proyecto: https://github.com/ElaineZhao92/CASE
