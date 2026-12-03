# camel-ai/opd_rl-qwen3-8b-think-sdpo-physics-best-step180

## Resumen

opd_rl-qwen3-8b-think-sdpo-physics-best-step180 es un checkpoint de investigación derivado de Qwen/Qwen3-8B, publicado por el equipo camel-ai. No se trata de un lanzamiento afinado para producción, sino de una instantánea intermedia (paso 180 de 400) conservada para analizar el comportamiento de una técnica concreta: la autodestilación con información privilegiada en el prompt del profesor (SDPO, self-distillation with privileged information). El modelo base opera con el modo de razonamiento activado (thinking on) y está especializado en preguntas de física de nivel 3 del benchmark SciKnowEval.

El interés del checkpoint es metodológico. El experimento al que pertenece estudia si SDPO degrada el rendimiento de un modelo de razonamiento en dominios para los que no fue entrenado, en comparación con GRPO. Este checkpoint concreto se entrenó únicamente con el split de entrenamiento de Física y representa el guardado con mejor puntuación de validación en su propio dominio, con una precisión del 70,5 % frente al 71,3 % del Qwen3-8B sin entrenar.

Arquitectónicamente es un transformer denso de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones), con los pesos en safetensors y bfloat16, y un repositorio de 16,4 GB. La licencia es Apache 2.0, heredada del modelo base. Su relevancia actual es acotada: sirve como evidencia empírica sobre los efectos secundarios de ciertas estrategias de RL con autodestilación, no como modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), modo thinking activado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con decodificador autorregresivo y modo de razonamiento explícito. Sobre esa base se aplica SDPO: un esquema de autodestilación en el que el profesor es una copia EMA del propio estudiante, cuyo prompt incluye una respuesta hermana correcta (información privilegiada que el estudiante no ve). Se generan 8 respuestas por pregunta, con una tasa de aprendizaje de 1e-5, y el entrenamiento recorre 400 pasos con 32 preguntas por paso en orden fijo.

Los datos de entrenamiento son exclusivamente el split de entrenamiento de SciKnowEval nivel 3, dominio Física, en formato de elección múltiple con opciones A–D. Los prompts siguen la plantilla de SciKnowEval: un mensaje de sistema que solicita bloques de razonamiento y respuesta, la pregunta con opciones y la instrucción de razonar paso a paso. El checkpoint publicado corresponde al paso 180, seleccionado por ser el de mejor validación en el dominio propio. La infraestructura utilizada es Miles (SGLang + Megatron), sobre un fork del repositorio (rama `sdpo`, commit `4d2a37f3`). No se documenta RLHF ni DPO adicionales.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo thinking activado.
- Resolución de preguntas de elección múltiple de nivel universitario en física (formato SciKnowEval).
- Producción de bloques estructurados de razonamiento y respuesta según la plantilla del benchmark.
- Generación de hasta 16.384 tokens nuevos por respuesta (configuración de evaluación documentada).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo thinking permite cadenas de razonamiento, pero no se valida su uso agéntico.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: ninguna más allá del modo thinking heredado del modelo base.

## Casos de uso

- Investigación sobre métodos de RL y autodestilación: el checkpoint permite reproducir y analizar el efecto de SDPO frente a GRPO en dominios fuera de distribución, comparando sus salidas con las del Qwen3-8B sin entrenar.
- Evaluación de olvido catastrófico: sirve para medir la degradación en Química (44,2 % frente a 52,9 %), Material (52,7 % frente a 65,8 %) y Biología (28,7 % frente a 33,6 %) tras entrenar solo en Física.
- Análisis de la brevedad de respuestas: el experimento documenta que las respuestas SDPO son 4–10 veces más cortas y aluden a una solución "original" que solo el profesor vio; este checkpoint permite inspeccionar ese fenómeno cualitativamente.
- Reproducción de experimentos académicos: con los prompts de SciKnowEval y la configuración de evaluación indicada (16 muestras, temperatura 0,6, top-p 0,95) se pueden replicar las cifras publicadas.
- Estudio de efectos de framework: dado que la reproducción de SDPO en Miles incumplió la regla preregistrada en 2 de 16 guardados (−5,5 y −7,8 puntos), el checkpoint es útil para aislar dichos efectos.
- Docencia y formación en evaluación de modelos: como ejemplo práctico de cómo un checkpoint intermedio con buena validación en su dominio puede seguir rindiendo peor que el modelo base en tareas relacionadas.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 70,5 | 71,3 |
| Chemistry | 44,2 | 52,9 |
| Material | 52,7 | 65,8 |
| Biology | 28,7 | 33,6 |

