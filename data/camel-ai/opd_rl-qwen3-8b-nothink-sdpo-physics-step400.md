# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-physics-step400

## Resumen

opd_rl-qwen3-8b-nothink-sdpo-physics-step400 es un checkpoint de investigación derivado de Qwen/Qwen3-8B, publicado por el equipo de camel-ai. No se trata de un lanzamiento de modelo afinado para producción, sino de un artefacto experimental conservado para el análisis de un estudio sobre destilación autoinducida (SDPO, *self-distillation with privileged information*). El problema que aborda es metodológico: comprobar si el entrenamiento SDPO, en el que el profesor es una copia EMA del alumno con una respuesta hermana correcta en el prompt, degrada el razonamiento de un modelo fuera de su dominio de entrenamiento más que GRPO.

El modelo parte de Qwen3-8B con el modo *thinking* desactivado y se entrena exclusivamente sobre el split de entrenamiento de SciKnowEval nivel 3 de la asignatura de Física (preguntas de opción múltiple A-D, orden fijo, 32 preguntas por paso, learning rate 1e-5, 8 respuestas por pregunta). El checkpoint publicado corresponde al paso 400 de 400. Su relevancia es fundamentalmente científica: documenta un fallo concreto de SDPO en dominios ajenos al entrenado, con caídas de hasta 25 puntos en el test de Material respecto al modelo sin entrenar.

Con 8.190.735.360 parámetros en formato safetensors (16,4 GB de repositorio), licencia Apache 2.0 y arquitectura transformer densa heredada de Qwen3, el checkpoint mantiene la ventana de contexto nativa de Qwen3-8B, aunque la model card no la explicita. Su utilidad práctica es limitada: sirve como referencia reproducible para investigar recetas de RL y destilación, no como base para despliegues.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Qwen/Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | No disponible en la model card; hereda los de Qwen3-8B |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso con atención completa estándar y modo *thinking* conmutable mediante la plantilla de chat (`enable_thinking=False` en este checkpoint). El entrenamiento se realizó con la librería verl sobre un fork de lasgroup/SDPO (commit `3175342`, run de xinhua). La receta SDPO emplea un profesor que es una copia EMA del propio alumno, al que se le inyecta en el prompt una respuesta hermana correcta como información privilegiada; se generan 8 respuestas por pregunta con learning rate 1e-5.

Los datos de entrenamiento son exclusivamente el split de entrenamiento de SciKnowEval nivel 3 de Física, en orden fijo de preguntas y con 32 preguntas por paso, hasta un total de 400 pasos. No se documenta número de tokens, composición del dataset más allá de esa asignatura, ni fases de RLHF/DPO adicionales. La innovación técnica del experimento es precisamente el mecanismo SDPO frente a GRPO, y el hallazgo publicado es que, con *thinking* desactivado, SDPO entrenado en Física, Química o Biología queda 20-31 puntos por debajo de GRPO en los tests de Física y Material en el paso 400, y deja en gran medida de mostrar cálculos.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de opción múltiple en formato SciKnowEval (bloques `reasoning` y `answer`).
- Razonamiento de dominio restringido: entrenado solo en Física nivel 3, con mejora en su propio test (67,2 % frente a 59,5 % del modelo sin entrenar).
- Modo *thinking* desactivado de forma nativa en este checkpoint (se invoca con `enable_thinking=False`).
- Capacidades multilingües: no disponibles en la model card; se heredan las de Qwen3-8B.
- Soporte de *tool calling* / *function calling*: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado; el formato de prompt es de razonamiento paso a paso de un solo turno.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de RL: sirve como checkpoint de referencia para replicar la comparativa SDPO frente a GRPO del estudio opd_rl, cargándolo con transformers y evaluándolo sobre los cuatro ficheros de test de SciKnowEval.
- Análisis de olvido catastrófico: útil para estudiar la caída de rendimiento en dominios no entrenados (Material pasa de 59,8 % a 34,2 %), comparando curvas por paso con `results/checkpoints.md`.
- Investigación sobre destilación con información privilegiada: permite inspeccionar cómo afecta el profesor EMA con respuesta hermana a la distribución de salidas y a la desaparición de cálculos intermedios.
- Evaluación de formatos de razonamiento: al usar el prompt de SciKnowEval con bloques `reasoning` y `answer`, sirve para medir la fidelidad al formato y la calidad de la cadena de razonamiento en modelos pequeños.
- Docencia y divulgación técnica: ejemplo concreto y reproducible de cómo una receta de RL puede degradar el rendimiento fuera de dominio, útil en cursos de posgrado sobre ajuste fino.
- Baseline en estudios de transferencia entre asignaturas: punto de partida para comparar con checkpoints entrenados en Química o Biología del mismo proyecto.
- Auditoría de artefactos de investigación: permite verificar las cifras publicadas en la model card ejecutando la inferencia con temperatura 0,6, top-p 0,95 y hasta 8.192 tokens nuevos.

