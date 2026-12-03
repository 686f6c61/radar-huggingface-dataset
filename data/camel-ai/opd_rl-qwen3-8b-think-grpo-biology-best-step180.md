# camel-ai/opd_rl-qwen3-8b-think-grpo-biology-best-step180

## Resumen

El modelo `opd_rl-qwen3-8b-think-grpo-biology-best-step180` es un checkpoint de investigación publicado por el equipo de camel-ai, derivado del modelo base Qwen/Qwen3-8B con el modo de razonamiento (thinking) activado. No se trata de un lanzamiento afinado para producción, sino de un artefacto experimental conservado para el análisis dentro del estudio `opd_rl`, que investiga si la autodestilización con información privilegiada en el prompt del profesor (SDPO) degrada el rendimiento de un modelo de razonamiento en dominios no entrenados en comparación con GRPO.

El checkpoint corresponde al paso 180 de 400 de un entrenamiento con GRPO sobre preguntas de opción múltiple de nivel 3 del conjunto SciKnowEval en la categoría de Biología. El modelo base tiene 8.190.735.360 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 16,4 GB.

Su relevancia es metodológica: sirve como evidencia empírica sobre el comportamiento de GRPO frente a SDPO en tareas de razonamiento científico, y permite reproducir los resultados del estudio. La mejora en el dominio propio (Biología) es de +18,5 puntos porcentuales, mientras que en los dominios ajenos el rendimiento se mantiene prácticamente plano o ligeramente inferior al del modelo sin entrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con modo thinking |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros con capacidad de razonamiento explícito mediante etiquetas think. Sobre esta base se aplicó un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization), usando únicamente la recompensa de respuesta correcta, 8 respuestas por pregunta y una tasa de aprendizaje de 1e-6. El entrenamiento se ejecutó con verl, sobre el fork de xinhua de la implementación lasgroup/SDPO (commit `3175342`).

Los datos de entrenamiento son preguntas de opción múltiple de nivel 3 del conjunto SciKnowEval en la categoría de Biología (split de entrenamiento), con orden fijo de preguntas y 32 preguntas por paso. El checkpoint publicado es el paso 180 de 400, seleccionado por ser el guardado con la mejor puntuación de validación en el dominio propio. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de esta categoría.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo thinking, con bloques `<reasoning>` y `<answer>` según el formato de prompt de SciKnowEval.
- Resolución de preguntas de opción múltiple (A–D) sobre conocimiento científico, con especial énfasis en Biología tras el entrenamiento.
- Razonamiento científico en dominios como Física, Química, Materiales y Biología, aunque el rendimiento en dominios ajenos al entrenamiento no mejora respecto al modelo base.
- Conversación multi-turno mediante plantilla de chat de Qwen3 con `enable_thinking=True`.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente; el modelo soporta razonamiento encadenado por su modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigación sobre métodos de RL para modelos de razonamiento: el checkpoint permite reproducir y analizar el comportamiento de GRPO frente a SDPO en tareas científicas, comparando curvas de aprendizaje y degradación en dominios ajenos.
- Evaluación de transferencia entre dominios: sirve para medir cómo un ajuste específico en Biología afecta al rendimiento en Física, Química y Materiales, usando los cuatro ficheros de test de SciKnowEval.
- Estudio de estabilidad del entrenamiento con GRPO: al ser el paso 180 de 400 con la mejor validación propia, permite analizar la evolución de la recompensa y el sobreajuste al dominio.
- Generación de respuestas razonadas en preguntas de biología de nivel universitario: el modelo produce cadenas de razonamiento explícitas con una precisión del 52,1% en su dominio de entrenamiento, útil como línea base en experimentos educativos.
- Análisis de longitud y estilo de las respuestas: el estudio documenta que las respuestas de los modelos SDPO son 4–10 veces más cortas y mencionan soluciones "originales" del profesor; este checkpoint GRPO sirve como contraste para ese análisis.
- Reproducción de experimentos con verl y el fork de SDPO: el checkpoint y el código asociado permiten reentrenar y comparar configuraciones de recompensa y datos.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 66,7 | 71,3 |
| Chemistry | 53,2 | 52,9 |
| Material | 64,5 | 65,8 |
| Biology | 52,1 | 33,6 |

En el dominio propio (Biología) la mejora es de +18,5 puntos porcentuales (intervalo del 95% sobre preguntas: [+4,2, +31,5]). En los dominios ajenos el rendimiento se mantiene dentro de un margen de ±4,6 puntos respecto al modelo sin entrenar.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más memoria para el contexto y el KV cache; se recomienda al menos 24 GB para secuencias largas.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para despliegue con contexto largo y batch alto; RTX 4090 (24 GB) viable en bfloat16 con batch pequeño o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantización a 8 bits o 4 bits; en 16 GB (RTX 4080, 4060 Ti) solo con cuantización agresiva.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no están documentados explícitamente en la información proporcionada, aunque al ser un modelo Qwen3 estándar en safetensors son opciones habituales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Biología (SciKnowEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO, paso 180) | 8,19 B | No disponible | 52,1% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base sin entrenar) | 8,19 B | No disponible | 33,6% | Apache 2.0 | Hugging Face |
| Checkpoints SDPO del mismo estudio | 8,19 B | No disponible | No disponible | Apache 2.0 | Hugging Face (camel-ai/opd_rl) |

La comparación principal es contra el modelo base, ya que el estudio se centra en el efecto del entrenamiento GRPO frente a SDPO. No se dispone de datos de otros modelos de 8B evaluados en SciKnowEval en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación de una única ejecución, no un lanzamiento afinado ni validado para producción.
- El rendimiento en dominios ajenos al entrenamiento (Física, Materiales) es igual o ligeramente inferior al del modelo base; no debe esperarse transferencia positiva.
- La precisión en el dominio propio es del 52,1%, insuficiente para aplicaciones de alta fiabilidad sin verificación humana.
- Riesgo de alucinación inherente a los modelos de razonamiento; las cadenas de razonamiento pueden contener pasos plausibles pero incorrectos.
- Idiomas soportados no documentados; el uso está orientado a prompts en inglés según el formato de SciKnowEval.
- Sesgos conocidos: no documentados específicamente, pero heredados del modelo base Qwen3-8B y de los datos de SciKnowEval.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto experimental se recomienda precaución y validación adicional antes de cualquier despliegue.
- El formato de prompt esperado incluye bloques `<reasoning>` y `<answer>`; usos fuera de ese formato pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-grpo-biology-best-step180
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Dataset de salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de SDPO utilizado: lasgroup/SDPO (commit `3175342`, fork de xinhua)
- Librería de entrenamiento: verl
