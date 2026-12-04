# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-c235-chemistry-step100

## Resumen

opd_rl-qwen3-8b-nothink-sdpo-judge-c235-chemistry-step100 es un checkpoint de investigación publicado por camel-ai dentro del proyecto opd_rl, entrenado por el usuario xinhua sobre el modelo base Qwen/Qwen3-8B. Se trata de un ajuste fino mediante SDPO (Self-Distillation Policy Optimization), una variante de aprendizaje por refuerzo implementada sobre un fork de verl de la implementación lasgroup/SDPO. El checkpoint corresponde al paso 100 de un entrenamiento orientado a preguntas del dominio de química del conjunto sciknoweval.

El modelo se entrenó con el modo de razonamiento desactivado (nothink), respuestas de hasta 8.192 tokens y 32 preguntas por paso con 8 rollouts cada una. La variante "judge" indica que el entrenamiento SDPO emplea una máscara de tokens generada por un modelo juez, un diseño que filtra qué partes de la respuesta contribuyen a la señal de recompensa. El nombre también codifica el dataset (c235-chemistry) y el número de paso (100).

Es relevante ahora únicamente como artefacto de investigación reproducible: el autor advierte explícitamente de que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl. Los pesos se distribuyen en formato raw de shards FSDP de verl, no convertidos a safetensors, por lo que requieren un paso de conversión antes de poder usarse con las herramientas habituales de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); ajuste fino con SDPO sobre verl |
| Parametros totales | 8 000 millones (aproximado, derivado de Qwen3-8B; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usa respuestas de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen sin convertir; habría que generar GGUF/AWQ tras la conversión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP raw de verl (`model_world_size_4_rank_*.pt`), no convertidos |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parámetros, y se ajusta con SDPO (Self-Distillation Policy Optimization), un método de aprendizaje por refuerzo que destila las respuestas del propio modelo bajo una señal de recompensa. El entrenamiento se ejecutó sobre un fork de verl de la implementación lasgroup/SDPO, con el modo de razonamiento desactivado, un límite de 8.192 tokens por respuesta y un esquema de 32 preguntas multiplicadas por 8 rollouts en cada paso. El checkpoint publicado corresponde al paso global 100.

La variante "judge" aplica una máscara de tokens basada en un modelo juez, de modo que solo ciertas partes de la respuesta reciben señal durante la optimización. El nombre del checkpoint codifica además otras variantes del proyecto (lr para tasas de aprendizaje distintas del ajuste del paper, srpo para SDPO con srpo=True y beta 1.0, opd-answer-only para un diseño OPD sobre la configuración GRPO), pero los scripts de trabajo con los hiperparámetros exactos del juez, SRPO y OPD no están incluidos en el repositorio. El conjunto de datos de entrenamiento es la partición de química de sciknoweval (sdpo-c235-chemistry-100) con 100 preguntas.

## Capacidades

- Generación de texto y razonamiento en el dominio de química, heredados del ajuste sobre Qwen3-8B.
- Entrenado en modo nothink: el modelo no produce cadenas de razonamiento explícitas, solo la respuesta final.
- Capacidad de responder preguntas de evaluación científica (sciknoweval, partición de química) con respuestas de hasta 8.192 tokens.
- Soporte multilingüe: no confirmado para este checkpoint; depende de las capacidades del Qwen3-8B subyacente, no documentadas en la model card.
- Tool calling y function calling: no documentado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el entrenamiento nothink limita el razonamiento explícito.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir o comparar el efecto de SDPO con máscara de juez frente a GRPO estándar sobre un modelo de 8B en una tarea de dominio acotado (química), usando el checkpoint como referencia del paso 100.
- Evaluación de métodos de auto-destilación: servir como punto de comparación en experimentos que analicen cómo evoluciona la política a lo largo del entrenamiento SDPO, dado que el nombre codifica paso, dataset y variante.
- Estudio de la desactivación del razonamiento: analizar el rendimiento de un modelo Qwen3-8B entrenado con nothink en preguntas científicas, comparándolo con checkpoints que sí activan el modo de razonamiento.
- Generación de respuestas de química para conjuntos de evaluación: una vez convertido a formato Hugging Face, puede emplearse para generar respuestas sobre preguntas tipo sciknoweval y medir su calidad con un juez automático.
- Reproducción de pipelines verl/FSDP: el repositorio sirve como ejemplo práctico del flujo de conversión de shards FSDP a safetensors con `verl.model_merger`, útil para equipos que trabajen con entrenamiento distribuido.
- Análisis de la máscara de juez: inspeccionar qué tokens reciben señal en la variante judge comparando las salidas con las de checkpoints SDPO sin juez del mismo proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl; los checkpoints convertidos y evaluados del proyecto están en la colección "opd_rl checkpoints" de camel-ai.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo denso de 8B en FP16, se necesitan aproximadamente 16 GB de VRAM para los pesos, más memoria para el contexto; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones generales para la arquitectura base, no datos publicados para este checkpoint.
- GPU recomendadas: no especificadas por el autor. Para la conversión de shards FSDP se requieren aproximadamente 40 GB de RAM según la model card.
- Cabe en GPU de consumo: probablemente sí tras la conversión y cuantización (por ejemplo, RTX 4090 de 24 GB en FP16 o cuantizaciones menores en GPUs de 8-12 GB), aunque no está verificado para este checkpoint.
- Opciones de despliegue: requiere primero la conversión con `python -m verl.model_merger merge --backend fsdp --local_dir . --target_dir ./hf`. Tras la conversión a formato Hugging Face, podría servirse con vLLM, TGI o llama.cpp (previa conversión a GGUF), pero ninguna de estas rutas está documentada ni probada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Estado |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge-c235-chemistry-step100 | ~8B (denso) | No disponible | SDPO con juez sobre sciknoweval química, paso 100 | Apache 2.0 | Checkpoint de investigación no evaluado, pesos sin convertir |
| Qwen/Qwen3-8B (base) | ~8B (denso) | No disponible en esta ficha | Preentrenamiento + post-entrenamiento general | Apache 2.0 | Modelo publicado y evaluado por el autor original |
| Otros checkpoints opd_rl de camel-ai | ~8B (denso) | No disponible | Variantes SDPO/GRPO/OPD | Apache 2.0 | Convertidos y evaluados en el protocolo cruzado de opd_rl |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto, por lo que la comparativa se limita a parámetros, licencia y estado de disponibilidad.

## Limitaciones y advertencias

- Checkpoint no evaluado: el autor indica que no ha pasado el protocolo cruzado de dominios de opd_rl, por lo que no hay garantía de calidad ni de comportamiento esperado.
- Pesos sin convertir: el repositorio contiene shards FSDP raw de verl; sin la conversión previa no puede cargarse con transformers, vLLM ni llama.cpp.
- Entrenamiento nothink: el modelo no genera cadenas de razonamiento explícitas, lo que puede degradar su rendimiento en tareas que se beneficien de razonamiento paso a paso.
- Dominio muy acotado: entrenado sobre 100 preguntas de química de sciknoweval, con 32 preguntas por paso y 8 rollouts; el riesgo de sobreajuste al conjunto es alto y la generalización fuera de ese dominio no está verificada.
- Reproducibilidad incompleta: los scripts de trabajo con los hiperparámetros exactos del juez, SRPO y OPD no están incluidos en el repositorio, lo que dificulta reproducir el entrenamiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 8B; no se han publicado evaluaciones de fidelidad para este checkpoint.
- Sesgos: no documentados; se heredan los del Qwen3-8B base, no caracterizados en esta model card.
- Idiomas: no documentados para este checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación sin evaluar, no se recomienda su uso en producción sin una validación propia.

## Enlaces

- [Hugging Face: camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-c235-chemistry-step100](https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-c235-chemistry-step100)
- [Modelo base: Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [Implementación SDPO de referencia: lasgroup/SDPO](https://github.com/lasgroup/SDPO)
- [verl (framework de entrenamiento)](https://github.com/volcengine/verl)
- Colección "opd_rl checkpoints" de camel-ai en Hugging Face (checkpoints convertidos y evaluados del proyecto)
