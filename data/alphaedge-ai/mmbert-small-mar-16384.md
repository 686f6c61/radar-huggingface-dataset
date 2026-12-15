# alphaedge-ai/mmBERT-small-mar-16384

## Resumen

mmBERT-small-mar-16384 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, especializada en maratí (mr) mediante reducción del vocabulario. El modelo lo publica alphaedge-ai y deriva del trabajo original de JHU CLSP sobre mmBERT, un encoder moderno multilingüe entrenado con aprendizaje de idiomas con annealing. La operación de trimming reduce el vocabulario de 256.000 a 16.384 tokens, lo que rebaja el número de parámetros de 140.493.696 a 48.481.152 (un 65,49 % menos) y el tamaño del repositorio a 0,2 GB.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye en formato safetensors para la librería transformers, con pipeline de fill-mask y feature-extraction. Su relevancia radica en que permite desplegar un encoder multilingüe de calidad en entornos con memoria muy limitada, a costa de perder cobertura léxica fuera del maratí. Está pensado para tareas de representación y enmascarado de tokens en maratí, no para generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | maratí (mr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). Sobre esa base, alphaedge-ai aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar los tokens relevantes en maratí y se recorta el vocabulario de 256.000 a 16.384 entradas, eliminando los tokens poco frecuentes en el idioma objetivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original de mmBERT ni sobre si hubo fases de RLHF o DPO; al tratarse de un encoder, estos procedimientos no son habituales. La innovación técnica destacable es precisamente el recorte de vocabulario, que reduce el tamaño del modelo un 65,49 % y la huella de memoria manteniendo un comportamiento esperado similar al original en maratí.

## Capacidades

- Extracción de características (feature-extraction): genera embeddings de texto para búsqueda semántica, clasificación y clustering.
- Enmascarado de tokens (fill-mask): predice tokens enmascarados en secuencias en maratí.
- Procesamiento de texto en maratí (mr) como idioma principal.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades multimodales (visión, audio).
- Capacidad multilingüe limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del maratí puede degradarse.

## Casos de uso

- Búsqueda semántica en maratí: usar los embeddings del modelo para indexar documentos y consultas en maratí y recuperar resultados por similitud vectorial, aprovechando su reducido tamaño para desplegar el índice en memoria limitada.
- Clasificación de textos en maratí: añadir una cabeza de clasificación sobre las representaciones del encoder para tareas como detección de spam, categorización de noticias o análisis de sentimiento.
- Rellenado de huecos (fill-mask) en pipelines de corrección o autocompletado: el pipeline nativo permite predecir tokens enmascarados en frases en maratí para asistencia de escritura.
- Clustering y deduplicación de corpus en maratí: generar embeddings de grandes colecciones de textos y agruparlos por similitud para limpieza de datasets o análisis exploratorio.
- Sistemas de recuperación aumentada (RAG) para maratí: emplear el modelo como encoder de recuperación densa en un pipeline RAG donde el generador sea otro modelo multilingüe.
- Despliegue en entornos con recursos muy limitados: al ocupar 0,2 GB en safetensors y 48,5 M de parámetros, puede ejecutarse en CPU o en GPU de gama baja para servicios de inferencia de embeddings a escala.
- Análisis de similitud entre documentos legales o administrativos en maratí: comparar representaciones para detectar duplicados o documentos relacionados en corpus institucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 48,5 M de parámetros, los pesos en fp32 ocupan aproximadamente 190 MB y en fp16 unos 97 MB; la VRAM total depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en GPU de datacenter (A100, H100) aunque no las aprovecha.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería nativa), y en principio exportable a ONNX o a formatos compatibles con llama.cpp/Ollama si se convierte, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mar-16384 | 48,5 M | no disponible | maratí | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140,5 M | no disponible | multilingüe | no disponible en la informacion | Hugging Face |
| Modelos encoder multilingües tipo XLM-R base | ~278 M | 512 | multilingüe | MIT | Hugging Face |

El modelo recortado ofrece un 65,49 % menos de parámetros que su base mmBERT-small, a cambio de restringir el vocabulario a maratí. Frente a encoders multilingües más grandes como XLM-R base, es mucho más ligero y rápido de desplegar, pero con cobertura lingüística limitada al maratí.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un corpus web (fineweb-2) puede heredar sesgos de los datos de origen.
- Riesgo de alucinación: al ser un encoder y no un generador, no produce texto libre; el riesgo se limita a predicciones de fill-mask incorrectas.
- Limitaciones de contexto o idioma: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del maratí puede degradarse notablemente; la longitud de contexto no está documentada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribución.
- Caveats para producción: el modelo tiene 23 descargas y 0 likes en el Hub, lo que indica un uso muy limitado y poca validación comunitaria; conviene evaluar su rendimiento en la tarea concreta antes de desplegarlo. No se documentan benchmarks ni métricas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mar-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
