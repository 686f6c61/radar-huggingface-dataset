# alphaedge-ai/mmBERT-base-fry-32768

## Resumen

mmBERT-base-fry-32768 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, especializada en frisón (fy) mediante reducción del vocabulario de 256.000 a 32.768 tokens. Lo publica el usuario alphaedge-ai y reduce el tamaño del modelo un 55,86%, pasando de 306.939.648 a 135.497.472 parámetros, con un repo de 0,5 GB en formato safetensors. La poda se realizó con el método trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar los tokens relevantes del frisón.

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask en frisón, con una huella de memoria mucho menor que el modelo base. Es relevante para despliegues en entornos con recursos limitados o para aplicaciones específicas en neerlandés-frisón donde no se necesita cobertura multilingüe amplia. El contexto de 32.768 tokens (indicado en el nombre) permite procesar documentos largos, aunque la model card no detalla explícitamente la longitud de contexto efectiva tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frisón (fy) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La poda se aplica exclusivamente al vocabulario: se eliminan los tokens poco frecuentes en frisón, reduciendo el vocabulario un 87,20% (de 256.000 a 32.768 tokens) y el total de parámetros un 55,86%. El proceso de minería utilizó 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar qué tokens conservar.

No se dispone de información sobre el entrenamiento adicional tras la poda, ni sobre si hubo fine-tuning específico en frisón. La model card indica que el modelo podado debería comportarse de forma similar al original en el idioma objetivo, pero advierte que puede rendir peor en otros idiomas porque se eliminaron tokens no comunes en frisón.

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en frisón.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Procesamiento de secuencias largas gracias al contexto de 32.768 tokens (según el nombre del modelo).
- Codificación de texto para tareas downstream (clasificación, NER, similitud semántica) mediante fine-tuning.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe muy limitada: solo frisón está declarado; el resto de idiomas puede degradarse por la poda del vocabulario.

## Casos de uso

- Clasificación de documentos en frisón: usar el encoder para obtener embeddings y entrenar un clasificador ligero (por ejemplo, análisis de sentimiento o categorización de noticias) con un coste de memoria mucho menor que el modelo base.
- Búsqueda semántica en corpus frisones: generar embeddings de pasajes y consultas para un sistema de recuperación (RAG) en una lengua de bajos recursos donde pocos modelos están optimizados.
- Etiquetado de entidades nombradas (NER) en frisón: fine-tuning sobre el encoder para extraer personas, lugares y organizaciones de textos administrativos o periodísticos.
- Relleno de máscaras para corrección o autocompletado: usar la cabeza fill-mask para sugerir tokens en herramientas de edición de texto en frisón.
- Análisis de similitud y deduplicación de textos: comparar embeddings para detectar documentos duplicados o casi duplicados en archivos frisones.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en safetensors y 135 M de parámetros, es viable en CPU o en GPUs de gama baja para inferencia por lotes.
- Investigación lingüística en frisón: extraer representaciones para estudios de variación léxica o sintáctica con un modelo específico del idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 (135 M de parámetros), menos de 0,5 GB en fp16/bf16; no se especifican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) sin problema, aunque están sobredimensionadas para este tamaño.
- Cabe en consumer GPU y en CPU: sí, es un modelo pequeño (135 M de parámetros) apto para CPU y GPUs de gama baja.
- Opciones de despliegue: transformers (librería declarada), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documentan formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-fry-32768 | 135,5 M | 32.768 (según nombre) | frisón (fy) | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306,9 M | no disponible en la información | multilingüe | no disponible en la información | Hugging Face |
| Modelos específicos de frisón (p. ej. encoders neerlandeses-frisones) | no disponible | no disponible | neerlandés/frisón | no disponible | no disponible |

El modelo base jhu-clsp/mmBERT-base es la referencia directa: es un 55,86% más grande y cubre muchos más idiomas, pero este modelo podado reduce la huella para frisón. No se dispone de datos de rendimiento comparativo ni de otros modelos específicos de frisón en la información proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens no comunes en frisón, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen que el rendimiento en frisón sea equivalente al del modelo original.
- Riesgo de alucinación: al ser un encoder para fill-mask y feature-extraction, no genera texto libre; el riesgo se limita a predicciones de tokens enmascarados.
- La longitud de contexto de 32.768 tokens se deduce del nombre del modelo, no está confirmada explícitamente en la model card.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y del dataset de minería.
- Solo 25 descargas y 0 likes en el Hub: modelo poco validado por la comunidad.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita opciones de despliegue en algunos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-fry-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
