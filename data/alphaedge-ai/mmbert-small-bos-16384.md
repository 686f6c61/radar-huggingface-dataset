# alphaedge-ai/mmBERT-small-bos-16384

## Resumen

mmBERT-small-bos-16384 es una versión recortada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma bosnio (código `bs`). Mediante la técnica de trimming de vocabulario, el modelo reduce su vocabulario original de 256.000 tokens a 16.384, lo que se traduce en una reducción del 93,60% en el tamaño del vocabulario y del 65,49% en el número total de parámetros (de 140.493.696 a 48.481.152). El resultado es un encoder de aproximadamente 48,5 millones de parámetros con una huella de memoria mucho menor y un repositorio de 0,2 GB.

El modelo está pensado para tareas de extracción de características (feature-extraction) y fill-mask en bosnio, manteniendo un rendimiento similar al modelo original dentro de ese idioma. Su relevancia radica en que permite desplegar un encoder multilingüe moderno en entornos con recursos limitados (CPU, dispositivos edge o GPUs de gama baja) sin renunciar a la arquitectura ModernBERT subyacente. La licencia MIT facilita su uso comercial y su integración en pipelines de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en precisión estándar) |
| Idiomas soportados | bosnio (bs) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), capas de atención con ventanas locales y globales alternadas, y optimizaciones para entrenamiento e inferencia eficientes.

El proceso de trimming consistió en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, eliminando los tokens poco frecuentes en bosnio. Para determinar qué tokens conservar se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. Tras el recorte del vocabulario, se eliminaron las filas correspondientes de la matriz de embeddings, reduciendo los parámetros de 140,5 millones a 48,5 millones. No se dispone de información sobre un reentrenamiento adicional ni sobre el uso de RLHF o DPO en esta versión recortada.

## Capacidades

- Generación de representaciones contextuales (embeddings) para textos en bosnio mediante feature-extraction.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream: clasificación, NER, similitud semántica, recuperación de información.
- Soporte multilingüe limitado: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del bosnio puede degradarse significativamente.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento (es un encoder, no un modelo generativo).
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Clasificación de textos en bosnio: el modelo puede usarse como encoder base para fine-tuning en tareas de clasificación (sentimiento, tópicos, spam) con un coste computacional muy reducido gracias a sus 48,5 millones de parámetros.
- Búsqueda semántica y recuperación de información: genera embeddings de documentos y consultas en bosnio para motores de búsqueda vectorial, con una huella de memoria de 0,2 GB que permite desplegarlo en servidores modestos.
- Extracción de entidades nombradas (NER): fine-tuning sobre corpus bosnios para identificar personas, organizaciones y lugares en textos administrativos o periodísticos.
- Sistemas de moderación de contenido: clasificación rápida de comentarios y publicaciones en bosnio en entornos de producción con requisitos de latencia bajos.
- Procesamiento en dispositivos edge o CPU: al ser un modelo pequeño (48,5 M de parámetros), puede ejecutarse en CPUs sin GPU para tareas de análisis de texto en tiempo real.
- Pipeline de preprocesamiento para modelos generativos: usar los embeddings del encoder como representación intermedia para alimentar clasificadores o sistemas de enrutamiento en aplicaciones de NLP en bosnio.
- Análisis de documentos legales o administrativos en bosnio: extracción de características para tareas de clustering y deduplicación de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en precisión FP32 (48,5 M de parámetros × 4 bytes); inferior a 0,1 GB en FP16.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer y en dispositivos edge con poca memoria.
- Opciones de despliegue: transformers (nativo), ONNX Runtime, TorchScript; compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se menciona soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja en CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bos-16384 | 48,5 M | no disponible | bosnio | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (original) | 140,5 M | no disponible | multilingüe | no disponible en la información | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 tokens | 104 idiomas | Apache 2.0 | Hugging Face |

La versión recortada ofrece una reducción del 65,49% en parámetros respecto al mmBERT-small original, a cambio de perder cobertura multilingüe y centrarse exclusivamente en bosnio. Frente a mBERT, es aproximadamente 3,7 veces más pequeño y está especializado en un solo idioma, lo que se traduce en menor huella de memoria pero menor generalidad.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en idiomas distintos del bosnio puede degradarse de forma significativa.
- Es un encoder, no un modelo generativo: no puede usarse para generación de texto libre, razonamiento ni conversación.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir predicciones erróneas en fill-mask y embeddings de baja calidad para dominios muy especializados.
- No se han publicado benchmarks que validen el rendimiento de la versión recortada frente al original; la afirmación de "rendimiento similar" proviene de la model card del autor y no está respaldada por métricas públicas.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-small, no disponible en la información proporcionada.
- El modelo tiene muy pocas descargas (24) y ningún like, lo que sugiere poca validación comunitaria.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse un valor concreto sin consultar la configuración del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bos-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
