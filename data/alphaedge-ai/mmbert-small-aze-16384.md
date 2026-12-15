# alphaedge-ai/mmBERT-small-aze-16384

## Resumen

mmBERT-small-aze-16384 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, especializada en azerbaiyano mediante reducción del vocabulario de 256.000 a 16.384 tokens. El autor del repositorio es alphaedge-ai y el modelo deriva del trabajo original de JHU CLSP sobre mmBERT, un encoder moderno multilingüe presentado en el paper arXiv:2509.06888. El resultado es un modelo un 65,49% más pequeño en parámetros (48,48 millones frente a 140,49 millones) y con una huella de memoria mucho menor, manteniendo una arquitectura ModernBERT.

La poda se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del azerbaiyano. El modelo está pensado para tareas de extracción de características y fill-mask (embeddings y representaciones contextuales) en ese idioma, no como modelo generativo. Su relevancia actual radica en que permite desplegar un encoder multilingüe moderno en entornos con recursos limitados cuando solo se necesita un idioma concreto, a costa de perder cobertura en el resto de lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small: un encoder transformer con atención y capas modernizadas, orientado a representaciones contextuales y tareas de comprensión, no a generación autoregresiva. La innovación de esta variante no está en el entrenamiento desde cero, sino en la poda del vocabulario: se reduce el embedding de 256.000 a 16.384 tokens (un 93,60% menos) mediante trimming, lo que elimina la mayor parte de los parámetros del modelo (65,49% de reducción total). El proceso de minería usó 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar los tokens más frecuentes en azerbaiyano.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original, ni si hubo fases de ajuste como RLHF o DPO; el modelo base es un encoder y no un modelo de chat, por lo que esas técnicas no aplican de forma habitual. Tampoco se documenta en la información disponible si se realizó un ajuste posterior tras la poda para recuperar rendimiento.

## Capacidades

- Generación de embeddings y representaciones contextuales para texto en azerbaiyano (pipeline feature-extraction).
- Relleno de máscaras (fill-mask) en azerbaiyano.
- Codificación de texto para tareas de clasificación, similitud semántica y recuperación de información.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling ni agentes.
- Capacidad multilingüe muy limitada: el vocabulario podado está optimizado para azerbaiyano y puede degradarse en otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en azerbaiyano: usar los embeddings del modelo para indexar y recuperar documentos en una base vectorial; su tamaño reducido (48 millones de parámetros, repo de 0,2 GB) permite desplegarlo en servidores modestos.
- Clasificación de textos en azerbaiyano: extraer representaciones y entrenar una cabeza de clasificación para moderación de contenido, análisis de sentimiento o categorización de noticias.
- Relleno de máscaras para corrección o autocompletado: el pipeline fill-mask permite sugerir tokens en textos azerbaiyanos, útil en herramientas de edición o asistencia de escritura.
- Deduplicación y agrupamiento de documentos: calcular similitud entre textos azerbaiyanos para detectar duplicados o agrupar contenidos por temática en pipelines de datos.
- Sistemas de recuperación aumentada (RAG) en azerbaiyano: emplear el modelo como encoder de consultas y pasajes cuando el corpus esté en ese idioma y se necesite baja latencia.
- Extracción de características para modelos downstream: servir como backbone congelado o ajustable en tareas de NER o etiquetado de secuencias en azerbaiyano.
- Despliegue en entornos con recursos limitados: al ser un 65,49% más pequeño que el original, cabe en CPU y en GPUs de gama baja para inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 48,48 millones de parámetros en safetensors (repo de 0,2 GB), la inferencia en FP32 requiere aproximadamente 0,2 GB de pesos más memoria de activaciones; en FP16/BF16, alrededor de 0,1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Funciona en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y en CPU para cargas por lotes.
- Opciones de despliegue: transformers (librería indicada en la model card), y en general cualquier runtime compatible con safetensors y arquitectura ModernBERT; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mmBERT-small-aze-16384 | 48,48 M | no disponible | azerbaiyano | MIT | Versión podada del original, vocabulario de 16.384 tokens |
| jhu-clsp/mmBERT-small | 140,49 M | no disponible | multilingüe | no disponible en la información | Modelo base original, vocabulario de 256.000 tokens |
| Otros encoders multilingües pequeños (p. ej. variantes de XLM-R small) | no disponible | no disponible | multilingüe | no disponible | No se dispone de datos comparativos en la información |

La comparativa se limita al modelo base, ya que no se proporcionan datos de benchmarks ni de otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens poco frecuentes en azerbaiyano, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No es un modelo generativo: no debe usarse para chat, generación de texto libre ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero las representaciones pueden ser menos precisas en dominios especializados no cubiertos por los 200.000 textos de minería.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, que no se detalla en la información disponible.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar cargas con textos largos.
- El modelo tiene muy pocas descargas (27) y 0 likes, lo que sugiere poca validación comunitaria; se recomienda evaluar su rendimiento en la tarea concreta antes de usarlo en producción.
- No se han publicado benchmarks que confirmen que el rendimiento tras la poda sea equivalente al del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-aze-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
