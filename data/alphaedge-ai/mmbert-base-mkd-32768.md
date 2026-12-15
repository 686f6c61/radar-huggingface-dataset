# alphaedge-ai/mmBERT-base-mkd-32768

## Resumen

mmBERT-base-mkd-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para el idioma macedonio. El recorte se realiza mediante reducción del vocabulario: se pasa de 256.000 tokens a 32.768 tokens, lo que elimina los tokens poco frecuentes en macedonio y reduce el tamaño del modelo un 55,86% (de 306.939.648 a 135.497.472 parámetros). El resultado es un modelo de extracción de características y fill-mask con una huella de memoria notablemente menor, adecuado para despliegues en entornos con recursos limitados.

La relevancia de este modelo radica en que demuestra una técnica práctica de compresión de vocabulario para adaptar encoders multilingües masivos a un idioma concreto sin reentrenar desde cero. Al mantener la arquitectura ModernBERT del modelo base y solo recortar el vocabulario, se obtiene un modelo ligero (repo de 0,5 GB) que conserva el comportamiento del original para macedonio, a costa de perder capacidad en otros idiomas. Está publicado bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, según modelo base jhu-clsp/mmBERT-base) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag "quantized" se refiere a la relación con el modelo base por recorte de vocabulario) |
| Idiomas soportados | macedonio (mk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). La innovación principal de esta versión no está en el entrenamiento desde cero, sino en el proceso de trimming: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en macedonio y eliminar del vocabulario los que no se usan habitualmente en ese idioma.

El vocabulario se reduce de 256.000 a 32.768 tokens (una reducción del 87,20%), lo que a su vez reduce el número de parámetros del modelo en un 55,86%. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas específicas de esta versión recortada más allá del propio método de trimming documentado en el blog de Hugging Face.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto en macedonio para tareas downstream como clasificación, clustering o búsqueda semántica.
- Fill-mask: predicción de tokens enmascarados, útil para tareas de comprensión del lenguaje.
- Procesamiento de texto en macedonio con un vocabulario optimizado para ese idioma.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (thinking).
- No se ha documentado soporte de visión, audio ni otras modalidades.
- Capacidad multilingüe limitada: el recorte de vocabulario degrada el rendimiento en idiomas distintos del macedonio.

## Casos de uso

- Clasificación de textos en macedonio: el modelo puede usarse como encoder para extraer embeddings y entrenar un clasificador ligero (por ejemplo, análisis de sentimiento o detección de spam) en entornos con poca memoria gracias a sus 135 millones de parámetros.
- Búsqueda semántica y recuperación de documentos: sus representaciones vectoriales permiten indexar y recuperar documentos en macedonio en sistemas de RAG o motores de búsqueda interna.
- Rellenado de huecos (fill-mask) para corrección o autocompletado: útil en herramientas de edición de texto en macedonio donde se sugiere el token más probable en una posición enmascarada.
- Clustering de noticias o contenidos en macedonio: agrupar artículos o publicaciones por similitud semántica usando los embeddings del modelo.
- Filtrado y moderación de contenido: clasificar comentarios o publicaciones en macedonio con un modelo pequeño que cabe en GPU de consumo.
- Extracción de características para pipelines de NLP downstream: servir como backbone congelado o fine-tuneado para tareas como NER o análisis de intención en macedonio, con un coste de memoria reducido respecto al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 135 millones de parámetros en safetensors (repo de 0,5 GB), la inferencia en precisión completa ronda los 0,5-1 GB de VRAM, y en cuantización de 8 bits o 4 bits puede bajar de 0,5 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para cargas ligeras.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer actual.
- Opciones de despliegue: transformers (según la model card), y por su formato safetensors es compatible con frameworks estándar de inferencia; no se documentan opciones específicas como vLLM, llama.cpp u Ollama para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mkd-32768 | 135.497.472 | no disponible | macedonio | MIT | Versión recortada del mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible en la información | Modelo base original, vocabulario de 256.000 tokens |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la información proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en macedonio, por lo que el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo base.
- Riesgo de alucinación: al ser un encoder de fill-mask y feature-extraction, no genera texto libre, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos o poco representados.
- No se han publicado benchmarks que validen el rendimiento del modelo recortado frente al original en macedonio.
- La longitud de contexto no está documentada en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se especifica en la información proporcionada.
- El modelo tiene muy pocas descargas (27) y ningún like, lo que sugiere poca validación comunitaria; conviene evaluarlo en el caso de uso concreto antes de llevarlo a producción.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse que las tenga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mkd-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT (arXiv): https://arxiv.org/abs/2509.06888
