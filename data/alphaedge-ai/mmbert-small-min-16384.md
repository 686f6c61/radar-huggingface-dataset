# alphaedge-ai/mmBERT-small-min-16384

## Resumen

mmBERT-small-min-16384 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma minangkabau (código ISO `min`). El recorte consiste en reducir el vocabulario original de 256.000 tokens a 16.384, lo que elimina los tokens poco frecuentes en minangkabau y reduce el tamaño del modelo un 65,49%, pasando de 140.493.696 a 48.481.152 parámetros.

El modelo conserva la arquitectura ModernBERT del original y se distribuye con licencia MIT en formato safetensors, con pipeline de `fill-mask` y `feature-extraction`. Su relevancia radica en que permite desplegar un codificador multilingüe moderno en entornos con recursos muy limitados para tareas en minangkabau, a costa de perder cobertura léxica en otros idiomas.

Al estar basado en mmBERT-small, hereda las innovaciones del codificador ModernBERT (atención con rotary embeddings, alternancia de atención local y global, y entrenamiento con annealed language learning), aunque el recorte de vocabulario limita su uso fuera del idioma objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 48.481.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | min (minangkabau) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, la arquitectura de codificadores modernos que sustituye a BERT/RoBERTa con mejoras como rotary positional embeddings (RoPE), atención alternada local/global y mayor eficiencia computacional. El modelo base, jhu-clsp/mmBERT-small, fue entrenado por el Johns Hopkins CLSP con la técnica de "annealed language learning" descrita en el paper arXiv:2509.06888, que ajusta progresivamente el muestreo de idiomas durante el preentrenamiento para mejorar el rendimiento multilingüe.

El proceso de trimming aplicado por alphaedge-ai consistió en minar 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes en minangkabau, y recortar el vocabulario de 256.000 a 16.384 tokens (reducción del 93,60%). No se especifica en la información disponible si hubo un reentrenamiento posterior de los embeddings recortados ni detalles sobre el dataset de preentrenamiento original (número de tokens, composición, uso de RLHF/DPO — no aplicable a un encoder).

## Capacidades

- Generación de representaciones contextuales (feature extraction) para texto en minangkabau.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream de clasificación, NER, similitud semántica y recuperación.
- Soporte de tokenización específica para minangkabau con vocabulario reducido de 16.384 tokens.
- Compatible con la librería `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades generativas, tool calling, agentes, visión ni audio (es un encoder, no un modelo causal).

## Casos de uso

- Clasificación de texto en minangkabau: usar los embeddings del modelo como entrada a una cabeza de clasificación para tareas como detección de spam, análisis de sentimiento o categorización de documentos en este idioma, aprovechando que el vocabulario está optimizado para él.
- Reconocimiento de entidades nombradas (NER) en minangkabau: el modelo puede ajustarse (fine-tuning) con un conjunto etiquetado para extraer nombres de personas, lugares y organizaciones en textos en minangkabau.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en minangkabau para construir índices vectoriales y sistemas de búsqueda semántica con un modelo de solo 48M de parámetros.
- Sistemas de preguntas y respuestas extractivas: usar el modelo como codificador en pipelines de QA extractiva sobre corpus en minangkabau, con bajo coste de memoria.
- Despliegue en dispositivos con recursos limitados: al ocupar aproximadamente 0,2 GB en el repositorio, es adecuado para entornos edge, contenedores pequeños o servicios con presupuesto de RAM muy ajustado.
- Preprocesamiento y filtrado de corpus: emplear el modelo para puntuar o filtrar textos en minangkabau en pipelines de curación de datos, por ejemplo detectando documentos relevantes antes de un entrenamiento mayor.
- Investigación lingüística computacional: obtener representaciones para estudios de similitud léxica o análisis de corpus en minangkabau con un modelo moderno y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" con 16.384 tokens, pero no aporta métricas cuantitativas (MMLU, GLUE, XNLI, etc.) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,19 GB solo para pesos (48,48M × 4 bytes), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 1 GB o más.
- VRAM estimada en fp16/bf16: aproximadamente 0,10 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso GPUs integradas o CPU; también A100/H100 si se integra en un servicio mayor, aunque el modelo es sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: `transformers` (AutoModel/AutoTokenizer), Hugging Face Inference Endpoints (marcado como `endpoints_compatible`), y potencialmente ONNX o cuantización posterior con herramientas estándar (no especificadas en la información).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (48M parámetros) se espera latencia de milisegundos por lote en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-min-16384 | 48,48M | 16.384 | no disponible | MIT | Recortado para minangkabau |
| jhu-clsp/mmBERT-small | 140,49M | 256.000 | no disponible | no disponible en la información | Modelo base multilingüe original |
| mBERT (bert-base-multilingual-cased) | ~178M | ~119.000 | 512 | Apache 2.0 | Codificador multilingüe clásico |
| XLM-RoBERTa base | ~278M | 250.000 | 512 | MIT | Codificador multilingüe de referencia |

El modelo recortado es entre 2,9 y 5,7 veces más pequeño que las alternativas multilingües, a cambio de perder cobertura léxica fuera del minangkabau. No hay datos de benchmarks que permitan comparar rendimiento numérico.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en minangkabau, por lo que el rendimiento en otros idiomas (incluido el español) se degrada significativamente; no debe usarse como modelo multilingüe general.
- Riesgo de alucinación no aplicable en sentido generativo (es un encoder), pero sí puede producir predicciones de fill-mask poco fiables si el token enmascarado no está en el vocabulario recortado.
- No se han publicado benchmarks que validen el rendimiento tras el recorte; la afirmación de "comportamiento similar al original" no está cuantificada.
- La longitud de contexto no está documentada en la información proporcionada; conviene verificarla en la configuración del modelo antes de usarlo en producción.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda conservar la atribución al modelo base y citar el paper de mmBERT.
- El modelo tiene muy pocas descargas (7) y 0 likes en el Hub, lo que sugiere poca validación comunitaria; conviene evaluarlo en el caso de uso concreto antes de adoptarlo.
- Al ser un modelo de la comunidad derivado de otro, no hay garantía de mantenimiento ni soporte por parte del autor original de mmBERT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-min-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