En el dominio propio, la diferencia es de −0,8 puntos con un intervalo del 95 % de [−9,6, +8,0] sobre las preguntas, por lo que no supera al modelo sin entrenar más allá del intervalo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16–17 GB solo para pesos, más memoria para caché KV; con 16.384 tokens nuevos de generación el consumo de caché puede ser considerable.
- Cuantización a 8 bits: aproximadamente 8–9 GB de pesos; a 4 bits, aproximadamente 4,5–5 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 sin cuantizar; RTX 4090 (24 GB) puede alojar los pesos en bfloat16 con margen justo para contextos moderados.
- GPU de consumo: cabe en RTX 4090 y en GPUs con 24 GB o más en bfloat16; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta endpoints_compatible) y, previsiblemente, vLLM y SGLang; llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-sdpo-physics-best-step180 | 8,19 B | no disponible | Physics 70,5; Chemistry 44,2; Material 52,7; Biology 28,7 | Apache 2.0 | Hugging Face (checkpoint de investigación) |
| Qwen/Qwen3-8B (sin entrenar) | 8,19 B | no disponible en esta ficha | Physics 71,3; Chemistry 52,9; Material 65,8; Biology 33,6 | Apache 2.0 | Hugging Face (modelo base oficial) |
| Alternativas de 7–9 B con RL (por ejemplo, variantes entrenadas con GRPO sobre Qwen3-8B) | ~8 B | no disponible | El experimento cita que GRPO supera a SDPO en 33–37 puntos en Physics y Material en el paso 400 | habitualmente Apache 2.0 | no disponible en detalle |

La comparación directa más relevante es con el modelo base, que supera a este checkpoint en los cuatro ficheros de test. No se dispone de datos numéricos de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación de un único entrenamiento, no una versión afinada ni validada para producción.
- Rinde peor que el modelo base en los cuatro dominios evaluados, incluido el suyo propio (−0,8 puntos en Física).
- Degradación acusada fuera de dominio: −8,7 puntos en Química, −13,1 en Material y −4,9 en Biología frente al Qwen3-8B sin entrenar.
- Las respuestas son 4–10 veces más cortas que las del modelo sin entrenar y mencionan una solución "original" que solo el profesor vio, lo que indica un sesgo aprendido hacia información privilegiada.
- Entrenado exclusivamente con preguntas de Física de SciKnowEval en orden fijo; no hay evidencia de generalización a otros formatos ni a lenguaje natural libre.
- Riesgo de alucinación no cuantificado; el formato de evaluación es de elección múltiple, lo que limita la extrapolación a respuestas abiertas.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; la evaluación se realizó en inglés.
- Efectos de framework posibles: la reproducción de SDPO en Miles incumplió la regla preregistrada en 2 de 16 guardados (−5,5 y −7,8 puntos), por lo que diferencias de ese orden podrían atribuirse a la infraestructura.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está recomendado para producción por su rendimiento inferior al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-sdpo-physics-best-step180
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: `camel-ai/opd_rl` en GitHub (directorio `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Dataset con salidas crudas: `camel-ai/opd_rl` en Hugging Face
- Código de entrenamiento: fork `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`
- Benchmark SciKnowEval: no se proporciona enlace directo en la información disponible
