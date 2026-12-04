# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-physics-step100

## Resumen

`opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-physics-step100` es un checkpoint de investigación publicado por camel-ai (entrenado por el usuario xinhua) dentro del proyecto opd_rl. Se trata de un ajuste fino del modelo base Qwen/Qwen3-8B de Alibaba, entrenado con la técnica SDPO (Self-Distillation Policy Optimization) sobre un fork de `lasgroup/SDPO` implementado con la librería verl, con el modo de razonamiento (thinking) desactivado y respuestas de hasta 8.192 tokens.

El checkpoint corresponde al paso 100 de un entrenamiento sobre el conjunto de datos `sciknoweval/physics`, con 32 preguntas y 8 rollouts por paso. La variante "judge" indica que emplea una máscara de tokens basada en un modelo juez durante el entrenamiento. Es, por tanto, un artefacto de experimentación más que un modelo listo para producción: no ha sido evaluado en el protocolo cruzado de dominios de opd_rl y no se han publicado métricas de rendimiento.

Su relevancia es metodológica: documenta un punto intermedio de un pipeline de auto-destilación aplicado a un modelo de 8.000 millones de parámetros, útil para investigadores que quieran reproducir o comparar configuraciones de RL para razonamiento científico. Los pesos se distribuyen en formato nativo de verl (shards FSDP), no en formato Hugging Face, por lo que requieren un paso de conversión antes de poder usarse con herramientas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); detalles exactos no disponibles en la informacion proporcionada |
| Parametros totales | 8.000 millones (aproximado, segun el nombre del modelo y el base Qwen3-8B); cifra exacta no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso respuestas de hasta 8.192 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en shards FSDP sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP nativos de verl (`model_world_size_4_rank_*.pt`), no convertidos a safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros, y se ajusta mediante SDPO (Self-Distillation Policy Optimization), una variante de optimización por política con auto-destilación implementada sobre un fork de `lasgroup/SDPO` usando verl. El entrenamiento se realizó con el modo thinking desactivado, respuestas de hasta 8.192 tokens y un esquema de 32 preguntas con 8 rollouts por paso, sobre el dataset `sciknoweval/physics`. La variante "judge" aplica una máscara de tokens guiada por un modelo juez, cuyo diseño concreto no se detalla en la model card.

