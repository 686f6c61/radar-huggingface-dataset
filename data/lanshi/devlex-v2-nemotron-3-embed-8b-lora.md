# lanshi/devlex-v2-nemotron-3-embed-8b-lora

## Resumen

`lanshi/devlex-v2-nemotron-3-embed-8b-lora` es un adaptador PEFT LoRA para recuperación de terminología de desarrollo (DevLex), ajustado sobre el modelo de embeddings `nvidia/Nemotron-3-Embed-8B-BF16` de NVIDIA. El adaptador especializa un backbone de 8B parámetros para tareas de feature extraction orientadas a búsqueda y desambiguación de conceptos técnicos, con pooling por media y una longitud máxima de secuencia de 192 tokens durante el entrenamiento.

El repositorio ocupa 178,3 MB (el adaptador pesa 178.318.944 bytes) y entrena 44.564.480 parámetros sobre un total de 7.997.247.488 (0,557 %). En el benchmark común v2 de 720 consultas y 300 conceptos, el adaptador alcanza R@1 de 0,9764, MRR@5 de 0,9882 y NDCG@5 de 0,8572, lo que le sitúa en la posición 4 de 9 entre los adaptadores DevLex evaluados.

Su relevancia es metodológica más que de rendimiento absoluto: el autor documenta que el modelo de 8B rinde por debajo de adaptadores v2 de 0,6B y 4B sobre el mismo benchmark, y señala sobreajuste por la brecha entre loss de entrenamiento (0,00055) y de validación (0,048). Es, por tanto, un caso útil para estudiar el equilibrio entre tamaño del backbone y datos de ajuste en tareas de retrieval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (modelo base Nemotron-3-Embed-8B) con adaptador PEFT LoRA |
| Parametros totales | 7.997.247.488 |
| Parametros activos | 44.564.480 entrenables (0,557 %); no es MoE |
| Longitud de contexto | 192 tokens (secuencia maxima de entrenamiento); contexto nativo del base: no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT; tamaño 178,3 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el backbone de embeddings `nvidia/Nemotron-3-Embed-8B-BF16` mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los módulos lineales (`all-linear`). La representación final se obtiene con pooling por media y la longitud máxima de secuencia se fija en 192 tokens. El entrenamiento se ejecutó en bf16 con gradient checkpointing activado, batch size 4 con acumulación de gradiente 8, 6 épocas, tasa de aprendizaje 0,0001, weight decay 0,01, warmup ratio 0,1 y semilla 42, durante 1860 pasos, 12,31 horas y un pico de VRAM de 16,8 GB (job `413128`).

Los datos de entrenamiento son el dataset v2 de DevLex: 9.892 ejemplos de train, 4.612 de validación, 720 consultas de benchmark y 300 conceptos. Se emplearon 2 negativos duros por muestra con un peso de 1,5 (hard-neg weight). El ajuste reduce la loss de validación de 0,5695 a 0,0483, pero la loss final de entrenamiento (0,00055) queda muy por debajo de la de validación, lo que el propio autor identifica como evidencia de sobreajuste. No se documenta uso de RLHF ni de DPO.

## Capacidades

