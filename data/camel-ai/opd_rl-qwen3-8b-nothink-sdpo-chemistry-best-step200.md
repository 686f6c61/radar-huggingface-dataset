# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-chemistry-best-step200

## Resumen

`opd_rl-qwen3-8b-nothink-sdpo-chemistry-best-step200` es un checkpoint de investigación publicado por el grupo camel-ai, derivado de Qwen/Qwen3-8B con el modo de razonamiento desactivado. No es un modelo pensado para producción ni un lanzamiento ajustado, sino un artefacto experimental conservado para el análisis del estudio opd_rl, que investiga si la autodestilación con información privilegiada en el prompt del profesor (SDPO) degrada el rendimiento en dominios no entrenados más que GRPO.

El checkpoint corresponde al paso 200 de 400 de un entrenamiento SDPO sobre el nivel 3 de SciKnowEval en la asignatura de Química, con 32 preguntas por paso y un orden de preguntas fijo. Se seleccionó por ser la guarda con mejor puntuación de validación en su propio dominio, alcanzando un 77,4 % de acierto frente al 40,4 % del modelo sin entrenar.

Su relevancia es metodológica: documenta un caso de especialización extrema con olvido catastrófico severo en dominios vecinos (Física cae de 59,5 % a 45,5 % y Material de 59,8 % a 34,7 %), y sirve como evidencia empírica sobre los efectos secundarios de la autodestilación frente a RL con recompensa verificable. La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8.190.735.360 parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8,19 mil millones de parámetros, y se ajusta con SDPO (self-distillation policy optimization). En este esquema, el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta como información privilegiada; se generan 8 respuestas por pregunta con una tasa de aprendizaje de 1e-5. El entrenamiento se ejecutó con la librería verl, a partir de un reentrenamiento con parada temprana del comando de xinhua, y el modo de pensamiento de Qwen3 permanece desactivado durante todo el proceso.

Los datos de entrenamiento son exclusivamente el split de entrenamiento de SciKnowEval nivel 3 para Química, en formato de elección múltiple con opciones A–D, con orden de preguntas fijo y 32 preguntas por paso. No se documenta en la información disponible el número total de tokens vistos, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO. La innovación técnica del checkpoint es precisamente el uso de información privilegiada en el prompt del profesor como señal de destilación, en lugar de una recompensa verificable externa.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de Qwen3 y modo de pensamiento desactivado (`enable_thinking=False`).
- Resolución de preguntas de elección múltiple de nivel universitario en Química, con formato de bloques de razonamiento y respuesta solicitado por el system prompt de SciKnowEval.
- Razonamiento paso a paso dentro del bloque de razonamiento, aunque el estudio señala que el modelo deja de mostrar cálculos en gran medida tras el entrenamiento SDPO.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint sirve como punto de comparación controlado para medir cuánto degrada SDPO el rendimiento en Física, Material y Biología respecto al modelo base, con cifras ya publicadas en la model card.
- Reproducción de experimentos de RL para LLM: permite replicar la curva de entrenamiento del paso 200 y contrastarla con GRPO usando el mismo dataset y la misma configuración de generación (16 muestras, temperatura 0,6, top-p 0,95, hasta 8.192 tokens nuevos).
- Evaluación de metodologías de destilación: útil para analizar si la información privilegiada en el prompt del profesor introduce atajos que el estudiante aprende y que no generalizan fuera del dominio de entrenamiento.
- Docencia e ilustración de especialización estrecha: sirve para mostrar de forma cuantitativa cómo un ajuste sobre una única asignatura eleva el acierto propio un 37 % absoluto mientras hunde dominios adyacentes.
- Análisis de formatos de respuesta estructurada: el modelo está entrenado para emitir bloques de razonamiento y respuesta según el esquema de SciKnowEval, lo que permite estudiar el cumplimiento de formatos bajo presión de entrenamiento.
- Auditoría de checkpoints intermedios: al existir los 400 pasos listados en `results/checkpoints.md`, se puede trazar la evolución del rendimiento por paso y detectar el punto de máxima especialización antes del colapso.

## Benchmarks y rendimiento

Resultados en los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar | Diferencia |
|---|---|---|---|
| Physics | 45,5 % | 59,5 % | -14,0 |
| Chemistry | 77,4 % | 40,4 % | +37,0 |
| Material | 34,7 % | 59,8 % | -25,1 |
| Biology | 28,0 % | 29,1 % | -1,1 |

El hallazgo del experimento al que pertenece el checkpoint indica que, con el pensamiento desactivado, SDPO entrenado en Física, Química o Biología queda entre 20 y 31 puntos por debajo de GRPO en los ficheros de test de Física y Material en el paso 400, y en gran medida deja de mostrar cálculos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 20-24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB de pesos, con margen adicional para contexto y activaciones.
- VRAM estimada en cuantización de 4 bits: alrededor de 4-5 GB de pesos, aunque no se publican pesos GGUF en el repositorio.
- GPU recomendadas: A100 40 GB o H100 para inferencia en bfloat16 sin cuantizar y con contexto largo; RTX 4090 (24 GB) para bfloat16 ajustado o 8 bits.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 24 GB en bfloat16 con contexto moderado; en 16 GB requiere cuantización.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo); vLLM, llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Química (SciKnowEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SDPO, paso 200) | 8,19 B | no disponible | 77,4 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B sin entrenar | 8,19 B | no disponible | 40,4 % | Apache 2.0 | Hugging Face |
| Checkpoints GRPO del mismo estudio | 8,19 B | no disponible | 20-31 puntos por encima de SDPO en Física y Material (paso 400) | Apache 2.0 | Hugging Face (dataset `camel-ai/opd_rl`) |
| Qwen3-8B con pensamiento activado | 8,19 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación relevante es interna al estudio: frente al modelo base y frente a la rama GRPO del mismo experimento, SDPO gana en el dominio de entrenamiento pero pierde de forma consistente en los dominios no vistos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse solo con preguntas de Química de SciKnowEval, la distribución de estilo y vocabulario está fuertemente sesgada hacia ese formato.
- Riesgo de alucinación: elevado fuera del dominio de Química, como sugiere la caída de 25,1 puntos en Material y de 14,0 en Física respecto al modelo sin entrenar.
- Olvido catastrófico documentado: el propio autor señala que el modelo deja de mostrar cálculos en gran medida, lo que degrada el razonamiento verificable.
- Limitación de contexto e idioma: no se especifican; el entrenamiento se realizó sobre un único dataset en el formato de SciKnowEval, sin datos multilingües declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigación de una sola ejecución, no una versión ajustada ni validada para producción.
- Caveat de producción: el autor lo describe explícitamente como "un solo entrenamiento, conservado para análisis, no un lanzamiento ajustado"; no debe desplegarse como modelo generalista.
- Reproducibilidad: depende de la plantilla de chat de Qwen3 con `enable_thinking=False` y del system prompt de SciKnowEval; cambiar el formato de prompt altera el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-chemistry-best-step200
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto en GitHub: `camel-ai/opd_rl` (ruta `experiments/cross-dataset-regression/cross-domain-paper-setting/`, con `results/checkpoints.md`)
- Dataset con las salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Organización en Hugging Face: https://huggingface.co/camel-ai