El checkpoint corresponde al paso global 100 de la ruta `sciknoweval/physics/sdpo-j8fv2-physics-100-qwen3-8b/global_step_100`. La nomenclatura del proyecto distingue configuraciones: `lr` para tasas de aprendizaje distintas a las del paper (SDPO 1e-5, GRPO 1e-6), `judge-*` para SDPO con máscara de juez, `srpo` para SDPO con `srpo=True`, `srpo_beta=1.0`, weight decay 0.01 y gradient clipping en 1.0, y `opd-answer-only` para un diseño OPD sobre la configuración GRPO. Los scripts de trabajo con los hiperparámetros exactos no están incluidos en el repositorio.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (el modo de razonamiento explícito está desactivado en este checkpoint).
- Resolución de preguntas de física y ciencia, dado el dominio del dataset de entrenamiento (`sciknoweval/physics`).
- Capacidades heredadas del base Qwen3-8B (código, matemáticas, multilingüismo), aunque no verificadas en este checkpoint concreto.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el base Qwen3-8B lo soporta, pero el ajuste puede haber alterado este comportamiento.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación en RL para razonamiento científico: sirve como punto de comparación intermedio (paso 100) frente a otros checkpoints de la colección opd_rl para estudiar la evolución de la política durante el entrenamiento.
- Reproducción de experimentos de auto-destilación: permite replicar la configuración SDPO con máscara de juez sobre Qwen3-8B y contrastar resultados con las variantes `srpo` y `opd-answer-only`.
- Análisis de la máscara de juez: al ser una ejecución `judge-*`, es útil para inspeccionar cómo la señal del modelo juez afecta a la distribución de tokens generados en tareas de física.
- Estudio de la desactivación de thinking: permite medir el impacto de entrenar sin modo de razonamiento en un modelo que originalmente lo soporta.
- Evaluación de pipelines de conversión verl: el propio proceso de merge a formato Hugging Face (con ~40 GB de RAM) sirve para validar herramientas de conversión de shards FSDP.
- Docencia y experimentación académica: al ser un checkpoint pequeño (8B) y con licencia Apache 2.0, es adecuado para laboratorios que quieran explorar RLHF/RL sin grandes presupuestos de cómputo.
- Base para ajuste posterior en dominios científicos: puede servir como inicialización para fine-tuning supervisado en tareas de física, aunque sin garantías de rendimiento al no estar evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl y llevan la etiqueta `not-evaluated`.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): en torno a 16 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto largo.
- Conversión a formato Hugging Face: requiere aproximadamente 40 GB de RAM según la model card, además de espacio en disco para los shards originales (32,8 GB) y el resultado convertido.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia con contexto completo; RTX 4090 (24 GB) podría servir para inferencia en BF16 con contexto moderado, y GPUs con 16 GB solo con cuantización (no disponible de serie, requeriría convertir y cuantizar).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 o RTX 3090 tras convertir a safetensors y, si es necesario, cuantizar a 8 o 4 bits; no hay pesos GGUF publicados.
- Opciones de despliegue: tras la conversión con `verl.model_merger`, podría usarse con vLLM, TGI o transformers; llama.cpp y Ollama requerirían una conversión adicional a GGUF no incluida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge (este) | ~8B | no disponible | No (not-evaluated) | Apache 2.0 | Shards FSDP, requiere conversion |
| Qwen/Qwen3-8B (base) | 8B | no disponible en la informacion | Si, en la model card original de Qwen | Apache 2.0 | Safetensors, ampliamente disponible |
| Otros checkpoints opd_rl (coleccion camel-ai) | ~8B | no disponible | Si, los convertidos y evaluados | Apache 2.0 | Safetensors convertidos |

La comparación cuantitativa de rendimiento no está disponible porque este checkpoint carece de evaluación publicada. Frente al Qwen3-8B original, la diferencia principal es el ajuste con SDPO sobre física y la desactivación del modo thinking; frente a los demás checkpoints de la colección opd_rl, la diferencia es el paso de entrenamiento y la variante metodológica (judge, srpo, opd-answer-only).

## Limitaciones y advertencias

- No evaluado: no hay métricas que respalden su calidad; la etiqueta `not-evaluated` es explícita.
- Formato no estándar: los pesos son shards FSDP de verl y requieren conversión (unos 40 GB de RAM) antes de usarse con herramientas convencionales.
- Modo thinking desactivado: no es adecuado para tareas que se beneficien de razonamiento explícito largo, a diferencia del Qwen3-8B original.
- Dominio restringido: entrenado sobre `sciknoweval/physics`; su comportamiento fuera de física no está caracterizado.
- Riesgo de alucinación: heredado del base y potencialmente agravado por el ajuste con RL sobre un dataset pequeño (32 preguntas por paso).
- Sesgos: no documentados; los sesgos del base Qwen3-8B no se han analizado en este checkpoint.
- Idiomas: no se especifican; el ajuste podría haber degradado el multilingüismo del base.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin evaluación, no se recomienda su despliegue en producción.
- Hiperparámetros incompletos: los scripts de trabajo con la configuración exacta del juez, SRPO y OPD no están en el repositorio, lo que dificulta la reproducibilidad completa.
- Fecha de creación futura (2026-12-02) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-physics-step100
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO referenciado: https://github.com/lasgroup/SDPO
- Librería verl: https://github.com/volcengine/verl
- Colección de checkpoints opd_rl de camel-ai: no disponible como URL directa en la informacion proporcionada (referenciada como "opd_rl checkpoints" en Hugging Face)
- Dataset sciknoweval/physics: no disponible como URL directa en la informacion proporcionada
