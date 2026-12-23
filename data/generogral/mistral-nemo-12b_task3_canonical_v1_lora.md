# GeneroGral/mistral-nemo-12b_task3_canonical_v1_lora

## Resumen

`GeneroGral/mistral-nemo-12b_task3_canonical_v1_lora` es un adaptador LoRA publicado en Hugging Face por el usuario GeneroGral, entrenado sobre el modelo base `unsloth/Mistral-Nemo-Instruct-2407`. Se trata de un ajuste fino supervisado (SFT) mediante la librería PEFT y el stack de Unsloth/TRL, orientado a generación de texto conversacional. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que contiene únicamente los pesos del adaptador y no el modelo completo.

El interés práctico de esta ficha es limitado: la model card es una plantilla sin rellenar (todos los campos figuran como "[More Information Needed]"), el modelo no registra descargas ni likes, y no se documentan datos de entrenamiento, hiperparámetros, evaluación ni licencia. Aun así, el adaptador hereda las características técnicas del modelo base Mistral-Nemo-Instruct-2407, que sí está ampliamente documentado, y puede cargarse junto a él mediante PEFT.

La relevancia actual es la de un ejemplo de adaptador LoRA de bajo coste para ajuste de instrucciones sobre un modelo de 12 000 millones de parámetros con contexto largo, útil para equipos que quieran reproducir el flujo Unsloth + PEFT + TRL en tareas concretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Mistral-Nemo-Instruct-2407) |
| Parámetros totales | No disponible para el adaptador; el modelo base tiene 12 000 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base Mistral-Nemo-Instruct-2407 soporta hasta 128 000 tokens |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización se aplica al modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se acopla a las capas del modelo base `unsloth/Mistral-Nemo-Instruct-2407`, un transformer decoder-only de 12 000 millones de parámetros desarrollado por Mistral AI y NVIDIA, con ventana de contexto de hasta 128 000 tokens. El adaptador se entrenó mediante SFT (supervised fine-tuning) con las librerías PEFT 0.17.1, TRL y Unsloth, según las etiquetas del repositorio. El nombre del repositorio sugiere una tarea concreta ("task3_canonical_v1"), pero no se especifica cuál.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA, la tasa de aprendizaje, el número de épocas ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias del adaptador. La única referencia bibliográfica presente en la model card es el artículo de Lacoste et al. (2019) sobre el calculador de impacto ambiental, que aparece en la plantilla estándar y no describe el entrenamiento.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Mistral-Nemo-Instruct-2407.
- Razonamiento y respuesta a instrucciones multi-turno, siempre que el adaptador no haya degradado estas capacidades (no hay evaluación que lo confirme).
- Soporte de tool calling y function calling: no disponible en la documentación del adaptador; el modelo base lo soporta.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingües: no disponibles; el modelo base declara soporte para varios idiomas europeos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ajuste específico para la tarea "task3_canonical_v1": mencionada en el nombre del repositorio pero sin descripción.

## Casos de uso

- Ajuste de instrucciones para una tarea interna concreta: el adaptador se carga sobre Mistral-Nemo-Instruct-2407 con PEFT y se usa para generar respuestas especializadas en el dominio de "task3", siempre que el equipo haya definido ese dominio.
- Experimentación con LoRA y Unsloth: sirve como referencia reproducible de un flujo SFT con PEFT 0.17.1 y TRL sobre un modelo de 12 000 millones de parámetros.
- Evaluación comparativa de adaptadores: al ser un LoRA pequeño (0,1 GB), permite probar múltiples adaptadores sobre el mismo modelo base sin duplicar los pesos completos.
- Despliegue en entornos con VRAM limitada: el adaptador puede combinarse con el modelo base cuantizado (por ejemplo, en 4 bits) para inferencia en una única GPU consumer de gama alta.
- Generación de texto conversacional en prototipos: el pipeline declarado es text-generation, por lo que puede integrarse en aplicaciones de chat de forma directa.
- Investigación sobre olvido catastrófico: útil para estudiar cómo un SFT de bajo rango afecta a las capacidades del modelo base en tareas no relacionadas con "task3".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador. Para el modelo base Mistral-Nemo-Instruct-2407, se estiman aproximadamente 24 GB en fp16/bf16, 12-14 GB en cuantización de 8 bits y 7-8 GB en cuantización de 4 bits (estimaciones orientativas, no confirmadas en la ficha).
- GPU recomendadas: no disponibles en la ficha. Para el modelo base, GPU de datacenter como A100 40 GB, H100 o L40S permiten fp16 con contexto largo; en consumer, una RTX 4090 (24 GB) puede ejecutar el modelo base en fp16 con contexto moderado o en cuantización de 4 bits con contexto extendido.
- Cabe en GPU consumer: sí, con el modelo base cuantizado a 4 bits en tarjetas de 8-12 GB o superiores; el adaptador en sí ocupa unos 0,1 GB.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeneroGral/mistral-nemo-12b_task3_canonical_v1_lora | Adaptador LoRA sobre 12 000 M | No disponible (base: 128 000) | No disponible | Hugging Face, 0 descargas |
| unsloth/Mistral-Nemo-Instruct-2407 | 12 000 M | 128 000 | No disponible en la ficha | Hugging Face, muy usado |
| Mistral-Nemo-Instruct-2407 (original) | 12 000 M | 128 000 | Apache 2.0 (según documentación pública de Mistral AI) | Hugging Face |
| Adaptadores LoRA comunitarios sobre Mistral-Nemo | Variable | 128 000 | Variable | Hugging Face |

La comparativa directa con otros adaptadores LoRA de la misma categoría no está disponible porque no se documentan métricas ni características del adaptador evaluado.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre sesgos, riesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación: no evaluado para el adaptador; se hereda el del modelo base.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; el modelo base soporta hasta 128 000 tokens y varios idiomas, pero el SFT puede haber reducido el rendimiento fuera de la tarea objetivo.
- Restricciones de licencia: la licencia del adaptador no está indicada. El modelo base Mistral-Nemo-Instruct-2407 se distribuye bajo Apache 2.0 según la documentación pública de Mistral AI, pero conviene verificarlo antes de uso comercial.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por la comunidad; no se recomienda su uso en producción sin evaluación propia.
- El nombre "task3_canonical_v1" sugiere un ajuste muy específico que puede degradar capacidades generales del modelo base (olvido catastrófico).
- Es necesario cargar el modelo base `unsloth/Mistral-Nemo-Instruct-2407` junto con el adaptador; el repositorio no es autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/GeneroGral/mistral-nemo-12b_task3_canonical_v1_lora
- Modelo base: https://huggingface.co/unsloth/Mistral-Nemo-Instruct-2407
- Mistral-Nemo-Instruct-2407 (original): https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Artículo citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto ambiental: https://mlco2.github.io/impact
