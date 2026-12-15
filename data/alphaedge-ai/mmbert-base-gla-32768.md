# alphaedge-ai/mmBERT-base-gla-32768

## Resumen

mmBERT-base-gla-32768 es una versión recortada (trimmed) del modelo jhu-clsp/mmBERT-base, un encoder multilingüe de tipo ModernBERT desarrollado por el grupo JHU-CLSP. Esta variante, publicada por alphaedge-ai, reduce el vocabulario original de 256.000 a 32.768 tokens para optimizarlo específicamente en gaélico escocés (gd), lo que disminuye el tamaño del modelo en un 55,86% (de 306.939.648 a 135.497.472 parámetros) y reduce drásticamente la huella de memoria.

El modelo resuelve el problema del coste computacional y de almacenamiento que supone mantener un vocabulario de 256.000 tokens cuando solo se necesita una fracción para un idioma concreto. Con 32.768 tokens de vocabulario, el modelo mantiene un comportamiento esperado similar al original en gaélico escocés, pero pierde capacidad en otros idiomas cuyos tokens fueron eliminados durante el recorte.

Es relevante porque demuestra una técnica práctica de especialización de encoders multilingües para idiomas de bajos recursos, permitiendo desplegar modelos de representación de texto más ligeros en entornos con restricciones de memoria sin reentrenar desde cero. La tarea principal es feature-extraction y fill-mask, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gaélico escocés (gd) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base jhu-clsp/mmBERT-base es un encoder multilingüe de arquitectura ModernBERT, presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT introduce mejoras sobre el transformer encoder clásico, como atención con rotaciones posicionales y eficiencia computacional mejorada para secuencias largas.

Esta variante concreta no se ha entrenado desde cero: se ha obtenido mediante la técnica de trimming aplicada al modelo base. El proceso de recorte utilizó 195.647 textos del dataset lbourdois/fineweb-2-trimming para determinar qué tokens del vocabulario original son relevantes para el gaélico escocés, eliminando el resto. El resultado es un vocabulario de 32.768 tokens (una reducción del 87,20% respecto a los 256.000 originales) y una reducción del 55,86% en el número total de parámetros. No se dispone de información sobre el proceso de entrenamiento posterior al recorte ni sobre si hubo ajuste fino adicional.

## Capacidades

- Generación de representaciones de texto (feature-extraction) para tareas downstream como clasificación, NER o similitud semántica.
- Relleno de máscaras (fill-mask) en gaélico escocés.
- Procesamiento de texto en gaélico escocés con un vocabulario especializado.
- Compatible con la librería transformers y con endpoints de Hugging Face.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- Capacidad multilingüe muy limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que su rendimiento fuera del gaélico escocés será degradado.

## Casos de uso

- Clasificación de textos en gaélico escocés: el modelo puede generar embeddings para alimentar clasificadores de sentimiento, tópicos o categorías en corpus en gaélico, aprovechando su vocabulario especializado y su menor huella de memoria.
- Búsqueda semántica en corpus gaélicos: los embeddings generados permiten construir índices vectoriales para recuperación de documentos en gaélico escocés con un coste de almacenamiento reducido.
- Relleno de máscaras para asistencia de escritura: la tarea fill-mask permite sugerir tokens faltantes en textos en gaélico, útil en herramientas de corrección o completado.
- Extracción de entidades nombradas (NER) en gaélico: el modelo sirve como backbone para fine-tuning en tareas de etiquetado de secuencias sobre textos en este idioma.
- Investigación en procesamiento de lenguas de bajos recursos: el modelo es un caso de estudio reproducible de trimming de vocabulario para idiomas minoritarios, útil para experimentos académicos.
- Despliegue en entornos con memoria limitada: al tener 135 millones de parámetros y un vocabulario reducido, puede ejecutarse en GPUs consumer o incluso en CPU para tareas de inferencia por lotes en gaélico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 540 MB para los pesos (135,5 M de parámetros), más overhead de activaciones y tokenizer.
- VRAM estimada en fp16/bf16: aproximadamente 270 MB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; cabe en GPUs consumer como RTX 3060, RTX 4090, e incluso en CPU para inferencia por lotes.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: transformers (AutoModel, AutoTokenizer), vLLM no aplica para encoders, llama.cpp no soporta ModernBERT de forma estándar, Ollama no disponible; se recomienda transformers o TGI con soporte de encoders.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-gla-32768 | 135,5 M | 32.768 | no disponible | MIT | gd |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | no disponible | MIT | multilingüe |
| xlm-roberta-base | 278 M | 250.002 | 512 | MIT | multilingüe |
| bert-base-multilingual-cased | 179 M | 119.547 | 512 | Apache 2.0 | multilingüe |

El modelo recortado es sustancialmente más pequeño que el mmBERT-base original y que xlm-roberta-base, pero su cobertura lingüística queda restringida al gaélico escocés. Frente a bert-base-multilingual-cased, tiene menos parámetros y un vocabulario mucho más reducido, lo que lo hace más eficiente en memoria pero inutilizable fuera del gaélico.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del gaélico escocés será degradado o directamente deficiente.
- No se han publicado benchmarks que validen el rendimiento del modelo recortado frente al original en gaélico escocés.
- Riesgo de alucinación en tareas generativas: aunque el modelo es un encoder orientado a feature-extraction y fill-mask, el relleno de máscaras puede producir predicciones incorrectas en contextos ambiguos.
- Sesgos potenciales heredados del modelo base y del corpus fineweb-2 utilizado para el trimming.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base jhu-clsp/mmBERT-base también es MIT, por lo que no hay conflicto.
- El modelo tiene solo 30 descargas y 0 likes en el Hub, lo que indica una validación comunitaria mínima; conviene evaluar su calidad antes de usarlo en producción.
- No se dispone de información sobre la longitud de contexto soportada ni sobre el proceso exacto de trimming aplicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-gla-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
