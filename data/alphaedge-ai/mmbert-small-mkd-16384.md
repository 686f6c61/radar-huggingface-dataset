# alphaedge-ai/mmBERT-small-mkd-16384

## Resumen

mmBERT-small-mkd-16384 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma macedonio (código `mk`). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y reduce el número de parámetros de 140.493.696 a 48.481.152 (una reducción del 65,49%), con un tamaño de repositorio de 0,2 GB.

El modelo está pensado para tareas de extracción de características y fill-mask en macedonio, manteniendo un rendimiento similar al modelo original en ese idioma pero con una huella de memoria mucho menor. Es relevante porque permite desplegar un encoder multilingüe moderno en entornos con recursos limitados cuando solo se necesita un idioma concreto, a costa de perder capacidad en el resto de idiomas.

La arquitectura subyacente es ModernBERT (encoder transformer), según se desprende del modelo base y de la referencia al paper de mmBERT. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | macedonio (mk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se dispone de detalles adicionales sobre el entrenamiento original en la información proporcionada.

La innovación principal de esta variante es el proceso de trimming: se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el macedonio y eliminar del vocabulario los tokens poco usados en ese idioma. El vocabulario resultante tiene 16.384 tokens frente a los 256.000 originales. No se especifica si hubo reentrenamiento posterior ni detalles sobre RLHF/DPO (poco habitual en encoders).

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en macedonio.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream como clasificación, NER o similitud semántica.
- Soporte exclusivo del idioma macedonio; el rendimiento en otros idiomas se degrada porque se eliminaron tokens de sus vocabularios.
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento (es un encoder, no un modelo generativo).

## Casos de uso

- Clasificación de textos en macedonio: usar el modelo como encoder para obtener embeddings y entrenar un clasificador ligero de noticias, reseñas o tickets de soporte, aprovechando su reducido tamaño (48,5M de parámetros).
- Búsqueda semántica en macedonio: generar embeddings de documentos y consultas para un motor de búsqueda vectorial, con menor huella de memoria que el modelo original.
- Named Entity Recognition (NER): afinar el modelo para extraer entidades en textos macedonios en pipelines de procesamiento documental.
- Relleno de máscaras para corrección o autocompletado: usar la cabeza fill-mask para sugerir tokens faltantes en plantillas o textos incompletos en macedonio.
- Análisis de sentimiento en redes sociales: desplegar el modelo en entornos con poca VRAM para clasificar opiniones en macedonio en tiempo real.
- Sistemas de moderación de contenido: codificar mensajes en macedonio para detectar contenido tóxico o spam con un modelo pequeño y de licencia MIT.
- Extracción de características para clustering de documentos: agrupar documentos macedonios por similitud semántica en pipelines de análisis exploratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa aproximadamente 0,2 GB en safetensors (48,5M de parámetros en fp32 ≈ 194 MB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problemas.
- Cabe en consumer GPU: sí, en cualquier RTX o incluso en iGPU.
- Opciones de despliegue: transformers (librería indicada), y presumiblemente ONNX o llama.cpp no aplican por ser encoder; no se especifican otras opciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mkd-16384 | 48,5M | 16.384 | no disponible | MIT | mk |
| jhu-clsp/mmBERT-small | 140,5M | 256.000 | no disponible | no disponible | multilingüe |
| Modelos BERT/RoBERTa base | ~110M-125M | ~30k-50k | 512 | variable | variable |

El modelo trimmed ofrece una reducción del 65,49% en parámetros respecto a su base, a cambio de perder cobertura multilingüe. Frente a encoders monolingües tradicionales, mantiene la arquitectura ModernBERT pero con un vocabulario muy reducido (16.384 tokens).

## Limitaciones y advertencias

- Solo está optimizado para macedonio; su rendimiento en otros idiomas puede degradarse significativamente al haberse eliminado tokens de sus vocabularios.
- Al ser un encoder, no genera texto libre ni soporta instrucciones conversacionales.
- No se dispone de información sobre sesgos, riesgo de alucinación (limitado en encoders) ni evaluación de calidad.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-small.
- No se especifica la longitud de contexto soportada; conviene consultar la documentación del modelo base.
- El modelo tiene muy pocas descargas (24) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mkd-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
