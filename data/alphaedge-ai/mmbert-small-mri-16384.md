# alphaedge-ai/mmBERT-small-mri-16384

## Resumen

mmBERT-small-mri-16384 es una versión podada (trimmed) del modelo de codificación multilingüe jhu-clsp/mmBERT-small, optimizada específicamente para el idioma maorí (código ISO `mi`). El modelo ha sido desarrollado por alphaedge-ai y se distribuye bajo licencia MIT. Su principal particularidad es la reducción del vocabulario original de 256.000 tokens a solo 16.384 tokens, lo que se traduce en una disminución del 93,60% en el tamaño del vocabulario y del 65,49% en el número total de parámetros (de 140.493.696 a 48.481.152).

El modelo está pensado para tareas de extracción de características y fill-mask en maorí, con una huella de memoria mucho menor que la del modelo original, lo que facilita su despliegue en entornos con recursos limitados. La poda se realizó mediante la metodología de trimming descrita en el blog de Hugging Face, utilizando 158.804 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el maorí.

Es relevante ahora porque demuestra una técnica práctica para adaptar modelos multilingües de gran vocabulario a idiomas con pocos recursos, reduciendo costes de inferencia y almacenamiento sin necesidad de reentrenar desde cero. No obstante, el modelo pierde capacidad para otros idiomas distintos del maorí, ya que los tokens no utilizados en ese idioma fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | maorí (mi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base jhu-clsp/mmBERT-small es un encoder transformer de la familia ModernBERT, diseñado para tareas de comprensión y representación de texto multilingüe. mmBERT introduce un esquema de aprendizaje de idiomas con annealing, según el paper arXiv:2509.06888. La versión podada conserva la arquitectura del encoder original pero reduce el vocabulario a 16.384 tokens, lo que afecta tanto a la matriz de embeddings como a la capa de salida.

El proceso de trimming se llevó a cabo con 158.804 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los tokens más relevantes para el maorí. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si hubo fases de RLHF o DPO. La innovación técnica principal es precisamente el método de trimming, que permite reducir drásticamente el tamaño del modelo manteniendo un rendimiento similar al original en el idioma objetivo, a costa de perder cobertura en otros idiomas.

## Capacidades

- Generación de representaciones de texto (feature-extraction) para tareas downstream como clasificación, NER o similitud semántica.
- Relleno de máscaras (fill-mask) en maorí.
- Procesamiento de texto en maorí exclusivamente; no se garantiza un rendimiento adecuado en otros idiomas.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte de agentes ni razonamiento multi-paso.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al maorí tras la poda del vocabulario.

## Casos de uso

- Clasificación de textos en maorí: el modelo puede utilizarse como extractor de características para entrenar clasificadores de documentos, noticias o reseñas en maorí, aprovechando su pequeño tamaño para despliegues en entornos con recursos limitados.
- Relleno de máscaras en aplicaciones educativas: útil para herramientas de aprendizaje del maorí que sugieren palabras faltantes en frases, gracias a su pipeline fill-mask.
- Búsqueda semántica en corpus maoríes: generar embeddings para indexar y recuperar documentos en maorí con un coste computacional reducido.
- Análisis de sentimiento en redes sociales en maorí: el modelo puede servir como base para fine-tuning en tareas de opinión y sentimiento en este idioma.
- Extracción de entidades nombradas en textos maoríes: adaptable para identificar personas, lugares y organizaciones en corpus en maorí.
- Sistemas de recomendación de contenido en maorí: usar los embeddings para calcular similitud entre textos y sugerir contenido relevante.
- Procesamiento de documentos históricos o culturales en maorí: su reducido tamaño facilita el despliegue en infraestructuras modestas para digitalización y análisis de archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 48,5 millones de parámetros, la inferencia en precisión completa (fp32) requiere aproximadamente 0,2 GB de VRAM; en fp16 o bf16, alrededor de 0,1 GB. Con cuantización de 8 bits o 4 bits, el consumo sería aún menor (por debajo de 0,1 GB), aunque no se especifican tipos de cuantización en la documentación.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también puede ejecutarse en CPU sin problemas.
- Cabe en cualquier GPU consumer, incluso en GPUs integradas o en CPU.
- Opciones de despliegue: compatible con la librería transformers; también podría desplegarse con ONNX Runtime, llama.cpp (si se convierte a GGUF) o TGI, aunque no se mencionan explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mri-16384 | 48,5 M | no disponible | maorí | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (original) | 140,5 M | no disponible | multilingüe | no disponible | Hugging Face |
| Otros modelos podados para maorí | no disponible | no disponible | maorí | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables específicos para maorí en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para maorí; su rendimiento en otros idiomas puede degradarse significativamente debido a la eliminación de tokens no utilizados en maorí.
- Riesgo de alucinación inherente a los modelos de lenguaje, aunque al ser un encoder para fill-mask y feature-extraction el riesgo es menor que en modelos generativos.
- No se dispone de información sobre sesgos conocidos; se recomienda evaluar en el contexto de uso concreto.
- La licencia MIT permite uso comercial sin restricciones, pero se debe conservar el aviso de copyright.
- La longitud de contexto no está especificada, lo que puede ser una limitación para documentos largos.
- El modelo no incluye mecanismos de seguridad ni filtros de contenido; es responsabilidad del usuario implementarlos en producción.
- Al ser una versión podada, puede tener un rendimiento ligeramente inferior al original incluso en maorí, aunque la model card indica que debería ser similar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/alphaedge-ai/mmBERT-small-mri-16384)
- [Modelo base jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- [Dataset lbourdois/fineweb-2-trimming](https://huggingface.co/datasets/lbourdois/fineweb-2-trimming)
- [Blog sobre trimming](https://huggingface.co/blog/lbourdois/introduction-to-trimming)
- [Paper mmBERT (arXiv:2509.06888)](https://arxiv.org/abs/2509.06888)
