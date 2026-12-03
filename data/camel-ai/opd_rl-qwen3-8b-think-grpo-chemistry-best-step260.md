# camel-ai/opd_rl-qwen3-8b-think-grpo-chemistry-best-step260

## Resumen

opd_rl-qwen3-8b-think-grpo-chemistry-best-step260 es un checkpoint de investigación derivado de Qwen/Qwen3-8B, publicado por el equipo camel-ai. No se trata de un lanzamiento de modelo afinado para producción, sino de un artefacto experimental conservado para el análisis de un estudio sobre destilación autoinducida (self-distillation) frente a GRPO en modelos de razonamiento. El modelo parte de Qwen3-8B con el modo de razonamiento activado y se entrena mediante GRPO (Group Relative Policy Optimization) sobre recompensa de respuesta correcta únicamente.

El entrenamiento emplea el split de entrenamiento de SciKnowEval nivel 3 de opción múltiple, concretamente la asignatura de Química, con orden fijo de preguntas y 32 preguntas por paso. Este checkpoint corresponde al paso 260 de 400, seleccionado por ser el guardado con mejor puntuación de validación en su propio dominio. Su relevancia es metodológica: forma parte de un experimento que mide si la destilación con información privilegiada en el prompt del profesor (SDPO) degrada el rendimiento del modelo en dominios no entrenados en comparación con GRPO.

Con 8.190.735.360 parámetros (8,19 mil millones) y pesos en safetensors de tipo bfloat16, el modelo mantiene la arquitectura y la ventana de contexto del Qwen3-8B original. La licencia es Apache 2.0, lo que permite uso comercial, aunque su naturaleza de checkpoint de investigación desaconseja el despliegue en producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking activado |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only denso de 8,19 mil millones de parámetros con modo de razonamiento (thinking) habilitado. Sobre esta base, el checkpoint aplica un ajuste por aprendizaje por refuerzo con GRPO, usando exclusivamente la recompensa de respuesta correcta (sin recompensa de formato ni de proceso), 8 respuestas generadas por pregunta y una tasa de aprendizaje de 1e-6. El entrenamiento se ejecuta con verl, sobre el fork de xinhua de lasgroup/SDPO (commit 3175342), y consume 32 preguntas por paso en orden fijo durante 400 pasos, de los cuales este es el guardado del paso 260.

Los datos de entrenamiento son preguntas de opción múltiple (A–D) del nivel 3 de SciKnowEval en la asignatura de Química. Los prompts siguen el formato de SciKnowEval: un mensaje de sistema que solicita bloques de razonamiento y respuesta, la pregunta con sus opciones y la instrucción de razonar paso a paso. No se documenta en la información disponible el volumen total de tokens de entrenamiento ni la composición completa del dataset más allá de esta asignatura y nivel. El experimento al que pertenece el checkpoint compara este enfoque GRPO con SDPO, y su hallazgo principal es que, con el modo thinking activado, SDPO entrenado en Química o Material queda 33–37 puntos por debajo de GRPO en los ficheros de test de Física y Material en el paso 400, con respuestas 4–10 veces más cortas que mencionan una solución "original" que solo el profesor vio.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo thinking activado (etiquetas think en la plantilla de chat).
- Resolución de preguntas de opción múltiple de nivel universitario en dominios científicos, con especial énfasis en Química tras el entrenamiento.
- Formato de salida estructurado con bloques de razonamiento y de respuesta, según la plantilla de SciKnowEval.
- Razonamiento multi-paso dentro de una misma respuesta, con hasta 16.384 tokens nuevos generados en la configuración de evaluación.
- Soporte de tool calling / function calling: no documentado en la información proporcionada (aunque Qwen3-8B base lo soporta, este checkpoint no lo declara).
- Capacidades de agente: no documentadas en la información proporcionada.
- Capacidades multilingües: no documentadas en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigación sobre aprendizaje por refuerzo: sirve como checkpoint de referencia para reproducir y analizar el comportamiento de GRPO frente a SDPO en tareas de razonamiento científico con modo thinking.
- Evaluación de degradación entre dominios: permite medir empíricamente cuánto pierde un modelo entrenado en Química al evaluarse en Física, Material o Biología, comparando con el Qwen3-8B sin entrenar.
- Análisis de longitud y estilo de razonamiento: al comparar sus respuestas con las del modelo base, se puede estudiar cómo el entrenamiento con recompensa de respuesta afecta a la extensión y estructura de la cadena de razonamiento.
- Generación de preguntas de opción múltiple resueltas en Química: útil para construir conjuntos de datos de evaluación o de entrenamiento en dominios científicos, dado su rendimiento del 72,3 % en su propio dominio.
- Baseline en pipelines de evaluación de modelos científicos: puede integrarse como punto de comparación en harnesses que midan exactitud en SciKnowEval y otros benchmarks de conocimiento científico.
- Estudio de formatos de prompt con bloques de razonamiento y respuesta: el modelo está ajustado a ese esquema, por lo que sirve para analizar la robustez del formato en tareas de razonamiento estructurado.
- Docencia e investigación en LLMs: como artefacto reproducible con código y resultados publicados, facilita experimentos de laboratorio sobre RLHF/RL y destilación.

