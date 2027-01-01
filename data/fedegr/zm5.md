# fedegr/zm5

## Resumen

zm5 es un fine-tune del cuerpo de lenguaje del modelo Zils d3-mini (construido a partir de Qwen/Qwen3.5-4B) orientado a tareas de decisión: predecir resultados binarios o categorías sobre elementos concretos. Lo publica el usuario fedegr en Hugging Face bajo licencia Apache 2.0, con 4.539.265.536 parámetros totales y un repositorio de 9,1 GB en formato safetensors.

El modelo parte del "soup" nocturno Zils d3-mini de la semana 53 de 2026 (geomslayer/zils-d3-mini-w53, revisión 31bdbd9c), que a su vez deriva de zils-ai/z3-mini-weekly. Sobre esos pesos se fusionó un LoRA de rango 16 con escala 1,5 en los pesos de lenguaje, entrenado con datos de decisiones resueltas: anuncios de categoría primaria de arXiv, revisiones de Wikipedia Articles for Creation, reversiones de ediciones de Wikipedia y algunas reversiones de Wikidata. No se usó material de GitHub ni de Stack Exchange.

Su relevancia es acotada: es un modelo de nicho, sin descargas ni likes en el momento de la ficha, pensado como un "decision model" experimental más que como un asistente generalista. No hay información publicada sobre contexto, cuantizaciones ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3.5-4B, sobre el que se aplicó una cadena de fine-tunes: zils-ai/z3-mini-weekly → geomslayer/zils-d3-mini-w53 (revisión 31bdbd9c63a42ec672a267bd89ff8c5b440538ab) → zm5. El ajuste final consiste en un LoRA de rango 16 fusionado con escala 1,5 en los pesos de lenguaje, sin que la model card detalle hiperparámetros adicionales (tasa de aprendizaje, pasos, épocas, precisión de entrenamiento).

Los datos de entrenamiento se componen de dos bloques. El primero son ítems resueltos de Zils Outcomes generados con `python -m zils.current` a partir de fuentes públicas: anuncios de categoría primaria de arXiv (metadatos CC0), revisiones de Wikipedia Articles for Creation y reversiones de ediciones de Wikipedia (texto CC BY-SA 4.0, con atribución mediante la URL de origen de cada ítem), y algunas reversiones de Wikidata (CC0). El segundo son filas públicas de decisión de los exámenes proxy de Zils, con objetivos tomados de las predicciones del soup semanal de la semana 53 de 2026. La model card indica explícitamente que no se empleó material de GitHub ni de Stack Exchange. No se menciona RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación y decisión sobre ítems: el entrenamiento apunta a predecir resultados resueltos (categorías de arXiv, decisiones de revisión de artículos, reversiones de ediciones).
- Generación de texto condicionada por el modelo base Qwen3.5-4B, aunque sin especificaciones propias publicadas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles en la información publicada.

## Casos de uso

- Triaje de anuncios de arXiv: usar el modelo para clasificar o validar la categoría primaria de nuevos envíos, aprovechando que se entrenó con anuncios de categoría primaria de arXiv. Adecuado porque el dominio de entrenamiento coincide exactamente con la tarea.
- Moderación asistida en Wikipedia Articles for Creation: puntuar borradores o propuestas de artículo para decidir si se aceptan, aplazan o rechazan, dado que el modelo vio revisiones de AfC en el entrenamiento.
- Detección de ediciones susceptibles de reversión en Wikipedia: usar el modelo como señal previa para priorizar patrullaje de cambios recientes, entrenado con reversiones reales de ediciones.
- Limpieza de datos en Wikidata: clasificar cambios como plausibles o revertibles, aprovechando las reversiones de Wikidata incluidas en el dataset.
- Evaluación comparativa de "soups" semanales: el modelo sirve como referencia para medir cómo evoluciona la cadena z3-mini-weekly → d3-mini-w53 → zm5 frente a los objetivos de los exámenes proxy de Zils.
- Prototipado de clasificadores binarios de bajo coste: al tener 4,5B parámetros, puede desplegarse en una única GPU consumer para experimentos de decisión, siempre que el dominio se parezca a los datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Como referencia orientativa basada en los 4.539.265.536 parámetros y el tamaño del repo (9,1 GB, pesos en safetensors probablemente en bf16/fp16), la inferencia en bf16 requeriría en torno a 9-10 GB de VRAM para los pesos, más el margen para la caché KV.
- GPU recomendadas: no disponibles en la documentación del autor. Por tamaño, cabría previsiblemente en GPUs consumer de 16-24 GB (por ejemplo, RTX 4080/4090) con cuantización o ajustes de memoria, y con holgura en A100/H100; no hay confirmación oficial.
- Opciones de despliegue: no disponibles. Al ser safetensors de un modelo basado en Qwen, serían aplicables los runners habituales (transformers, vLLM, llama.cpp con conversión a GGUF), pero no está verificado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|
| fedegr/zm5 | 4.539.265.536 | no disponible | Apache 2.0 | Decisión sobre ítems (arXiv, Wikipedia, Wikidata) | Público, 0 descargas |
| Qwen/Qwen3.5-4B (base) | no disponible en esta ficha | no disponible | no disponible en esta ficha | Modelo generalista de lenguaje | Público |
| geomslayer/zils-d3-mini-w53 | no disponible | no disponible | no disponible en esta ficha | Cuerpo base del soup semanal | Público |
| zils-ai/z3-mini-weekly | no disponible | no disponible | no disponible en esta ficha | Base semanal del linaje | Público |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a filiación y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Los datos provienen de fuentes públicas (arXiv, Wikipedia, Wikidata) con los sesgos propios de esas comunidades.
- Riesgo de alucinación: no cuantificado; al estar orientado a decisión y no a generación abierta, el riesgo de respuestas inventadas no está evaluado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: los pesos están bajo Apache 2.0, pero parte del entrenamiento usa texto de Wikipedia bajo CC BY-SA 4.0, con atribución mediante URL de origen; conviene revisar las obligaciones de atribución si se redistribuye el modelo o sus derivados.
- Producción: el modelo tiene 0 descargas y 0 likes, sin benchmarks ni documentación de evaluación; no hay garantía de calidad fuera del dominio de entrenamiento. No se recomienda su uso en producción sin una evaluación propia.
- El dataset de entrenamiento incluye objetivos tomados de las predicciones del soup semanal de Zils (2026-w53), lo que puede introducir un sesgo de destilación hacia esos objetivos.
- La model card no especifica pipeline de inferencia, formato de prompt ni plantilla de chat.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zm5
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo Zils d3-mini w53: https://huggingface.co/geomslayer/zils-d3-mini-w53
- Linaje semanal: https://huggingface.co/zils-ai/z3-mini-weekly
