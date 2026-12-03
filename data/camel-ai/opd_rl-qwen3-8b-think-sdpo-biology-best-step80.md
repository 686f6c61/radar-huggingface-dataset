# camel-ai/opd_rl-qwen3-8b-think-sdpo-biology-best-step80

## Resumen

`opd_rl-qwen3-8b-think-sdpo-biology-best-step80` es un checkpoint de investigación derivado de Qwen3-8B (8.190.735.360 parámetros) publicado por el equipo camel-ai. No es un modelo de producción, sino un artefacto experimental del estudio `opd_rl`, que investiga si la autodestilación con información privilegiada en el prompt del profesor (SDPO) degrada el razonamiento de un modelo en dominios distintos a los de entrenamiento en comparación con GRPO. Este checkpoint concreto es el paso 80 de 400 de una ejecución SDPO entrenada sobre el nivel 3 de SciKnowEval en la asignatura de Biología.

El modelo parte de Qwen3-8B con el modo de razonamiento activado (thinking on) y se ajusta con SDPO: un profesor que es una copia EMA del propio alumno, con una respuesta hermana correcta insertada en su prompt, y 8 respuestas generadas por pregunta con una tasa de aprendizaje de 1e-5. El resultado en su dominio propio es un incremento de precisión del 33,6% al 60,4% en el fichero de test de Biología, pero con una caída simultánea y severa en los otros tres dominios evaluados (Física, Química y Materiales), lo que constituye precisamente el hallazgo que el estudio documenta.

Su relevancia es metodológica, no práctica: sirve para analizar cómo las técnicas de autodestilación con profesores privilegiados pueden producir ajustes que sobreajustan al dominio entrenado y colapsan el razonamiento general, además de generar respuestas más cortas que alucinan una "solución original" que solo el profesor vio. La licencia es Apache 2.0 y los pesos están en safetensors, con un repositorio de 16,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros con modo de razonamiento explícito (thinking on). Sobre esa base se aplica SDPO (self-distillation with privileged information): el profesor es una copia EMA del alumno cuyo prompt incluye una respuesta hermana correcta a la misma pregunta, y el alumno se entrena para reproducir la distribución del profesor. Se generan 8 respuestas por pregunta, con una tasa de aprendizaje de 1e-5 y 32 preguntas por paso, en orden fijo, sobre el split de entrenamiento del nivel 3 de SciKnowEval en Biología.

El entrenamiento se ejecutó con Miles (SGLang + Megatron), usando el fork `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`. El checkpoint corresponde al paso 80 de 400, seleccionado por ser el guardado con mejor puntuación de validación en el dominio propio. La model card advierte de que la reproducción de SDPO de verl por parte de Miles no cumplió la regla preregistrada en 2 de 16 guardados (con desviaciones de −5,5 y −7,8 puntos), por lo que deben considerarse posibles efectos del framework de ese orden de magnitud. No se documenta en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de SciKnowEval nivel 3 de Biología.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo thinking, con bloques `<reasoning>` y `<answer>` solicitados por el prompt del sistema de SciKnowEval.
- Resolución de preguntas de opción múltiple (A–D) sobre conocimiento científico, específicamente en el dominio de Biología del nivel 3 de SciKnowEval.
- Razonamiento científico en Física, Química y Materiales, aunque con rendimiento degradado respecto al modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: modo thinking activable mediante `enable_thinking=True` en la plantilla de chat; no se documentan visión ni audio.

## Casos de uso

