# Charlie320/zils-mini-njos1

## Resumen

zils-mini-njos1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 en Hugging Face. Se trata de un "body" (cuerpo de pesos) destinado al pool de modelos tipo soup denominado `d3-mini`, asociado a la subred 127 de Bittensor (Zils), un ecosistema de modelos de decisión. El modelo parte de la media ponderada uniforme de tres cuerpos previos del soup del 14 de noviembre de 2026 y aplica sobre esa base un LoRA de rango 64 fusionado.

El modelo está orientado a tareas de decisión en formato de examen (exam-format decision items), con datos de entrenamiento provenientes de tareas de razonamiento tipo BIG-bench, decisiones tipadas del dataset tasksource-jev-typed-decisions y registros públicos de decisiones con resultados conocidos (revisiones de código en Gerrit, reversiones de ediciones en Wikipedia y Wikidata, revisiones de Articles for Creation y etiquetas de categoría de arXiv).

Con 4.539.265.536 parámetros en BF16 y un tamaño de repositorio de 9,1 GB, el modelo conserva la torre de visión del progenitor Qwen3.5-4B según la model card, aunque no se detallan las capacidades multimodales efectivas tras el ajuste. La licencia es Apache 2.0 y el modelo se distribuye únicamente en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B con LoRA rango 64 fusionado) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el repositorio) |
| Idiomas soportados | no disponible (la model card no especifica lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer Qwen/Qwen3.5-4B. El punto de partida es la media ponderada uniforme de los pesos de tres cuerpos del soup `d3-mini` del 14 de noviembre de 2026: Zayaan/zils-mini-hm4, qhoenix/zils-mini-decision-t2avg y joamCriff123/zils-mini-m1113b, todos bajo licencia Apache 2.0. Sobre esa base se ejecutó un único LoRA de rango 64 con tasa de aprendizaje 5e-5, que se fusionó en los pesos resultantes. La model card indica que se entrenaron los pesos de lenguaje y que la torre de visión proviene del modelo progenitor.

Los datos de entrenamiento suman aproximadamente 133.000 filas, de las cuales 120.000 se vieron en una sola pasada barajada. Se componen de tres bloques: (1) ítems de decisión en formato de examen generados con la receta pública `scripts/author_exam.py` por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos (divisiones de entrenamiento de familias de tareas conocidas y pools de tareas de nuevo dominio, incluyendo archivos de tareas BIG-bench y respuestas del profesor relay de Zils); (2) 63.840 decisiones tipadas del split de entrenamiento de tasksource/tasksource-jev-typed-decisions, filtradas a filas con `license_use: commercial`, texto mayoritariamente ASCII y un máximo de 200 filas por dataset fuente (413 fuentes); y (3) unos 24.500 registros públicos de decisiones con resultados conocidos, recopilados con el constructor público de Outcomes de Zils, procedentes de revisiones de código en Gerrit (AOSP, Wikimedia, OpenDev), reversiones de ediciones en Wikipedia (9 idiomas) y Wikidata, revisiones de Articles for Creation de Wikipedia en inglés y etiquetas de categoría primaria de arXiv. No se usaron ítems de exámenes de validadores, ítems de exámenes semilla públicos ni datos de clientes.

## Capacidades

- Generación de texto y razonamiento en formato de decisión tipo examen, orientado a ítems de opción múltiple y tareas de clasificación de decisiones.
- Clasificación y etiquetado de decisiones con resultados conocidos (por ejemplo, predecir si una revisión de código se fusionará o se abandonará).
- Razonamiento sobre tareas de estilo BIG-bench y pools de nuevo dominio incluidos en el entrenamiento.
- Capacidades multilingües limitadas: la model card menciona datos de Wikipedia en 9 idiomas, pero no se declara una lista oficial de idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad de visión: la model card indica que la torre de visión proviene del progenitor Qwen3.5-4B, pero no se detalla su funcionamiento tras el ajuste.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos de decisión en competiciones de subred Bittensor: el modelo está diseñado como cuerpo para el pool `d3-mini` de la subred 127, por lo que su uso principal es participar en las evaluaciones de exámenes de esa competición.
- Predicción de resultados de revisiones de código: dado un parche o una revisión en Gerrit, el modelo puede clasificar si la revisión se fusionará o se abandonará, aprovechando los datos de AOSP, Wikimedia y OpenDev incluidos en el entrenamiento.
- Moderación y análisis de ediciones en Wikipedia y Wikidata: puede estimar la probabilidad de que una edición sea revertida, útil para priorizar revisiones humanas en entornos colaborativos.
- Clasificación de artículos científicos por categoría arXiv: el modelo puede asignar etiquetas de categoría primaria a partir del texto de resúmenes o metadatos, entrenado con etiquetas públicas de arXiv.
- Filtrado de candidaturas en procesos de revisión tipo Articles for Creation: puede predecir el resultado de una revisión de borrador de artículo en Wikipedia en inglés y ayudar a priorizar la cola de revisión.
- Investigación sobre ajuste fino y soups de modelos: sirve como caso de estudio reproducible de cómo un LoRA de rango 64 fusionado sobre una media de pesos afecta al rendimiento en tareas de decisión.
- Generación de ítems de evaluación en formato examen: aunque el modelo no está pensado como generador, su entrenamiento con ítems de examen permite usarlo como referencia para estudiar la distribución de tareas de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB para los pesos; en 4 bits, alrededor de 2,5-3 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 con contexto limitado, y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada), Ollama (requiere conversión, no publicada), Transformers con safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-njos1 | 4.539.265.536 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (progenitor) | ~4B | no disponible | no disponible en esta ficha | Hugging Face |
| Zayaan/zils-mini-hm4 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| qhoenix/zils-mini-decision-t2avg | no disponible | no disponible | Apache 2.0 | Hugging Face |
| joamCriff123/zils-mini-m1113b | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Los tres cuerpos del soup son los componentes directos del punto de partida de este modelo, por lo que la comparación relevante es con ellos, pero no se han publicado métricas.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.
- La model card no especifica la longitud de contexto efectiva, los idiomas soportados ni el pipeline de la tarea, lo que dificulta su integración directa.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar respuestas plausibles pero incorrectas, especialmente en tareas de decisión fuera de las familias de tareas del entrenamiento.
- Sesgos conocidos: el entrenamiento incluye datos de Wikipedia en 9 idiomas y de revisiones de código de proyectos concretos (AOSP, Wikimedia, OpenDev), lo que puede introducir sesgos hacia esos dominios y comunidades.
- Restricciones de licencia: los pesos son Apache 2.0, pero los datos de entrenamiento conservan sus licencias originales (por ejemplo, Wikipedia y Wikidata bajo CC BY-SA 4.0, y tasksource-jev-typed-decisions bajo las condiciones de cada fuente). La model card advierte de que se consulten los términos de los datasets fuente antes de reutilizar.
- El repositorio contiene solo pesos; no se incluyen scripts de entrenamiento ni de evaluación, lo que limita la reproducibilidad.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue en entornos con poca VRAM requiere conversión manual.
- El modelo está diseñado específicamente para el ecosistema Zils y la subred 127 de Bittensor; su rendimiento fuera de ese contexto no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-njos1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo del soup: https://huggingface.co/Zayaan/zils-mini-hm4
- Cuerpo del soup: https://huggingface.co/qhoenix/zils-mini-decision-t2avg
- Cuerpo del soup: https://huggingface.co/joamCriff123/zils-mini-m1113b
- Dataset de decisiones tipadas: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
