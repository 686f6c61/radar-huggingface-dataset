# alphaedge-ai/mmBERT-base-fil-32768

## Resumen

mmBERT-base-fil-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, adaptada específicamente al filipino mediante reducción de vocabulario. Lo publica el usuario alphaedge-ai y mantiene la arquitectura ModernBERT del modelo original, pero reduce el vocabulario de 256.000 a 32.768 tokens, lo que disminuye el número de parámetros de 306.939.648 a 135.497.472 (un 55,86% menos) y el tamaño del repositorio a unos 0,5 GB.

El modelo está pensado para tareas de representación de texto (feature-extraction) y fill-mask en filipino, con una huella de memoria mucho menor que el original. Es relevante porque permite desplegar un encoder multilingüe moderno en entornos con recursos limitados, a costa de perder cobertura léxica en otros idiomas. La licencia es MIT y los pesos se distribuyen en formato safetensors para la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | filipino (fil) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La arquitectura es un transformer encoder con atención bidireccional, orientado a tareas de comprensión y representación, no a generación autoregresiva.

Sobre ese modelo base se aplicó la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minaron 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en filipino y se recortó el vocabulario de 256.000 a 32.768 tokens (una reducción del 87,20%). No se dispone de información sobre el número de tokens de entrenamiento adicionales, la composición exacta del dataset de ajuste ni si hubo fases de RLHF o DPO; al ser un encoder, estas técnicas no son habituales en su entrenamiento.

## Capacidades

- Representación de texto (feature-extraction) para embeddings de frases o documentos en filipino.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación bidireccional de contexto, adecuada para clasificación, recuperación y similitud semántica.
- Soporte multilingüe limitado: el vocabulario recortado elimina tokens poco frecuentes en filipino, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generación de texto autoregresiva, tool calling, capacidades de agente, visión ni audio.
- No se menciona un modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Clasificación de textos en filipino: usar los embeddings del encoder como entrada a un clasificador ligero para moderación de contenido, análisis de sentimiento o etiquetado de reseñas, aprovechando la reducción de memoria frente al modelo original.
- Búsqueda semántica y recuperación: generar embeddings de documentos y consultas en filipino para un motor de búsqueda vectorial, con un coste de almacenamiento menor gracias a los 135 millones de parámetros.
- Relleno de máscaras en herramientas de edición: integración en asistentes de escritura que sugieren palabras faltantes en textos filipinos mediante la tarea fill-mask.
- Extracción de características para clustering: agrupar documentos filipinos por temática a partir de embeddings, útil en análisis de corpus o descubrimiento de temas.
- Sistemas de preguntas y respuestas extractivas: combinar el encoder con una cabeza de span prediction para localizar respuestas en pasajes filipinos.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o GPU de gama baja para tareas de NLP en filipino donde el mmBERT-base completo (306 millones de parámetros) no cabría por memoria.
- Filtrado y deduplicación de datasets: calcular similitud entre textos filipinos para eliminar duplicados en pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 millones de parámetros); en fp16 o bf16, unos 0,27 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo es pequeño y no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería indicada en la model card), así como servidores de inferencia compatibles con modelos de transformers; no se mencionan formatos GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fil-32768 | 135.497.472 | no disponible | fil | MIT | Vocabulario recortado a 32.768 tokens |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible en la información | Modelo original, vocabulario de 256.000 tokens |
| Otros encoders para filipino | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en filipino; el modelo puede rendir peor en otros idiomas o en textos con mezcla de lenguas.
- Al ser un encoder, no genera texto libre ni mantiene conversaciones; no debe usarse para tareas generativas.
- Riesgo de alucinación en fill-mask: las predicciones de tokens enmascarados pueden ser incorrectas en contextos ambiguos o especializados.
- La longitud máxima de contexto no está documentada en la información disponible; conviene verificarla antes de procesar documentos largos.
- La licencia MIT permite uso comercial, pero el modelo base jhu-clsp/mmBERT-base no tiene licencia indicada en la información proporcionada; conviene revisar sus términos antes de producción.
- El modelo tiene muy pocas descargas y likes, y no se han publicado benchmarks que validen su rendimiento frente al original.
- No se especifican tipos de cuantización ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fil-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
