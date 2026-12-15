# alphaedge-ai/mmBERT-small-arb-32768

## Resumen

mmBERT-small-arb-32768 es una versión reducida mediante trimming del modelo de codificación jhu-clsp/mmBERT-small, especializada en árabe (código de idioma `arb`) y publicada por alphaedge-ai. El proceso de trimming recorta el vocabulario original de 256.000 tokens hasta 32.768, lo que reduce el número de parámetros de 140.493.696 a 54.772.608 (un 61,01% menos) y el tamaño del repositorio a unos 0,2 GB. El modelo mantiene la arquitectura ModernBERT del original y está pensado para tareas de extracción de características y fill-mask.

La relevancia de esta variante radica en su huella de memoria mucho menor: al conservar solo los tokens más frecuentes del árabe, se obtiene un encoder compacto que puede desplegarse en entornos con recursos limitados sin renunciar a la arquitectura ModernBERT. El modelo se apoya en el dataset lbourdois/fineweb-2-trimming (200.000 textos usados para el minado de vocabulario) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la arquitectura ModernBERT base soporta hasta 8.192 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `base_model:quantized` indica relación de cuantización/recorte respecto al base) |
| Idiomas soportados | arabe (`arb`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer moderno orientado a representaciones multilingües. La modificación principal es el trimming de vocabulario: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del árabe y se eliminaron del vocabulario los tokens poco usados en ese idioma, pasando de 256.000 a 32.768 entradas (una reducción del 87,20% en vocabulario).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo fases de ajuste como RLHF o DPO. El modelo se presenta como una versión recortada del base que debería comportarse de forma similar en árabe, aunque puede degradarse en otros idiomas al haberse eliminado tokens no frecuentes en la lengua seleccionada.

## Capacidades

- Extracción de características (embeddings) para textos en árabe.
- Relleno de máscaras (fill-mask) mediante la cabeza de lenguaje enmascarado.
- Codificación de texto para tareas downstream de clasificación, recuperación o similitud semántica.
- Procesamiento de texto en árabe (`arb`) como idioma principal.
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de textos en árabe: usar los embeddings del modelo como entrada para un clasificador ligero (por ejemplo, regresión logística o una cabeza de clasificación) en tareas de moderación o categorización de contenidos.
- Búsqueda semántica y recuperación: generar embeddings de documentos y consultas en árabe para un motor de búsqueda vectorial, aprovechando el reducido tamaño del modelo para indexar grandes volúmenes.
- Relleno de máscaras en pipelines de preprocesado: completar tokens enmascarados para tareas de limpieza, aumento de datos o evaluación de modelos lingüísticos en árabe.
- Sistemas de recomendación de contenido: calcular similitud entre textos árabes (noticias, reseñas, publicaciones) para sugerir elementos relacionados.
- Detección de duplicados y agrupamiento: agrupar documentos árabes por similitud semántica en pipelines de deduplicación de corpus.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,2 GB en safetensors y 54,7 millones de parámetros, el modelo puede ejecutarse en CPU o en GPUs de gama baja para servicios de inferencia de embeddings en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 54,7 millones de parámetros en fp32 el modelo ocupa aproximadamente 0,22 GB de pesos, y en fp16 unos 0,11 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y por su formato safetensors es compatible con frameworks de inferencia basados en transformers; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-arb-32768 | 54.772.608 | no disponible | arabe (`arb`) | MIT | Version trimmed del base, vocabulario de 32.768 tokens |
| jhu-clsp/mmBERT-small | 140.493.696 | no disponible | multilingue | no disponible en la informacion | Modelo base original, vocabulario de 256.000 tokens |
| Otras variantes trimmed de mmBERT-small | no disponible | no disponible | segun idioma | MIT (segun el patron de la familia) | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en árabe, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen que el rendimiento en árabe iguala al del modelo base.
- Riesgo de alucinación no aplica de forma directa a un encoder de fill-mask, pero las predicciones de tokens enmascarados pueden ser inexactas en dominios especializados.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene un uso muy limitado en el Hub (8 descargas, 0 likes) y fue creado en 2026, por lo que la validación comunitaria es escasa.
- No se documenta la longitud de contexto efectiva ni el comportamiento con secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-arb-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