- Investigación sobre métodos de ajuste con RL: el checkpoint permite reproducir y analizar el comportamiento de SDPO frente a GRPO en un dominio concreto, comparando curvas de precisión por paso y longitud de respuesta.
- Análisis de olvido catastrófico y regresión entre dominios: sirve para estudiar cómo el ajuste en Biología degrada Física (71,3% a 50,8%), Química (52,9% a 39,1%) y Materiales (65,8% a 48,2%) en el mismo modelo base.
- Auditoría de alucinación inducida por el profesor: permite examinar las respuestas que mencionan una "solución original" que solo el profesor privilegiado vio, un fenómeno documentado en el estudio y útil para diseñar detectores de este patrón.
- Evaluación de frameworks de entrenamiento: al estar entrenado con Miles y existir una comparación con la reproducción de verl, se puede usar para medir la variabilidad introducida por el framework en experimentos de RL.
- Estudio de la longitud de respuesta como señal de colapso: con respuestas 4–10 veces más cortas que las de GRPO según el hallazgo del experimento, el checkpoint sirve para calibrar métricas de brevedad anómala en modelos de razonamiento.
- Docencia y divulgación sobre RLHF/RLVR: como ejemplo reproducible de un checkpoint intermedio con métricas propias y cruzadas publicadas, es adecuado para ilustrar en cursos cómo se evalúa un ajuste científico y qué errores de generalización aparecen.
- Línea base en experimentos de destilación: dado que la model card publica la precisión del modelo sin entrenar en los cuatro ficheros, este checkpoint puede actuar como referencia entrenada en Biología para comparar nuevas variantes de SDPO.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 50,8 | 71,3 |
| Chemistry | 39,1 | 52,9 |
| Material | 48,2 | 65,8 |
| Biology | 60,4 | 33,6 |

En el dominio propio (Biología), la mejora es de +26,8 puntos (intervalo del 95% sobre preguntas: [+11,4, +40,8]), lo que cumple la regla preregistrada del estudio para contar como evidencia. El hallazgo global del experimento al que pertenece este checkpoint es que, con thinking activado, SDPO entrenado en Química o Materiales queda 33–37 puntos por debajo de GRPO en los ficheros de test de Física y Materiales en el paso 400, ya en su mejor paso de dominio propio.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más caché KV; en la práctica se recomienda al menos 24 GB para contexto moderado.
- Cuantización a 8 bits: en torno a 8–9 GB de pesos; a 4 bits, en torno a 4,5–5 GB, aunque no se publican ficheros GGUF en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue en bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 con contexto moderado o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 en bfloat16 con gestión de contexto, y en GPUs de 12–16 GB si se cuantiza.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en Biología (SciKnowEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SDPO, paso 80) | 8,19 B | no disponible | 60,4% | Apache 2.0 | Hugging Face, 113 descargas |
| Qwen3-8B sin entrenar | 8,19 B | no disponible | 33,6% | Apache 2.0 | Hugging Face (Qwen/Qwen3-8B) |
| Variantes SDPO entrenadas en Química o Materiales del mismo estudio | 8,19 B | no disponible | no disponible para Biología en la información proporcionada | Apache 2.0 | Repositorio `camel-ai/opd_rl` |
| GRPO sobre Qwen3-8B (referencia del estudio) | 8,19 B | no disponible | no disponible en cifras absolutas; se reporta 33–37 puntos por encima de SDPO en Física y Materiales | no disponible | no disponible |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una única ejecución, no una versión ajustada para producción; la propia model card lo describe como material para análisis.
- Regresión severa entre dominios: pierde 20,5 puntos en Física, 13,8 en Química y 17,6 en Materiales respecto al modelo sin entrenar.
- Alucinación inducida por el profesor: las respuestas tienden a mencionar una "solución original" que solo el profesor privilegiado vio, y son 4–10 veces más cortas que las de GRPO.
- Posibles efectos del framework: la reproducción de SDPO de verl por parte de Miles incumplió la regla preregistrada en 2 de 16 guardados, con desviaciones de −5,5 y −7,8 puntos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se realizó sobre preguntas en el formato de SciKnowEval, sin datos de cobertura multilingüe.
- Longitud de contexto: no especificada en la información proporcionada; debe asumirse la del modelo base Qwen3-8B.
- Licencia Apache 2.0, que permite uso comercial, pero el estado experimental y el rendimiento degradado desaconsejan su uso en producción.
- El prompt de evaluación está acoplado al formato de SciKnowEval (bloques `<reasoning>` y `<answer>`, opciones A–D, "Please reason step by step"); fuera de ese formato el comportamiento no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-sdpo-biology-best-step80
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto en GitHub: `camel-ai/opd_rl` (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Dataset con las salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de Miles utilizado: `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`
- SciKnowEval: no disponible enlace directo en la información proporcionada
