# davidheineman/r1-1.5b-reuse-set-cover-16-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Set cover — 16 questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo completo, sino de un ajuste fino mediante PEFT (Parameter-Efficient Fine-Tuning) que modifica el comportamiento del modelo base para una tarea concreta: la resolución de problemas de "Set cover" (cobertura de conjuntos) a partir de un pool reducido de 16 preguntas y 4.096 respuestas de entrenamiento.

El interés de esta ficha es fundamentalmente metodológico. El adaptador se enmarca en el campo de la "science-of-rl-data" (ciencia de los datos para aprendizaje por refuerzo), es decir, el estudio de cómo la composición, reutilización y selección de datos de entrenamiento afecta al comportamiento de modelos ajustados con RL. El nombre del repositorio sugiere un experimento sobre reutilización de datos: se entrena un "teacher" LoRA final sobre un conjunto muy pequeño de preguntas, probablemente para estudiar fenómenos de sobreajuste, memorización o destilación en entornos controlados.

Por su naturaleza de adaptador de investigación, el modelo no está pensado para uso en producción ni para tareas generales. Hereda del modelo base DeepSeek-R1-Distill-Qwen-1.5B una arquitectura transformer de 1.500 millones de parámetros con capacidad de razonamiento tipo cadena de pensamiento, pero el ajuste LoRA lo especializa en un dominio muy restringido. Los datos de licencia, idiomas y benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen-1.5B) con adaptador LoRA (PEFT) |
| Parametros totales | ~1.500 millones (modelo base); el adaptador LoRA añade un número reducido de parámetros no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información del adaptador; heredada del modelo base (no confirmada aquí) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones que soporte transformers/GGUF, no confirmadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base en transformers |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se construye sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo transformer decoder-only de aproximadamente 1.500 millones de parámetros destilado del modelo de razonamiento DeepSeek-R1. Sobre esta base se aplica un ajuste LoRA (Low-Rank Adaptation), que congela los pesos originales e introduce matrices de bajo rango entrenables en determinadas capas, reduciendo drásticamente el coste de entrenamiento y el tamaño del artefacto (0,1 GB en el repositorio).

Según la model card, se trata de "un LoRA teacher final para Set cover, entrenado durante 4.096 respuestas con un pool de 16 preguntas". Esto indica un régimen de entrenamiento con reutilización intensiva de datos: 16 preguntas distintas generan 4.096 respuestas, lo que implica múltiples muestras por pregunta. El contexto de "science-of-rl-data" sugiere que el objetivo es estudiar cómo la reutilización de datos afecta al aprendizaje, probablemente mediante RL o destilación de un teacher. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otros métodos de alineamiento. Tampoco se detalla la configuración del LoRA (rango, alpha, capas objetivo).

## Capacidades

- Generación de texto condicionada al dominio de problemas de cobertura de conjuntos (Set cover), para el que fue ajustado.
- Razonamiento tipo cadena de pensamiento heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B, con etiquetas think.
- Resolución de problemas algorítmicos y combinatorios en el ámbito del experimento.
- No se documenta soporte de tool calling ni function calling en el adaptador.
- No se documenta soporte explícito de agentes o razonamiento multi-paso fuera del dominio de entrenamiento.
- Capacidades multilingües no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación en ciencia de datos para RL: el adaptador sirve como artefacto de estudio para analizar cómo la reutilización de un pool pequeño de preguntas (16) afecta al comportamiento del modelo; se usaría cargándolo con PEFT sobre el modelo base y evaluando su rendimiento en el conjunto de preguntas de Set cover.
- Reproducción de experimentos de destilación: permite reproducir el "teacher" final de un pipeline de entrenamiento con RL, comparando sus salidas con las de estudiantes entrenados con distintos esquemas de datos.
- Análisis de sobreajuste y memorización: al entrenarse con 4.096 respuestas sobre solo 16 preguntas, es útil para medir hasta qué punto el modelo memoriza las respuestas frente a generalizar a variantes del problema.
- Estudio de adaptadores LoRA como objetos de investigación: su reducido tamaño (0,1 GB) facilita el versionado, la comparación y el intercambio de adaptadores entre investigadores.
- Evaluación de metodologías de selección de datos: sirve como referencia en experimentos que comparan estrategias de muestreo o cobertura de conjuntos de preguntas.
- Docencia y formación en PEFT: ejemplo mínimo y reproducible de cómo aplicar un adaptador LoRA sobre un modelo de razonamiento de 1,5B en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precisión fp16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB (estimaciones orientativas, no confirmadas para este adaptador).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 son suficientes. Para entrenamiento o evaluación a gran escala, A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de GPU modernas con 6 GB o más de VRAM.
- Opciones de despliegue: carga mediante transformers + peft (según el snippet de la model card); el modelo base puede servirse con vLLM, TGI o llama.cpp, aunque la integración del adaptador LoRA requiere soporte específico de cada framework (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-cover-16-questions | ~1,5B (base) + LoRA | no disponible | Adaptador LoRA de investigación | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | no disponible en esta ficha | Modelo completo de razonamiento | no disponible en esta ficha | Hugging Face (modelo base) |
| Qwen2.5-1.5B | ~1,5B | 32K (referencia general, no confirmada aquí) | Modelo completo | Apache 2.0 (referencia general, no confirmada aquí) | Hugging Face |

La comparación directa con alternativas de la misma categoría (adaptadores LoRA de investigación sobre modelos de razonamiento de 1,5B) no está disponible en la información proporcionada. El modelo base DeepSeek-R1-Distill-Qwen-1.5B es el referente más directo, ya que el adaptador modifica su comportamiento solo en el dominio de Set cover.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar del modelo base, puede reproducir sesgos presentes en los datos de destilación de DeepSeek-R1.
- Riesgo de alucinación: elevado fuera del dominio de Set cover, ya que el adaptador está especializado en un pool muy reducido de 16 preguntas.
- Limitaciones de contexto e idioma: no se especifican; el adaptador no documenta idiomas soportados ni longitud de contexto propia.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial. Debe verificarse la licencia del modelo base y del adaptador antes de cualquier uso en producción.
- Caveat de producción: es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia de validación externa, benchmarks ni mantenimiento. No debe usarse en sistemas productivos sin una evaluación exhaustiva.
- El ajuste sobre 16 preguntas con 4.096 respuestas sugiere un alto riesgo de sobreajuste y escasa generalización fuera del conjunto de entrenamiento.
- Requiere cargar el modelo base por separado; el repositorio solo contiene el adaptador LoRA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-cover-16-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
