# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-biology-step400

## Resumen

opd_rl-qwen3-8b-nothink-sdpo-biology-step400 es un checkpoint de investigación derivado de Qwen3-8B, publicado por el equipo de camel-ai. No se trata de un modelo de propósito general ni de una release depurada, sino de un artefacto experimental conservado para analizar el comportamiento de una técnica concreta de entrenamiento: SDPO (self-distillation con información privilegiada en el prompt del profesor), comparada con GRPO en dominios distintos al de entrenamiento.

El modelo parte de Qwen3-8B con el modo de razonamiento desactivado (thinking off) y se ha afinado sobre el split de entrenamiento de Biología de SciKnowEval nivel 3 (preguntas de elección múltiple con opciones A-D). El entrenamiento usa 8 respuestas por pregunta, learning rate de 1e-5 y un profesor que es una copia EMA del alumno con una respuesta hermana correcta en su prompt. El checkpoint corresponde al paso 400 de 400.

Su relevancia es metodológica más que práctica: documenta un resultado negativo. Según la model card, con thinking off, SDPO entrenado en Física, Química o Biología queda entre 20 y 31 puntos por debajo de GRPO en los ficheros de test de Física y Material en el paso 400, y en gran medida deja de mostrar cálculos. La precisión en su propio dominio (Biología) sube del 29,1% al 54,0%, pero a costa de una degradación severa en Física (59,5% a 32,3%) y Material (59,8% a 30,7%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking desactivado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B: un transformer decoder-only denso de aproximadamente 8.190 millones de parámetros, utilizado aquí con el modo de razonamiento desactivado. El checkpoint no modifica la arquitectura base, solo los pesos mediante un proceso de ajuste fino con aprendizaje por refuerzo.

El entrenamiento emplea SDPO (self-distillation con información privilegiada): el profesor es una copia EMA del propio alumno cuyo prompt incluye una respuesta hermana correcta, y se generan 8 respuestas por pregunta. Los datos son preguntas de elección múltiple de SciKnowEval nivel 3, dominio Biología (split de entrenamiento), con orden fijo de preguntas y 32 preguntas por paso. El learning rate es 1e-5 y el checkpoint publicado es el paso 400 de 400. El código de entrenamiento es verl, sobre un fork de lasgroup/SDPO (commit 3175342). Los prompts incluyen un mensaje de sistema que solicita bloques de razonamiento y respuesta (etiquetas reasoning y answer), la pregunta con opciones A-D y la instrucción de razonar paso a paso.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de Qwen3 y opción enable_thinking desactivada.
- Resolución de preguntas de elección múltiple con razonamiento explícito en formato estructurado (bloques de razonamiento y respuesta).
- Razonamiento de dominio científico limitado: el ajuste se centra en Biología de nivel 3 de SciKnowEval.
- Soporte de tool calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo thinking está desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: ninguna más allá del formato de respuesta con etiquetas reasoning y answer.

## Casos de uso

- Investigación sobre métodos de RL para LLM: sirve como punto de comparación reproducible entre SDPO y GRPO en dominios cruzados, usando los ficheros de test de SciKnowEval y la configuración de muestreo documentada (16 muestras, temperatura 0,6, top-p 0,95, hasta 8.192 tokens nuevos).
- Análisis de transferencia y olvido catastrófico: permite estudiar cómo el ajuste en Biología degrada el rendimiento en Física (de 59,5% a 32,3%) y Material (de 59,8% a 30,7%), un caso claro de regresión entre dominios.
- Evaluación de la pérdida de conducta de cálculo: útil para medir empíricamente cómo el entrenamiento con thinking off reduce la aparición de cálculos en las respuestas, tal como reporta la model card.
- Reproducción de experimentos académicos: el checkpoint y el dataset camel-ai/opd_rl permiten replicar las curvas de precisión por paso y validar las conclusiones del estudio.
- Docencia y formación en RLHF/RL para LLM: ejemplo práctico de configuración SDPO con profesor EMA y respuestas hermanas, útil en cursos avanzados de ajuste fino.
- Baseline negativo en pipelines de selección de modelos: sirve para contrastar si una técnica de destilación propia supera realmente a GRPO antes de invertir en producción, dado que este checkpoint no está pensado para despliegue.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 32,3 | 59,5 |
| Chemistry | 36,0 | 40,4 |
| Material | 30,7 | 59,8 |
| Biology | 54,0 | 29,1 |

Hallazgo del experimento: con thinking off, SDPO entrenado en Física, Química o Biología queda 20-31 puntos por debajo de GRPO en los ficheros de test de Física y Material en el paso 400, y en gran medida deja de mostrar cálculos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con bfloat16 y secuencias moderadas; en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama no están confirmados en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SciKnowEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-biology-step400 | 8,19 B | No disponible | Biology 54,0; Physics 32,3; Chemistry 36,0; Material 30,7 | Apache 2.0 | Hugging Face (131 descargas) |
| Qwen/Qwen3-8B (sin entrenar) | 8,19 B | No disponible en la informacion | Biology 29,1; Physics 59,5; Chemistry 40,4; Material 59,8 | Apache 2.0 | Hugging Face |
| Checkpoints GRPO del mismo estudio | No disponible | No disponible | 20-31 puntos por encima de SDPO en Physics y Material (paso 400) | No disponible | Repositorio camel-ai/opd_rl |

## Limitaciones y advertencias

- No es un modelo de producción: la propia model card lo describe como un único run de entrenamiento conservado para análisis, no una release ajustada.
- Regresión severa entre dominios: pierde 27,2 puntos en Physics y 29,1 puntos en Material respecto al modelo base sin entrenar.
- Pérdida de conducta de razonamiento cuantitativo: según la model card, el modelo en gran medida deja de mostrar cálculos.
- Modo thinking desactivado: no aprovecha el razonamiento extendido de Qwen3, lo que limita tareas que requieran cadenas de pensamiento largas.
- Riesgo de alucinación: no cuantificado en la información proporcionada; al ser un checkpoint de investigación sin evaluación de seguridad, se debe asumir riesgo alto en usos abiertos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se ha realizado sobre preguntas en inglés de SciKnowEval.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja su despliegue en producción.
- Contexto máximo: no confirmado en la información proporcionada; conviene verificar la configuración de Qwen3-8B antes de usarlo con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-biology-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta experiments/cross-dataset-regression/cross-domain-paper-setting/, con results/checkpoints.md)
- Fork de SDPO utilizado: lasgroup/SDPO (commit 3175342)
- Librería de entrenamiento: verl
