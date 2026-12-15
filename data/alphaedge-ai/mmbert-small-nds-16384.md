# alphaedge-ai/mmBERT-small-nds-16384

## Resumen

mmBERT-small-nds-16384 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y especializada en bajo alemán (Low German, código nds). El modelo reduce el vocabulario original de 256.000 tokens a 16.384 (un 93,60% menos) y pasa de 140.493.696 a 48.481.152 parámetros (un 65,49% menos), lo que reduce drásticamente la huella de memoria manteniendo un comportamiento esperado similar al original para el idioma objetivo.

Está pensado para tareas de extracción de características y fill-mask en bajo alemán, con una licencia MIT permisiva y un tamaño de repositorio de 0,2 GB. Su relevancia radica en que permite desplegar un codificador multilingüe moderno en entornos con recursos limitados cuando solo se necesita un idioma concreto, a costa de perder cobertura en el resto de lenguas del vocabulario original.

La información disponible no detalla la longitud de contexto ni los datos de entrenamiento específicos más allá del conjunto de minería utilizado para seleccionar los tokens del vocabulario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 48.481.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo se etiqueta como quantized respecto al base, pero no se detallan formatos) |
| Idiomas soportados | nds (bajo alemán) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un codificador transformer multilingüe presentado en el paper mmBERT (arXiv:2509.06888) con aprendizaje lingüístico annealed. Sobre esa base, alphaedge-ai aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario de 256.000 a 16.384 tokens eliminando los tokens poco frecuentes en el idioma objetivo, y se recorta la matriz de embeddings en consecuencia, lo que explica la reducción del 65,49% en parámetros totales.

La selección de tokens se realizó a partir de 64.948 textos del conjunto lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo fases de ajuste fino o RLHF/DPO. El modelo se distribuye con pipeline fill-mask y feature-extraction.

## Capacidades

- Extracción de características (embeddings) para textos en bajo alemán.
- Rellenado de máscaras (fill-mask) en bajo alemán.
- Codificación de texto para tareas downstream como clasificación, NER o similitud semántica.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- Capacidad multilingüe muy limitada: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento fuera de nds puede degradarse.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Clasificación de documentos en bajo alemán: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística o una cabeza MLP) en tareas de moderación o categorización de textos.
- Búsqueda semántica en corpus en bajo alemán: generar embeddings de documentos y consultas para un motor de recuperación vectorial, aprovechando el reducido tamaño del modelo para indexar en memoria.
- Rellenado de máscaras para asistencia de escritura: completar palabras o tokens en herramientas de edición de texto en bajo alemán mediante el pipeline fill-mask.
- Extracción de entidades nombradas: ajustar una cabeza de token classification sobre los embeddings para detectar personas, lugares y organizaciones en textos en nds.
- Análisis de similitud y deduplicación de textos: calcular similitud coseno entre embeddings para agrupar documentos duplicados o casi duplicados en un corpus en bajo alemán.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB y 48 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para servicios de inferencia de embeddings en producción.
- Filtrado de datos para entrenamiento: usar el modelo para puntuar o filtrar textos en bajo alemán dentro de pipelines de curación de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (48,5 millones de parámetros, unos 194 MB de pesos) y aproximadamente 0,1 GB en fp16/bf16; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors y ModernBERT, potencialmente vLLM, TGI o llama.cpp si existe soporte para la arquitectura, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-nds-16384 | 48.481.152 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | no disponible | no disponible en la información | Hugging Face |
| Otras variantes trimmed de mmBERT-small | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base jhu-clsp/mmBERT-small: el modelo podado reduce parámetros un 65,49% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El rendimiento fuera del bajo alemán puede degradarse significativamente porque se eliminaron tokens de otros idiomas del vocabulario.
- Riesgo de alucinación no aplicable directamente (es un encoder, no un generador), pero sí puede producir predicciones erróneas en fill-mask si el contexto contiene tokens fuera del vocabulario reducido.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- La licencia MIT permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- No se dispone de información sobre longitud de contexto máxima, por lo que debe validarse empíricamente antes de usarlo en producción con textos largos.
- El modelo tiene muy pocas descargas (7) y ningún like, lo que sugiere poca validación comunitaria; conviene evaluar su calidad en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-nds-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
