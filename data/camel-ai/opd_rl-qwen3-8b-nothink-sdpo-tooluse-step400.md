# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-tooluse-step400

## Resumen

opd_rl-qwen3-8b-nothink-sdpo-tooluse-step400 es un checkpoint de investigación publicado por camel-ai dentro del proyecto opd_rl, derivado del modelo base Qwen/Qwen3-8B mediante un proceso de self-distillation con preferencias (SDPO) orientado al uso de herramientas (tool use). El entrenamiento se realizó con un fork de verl sobre lasgroup/SDPO, con el modo de razonamiento desactivado (thinking off), respuestas de hasta 8.192 tokens y 32 preguntas por 8 rollouts en cada paso, correspondiendo este checkpoint al paso global 400 del experimento `tooluse/sdpo-tooluse-qwen3-8b`.

El modelo conserva la arquitectura y el tamaño del Qwen3-8B original (8.000 millones de parámetros, transformer denso), pero sus pesos se distribuyen en formato nativo de verl FSDP (`model_world_size_4_rank_*.pt`), no en safetensors ni GGUF, por lo que requiere un paso de conversión previo a su uso con librerías estándar. El repositorio ocupa 32,8 GB, coherente con pesos en precisión completa o BF16 de un modelo de 8B.

Su relevancia es acotada y de carácter experimental: el autor indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cross-domain de opd_rl, y el propio tag del repositorio incluye `not-evaluated` y `research-checkpoint`. No obstante, resulta útil para investigadores interesados en recetas de RL con self-distillation aplicadas a tool calling sobre modelos de 8B con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B); entrenamiento con verl FSDP |
| Parametros totales | 8.000 millones (8B, segun modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso respuestas de hasta 8.192 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen sin cuantizar en formato verl FSDP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP de verl (`model_world_size_4_rank_*.pt`); requiere conversion a formato Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8.000 millones de parámetros, y se afina mediante SDPO (self-distillation con preferencias) implementado sobre un fork de verl de lasgroup/SDPO. La configuración concreta de este checkpoint desactiva el modo de razonamiento (thinking off), limita las respuestas a 8.192 tokens y emplea 32 preguntas con 8 rollouts por paso de entrenamiento. El checkpoint corresponde al paso global 400 del experimento `tooluse/sdpo-tooluse-qwen3-8b`, orientado a mejorar el comportamiento del modelo en el uso de herramientas.

La model card documenta la nomenclatura de las distintas variantes del proyecto (sufijo `lr` para tasas de aprendizaje distintas a las del paper, `judge-*` para SDPO con máscara de tokens de modelo juez, `srpo` para SDPO con `srpo=True`, `srpo_beta=1.0`, weight decay 0.01 y gradient clipping 1.0, y `opd-answer-only` para un diseño OPD sobre la configuración GRPO), pero advierte de que los ajustes exactos de las variantes judge, SRPO y OPD están en los scripts del autor, que no se incluyen en el repositorio. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá de la propia receta SDPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3-8B, aunque con el modo thinking desactivado en este checkpoint.
- Uso de herramientas (tool calling / function calling): el entrenamiento se orienta específicamente a tareas de tool use, con respuestas de hasta 8.192 tokens.
- Razonamiento multi-paso dentro de una misma respuesta, favorecido por la ventana de generación amplia usada durante el entrenamiento.
- Capacidades multilingües: no documentadas en la información disponible para este checkpoint concreto.
- Capacidades de código y matemáticas: no documentadas específicamente para este checkpoint; se heredan potencialmente del modelo base.
- Modo thinking: desactivado explícitamente en este checkpoint (sufijo `nothink`), por lo que no se emiten etiquetas think.

## Casos de uso

- Investigación en RL para tool calling: el checkpoint sirve como referencia reproducible del paso 400 de una receta SDPO sobre Qwen3-8B, útil para comparar curvas de entrenamiento y estabilidad con otras variantes del proyecto opd_rl.
- Experimentos de self-distillation: permite estudiar cómo evoluciona el comportamiento del modelo con preferencias autogeneradas en tareas de uso de herramientas, partiendo de un modelo base conocido y con licencia Apache 2.0.
- Evaluación de recetas de entrenamiento: al disponer de variantes con distinta tasa de aprendizaje, máscara de juez y SRPO, se puede usar como punto de comparación en estudios sobre hiperparámetros de RL.
- Prototipado de agentes con herramientas en entornos controlados: el modelo puede invocarse para generar llamadas a funciones en pipelines de investigación, siempre tras convertir los pesos y validar su calidad, dado que no ha sido evaluado formalmente.
- Reproducibilidad académica: el formato de shards FSDP y la receta documentada permiten replicar el entrenamiento con verl en clústeres con al menos 4 ranks.
- Base para fine-tuning posterior: al derivar de Qwen3-8B con licencia permisiva, puede servir como punto de partida para ajustes específicos en dominios donde el tool calling sea relevante, una vez convertido a formato Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cross-domain de opd_rl.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones para un modelo denso de 8B, no verificadas para este checkpoint).
- Conversión de pesos: el propio autor indica que el proceso de merge con verl requiere aproximadamente 40 GB de RAM.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) suficiente para inferencia en BF16 de un modelo de 8B.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en BF16 y en tarjetas de 8 GB con cuantización de 4 bits, una vez convertido el checkpoint.
- Opciones de despliegue: tras la conversión a formato Hugging Face, es compatible con vLLM, TGI, llama.cpp y Ollama (prevía conversión a GGUF); el formato original solo es utilizable con verl.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-tooluse-step400 | 8B | No disponible | Apache 2.0 | Checkpoint de investigación, sin evaluar |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Apache 2.0 | Modelo base publicado y evaluado por el autor original |
| Otros checkpoints opd_rl convertidos y evaluados (colección camel-ai) | 8B (derivados de Qwen3-8B) | No disponible | Apache 2.0 | Convertidos y evaluados en el protocolo cross-domain |

La comparación con alternativas de otros desarrolladores no está disponible en la información proporcionada; la referencia más directa son los demás checkpoints de la colección opd_rl de camel-ai, que sí han sido convertidos y evaluados.

## Limitaciones y advertencias

- Checkpoint no evaluado: el autor indica que no ha pasado el protocolo cross-domain de opd_rl, por lo que no hay garantías de calidad ni métricas de rendimiento.
- Formato no estándar: los pesos están en shards FSDP de verl y requieren conversión (unos 40 GB de RAM) antes de poder usarse con Hugging Face, vLLM o llama.cpp.
- Modo thinking desactivado: no se aprovecha la capacidad de razonamiento extendido del Qwen3-8B original, lo que puede limitar tareas complejas de razonamiento.
- Configuración incompleta: los ajustes exactos de las variantes judge, SRPO y OPD no están incluidos en el repositorio, lo que dificulta la reproducibilidad completa.
- Riesgo de alucinación: no documentado específicamente para este checkpoint; se hereda el riesgo del modelo base y del proceso de RL, sin evaluación que lo cuantifique.
- Sesgos: no documentados en la información disponible.
- Idiomas: no se especifican los idiomas soportados para este checkpoint.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al tratarse de un checkpoint de investigación sin evaluar, no se recomienda su uso en producción sin validación previa.
- Fecha de creación: el repositorio figura creado el 2026-12-02, dato que conviene verificar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-tooluse-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO de referencia: https://github.com/lasgroup/SDPO
- Framework verl: https://github.com/volcengine/verl
