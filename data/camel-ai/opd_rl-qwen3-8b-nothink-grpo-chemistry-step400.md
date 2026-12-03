# camel-ai/opd_rl-qwen3-8b-nothink-grpo-chemistry-step400

## Resumen

opd_rl-qwen3-8b-nothink-grpo-chemistry-step400 es un checkpoint de investigación derivado de Qwen/Qwen3-8B, publicado por el equipo de camel-ai. No se trata de un lanzamiento afinado para producción, sino de un artefacto experimental conservado para el análisis de un estudio sobre destilación autoinducida (SDPO) frente a GRPO en modelos de razonamiento. El modelo parte de Qwen3-8B con el modo de razonamiento desactivado (thinking off) y se entrena con GRPO sobre la recompensa de respuesta únicamente.

El entrenamiento utiliza el conjunto SciKnowEval de nivel 3 de opción múltiple, restringido a la categoría de Química (split de entrenamiento), con orden fijo de preguntas y 32 preguntas por paso. Este checkpoint corresponde al paso 400 de 400, es decir, al final del entrenamiento. Su relevancia es metodológica: forma parte de un experimento que compara si la destilación con información privilegiada en el prompt del profesor degrada el rendimiento en dominios no entrenados respecto a GRPO.

Arquitectura transformer densa de 8.190.735.360 parámetros, licencia Apache 2.0 y pesos en safetensors. El modelo está pensado para reproducir resultados de investigación, no como base de despliegue comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), modo thinking desactivado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con aproximadamente 8.190 millones de parámetros. El ajuste se realiza con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo que optimiza únicamente la recompensa de la respuesta final, sin recompensa de proceso. Se generan 8 respuestas por pregunta, con una tasa de aprendizaje de 1e-6. El entrenamiento se ejecuta con la librería verl sobre un fork de lasgroup/SDPO (commit 3175342).

Los datos de entrenamiento son preguntas de opción múltiple de nivel 3 de SciKnowEval en la categoría de Química, en orden fijo y con 32 preguntas por paso, hasta alcanzar el paso 400. El prompt de sistema solicita bloques de razonamiento y respuesta, presenta la pregunta con opciones A–D e incluye la instrucción «Please reason step by step». El experimento del que forma parte este checkpoint investiga si la destilación autoinducida con información privilegiada en el prompt del profesor (SDPO) empeora el rendimiento frente a GRPO en dominios no entrenados; el hallazgo reportado es que, con thinking off, SDPO entrenado en Física, Química o Biología queda 20–31 puntos por debajo de GRPO en los ficheros de test de Física y Material en el paso 400, y deja en gran medida de mostrar cálculos.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de opción múltiple en el dominio científico (Química, según el entrenamiento).
- Razonamiento paso a paso en formato de bloques de razonamiento y respuesta, conforme al prompt de SciKnowEval.
- Evaluación en dominios científicos adicionales (Física, Material, Biología) como parte del estudio, con rendimiento cercano al modelo base no entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del formato de respuesta solicitado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking desactivado de forma explícita en el uso previsto.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Reproducción de experimentos de investigación: sirve para replicar los resultados del estudio opd_rl sobre GRPO frente a SDPO en Química, usando los mismos prompts y parámetros de muestreo (temperatura 0.6, top-p 0.95, hasta 8.192 tokens nuevos).
- Análisis de degradación en dominios no entrenados: permite medir la caída de rendimiento en Física y Material respecto al modelo base, comparando las cifras de los cuatro ficheros de test de SciKnowEval.
- Estudio de formatos de razonamiento: útil para analizar si el modelo mantiene los cálculos paso a paso con thinking off, dado que el experimento reporta que deja de mostrarlos.
- Evaluación comparativa de algoritmos de RL: como checkpoint final de GRPO, sirve de referencia frente a los checkpoints SDPO del mismo estudio en la misma tarea.
- Docencia e investigación en aprendizaje por refuerzo: ejemplo reproducible de entrenamiento GRPO con recompensa de respuesta sobre un conjunto de opción múltiple científico.
- Auditoría de artefactos de investigación: permite inspeccionar un checkpoint intermedio de un pipeline verl y verificar los resultados publicados en el dataset camel-ai/opd_rl.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0.6, top-p 0.95 y hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 59.2 | 59.5 |
| Chemistry | 65.6 | 40.4 |
| Material | 59.7 | 59.8 |
| Biology | 29.5 | 29.1 |

La mejora se concentra en el dominio de entrenamiento (Química, +25,2 puntos), mientras que en Física, Material y Biología el rendimiento es prácticamente idéntico al del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más memoria para el contexto y el estado de activaciones; en la práctica se recomienda al menos 24 GB.
- GPU recomendadas para bfloat16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, ajustada para contextos largos).
- En GPU de consumo: cabe en RTX 4090 con bfloat16 para contextos moderados; en GPUs de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta endpoints_compatible), y alternativas estándar para modelos Qwen3 como vLLM o llama.cpp previa conversión a GGUF, no verificadas por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-grpo-chemistry-step400 | 8,19 B | no disponible | Química 65,6 %; Física 59,2 %; Material 59,7 %; Biología 29,5 % (SciKnowEval) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base, thinking off) | 8,19 B | no disponible | Química 40,4 %; Física 59,5 %; Material 59,8 %; Biología 29,1 % | Apache 2.0 | Hugging Face |
| Checkpoints SDPO del mismo estudio (opd_rl) | 8,19 B | no disponible | 20–31 puntos por debajo de GRPO en Física y Material en el paso 400 | Apache 2.0 | Hugging Face (dataset camel-ai/opd_rl) |

## Limitaciones y advertencias

- Checkpoint de investigación de una única ejecución, conservado para análisis y no como versión afinada para producción.
- Entrenado exclusivamente en Química de SciKnowEval; el rendimiento en otros dominios no mejora respecto al modelo base.
- El propio estudio reporta que, con thinking off, los modelos SDPO de la misma familia dejan de mostrar cálculos; este checkpoint GRPO debe evaluarse con cautela en tareas que exijan razonamiento aritmético explícito.
- Riesgo de alucinación inherente a un modelo de 8 B sin ajuste de alineamiento específico documentado.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no valida el modelo para producción.
- El prompt de evaluación incluye etiquetas de razonamiento y respuesta específicas de SciKnowEval; fuera de ese formato el comportamiento puede degradarse.
- No se documentan cuantizaciones oficiales ni resultados de despliegue con vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-grpo-chemistry-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl
- Fork de SDPO utilizado: https://github.com/lasgroup/SDPO
- Librería de entrenamiento: https://github.com/volcengine/verl
