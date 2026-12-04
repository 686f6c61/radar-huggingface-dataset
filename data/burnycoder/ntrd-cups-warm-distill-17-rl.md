# BurnyCoder/ntrd-cups-warm-distill-17-rl

## Resumen

ntrd-cups-warm-distill-17-rl es un adaptador de investigación publicado por BurnyCoder sobre el modelo de difusión Qwen3-0.6B-diffusion-mdlm-v0.1 (dllm-hub). No se trata de un modelo completo, sino de un conjunto de "filas de tokens aprendidas selectivamente" y adaptadores de atención de rango ocho que se superponen al modelo base mediante un cargador propio del estudio (row-overlay loader). El repositorio tiene 0 GB de tamaño, lo que confirma que solo contiene los pesos del adaptador, no el modelo base.

El checkpoint forma parte de un estudio sobre razonamiento en modelos de difusión de lenguaje (masked diffusion language models) y se ha entrenado con refuerzo (reinforcement learning) sobre una tarea sintética de seguimiento de estado: cuatro vasos con bolas de colores y una secuencia de intercambios. La evaluación se realiza sobre el conjunto test-cups (4096 problemas) y varios conjuntos de validación de 128 problemas cada uno.

La relevancia es acotada: los resultados publicados muestran que el adaptador no supera al modelo donante (donor) en la mayoría de las evaluaciones, con diferencias de 0.00 puntos porcentuales en test-cups y en tres de los cuatro conjuntos de validación. Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo de difusión enmascarada (masked diffusion) Qwen3-0.6B; filas de tokens selectivas y adaptadores de atención de rango 8 |
| Parametros totales | No disponible (el adaptador no declara recuento; el modelo base es Qwen3-0.6B, ~0.6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el autor indica que requiere el row-overlay loader del código de investigación) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B-diffusion-mdlm-v0.1, un modelo de difusión de tokens enmascarados (masked diffusion language model) derivado de Qwen3-0.6B. La innovación del checkpoint consiste en dos componentes: filas de tokens aprendidas de forma selectiva (selective learned token rows) y adaptadores de atención de rango ocho. Ambos se superponen al modelo base mediante un cargador específico del estudio, por lo que no son compatibles con los pipelines estándar de transformers sin ese código.

El entrenamiento combina destilación (warm distill, según el nombre del checkpoint) con refuerzo (rl). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La evaluación se centra en una única familia de tareas de seguimiento de estado (intercambios de vasos), con comparación frente a un modelo donante y frente a líneas base aleatoria y directa.

## Capacidades

- Generación de texto sobre un modelo de difusión enmascarada (no autoregresivo).
- Razonamiento de seguimiento de estado en tareas sintéticas de intercambio de objetos (tipo "cups").
- Adaptación mediante filas de tokens y adaptadores de atención de bajo rango.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la tarea de seguimiento de estado.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Reproducción de investigación en modelos de difusión de lenguaje: el checkpoint permite replicar el experimento de adaptadores de rango 8 sobre Qwen3-0.6B-diffusion-mdlm-v0.1 usando el código fijado en el repositorio de GitHub del autor.
- Estudio de destilación con refuerzo en tareas sintéticas: sirve como punto de partida para analizar si el refuerzo mejora el seguimiento de estado en modelos de difusión enmascarada.
- Evaluación de metodologías de comparación (own vs donor vs random vs direct): el registro de resultados con intervalos de confianza al 95 % es útil para estudiar cómo medir mejoras en tareas de razonamiento con pocos datos.
- Análisis de adaptadores de bajo rango en modelos de difusión: el checkpoint permite inspeccionar cómo afectan las filas de tokens selectivas al comportamiento del modelo base.
- Docencia y experimentación con masked diffusion: al ser un adaptador pequeño sobre un modelo de 0.6B, es viable en entornos con recursos limitados para ilustrar el funcionamiento de la difusión de tokens.
- Verificación de pipelines de carga personalizados: útil para probar el row-overlay loader del estudio en un entorno controlado antes de aplicarlo a otros checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de acierto):

| Run | Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-warm-distill-17-rl | test-cups | 4096 | 24.95 | 24.95 | 24.88 | 25.00 | 0.00 | 0.00 a 0.00 |
| cups-warm-distill-17-rl | valid-00000 | 128 | 18.75 | 18.75 | — | — | 0.00 | 0.00 a 0.00 |
| cups-warm-distill-17-rl | valid-00512 | 128 | 22.66 | 21.09 | — | — | 1.56 | -2.34 a 6.25 |
| cups-warm-distill-17-rl | valid-00768 | 128 | 25.00 | 25.00 | — | — | 0.00 | 0.00 a 0.00 |
| cups-warm-distill-17-rl | valid-01024 | 128 | 25.00 | 25.00 | — | — | 0.00 | 0.00 a 0.00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de ~0.6B parámetros, por lo que en fp16 cabría en GPUs consumer de 8 GB o menos; el adaptador añade una sobrecarga no cuantificada.
- GPU recomendadas: no disponibles; por el tamaño del modelo base, una RTX 3060/4060 o superior sería suficiente en teoría, pero no está verificado en la documentación.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo base, aunque no se confirma.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El autor indica que se debe usar el código de investigación con el row-overlay loader (`uv run novel-tokens solve ...`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en test-cups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-warm-distill-17-rl | Adaptador sobre ~0.6B | No disponible | 24.95 % (own) | Apache 2.0 | Hugging Face + código de investigación |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 (donor) | ~0.6B | No disponible | 24.95 % (donor) | No disponible en esta ficha | Hugging Face |
| Línea base aleatoria | — | — | 24.88 % | — | — |
| Línea base directa | — | — | 25.00 % | — | — |

No se dispone de comparación con otros adaptadores de difusión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo donante en test-cups (0.00 pp de diferencia) ni en tres de los cuatro conjuntos de validación; la única mejora observada (valid-00512, +1.56 pp) tiene un intervalo de confianza que cruza cero.
- El rendimiento está en el nivel del azar (25 % en una tarea de cuatro opciones), lo que sugiere que el modelo no resuelve la tarea de forma fiable.
- Requiere un cargador y un pipeline personalizados (row-overlay loader); no es compatible con herramientas estándar de inferencia.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de la tarea de evaluación.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint y la ausencia de validación fuera de la tarea sintética desaconsejan su uso en producción.
- El repositorio tiene 0 GB, por lo que no contiene el modelo base; es necesario descargarlo por separado.
- Las filas de validación informaron la decisión de fallback registrada, según indica el autor; conviene leer el análisis preregistrado antes de extraer conclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-warm-distill-17-rl
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/d593342ddb8a3b0b2da54a5f510ee9a9589e2238
- Registro de resultados del experimento: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-warm-distill-17-rl
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
