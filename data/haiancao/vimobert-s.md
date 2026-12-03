# HaianCao/ViMoBERT-S

## Resumen

ViMoBERT-S es un modelo de lenguaje de tipo encoder basado en la arquitectura ModernBERT, desarrollado por el usuario HaianCao y publicado en Hugging Face. Está especializado en vietnamita y entrenado para la tarea de masked language modeling (fill-mask), es decir, predecir tokens enmascarados dentro de una secuencia. Con 150,9 millones de parámetros, se posiciona como un modelo compacto orientado a comprensión del lenguaje más que a generación.

El modelo sigue la estela de ModernBERT, una arquitectura de encoder moderna que incorpora mejoras sobre BERT clásico como atención con RoPE, alternancia entre atención global y local, y mayor eficiencia en contextos largos. ViMoBERT-S aplica este diseño al idioma vietnamita, un mercado con relativamente pocos encoder específicos de calidad en el ecosistema open source.

La relevancia de este modelo radica en su especialización lingüística y su tamaño reducido, que lo hace adecuado para tareas de comprensión (clasificación, NER, reranking, extracción de embeddings) en entornos con recursos limitados. No obstante, la información pública disponible es muy escasa: no hay model card detallada, benchmarks ni documentación sobre el proceso de entrenamiento, y el acceso está restringido (gated), lo que limita su evaluación inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 150.906.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a FP16/INT8/GGUF no documentada) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ViMoBERT-S emplea la arquitectura ModernBERT, un diseño de encoder transformer que moderniza el BERT original mediante attention con rotary position embeddings (RoPE), una combinación de capas de atención global y local para manejar contextos largos de forma eficiente, y mejoras en la implementación de kernels de atención. El modelo está etiquetado como encoder y entrenado con objetivo de masked language modeling, lo que lo orienta a producir representaciones contextuales del texto vietnamita.

No se dispone de información pública sobre el volumen de tokens de entrenamiento, la composición del corpus, si se aplicaron técnicas de destilación, ni sobre el preprocesado específico para vietnamita (segmentación de palabras, normalización de diacríticos). Tampoco hay datos sobre innovaciones técnicas adicionales más allá de las inherentes a ModernBERT. Toda esta información debe considerarse no disponible.

## Capacidades

- Relleno de máscaras (fill-mask): predice tokens enmascarados en una secuencia, útil para evaluación intrínseca y para tareas derivadas.
- Generación de representaciones contextuales: al ser un encoder, produce embeddings de tokens y de secuencia aprovechables para clasificación, NER, similitud semántica y reranking.
- Comprensión del vietnamita: especializado en un único idioma, con previsible mejor cobertura léxica y morfológica que modelos multilingües genéricos del mismo tamaño.
- No soporta generación de texto libre, tool calling, function calling ni razonamiento multi-paso, al no ser un modelo causal ni estar instruido.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidades multilingües: limitadas al vietnamita según los metadatos; no se documenta transferencia a otros idiomas.

## Casos de uso

- Clasificación de texto en vietnamita: fine-tuning sobre las representaciones del encoder para análisis de sentimiento, detección de spam o categorización de noticias, aprovechando su tamaño compacto para entrenamiento rápido.
- Reconocimiento de entidades nombradas (NER): extracción de nombres de personas, organizaciones y lugares en documentos vietnamitas mediante una cabeza de token classification sobre el encoder.
- Reranking en sistemas de búsqueda: uso de las puntuaciones del modelo para reordenar resultados de un recuperador inicial en un pipeline RAG orientado a contenido vietnamita.
- Embeddings para similitud semántica: generación de vectores de frase (con pooling adecuado) para deduplicación de documentos, clustering temático o motores de recomendación de contenido en vietnamita.
- Filtrado y moderación de contenido: clasificación de comentarios o publicaciones en plataformas vietnamitas para detectar toxicidad o contenido no deseado, con inferencia en CPU viable por su tamaño.
- Anotación asistida y preetiquetado: uso del fill-mask y de las representaciones para sugerir etiquetas en herramientas de anotación humana, reduciendo el coste de creación de datasets en vietnamita.
- Investigación lingüística: análisis de probabilidades contextuales de tokens para estudios de ambigüedad léxica o evaluación de modelos en vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,6 GB de pesos (150,9 M de parámetros); en FP16, unos 0,3 GB; en INT8, unos 0,15 GB. El consumo real añade memoria para activaciones y batch, típicamente por debajo de 2 GB en configuraciones moderadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU de gama media son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TGI (Text Generation Inference no aplica a encoders, pero sí servidores de embeddings como TEI), y exportación a GGUF para llama.cpp si se convierte, aunque no está documentada.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera un throughput alto en GPU y latencia de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViMoBERT-S | 150,9 M | no disponible | vietnamita | MIT | gated en Hugging Face |
| PhoBERT-base | ~135 M | 256 tokens | vietnamita | MIT | público |
| XLM-RoBERTa-base | ~278 M | 512 tokens | multilingüe (incluye vi) | MIT | público |
| ModernBERT-base | ~149 M | 8192 tokens | inglés principalmente | Apache 2.0 | público |

La comparación se basa en características públicas de modelos de la misma categoría; no hay datos de rendimiento de ViMoBERT-S que permitan una comparación cuantitativa. PhoBERT es la referencia clásica para vietnamita, mientras que XLM-RoBERTa ofrece cobertura multilingüe a costa de mayor tamaño. ModernBERT-base comparte arquitectura pero está orientado al inglés.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, sesgos ni evaluación, lo que dificulta valorar su calidad real.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar su uso automatizado en pipelines.
- Riesgo de alucinación en tareas generativas: al ser un encoder de fill-mask, no está diseñado para generar texto coherente y puede producir predicciones plausibles pero incorrectas.
- Sesgos potenciales: al entrenarse presumiblemente con corpus vietnamitas no documentados, puede heredar sesgos sociales, regionales o de género presentes en esos datos.
- Limitación de idioma: solo vietnamita; su uso en otros idiomas no está soportado ni evaluado.
- Contexto máximo no documentado: se desconoce si soporta contextos largos propios de ModernBERT o si se ha recortado; conviene verificar en la configuración antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero al ser un modelo gated debe respetarse cualquier condición adicional impuesta por el autor al aceptar el acceso.
- Sin benchmarks: no hay evidencia pública de su rendimiento frente a alternativas establecidas como PhoBERT, por lo que se recomienda evaluarlo en la tarea concreta antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/HaianCao/ViMoBERT-S
- Paper de ModernBERT (arquitectura base): https://arxiv.org/abs/2412.13663
- Repositorio de ModernBERT en Hugging Face: https://huggingface.co/answerdotai/ModernBERT-base
- PhoBERT (alternativa en vietnamita): https://huggingface.co/vinai/phobert-base
- XLM-RoBERTa (alternativa multilingüe): https://huggingface.co/FacebookAI/xlm-roberta-base
