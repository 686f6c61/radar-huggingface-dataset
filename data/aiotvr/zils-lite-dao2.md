# AIOTVR/zils-lite-dao2

## Resumen

AIOTVR/zils-lite-dao2 es un modelo de extracción de características (feature-extraction) publicado en Hugging Face por el usuario AIOTVR bajo licencia Apache 2.0. Con 852.985.920 parámetros (aproximadamente 853 millones), se trata de un modelo de tamaño medio construido sobre la arquitectura etiquetada como `qwen3_5` y empaquetado con la librería transformers en formato safetensors. Su pipeline declarado es feature-extraction, no generación de texto, lo que orienta su uso hacia la obtención de representaciones vectoriales y tareas derivadas de clasificación o puntuación.

La model card describe el modelo como un "soup body" del pool `d3-lite`, resultado de un fine-tuning secuencial con LoRA sobre `lite-items3` utilizando datos de un flujo de trabajo quirúrgico (denominado "surgical items stream") que combina casos `items2_cases`, datos de Gerrit (9,9K), GIC (2K) y un ancla de "soup" duplicada. El entrenamiento emplea un objetivo basado en Brier/RPS, métricas propias de problemas de puntuación probabilística y clasificación ordinal, lo que sugiere que el modelo está orientado a producir estimaciones calibradas más que texto libre.

El modelo es relevante en el contexto de experimentación con fine-tuning ligero (LoRA secuencial) y evaluación de transferencia sobre conjuntos de retención puros. La model card reporta métricas internas (k52.90, nb46.37, gerrit-unseen 48.14, gic-unseen 50.06) que, aunque no son comparables con benchmarks estándar, indican que el autor verificó la transferencia en holdouts. Su reducido número de descargas (87) y la ausencia de likes reflejan que se trata de un artefacto de investigación de nicho, no de un modelo de producción ampliamente validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5`), fine-tuning con LoRA secuencial |
| Parámetros totales | 852.985.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el repo ocupa 6,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura transformer etiquetada como `qwen3_5`, con 853 millones de parámetros totales. El proceso de entrenamiento descrito en la model card consiste en un fine-tuning secuencial con LoRA sobre el modelo `lite-items3`, aplicado a un flujo de datos denominado "surgical items stream". Este flujo combina `items2_cases`, datos de Gerrit (9,9K), GIC (2K) y un ancla de "soup" duplicada. La técnica de "soup" (model soup) implica promediar pesos de distintos checkpoints o variantes para mejorar la robustez, aunque la model card no detalla el procedimiento exacto de promediado.

El objetivo de entrenamiento es Brier/RPS, lo que indica que el modelo se optimiza para producir puntuaciones probabilísticas calibradas (Brier score) y para problemas de clasificación ordinal (Ranked Probability Score). No se especifica el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona métricas internas de validación (k52.90, nb46.37) y resultados en conjuntos de retención puros (gerrit-unseen 48.14, tools 0.3, gic-unseen 50.06, reasoning 0.1), aunque sin definir la escala ni el significado exacto de estas cifras. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de características: pipeline principal declarado (`feature-extraction`), orientado a generar representaciones vectoriales de texto.
- Puntuación probabilística: entrenado con objetivo Brier/RPS, adecuado para estimar probabilidades calibradas y clasificación ordinal.
- Clasificación de casos: los datos de entrenamiento ("surgical items", `items2_cases`) sugieren capacidad para categorizar o puntuar casos dentro de un flujo de trabajo específico.
- Integración con transformers: compatible con la librería transformers y con endpoints (tag `endpoints_compatible`).
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; las métricas de "reasoning" reportadas son muy bajas (0.1) y no evidencian capacidad agéntica.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no documentadas.

## Casos de uso

- Puntuación de casos en flujos de revisión de código: dado que el entrenamiento incluye datos de Gerrit (9,9K), el modelo podría emplearse para asignar puntuaciones probabilísticas a parches o cambios en revisión, ayudando a priorizar la revisión humana según el riesgo estimado.
- Clasificación ordinal de incidencias: con un objetivo RPS, encaja en escenarios donde las etiquetas tienen orden (por ejemplo, severidad baja/media/alta) y se requiere una distribución de probabilidad calibrada en lugar de una etiqueta dura.
- Extracción de embeddings para búsqueda semántica: al ser un modelo de feature-extraction, puede generar vectores para indexar y recuperar documentos técnicos o casos similares dentro de un corpus interno.
- Filtrado previo en pipelines de CI: integrado como clasificador ligero (853M parámetros), podría descartar o marcar cambios de bajo riesgo antes de ejecutar pruebas costosas, reduciendo el tiempo de CI.
- Análisis de datos de GIC: los 2K ejemplos de GIC en el entrenamiento permiten usar el modelo para puntuar o categorizar entradas de ese dominio concreto, siempre que el formato de inferencia coincida con el de entrenamiento.
- Investigación sobre calibración: útil como banco de pruebas para estudiar cómo el fine-tuning LoRA secuencial con objetivos Brier/RPS afecta la calibración y la transferencia a holdouts, comparando con el modelo base `lite-items3`.
- Detección de anomalías en flujos de trabajo: las puntuaciones probabilísticas pueden servir como señal para identificar casos atípicos que requieran revisión manual.

## Benchmarks y rendimiento

La model card reporta métricas internas, no benchmarks estándar. Se presentan tal cual, sin interpretación de escala:

| Métrica | Valor |
|---|---|
| k | 52.90 |
| nb | 46.37 |
| gerrit-unseen | 48.14 |
| tools (gerrit-unseen) | 0.3 |
| gic-unseen | 50.06 |
| reasoning (gic-unseen) | 0.1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 853M parámetros, en FP16 se requieren aproximadamente 1,7 GB solo para pesos; en FP32, unos 3,4 GB. El repo ocupa 6,9 GB, lo que sugiere que puede contener múltiples checkpoints o pesos en mayor precisión.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o FP32, se recomienda 8 GB o más (RTX 3070/4070, A10).
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 y equivalentes.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI; al ser un modelo de feature-extraction con `custom_code`, la integración puede requerir código específico del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la documentación proporcionada. Como referencia de categoría, se comparan alternativas genéricas de tamaño similar, aunque sin datos de rendimiento del modelo evaluado:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AIOTVR/zils-lite-dao2 | 853M | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7B | 8K | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2K | Apache 2.0 | Hugging Face |

La comparación de rendimiento no está disponible porque el modelo evaluado no publica benchmarks estándar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con datos de Gerrit y GIC puede introducir sesgos específicos de esos dominios y comunidades.
- Riesgo de alucinación: al ser un modelo de feature-extraction y no de generación, el riesgo de alucinación textual es bajo, pero las puntuaciones probabilísticas pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados; el uso fuera del dominio "surgical items" no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo incluye `custom_code`, por lo que conviene revisar el código personalizado antes de desplegarlo en producción.
- Caveat para producción: las métricas reportadas son internas y no comparables con benchmarks estándar; el modelo tiene muy poca adopción (87 descargas, 0 likes) y no hay evidencia de validación independiente.
- Dependencia del pipeline: al declarar `feature-extraction`, no debe esperarse generación de texto coherente; usarlo como modelo conversacional produciría resultados deficientes.

## Enlaces

- Hugging Face: https://huggingface.co/AIOTVR/zils-lite-dao2