## Benchmarks y rendimiento

Resultados en los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo (%) | Qwen3-8B sin entrenar (%) |
|---|---|---|
| Physics | 68,1 | 71,3 |
| Chemistry | 72,3 | 52,9 |
| Material | 64,0 | 65,8 |
| Biology | 34,8 | 33,6 |

El modelo supera al base en su dominio de entrenamiento (Química) con un cambio de +19,5 puntos (intervalo del 95 % sobre preguntas: [+14,6, +24,5]), mientras que en Física y Material queda ligeramente por debajo y en Biología prácticamente igual. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 8–9 GB; en 4 bits, alrededor de 4,5–5 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto reducido; RTX 3090/4090 o GPUs de 16 GB para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con bfloat16 y contexto moderado, y en GPUs de 16 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM, llama.cpp u Ollama mediante conversión a GGUF, aunque no se documenta explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en SciKnowEval Chemistry | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-grpo-chemistry-best-step260 | 8,19 mil millones | No disponible | 72,3 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base sin entrenar) | 8,19 mil millones | No disponible | 52,9 % | Apache 2.0 | Hugging Face |
| Checkpoints GRPO del mismo estudio (otros pasos y asignaturas) | 8,19 mil millones | No disponible | No disponible | Apache 2.0 | Hugging Face (camel-ai/opd_rl) |

La comparación más directa es con el modelo base, del que este checkpoint se separa únicamente por el ajuste GRPO en Química. No se dispone de datos de otros modelos de 8 mil millones evaluados en SciKnowEval en la información proporcionada, por lo que no se incluyen alternativas adicionales.

## Limitaciones y advertencias

- Checkpoint de investigación de una única ejecución, no un lanzamiento afinado: el propio autor indica que se conserva para análisis, no para uso en producción.
- Degradación en dominios no entrenados: en Física y Material rinde por debajo del modelo base (68,1 frente a 71,3 y 64,0 frente a 65,8), y en Biología la mejora es marginal (34,8 frente a 33,6).
- Riesgo de alucinación: al entrenarse solo con recompensa de respuesta, puede generar cadenas de razonamiento que mencionan soluciones "originales" no presentes en los datos, un comportamiento documentado en el experimento del que forma parte.
- Sesgo de dominio: el entrenamiento se limita a Química de nivel 3 de SciKnowEval, con orden fijo de preguntas, lo que puede sobreajustar al formato y a la distribución de ese conjunto.
- Idiomas soportados no documentados: no se especifica el alcance multilingüe de este checkpoint.
- Contexto máximo no documentado en la ficha: debe consultarse la documentación de Qwen3-8B para planificar despliegues con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero la falta de evaluación en producción y la naturaleza experimental desaconsejan su uso sin validación previa.
- Sin métricas de latencia ni throughput publicadas, lo que dificulta estimar costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-grpo-chemistry-best-step260
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Código de entrenamiento (verl): https://github.com/volcengine/verl
- Fork de SDPO utilizado: https://github.com/lasgroup/SDPO (fork de xinhua, commit 3175342)
- SciKnowEval (benchmark): no se proporciona enlace directo en la información disponible
