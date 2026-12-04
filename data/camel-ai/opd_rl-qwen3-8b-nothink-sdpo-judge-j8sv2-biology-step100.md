# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-biology-step100

## Resumen

El modelo `opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-biology-step100` es un checkpoint de investigación desarrollado por el equipo de camel-ai (atribuido a un colaborador identificado como "xinhua" en la model card) dentro del proyecto opd_rl. Se trata de un ajuste fino del modelo base Qwen/Qwen3-8B mediante SDPO (Self-Distillation Policy Optimization), una variante de aprendizaje por refuerzo implementada sobre un fork de `lasgroup/SDPO` construido con la librería verl. El checkpoint corresponde al paso 100 de entrenamiento sobre un conjunto de datos de evaluación de conocimiento científico en el dominio de biología (sciknoweval/biology).

El modelo se entrenó con el modo de razonamiento desactivado ("nothink"), respuestas de hasta 8.192 tokens y 32 preguntas con 8 rollouts por paso. La variante `judge` indica que se aplica una máscara de tokens basada en un modelo juez durante el entrenamiento SDPO. Es un artefacto puramente investigador: no ha sido evaluado en el protocolo de evaluación cruzada de dominios de opd_rl y se distribuye en formato de shards FSDP crudos de verl, no en formato Hugging Face listo para usar.

Por su naturaleza de checkpoint intermedio no evaluado, su interés es limitado para uso en producción. Resulta relevante para investigadores que quieran reproducir o auditar el pipeline de SDPO con máscara de juez sobre Qwen3-8B, o como punto de partida para continuar el entrenamiento. El repositorio ocupa 32,8 GB y requiere un paso de conversión previo antes de poder cargarse con transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); entrenamiento con SDPO sobre verl (FSDP) |
| Parámetros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó respuestas de hasta 8.192 tokens) |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en shards FSDP en punto flotante; la cuantización requeriría conversión previa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP crudos de verl (`model_world_size_4_rank_*.pt`), no convertidos a safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. Sobre esa base se aplica SDPO (Self-Distillation Policy Optimization), un método de aprendizaje por refuerzo que combina autodestilación con optimización de política. El entrenamiento se ejecutó con un fork de verl mantenido por el autor del checkpoint, derivado de `lasgroup/SDPO`, con paralelismo FSDP sobre 4 rangos (según el nombre de los shards, `model_world_size_4_rank_*`).

Los detalles concretos del entrenamiento son escasos: se sabe que el modo thinking estaba desactivado, que las respuestas se limitaban a 8.192 tokens y que cada paso usaba 32 preguntas con 8 rollouts. La variante `judge` implica una máscara de tokens calculada por un modelo juez, cuyos parámetros exactos no se documentan en la model card (el autor remite a scripts de trabajo no incluidos en el registro). El checkpoint corresponde al paso 100 sobre el dataset `sciknoweval/biology`. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el dominio de biología y conocimiento científico, dado el dataset de entrenamiento.
- Entrenado en modo "nothink": no se espera que emita cadenas de razonamiento extendidas ni etiquetas think.
- Capacidades heredadas de Qwen3-8B (código, matemáticas, multilingüismo) potencialmente alteradas por el ajuste fino; no verificadas en este checkpoint.
- Soporte de tool calling y function calling: no disponible (no evaluado en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible (no evaluado).
- Capacidades multilingües: no disponibles (no documentadas para este checkpoint).
- Capacidades especiales (visión, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Investigación en RL para LLM: reproducir el pipeline SDPO con máscara de juez sobre Qwen3-8B, comparando el paso 100 con otros checkpoints de la colección opd_rl para estudiar la dinámica de entrenamiento.
- Auditoría de métodos de autodestilación: analizar cómo evoluciona la distribución de respuestas del modelo tras 100 pasos de SDPO en un dominio acotado como biología.
- Punto de partida para ajuste continuado: cargar el checkpoint convertido y continuar el entrenamiento con verl sobre nuevos dominios o configuraciones de hiperparámetros.
- Evaluación de dominio científico: medir la competencia en preguntas de biología del tipo sciknoweval, siempre que se complete la conversión a formato Hugging Face y se ejecute una evaluación propia.
- Estudio de la máscara de juez: comparar esta variante `judge` con las variantes sin juez del mismo proyecto para aislar el efecto de la máscara de tokens en el aprendizaje.
- Docencia y experimentación académica: usar un checkpoint pequeño (8B) y de licencia permisiva como ejemplo práctico de entrenamiento RL con verl en un entorno con recursos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que estos checkpoints no han sido evaluados en el protocolo de evaluación cruzada de dominios de opd_rl.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint sin conversión. Para el modelo base Qwen3-8B en precisión completa (BF16) se necesitan aproximadamente 16 GB de pesos, más memoria para el KV cache.
- Conversión: el proceso de merge con verl requiere alrededor de 40 GB de RAM, según la model card.
- GPU recomendadas: no disponibles para este checkpoint. Para el modelo base convertido, una GPU con 24 GB (RTX 4090, A10G) permite inferencia en BF16 con contexto moderado; A100 o H100 para contextos largos o mayor throughput.
- Cabe en GPU de consumo: probablemente sí tras la conversión y con cuantización, pero no verificado para este checkpoint.
- Opciones de despliegue: tras la conversión a formato Hugging Face, sería compatible con vLLM, TGI, llama.cpp u Ollama, pero no se ha validado. En su estado actual solo es utilizable con verl.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-biology-step100 | 8B | no disponible | Apache 2.0 | Checkpoint de investigación no evaluado | Shards FSDP, requiere conversión |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | Apache 2.0 | Modelo base publicado y evaluado | Safetensors en Hugging Face |
| Otros checkpoints de la colección opd_rl (camel-ai) | 8B (base Qwen3) | no disponible | Apache 2.0 | Convertidos y evaluados según la model card | Formato Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos de 8B ajustados con RL) no está disponible porque este checkpoint carece de evaluación publicada. El modelo base Qwen3-8B es la referencia natural, y los demás checkpoints de la colección opd_rl son la comparación más cercana metodológicamente.

## Limitaciones y advertencias

- Checkpoint no evaluado: no hay resultados de benchmarks ni validación en el protocolo de opd_rl; su rendimiento real es desconocido.
- Formato no listo para producción: se distribuye en shards FSDP crudos que requieren conversión con verl (unos 40 GB de RAM) antes de poder usarse con transformers, vLLM o llama.cpp.
- Sin documentación de hiperparámetros: los detalles de la máscara de juez y de la configuración exacta del entrenamiento están en scripts no incluidos en el registro.
- Dominio estrecho: el entrenamiento se centró en biología (sciknoweval/biology), lo que puede degradar el rendimiento en otras áreas respecto al modelo base.
- Modo "nothink": no se espera razonamiento extendido; tareas que requieran cadenas de pensamiento largas pueden verse afectadas.
- Riesgo de alucinación: inherente a los modelos de 8B ajustados con RL sobre dominios específicos; no cuantificado para este checkpoint.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación sin evaluación, no se recomienda su despliegue en producción sin validación previa.
- Idiomas: no documentados para este checkpoint; el comportamiento multilingüe puede diferir del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-biology-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO de referencia: https://github.com/lasgroup/SDPO
- Librería verl: https://github.com/volcengine/verl
- Colección "opd_rl checkpoints" (camel-ai): no disponible en la información proporcionada (referenciada en la model card)
