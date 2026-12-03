# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-material-step400

## Resumen

opd_rl-qwen3-8b-nothink-sdpo-material-step400 es un checkpoint de investigación publicado por el equipo de camel-ai dentro del proyecto opd_rl, un estudio empírico sobre si la autodestilación con información privilegiada en el prompt del profesor (SDPO, self-distillation with privileged information) degrada el razonamiento de un modelo respecto a GRPO en dominios distintos a los de entrenamiento. El modelo parte de Qwen/Qwen3-8B con el modo de razonamiento desactivado y se ha afinado sobre preguntas de opción múltiple de nivel 3 del subconjunto Material de SciKnowEval.

No se trata de un lanzamiento depurado ni de un modelo destinado a producción: es el paso 400 de 400 de una única ejecución de entrenamiento, conservado para análisis. La relevancia es metodológica, ya que documenta el efecto de SDPO sobre el rendimiento fuera de dominio y sirve como evidencia reproducible para la conclusión del estudio.

El checkpoint mantiene la arquitectura y el tamaño del modelo base Qwen3-8B (8.190.735.360 parámetros reales según safetensors) y se distribuye con licencia Apache 2.0 en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-8B denso, un transformer decoder-only de aproximadamente 8.200 millones de parámetros, con el modo de razonamiento (thinking) desactivado durante el entrenamiento y la inferencia. El método de ajuste es SDPO: autodestilación en la que el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta como información privilegiada. Se generan 8 respuestas por pregunta, con tasa de aprendizaje de 1e-5, sobre el split de entrenamiento de SciKnowEval nivel 3, subconjunto Material, en orden fijo de preguntas y 32 preguntas por paso.

El entrenamiento se realizó con verl, sobre un fork de lasgroup/SDPO (commit 3175342), y el checkpoint publicado corresponde al paso 400 de 400. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO. La innovación técnica del trabajo es precisamente el esquema SDPO con información privilegiada en el prompt del profesor, evaluado frente a GRPO en dominios cruzados.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de opción múltiple en formato estructurado con bloques de razonamiento y respuesta.
- Razonamiento de dominio científico limitado al subconjunto Material de SciKnowEval; el propio autor señala que el modelo deja de mostrar cálculos en gran medida.
- Modo de razonamiento desactivado (thinking off): el template de chat debe invocarse con enable_thinking=False.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento se limita a preguntas de opción múltiple.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: sirve para replicar la comparación SDPO frente a GRPO en dominios cruzados, cargando el checkpoint con transformers y el template de chat de Qwen3-8B con thinking desactivado.
- Análisis de degradación fuera de dominio: útil para estudiar por qué un ajuste sobre Material reduce la precisión en Physics de 59,5% a 27,3%, un caso concreto de olvido catastrófico inducido por el método.
- Evaluación de métodos de autodestilación: punto de comparación para trabajos que propongan variantes de SDPO o de información privilegiada en el prompt del profesor.
- Auditoría de formatos de respuesta: permite analizar el cumplimiento del esquema de bloques reasoning/answer exigido por los prompts de SciKnowEval.
- Docencia y divulgación: ejemplo reproducible de cómo un ajuste estrecho en un subconjunto científico afecta a la capacidad de cálculo del modelo.
- Base para ablaciones controladas: al estar entrenado con orden fijo de preguntas y 32 preguntas por paso, facilita comparaciones con otras semillas o configuraciones del mismo pipeline.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines de agentes, dado su carácter de checkpoint de investigación.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 27,3 | 59,5 |
| Chemistry | 42,9 | 40,4 |
| Material | 58,0 | 59,8 |
| Biology | 31,2 | 29,1 |

El propio autor indica que este checkpoint no cuenta para la conclusión del estudio, ya que la regla exige superar al modelo sin entrenar en su propio fichero de test y aquí la precisión en Material (58,0%) queda por debajo del 59,8% del modelo base. El hallazgo del experimento es que, con thinking desactivado, SDPO entrenado en Physics, Chemistry o Biology queda 20-31 puntos por debajo de GRPO en los test de Physics y Material en el paso 400.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con margen ajustado.
- Cabe en GPU de consumo: sí en RTX 4090 o RTX 3090 con bfloat16 y contexto moderado; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (ruta documentada por el autor), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión Material (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-material-step400 | 8,19 B | no disponible | 58,0% | Apache 2.0 | Hugging Face (camel-ai) |
| Qwen/Qwen3-8B (sin entrenar) | 8,19 B | no disponible | 59,8% | Apache 2.0 | Hugging Face (Qwen) |
| Checkpoints SDPO de otros dominios del mismo estudio | 8,19 B | no disponible | no disponible | Apache 2.0 | Hugging Face (camel-ai) |
| Equivalentes GRPO del mismo estudio | 8,19 B | no disponible | no disponible | Apache 2.0 | Hugging Face (camel-ai) |

## Limitaciones y advertencias

- Checkpoint de investigación de una sola ejecución, no un modelo depurado ni ajustado para producción.
- Degradación severa fuera de dominio: la precisión en Physics cae del 59,5% al 27,3% respecto al modelo base.
- No supera al modelo sin entrenar ni siquiera en su propio dominio (58,0% frente a 59,8% en Material).
- El autor señala que el modelo deja de mostrar cálculos en gran medida, lo que limita su utilidad para razonamiento matemático o científico verificable.
- Riesgo de alucinación y de respuestas incompletas en formatos distintos al esquema reasoning/answer de SciKnowEval.
- Idiomas soportados no documentados; el entrenamiento se limita a preguntas en el formato de SciKnowEval.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque hereda los del modelo base Qwen3-8B.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue en producción.
- Requiere invocar el template de chat con enable_thinking=False para reproducir el comportamiento evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-material-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto (GitHub): camel-ai/opd_rl, ruta experiments/cross-dataset-regression/cross-domain-paper-setting/, con results/checkpoints.md
- Dataset de salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de SDPO utilizado: lasgroup/SDPO, commit 3175342
- Framework de entrenamiento: verl
