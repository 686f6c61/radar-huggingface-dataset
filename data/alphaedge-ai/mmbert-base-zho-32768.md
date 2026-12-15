# alphaedge-ai/mmBERT-base-zho-32768

## Resumen

mmBERT-base-zho-32768 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, publicada por alphaedge-ai y optimizada específicamente para chino. La poda consiste en reducir el vocabulario original de 256.000 tokens a 32.768, lo que elimina el 87,20% de las entradas del vocabulario y reduce el número de parámetros del modelo de 306.939.648 a 135.497.472 (un 55,86% menos), con un tamaño de repositorio de 0,5 GB.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye en formato safetensors para la librería transformers, con pipeline de fill-mask y extracción de características. Su relevancia radica en que permite desplegar un encoder multilingüe de calidad en entornos con recursos limitados cuando el caso de uso es exclusivamente en chino, a costa de degradar el rendimiento en otros idiomas. La poda se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar los tokens a conservar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag "quantized" en el Hub se refiere a la poda del vocabulario, no a cuantizacion numérica) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha entrenado desde cero: es un proceso de poda de vocabulario sobre el modelo base, en el que se eliminan los tokens poco frecuentes en chino y se conservan 32.768 entradas.

La selección de tokens se realizó minando 200.000 textos del dataset lbourdois/fineweb-2-trimming. Según la model card, el modelo podado debería comportarse de forma similar al original en chino, pero puede rendir peor en otros idiomas porque los tokens no habituales en el idioma seleccionado se eliminaron del vocabulario. No se dispone de información sobre el proceso de entrenamiento posterior a la poda (fine-tuning, ajuste de embeddings, etc.).

## Capacidades

- Extracción de características (feature-extraction): genera representaciones contextuales para texto en chino.
- Fill-mask: predicción de tokens enmascarados, útil para tareas de comprensión y evaluación.
- Procesamiento de texto en chino exclusivamente; el rendimiento en otros idiomas no está garantizado.
- No se ha documentado soporte de tool calling, function calling ni comportamiento de agente.
- No se ha documentado modo de razonamiento (thinking) ni capacidades multimodales (visión, audio).
- No se ha documentado generación de texto autoregresiva: es un encoder, no un modelo causal.

## Casos de uso

- Clasificación de texto en chino: usar los embeddings del modelo como entrada para un clasificador ligero (sentimiento, spam, categorización de tickets) aprovechando su tamaño reducido de 135 millones de parámetros.
- Búsqueda semántica y recuperación: indexar documentos en chino con embeddings del encoder para sistemas RAG o motores de búsqueda vectorial, con menor huella de memoria que el modelo original.
- Reranking en pipelines de recuperación: puntuar pares consulta-documento en chino en aplicaciones de búsqueda interna o atención al cliente.
- Extracción de entidades y etiquetado de secuencias: fine-tuning sobre el encoder para NER o POS en corpus chinos, donde el vocabulario reducido cubre los tokens relevantes.
- Evaluación de similitud textual: comparar documentos o detectar duplicados en chino mediante similitud coseno de embeddings.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o GPUs de gama baja para tareas de comprensión en chino, gracias a la reducción del 55,86% de parámetros frente al original.
- Relleno de huecos (fill-mask) en herramientas de asistencia de escritura o corrección en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que el modelo podado "debería rendir de forma similar al original" en chino, sin cifras de MMLU, GLUE, C-Eval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 540 MB solo para pesos (135,5 millones de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en FP16/BF16: aproximadamente 270 MB para pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo y también en CPU; el tamaño de repositorio de 0,5 GB facilita el despliegue en portátiles.
- Opciones de despliegue: transformers (librería indicada en la model card), y en principio cualquier runtime compatible con safetensors y arquitectura ModernBERT; no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-zho-32768 | 135.497.472 | 32.768 | no disponible | zh | MIT |
| jhu-clsp/mmBERT-base (original) | 306.939.648 | 256.000 | no disponible | multilingüe | no disponible en la informacion proporcionada |
| Otros encoders multilingües (p. ej. familia XLM-R / mBERT) | no disponible | no disponible | no disponible | multilingüe | no disponible |

La comparación principal es con su modelo base: el podado reduce parámetros un 55,86% y vocabulario un 87,20%, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del chino puede degradarse notablemente, ya que se eliminaron tokens no frecuentes en chino del vocabulario.
- Riesgo de alucinación no aplica de forma directa al ser un encoder, pero sí puede producir predicciones erróneas en fill-mask o embeddings de baja calidad en dominios no cubiertos.
- No se han publicado benchmarks que respalden la afirmación de rendimiento similar al original en chino.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-base, no indicada en la información proporcionada.
- Al ser un encoder, no sirve para generación de texto autoregresiva ni para tareas de chat o agentes.
- El tag "quantized" del Hub se refiere a la poda del vocabulario, no a cuantización numérica de pesos; no asumir pesos cuantizados.
- El modelo tiene muy poca tracción en el Hub (35 descargas, 0 likes en el momento de la consulta), por lo que la validación comunitaria es escasa.
- La longitud de contexto no está documentada; no asumir valores del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-zho-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