- Generación de embeddings para recuperación de terminología de desarrollo (feature extraction con pooling por media).
- Búsqueda uno a uno y uno a varios de conceptos técnicos frente a consultas de desarrolladores.
- Desambiguación de términos con significados solapados (tarea `disambiguation`, R@1 de 0,9750).
- Búsqueda inversa, es decir, recuperar la consulta o concepto a partir de la definición (tarea `reverse_search`, R@1 de 0,9417).
- Discriminación de negativos duros: tasa de victoria de 0,9995 y margen de 0,5789 en validación.
- No es un modelo generativo: no se documenta chat, tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Glosario técnico interno indexado por embeddings: codificar definiciones y entradas de términos de desarrollo con el adaptador y recuperar el término exacto a partir de una consulta corta, aprovechando el R@1 de 0,9972 en la tarea uno a uno.
- Detección de términos ambiguos en documentación: usar la tarea de desambiguación (R@1 0,9750, NDCG@5 0,9908) para asignar cada mención de un término a la definición correcta dentro de un corpus con homónimos.
- Búsqueda inversa en bases de conocimiento: dada una descripción funcional, recuperar el concepto o API correspondiente, con R@1 de 0,9417 en la tarea `reverse_search`.
- Enrutado de consultas soportadas: clasificar o redirigir consultas de usuarios hacia documentación interna comparando el embedding de la consulta contra un índice de conceptos con hard-negative training, lo que da buen margen (0,5789) frente a conceptos parecidos.
- Filtrado de negativos en pipelines de anotación: ordenar candidatos por similitud y descartar los que no llegan a un umbral, usando R@5 de 1,0000 en el benchmark v2 (ningún concepto correcto queda fuera del top 5).
- Evaluación de estrategias de fine-tuning: el repositorio y el informe técnico asociados permiten comparar, sobre el mismo benchmark de 720 consultas, un backbone de 8B frente a alternativas de 0,6B y 4B, útil para decidir arquitecturas en un sistema de retrieval.

## Benchmarks y rendimiento

Evaluación sobre el benchmark común v2 de DevLex (720 consultas, 300 conceptos), comparando el modelo base frente al adaptador LoRA:

| Metrica | Modelo base | LoRA fine-tuned | Delta |
|---|---|---|---|
| Benchmark R@1 | 0.9222 | 0.9764 | +0.0542 |
| Benchmark R@3 | 0.9861 | 1.0000 | +0.0139 |
| Benchmark R@5 | 0.9931 | 1.0000 | +0.0069 |
| MRR@5 | 0.9541 | 0.9882 | +0.0341 |
| Multi-concept R@5 | 0.8559 | 0.8309 | -0.0250 |
| NDCG@5 | 0.8588 | 0.8572 | -0.0016 |
| Val R@1 | 0.8812 | 0.9792 | +0.0980 |
| Val hard-neg win rate | 0.9838 | 0.9995 | +0.0157 |
| Val hard-neg margin | 0.2250 | 0.5789 | +0.3539 |

Rendimiento por tarea del adaptador LoRA:

| Tarea | R@1 | MRR@5 | NDCG@5 |
|---|---|---|---|
| disambiguation | 0.9750 | 0.9875 | 0.9908 |
| one_to_many | 0.9500 | 0.9750 | 0.5814 |
| one_to_one | 0.9972 | 0.9986 | 0.9990 |
| reverse_search | 0.9417 | 0.9708 | 0.5740 |

Ranking de los 9 adaptadores DevLex sobre el mismo benchmark v2:

| Rank | Modelo | Version | Base R@1 | LoRA R@1 | MRR@5 | NDCG@5 | Val R@1 |
|---|---|---|---|---|---|---|---|
| 1 | Qwen3-4B | v2 | 0.9097 | 0.9917 | 0.9955 | 0.8707 | 0.9900 |
| 2 | Qwen3-0.6B | v2 | 0.8486 | 0.9889 | 0.9937 | 0.8493 | 0.9887 |
| 3 | Harrier 0.6B | v2 | 0.8653 | 0.9875 | 0.9932 | 0.8537 | 0.9900 |
| 4 | Nemotron-8B | v2 | 0.9222 | 0.9764 | 0.9882 | 0.8572 | 0.9792 |
| 5 | Qwen3-4B | v1 | 0.9097 | 0.9736 | 0.9868 | 0.8625 | 0.9332 |
| 6 | Harrier 0.6B | v1 | 0.8653 | 0.9639 | 0.9795 | 0.8439 | 0.9315 |
| 7 | Nemotron-8B | v1 | 0.9222 | 0.9611 | 0.9799 | 0.8602 | 0.9404 |
| 8 | Qwen3-0.6B | v1 | 0.8486 | 0.9569 | 0.9778 | 0.8424 | 0.9152 |
| 9 | e5-small | v1 | 0.7097 | 0.9472 | 0.9704 | 0.8331 | 0.9200 |

