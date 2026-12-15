# alphaedge-ai/mmBERT-base-mya-32768

## Resumen

mmBERT-base-mya-32768 es una versión recortada (trimmed) del modelo encoder multilingüe jhu-clsp/mmBERT-base, adaptada específicamente al idioma birmano (código `my`) mediante reducción del vocabulario de 256.000 a 32.768 tokens. El modelo resultante conserva la arquitectura ModernBERT del original pero reduce el número de parámetros en un 55,86% (de 306,9 millones a 135,5 millones), lo que se traduce en un footprint de memoria sensiblemente menor y una mayor eficiencia en inferencia para tareas de representación de texto en birmano.

El modelo está pensado para tareas de extracción de características y fill-mask en birmano, y su reducción de vocabulario se realizó mediante la técnica de trimming aplicada sobre un corpus de 200.000 textos del dataset lbourdois/fineweb-2-trimming. La licencia es MIT, lo que facilita su uso comercial y su integración en pipelines de NLP. Su relevancia actual radica en que permite desplegar un encoder multilingüe de calidad en entornos con recursos limitados para un idioma de bajos recursos como el birmano, sin necesidad de cargar el modelo completo de 256.000 tokens.

Es importante señalar que el modelo está optimizado exclusivamente para birmano: los tokens poco frecuentes en ese idioma fueron eliminados del vocabulario, por lo que su rendimiento en otros idiomas puede degradarse notablemente respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base está cuantizado según metadatos del Hub) |
| Idiomas soportados | birmano (`my`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), atención lineal para contextos largos y capas normalizadas modernas. El modelo original tiene 306.939.648 parámetros y un vocabulario de 256.000 tokens.

La adaptación al birmano se realizó mediante trimming: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en birmano, y se recortó el vocabulario a 32.768 tokens (una reducción del 87,20%). Esto elimina los embeddings y cabezas de salida asociados a tokens no utilizados, reduciendo el total de parámetros en un 55,86%. No se dispone de información sobre el proceso de ajuste posterior ni sobre si hubo reentrenamiento adicional tras el recorte. El modelo base figura en los metadatos del Hub con relación `quantized` respecto a jhu-clsp/mmBERT-base.

## Capacidades

- Extracción de características (feature extraction) para representaciones de texto en birmano.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream como clasificación, NER o similitud semántica (mediante fine-tuning).
- Soporte multilingüe limitado: optimizado para birmano; el rendimiento en otros idiomas puede degradarse.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto autoregresiva (es un encoder, no un modelo generativo).
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de texto en birmano: el modelo puede usarse como encoder base para fine-tuning en tareas de clasificación (sentimiento, tópicos, spam) con un coste de memoria muy inferior al modelo original de 256.000 tokens.
- Reconocimiento de entidades nombradas (NER) en birmano: al ser un encoder ModernBERT, se puede añadir una cabeza de token classification y entrenar sobre corpus anotados en birmano, aprovechando el vocabulario reducido para acelerar la inferencia.
- Búsqueda semántica y recuperación de información en birmano: las representaciones generadas por el encoder pueden indexarse en bases vectoriales para motores de búsqueda o sistemas RAG en ese idioma.
- Sistemas de moderación de contenido en birmano: clasificación de textos de usuario en plataformas con recursos limitados, donde el menor footprint permite desplegar en CPU o GPUs modestas.
- Análisis de reseñas y encuestas en birmano: extracción de embeddings para agrupar opiniones o detectar temas recurrentes en corpus de atención al cliente.
- Pipeline de preprocesado para modelos generativos: usar el encoder para filtrar, deduplicar o puntuar textos en birmano antes de alimentar un LLM, gracias a su bajo coste de inferencia.
- Investigación en NLP de bajos recursos: punto de partida para experimentos de transferencia y evaluación de técnicas de trimming en idiomas con poca representación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en fp16/bf16 rondaría los 0,27 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad, por lo que no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (librería nativa según la model card), y por compatibilidad con el formato safetensors y la arquitectura ModernBERT, debería poder servirse con TGI o vLLM si la versión instalada soporta ModernBERT; no se confirma en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mya-32768 | 135,5 M | 32.768 | no disponible | MIT | Trimmed para birmano |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | no disponible | no disponible en la información | Modelo original multilingüe |
| Otros encoders para birmano (p. ej. XLM-R base trimmed) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa directa más relevante es con su modelo base jhu-clsp/mmBERT-base: el trimmed reduce parámetros un 55,86% y vocabulario un 87,20%, a cambio de perder cobertura multilingüe fuera del birmano. No se dispone de datos de benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para birmano; los tokens poco frecuentes en ese idioma fueron eliminados, por lo que el rendimiento en otros idiomas puede ser deficiente.
- Al ser un encoder de extracción de características y fill-mask, no genera texto libre ni soporta conversaciones; no debe usarse como sustituto de un LLM.
- Riesgo de alucinación en tareas de fill-mask: las predicciones de tokens enmascarados pueden ser incorrectas, especialmente en contextos ambiguos o poco representados.
- No se han publicado benchmarks que validen el rendimiento tras el trimming; la afirmación de la model card de que "debería rendir de forma similar al original" no está respaldada con métricas en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo base jhu-clsp/mmBERT-base no tiene licencia especificada en la información proporcionada; conviene verificar la licencia del modelo original antes de uso comercial.
- El modelo tiene muy pocas descargas (30) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del corpus de entrenamiento original de mmBERT.

## Enlaces

- [Hugging Face: alphaedge-ai/mmBERT-base-mya-32768](https://huggingface.co/alphaedge-ai/mmBERT-base-mya-32768)
- [Modelo base: jhu-clsp/mmBERT-base](https://huggingface.co/jhu-clsp/mmBERT-base)
- [Dataset de minado: lbourdois/fineweb-2-trimming](https://huggingface.co/datasets/lbourdois/fineweb-2-trimming)
- [Blog sobre trimming: Introduction to Trimming](https://huggingface.co/blog/lbourdois/introduction-to-trimming)
- [Paper mmBERT: arXiv:2509.06888](https://arxiv.org/abs/2509.06888)
