# alphaedge-ai/mmBERT-base-oci-32768

## Resumen

mmBERT-base-oci-32768 es una versión recortada (trimmed) de mmBERT-base, un encoder multilingüe moderno desarrollado por el grupo JHU CLSP. Este modelo concreto, publicado por alphaedge-ai, reduce el vocabulario original de 256.000 tokens a 32.768 tokens para optimizarlo en occitano, lo que se traduce en una reducción del 87,20% en el tamaño del vocabulario y del 55,86% en el número total de parámetros (de 306.939.648 a 135.497.472).

El modelo está pensado para tareas de extracción de características y fill-mask en occitano, con una huella de memoria mucho menor que el modelo original. Es relevante porque demuestra cómo la técnica de trimming permite adaptar encoders multilingües grandes a idiomas de bajos recursos sin necesidad de reentrenar desde cero, manteniendo un rendimiento esperado similar al original en el idioma objetivo.

La arquitectura subyacente es ModernBERT (encoder transformer), con una ventana de contexto de 32.768 tokens según indica el nombre del modelo. La licencia es MIT y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el nombre del modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | occitano (oc) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingüe basado en ModernBERT presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). La innovación principal de mmBERT es el aprendizaje lingüístico con annealing, que permite entrenar un encoder multilingüe de forma eficiente en un gran número de idiomas.

Sobre esa base, alphaedge-ai aplica la técnica de trimming (recorte de vocabulario) descrita en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en seleccionar los tokens más relevantes para el occitano a partir de un corpus de minería de 70.426 textos del dataset lbourdois/fineweb-2-trimming, y eliminar del vocabulario y de la matriz de embeddings todos los tokens no utilizados. Esto reduce el vocabulario de 256.000 a 32.768 tokens y elimina 171.442.176 parámetros. No se dispone de información sobre reentrenamiento adicional, RLHF o DPO; el modelo se presenta como una versión cuantizada/recortada del original.

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales para texto en occitano.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Procesamiento de secuencias largas gracias a la ventana de contexto de 32.768 tokens heredada de ModernBERT.
- Capacidades multilingües limitadas: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del occitano puede degradarse.
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento (es un encoder, no un modelo generativo).

## Casos de uso

- Clasificación de textos en occitano: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística, MLP) en tareas como detección de spam, categorización de noticias o análisis de sentimiento en corpus occitanos.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en occitano para construir índices vectoriales, aprovechando la ventana de 32.768 tokens para documentos largos.
- Relleno de huecos (fill-mask) en herramientas de asistencia a la escritura en occitano: sugerir palabras enmascaradas en textos para correctores o editores.
- Etiquetado de secuencias (NER, POS tagging): afinar el modelo con una cabeza de clasificación token a token para tareas de anotación lingüística en occitano.
- Análisis de corpus lingüísticos: extraer representaciones para estudios de similitud semántica, clustering de documentos o análisis diacrónico en textos occitanos.
- Despliegue en entornos con recursos limitados: al tener 135 millones de parámetros y un repo de 0,5 GB, puede ejecutarse en CPU o en GPUs consumer para tareas de inferencia por lotes en proyectos de preservación lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 M × 4 bytes); en fp16/bf16, unos 0,27 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: transformers (librería nativa), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documenta soporte oficial para estas últimas.
- Latencia y throughput estimados: no disponibles. Al ser un encoder de 135 M de parámetros, se espera una inferencia rápida en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmBERT-base-oci-32768 | 135,5 M | 32.768 | occitano | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306,9 M | 32.768 | multilingüe | no disponible en la info | Hugging Face |
| Modelos BERT-base multilingües (p. ej. bert-base-multilingual-cased) | ~178 M | 512 | multilingüe | Apache 2.0 | Hugging Face |

El modelo recortado ofrece un 55,86% menos de parámetros que mmBERT-base original, a costa de perder cobertura multilingüe. Frente a BERT-base multilingüe, tiene una ventana de contexto mucho mayor (32.768 frente a 512) pero está especializado en occitano.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en occitano, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- Es un encoder, no un modelo generativo: no puede usarse para generación de texto libre, razonamiento o conversación.
- No se han publicado benchmarks que validen el rendimiento real tras el trimming; la afirmación de "rendimiento similar al original" es una expectativa del autor, no un dato medido.
- Riesgo de sesgos heredados del corpus de entrenamiento original (fineweb-2 y datos de mmBERT).
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene muy pocas descargas (23) y ningún like, lo que sugiere poca validación comunitaria.
- La longitud de contexto de 32.768 tokens se infiere del nombre del modelo; no se confirma explícitamente en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-oci-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