Nota del autor sobre la resolución estadística: con 720 consultas, una sola consulta mueve R@1 en 0,14 puntos porcentuales, por lo que diferencias inferiores a ~1 pp no deben considerarse decisivas.

## Requisitos de hardware

- VRAM de entrenamiento observada: pico de 16,8 GB en bf16 con batch 4 × 8 y gradient checkpointing sobre el backbone de 8B.
- VRAM de inferencia estimada para el backbone de 8B en bf16: del orden de 16 GB; con cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones y no aparecen publicadas en la model card.
- GPU de datacenter recomendadas para el backbone sin cuantizar: A100 40 GB, H100 40/80 GB, L40S. En consumer cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 8-12 GB con cuantización.
- El adaptador en sí (178,3 MB en safetensors) puede cargarse con `PeftModel.from_pretrained` sobre el base mediante `transformers` y `peft`.
- Opciones de despliegue: `transformers` + `peft` para inferencia de embeddings; vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | LoRA R@1 (v2) | NDCG@5 | Val R@1 | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B (v2) | 4B | 0.9917 | 0.8707 | 0.9900 | no disponible en esta ficha |
| Qwen3-0.6B (v2) | 0.6B | 0.9889 | 0.8493 | 0.9887 | no disponible en esta ficha |
| Harrier 0.6B (v2) | 0.6B | 0.9875 | 0.8537 | 0.9900 | no disponible en esta ficha |
| Nemotron-8B (v2, este adaptador) | 8B | 0.9764 | 0.8572 | 0.9792 | no disponible |

El adaptador de 8B ocupa la cuarta posición en R@1 y MRR@5 y la tercera en NDCG@5, por detrás de dos modelos de 0,6B y uno de 4B, con un coste de inferencia sustancialmente mayor.

## Limitaciones y advertencias

- Sobreajuste indicado por el propio autor: loss final de entrenamiento 0,00055 frente a 0,048 de validación.
- El NDCG@5 del adaptador (0,8572) es ligeramente inferior al del modelo base (0,8588), por lo que el ajuste no mejora todas las métricas.
- Regresión en la métrica Multi-concept R@5: -0,0250 respecto al base (0,8309 frente a 0,8559).
- Rendimiento débil relativo en las tareas one_to_many (NDCG@5 0,5814) y reverse_search (NDCG@5 0,5740) pese a sus buenos valores de R@1.
- Ventana de secuencia de 192 tokens: las entradas más largas deben truncarse o dividirse, lo que limita el uso con descripciones extensas.
- Licencia no disponible en la información proporcionada: no se puede verificar si se permite uso comercial.
- Idiomas soportados no disponibles: el comportamiento multilingüe no está acreditado.
- Sesgos conocidos y riesgo de alucinación: no evaluados en la documentación disponible; al ser un modelo de embeddings y no generativo, el riesgo se traslada a falsos positivos en la recuperación.
- El repositorio tiene 19 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por terceros.
- Diferencias de R@1 inferiores a ~1 pp no son estadísticamente decisivas con 720 consultas, según el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lanshi/devlex-v2-nemotron-3-embed-8b-lora
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Dataset de resultados de evaluación: https://huggingface.co/datasets/lanshi/devlex-eval-results
- Informe tecnico completo: https://huggingface.co/datasets/lanshi/devlex-eval-results/blob/main/TECHNICAL_REPORT.md
- Leaderboard del benchmark v2 (imagen): https://huggingface.co/datasets/lanshi/devlex-eval-results/resolve/main/assets/v2_leaderboard.png
- Mapa de calor por tarea (imagen): https://huggingface.co/datasets/lanshi/devlex-eval-results/resolve/main/assets/v2_per_task_heatmap.png