## Benchmarks y rendimiento

Resultados en los cuatro ficheros de test de SciKnowEval (precisión en %, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 8.192 tokens nuevos):

| Fichero de test | Este modelo | Qwen3-8B sin entrenar | Diferencia |
|---|---|---|---|
| Physics | 67,2 | 59,5 | +7,7 |
| Chemistry | 46,2 | 40,4 | +5,8 |
| Material | 34,2 | 59,8 | -25,6 |
| Biology | 35,9 | 29,1 | +6,8 |

El hallazgo del experimento sitúa a SDPO con *thinking* desactivado 20-31 puntos por debajo de GRPO en los tests de Física y Material en el paso 400. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 4,5-5 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto ajustado, y en RTX 3090/4080 con cuantización 8 o 4 bits.
- Opciones de despliegue: transformers (receta oficial de la model card), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-physics-step400 | 8,19 B | No disponible | 67,2 % Physics; 34,2 % Material (SciKnowEval) | Apache 2.0 | Hugging Face (98 descargas) |
| Qwen/Qwen3-8B (base sin entrenar) | 8,19 B | No disponible en la información | 59,5 % Physics; 59,8 % Material | Apache 2.0 | Hugging Face |
| Checkpoints GRPO del mismo estudio opd_rl | 8,19 B | No disponible | 20-31 puntos por encima de SDPO en Physics y Material según el hallazgo | Apache 2.0 (presumible) | Repositorio del proyecto |

No se dispone de comparación directa con otros modelos de 8 B (Llama 3.1 8B, Mistral 7B) en estos benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación de una sola ejecución, no una versión afinada ni validada para producción.
- Degradación severa fuera de dominio: el test de Material cae 25,6 puntos respecto al modelo sin entrenar.
- El modelo deja en gran medida de mostrar cálculos intermedios, lo que reduce la trazabilidad del razonamiento.
- Entrenado solo en Física nivel 3 de SciKnowEval; no hay garantía de generalización a otras tareas, idiomas o formatos de prompt.
- Riesgo de alucinación no cuantificado en la model card; al ser un modelo de 8 B sin alineamiento adicional documentado, es esperable en preguntas abiertas.
- Idiomas soportados no declarados; el comportamiento multilingüe no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto no está pensado ni validado para ello.
- El formato de prompt esperado es específico (system message con bloques `reasoning` y `answer`, opciones A-D, "Please reason step by step"); otros formatos pueden degradar el rendimiento.
- Las cifras de benchmarks dependen de la configuración de muestreo indicada (16 muestras, temperatura 0,6, top-p 0,95, 8.192 tokens); no son directamente comparables con evaluaciones de un solo disparo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-physics-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl
- Fork de SDPO utilizado: https://github.com/lasgroup/SDPO (commit `3175342`)
- Librería de entrenamiento: https://github.com/volcengine/verl
