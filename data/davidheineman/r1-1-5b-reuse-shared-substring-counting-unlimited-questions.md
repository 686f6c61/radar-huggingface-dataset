# davidheineman/r1-1.5b-reuse-shared-substring-counting-unlimited-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Shared substring counting — unlimited questions", desarrollado por davidheineman y publicado bajo el paraguas del proyecto science-of-rl-data. No es un modelo de propósito general, sino un "teacher" final de un experimento de aprendizaje por refuerzo orientado a estudiar la reutilización de datos durante el entrenamiento. Se construye sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un modelo destilado de 1.500 millones de parámetros derivado de la familia DeepSeek-R1.

El adaptador se ha entrenado para 4.096 respuestas sobre un conjunto de preguntas de cardinalidad ilimitada ("infinite-question pool") en la tarea concreta de contar subcadenas compartidas entre cadenas de texto. Por tanto, su relevancia es fundamentalmente metodológica: sirve para investigar cómo afecta la reutilización de datos y la variedad de preguntas al aprendizaje por refuerzo, más que para desplegarse como asistente en producción.

Al tratarse de un adaptador PEFT (LoRA) de escaso tamaño (0,1 GB de repositorio), requiere cargar el modelo base por separado. La información pública disponible es muy limitada: no se declaran licencia, idiomas ni resultados de evaluación, por lo que debe tratarse como un artefacto de investigación experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | No disponible (el adaptador LoRA se suma a los ~1.500 M del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en el repositorio) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de aproximadamente 1.500 millones de parámetros obtenido por destilación de DeepSeek-R1 sobre Qwen. El adaptador modifica un subconjunto de pesos del modelo base mediante matrices de bajo rango, lo que permite un entrenamiento eficiente en memoria sin reentrenar el modelo completo.

Según la model card, se trata de un "teacher" final entrenado con aprendizaje por refuerzo para 4.096 respuestas sobre un pool de preguntas ilimitado en la tarea de conteo de subcadenas compartidas. El objetivo declarado es estudiar la reutilización de datos ("data reuse") y el efecto de disponer de preguntas ilimitadas frente a conjuntos finitos. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. Tampoco se detalla el algoritmo de RL concreto ni hiperparámetros del adaptador (rango, alpha, módulos objetivo).

## Capacidades

- Generación de texto condicionada al adaptador LoRA sobre el modelo base destilado de R1.
- Razonamiento con etiquetas think heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Resolución de la tarea específica de conteo de subcadenas compartidas ("shared substring counting") para la que fue entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del que herede el modelo base.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión, audio ni modo thinking adicionales a las del modelo base.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como "teacher" de referencia para comparar experimentos en los que se varía el pool de preguntas (finito frente a ilimitado) y se mide el efecto sobre el aprendizaje.
- Estudio de currículos de preguntas sintéticas: permite analizar cómo la cardinalidad del conjunto de preguntas afecta a la generalización en tareas de conteo de subcadenas.
- Reproducción de experimentos de science-of-rl-data: al estar publicado con el código de carga estándar de PEFT, facilita replicar el pipeline de entrenamiento y evaluación descrito por el autor.
- Generación de datos de entrenamiento para tareas de conteo de subcadenas: puede emplearse para producir respuestas de referencia sobre las que entrenar o evaluar modelos más pequeños.
- Análisis de destilación sobre R1-Distill-Qwen-1.5B: útil para medir cuánto conocimiento de la tarea específica se puede inyectar en un modelo de 1,5 B mediante un adaptador de bajo rango.
- Evaluación de robustez ante preguntas ilimitadas: permite probar si el modelo mantiene el rendimiento cuando se le presentan preguntas fuera de la distribución del pool de entrenamiento.
- Docencia y divulgación: ejemplo práctico y ligero de cómo se estructura un adaptador LoRA para RL sobre un modelo destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0,1 GB, pero requiere cargar el modelo base de ~1,5 B. En fp16, el modelo base ocupa aproximadamente 3 GB de VRAM; en 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en fp16, y en 4 GB o más con cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), y, tras fusionar el adaptador con el modelo base, vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-shared-substring-counting-unlimited-questions | Adaptador LoRA sobre ~1,5 B | No disponible | No disponible | Hugging Face | Adaptador de investigación para conteo de subcadenas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1,5 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base destilado de R1; propósito general |
| Qwen2.5-1.5B | ~1,5 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Alternativa de tamaño similar de propósito general |

La comparación directa con alternativas de propósito general no es significativa, ya que este adaptador está especializado en una única tarea de investigación y no declara métricas de rendimiento.

## Limitaciones y advertencias

- Es un adaptador de investigación especializado en una tarea muy concreta (conteo de subcadenas compartidas); no debe usarse como asistente general.
- No se declara licencia, lo que impide determinar si su uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación y de degradación fuera de la distribución del pool de preguntas de entrenamiento.
- No se han publicado benchmarks ni evaluaciones de sesgo; no hay evidencia de robustez en dominios distintos al de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Al depender del modelo base, hereda sus sesgos y limitaciones, incluidos los del proceso de destilación de DeepSeek-R1.
- El entrenamiento con RL sobre preguntas ilimitadas puede producir sobreajuste a la plantilla de la tarea; se recomienda evaluar con preguntas externas antes de reutilizarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-unlimited-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio del autor en Hugging Face: https://huggingface.co/davidheineman
