# Evillain/GLM-4.7-EXL3-3.45bpw

## Resumen

GLM-4.7-EXL3-3.45bpw es una cuantización mixta en formato EXL3 (ExLlamaV3) del modelo base zai-org/GLM-4.7, publicada por el usuario Evillain. El modelo original es un transformer de arquitectura MoE (mezcla de expertos) con 77.127.970.208 parámetros totales, según los metadatos del Hub. Esta versión cuantizada reduce el peso a 154,4 GB repartidos en 45 shards de safetensors, con una precisión media de 3,45 bits por peso (bpw), pensada para ejecutarse con la librería exllamav3 en GPUs de consumo o estaciones de trabajo con VRAM limitada.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño con una huella de memoria muy inferior a la de los pesos en precisión completa, manteniendo capas críticas (atención, capas densas, expertos compartidos y lm_head) a 6 bpw para preservar calidad. La receta de cuantización es mixta: los expertos enrutados gate_proj y up_proj se cuantizan a 3 bpw y down_proj a 4 bpw, lo que concentra la compresión en los parámetros con menor impacto en la salida.

La licencia declarada es MIT, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base original. El repositorio se creó y actualizó el 15 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe), cuantizado en EXL3 |
| Parametros totales | 77.127.970.208 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixta: 6 bpw en capas no expertas, densas (0-2), expertos compartidos, atencion y lm_head; 3 bpw en gate_proj y up_proj de expertos enrutados; 4 bpw en down_proj de expertos enrutados |
| Idiomas soportados | no disponible (calibracion bilingue EN/RU) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 45 shards, 154,37 GB / 143,76 GiB) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.7 emplea una arquitectura transformer con mezcla de expertos (glm4_moe), con 77.127.970.208 parámetros totales según los metadatos del Hub. No se dispone de información sobre el número de parámetros activos por token, la longitud de contexto nativa ni los detalles del entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

La cuantización se realizó con exllamav3 1.7.4, codebook `mul1` y `out_scales: auto`, sobre la revisión `602d01efcdd332c5238ca4bcede555defbe83eb7` del modelo base. La calibración utilizó 250 secuencias de diálogo multiturno bilingües (inglés/ruso) de longitud 2048. La receta mixta asigna 6 bpw a las capas de atención, capas densas 0-2, expertos compartidos y lm_head, y comprime los expertos enrutados a 3 bpw (gate_proj, up_proj) y 4 bpw (down_proj), logrando una media de 3,45 bpw.

## Capacidades

- Generación de texto y razonamiento en el modelo base GLM-4.7 (capacidades específicas no detalladas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (la calibración usó inglés y ruso, pero no se declaran los idiomas soportados).
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Ejecución optimizada mediante exllamav3 para GPUs NVIDIA con cuantización EXL3.

## Casos de uso

- Inferencia local de un MoE de 77.000 millones de parámetros en GPUs de consumo o estaciones de trabajo: la cuantización a 3,45 bpw reduce el peso a 154,4 GB, lo que permite cargar el modelo en configuraciones multi-GPU con menos VRAM que la versión en precisión completa, usando exllamav3 como backend.
- Despliegue en servidores con VRAM limitada: al mantener atención, capas densas y lm_head a 6 bpw, el modelo conserva calidad en las capas críticas mientras comprime los expertos enrutados, adecuado para entornos donde el presupuesto de memoria es la restricción principal.
- Experimentación e investigación con modelos MoE de gran escala: útil para evaluar el impacto de la cuantización mixta en la calidad de salida comparando esta versión con el modelo base zai-org/GLM-4.7.
- Generación de texto en pipelines de producción con licencia permisiva: la licencia MIT declarada facilita la integración comercial, siempre que se verifiquen las condiciones del modelo base.
- Evaluación de recetas de cuantización: la receta documentada (6/3/4 bpw por tipo de capa y calibración bilingüe EN/RU) sirve como referencia reproducible para otras cuantizaciones EXL3 de modelos MoE.
- Servicio de chat multiturno: la calibración con secuencias de diálogo multiturno de 2048 tokens sugiere uso en conversaciones, aunque el contexto máximo real no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 154,4 GB (143,76 GiB) en 45 shards de safetensors; se requiere al menos esa cantidad de VRAM más margen para el contexto y el runtime de exllamav3.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo se necesitan configuraciones multi-GPU de gama alta (por ejemplo, varias A100/H100 de 80 GB) o GPUs con suficiente VRAM agregada.
- ¿Cabe en consumer GPU?: no en una sola GPU de consumo; el peso de 154,4 GB excede la VRAM de cualquier GPU consumer individual.
- Opciones de despliegue: exllamav3 (librería declarada en el repo). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas para el formato EXL3 en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-EXL3-3.45bpw (este) | 77.127.970.208 | no disponible | EXL3 mixta 3,45 bpw | MIT | Hugging Face, exllamav3 |
| zai-org/GLM-4.7 (base) | 77.127.970.208 | no disponible | pesos originales | no disponible | Hugging Face |
| Otros modelos MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,45 bpw introduce pérdida de calidad respecto al modelo base; no hay benchmarks publicados que cuantifiquen esa degradación.
- La calibración se realizó con 250 secuencias bilingües EN/RU de 2048 tokens, lo que puede sesgar el comportamiento en otros idiomas o dominios no representados.
- No se documentan los idiomas soportados ni la longitud de contexto del modelo base en esta ficha.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos para esta versión cuantizada.
- Restricciones de licencia: la cuantización declara MIT, pero deben verificarse las condiciones del modelo base zai-org/GLM-4.7 antes de uso comercial.
- El formato EXL3 requiere exllamav3; no es compatible con backends estándar como GGUF o vLLM sin conversión.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación de la cuantización.
- No se dispone de información sobre parámetros activos, contexto máximo ni requisitos de hardware oficiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Evillain/GLM-4.7-EXL3-3.45bpw
- Modelo base: https://huggingface.co/zai-org/GLM-4.7
