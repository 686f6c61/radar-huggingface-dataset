# alphaedge-ai/mmBERT-small-bar-16384

## Resumen

`alphaedge-ai/mmBERT-small-bar-16384` es una versión recortada (*trimmed*) del encoder multilingüe `jhu-clsp/mmBERT-small`, especializada en bávaro (`bar`) mediante reducción del vocabulario. El modelo conserva la arquitectura ModernBERT del original pero reduce el vocabulario de 256.000 a 16.384 tokens, lo que disminuye el número de parámetros de 140,5 M a 48,5 M (un 65,49 % menos) y el tamaño del repositorio hasta unos 0,2 GB.

La operación de *trimming* elimina los tokens poco frecuentes en bávaro del vocabulario original, de modo que el modelo mantiene un comportamiento cercano al original para esa lengua con una huella de memoria mucho menor. El modelo se publica bajo licencia MIT y está pensado para tareas de *feature extraction* y *fill-mask* en bávaro, no como generador de texto.

Es relevante porque muestra una técnica práctica de compresión de encoders multilingües para lenguas de recursos limitados: en lugar de reentrenar desde cero, se recorta el vocabulario usando un corpus de minería de 88.675 textos del dataset `lbourdois/fineweb-2-trimming`, obteniendo un modelo viable para despliegue en entornos con recursos ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers) |
| Idiomas soportados | bávaro (`bar`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de `jhu-clsp/mmBERT-small`, un encoder transformer multilingüe presentado en el paper arXiv:2509.06888 (*mmBERT: A Modern Multilingual Encoder with Annealed Language Learning*). No se ha reentrenado desde cero: la adaptación consiste en un *trimming* del vocabulario, reduciendo de 256.000 a 16.384 tokens (un 93,60 % menos) los tokens disponibles.

El vocabulario recortado se seleccionó mediante minería sobre 88.675 textos del dataset `lbourdois/fineweb-2-trimming`, orientada a conservar los tokens relevantes para bávaro. El resultado es un modelo de 48,5 M de parámetros frente a los 140,5 M del original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni sobre si hubo fases de RLHF o DPO (en un encoder de este tipo no es lo habitual).

## Capacidades

- Extracción de características (*feature extraction*): representaciones contextuales por token para tareas posteriores de clasificación, NER o similitud semántica.
- Relleno de máscaras (*fill-mask*): predicción del token enmascarado en una secuencia.
- Procesamiento de texto en bávaro.
- No incluye generación de texto libre, *tool calling*, razonamiento multi-paso ni capacidades de visión o audio.
- No dispone de modo *thinking* ni etiquetas think.

## Casos de uso

- Clasificación de textos en bávaro: usar las representaciones del encoder como entrada para un clasificador ligero (por ejemplo, análisis de sentimiento o detección de temas) en corpus de lengua bávara.
- Reconocimiento de entidades nombradas (NER): afinar el modelo sobre un conjunto etiquetado en bávaro para extraer nombres de lugares, personas u organizaciones.
- Búsqueda semántica en documentos bávaros: generar embeddings de frases y construir un índice vectorial para recuperación de información.
- Relleno de máscaras en herramientas de asistencia de escritura: completar palabras o tokens enmascarados en textos bávaros.
- Filtrado y deduplicación de corpus: calcular similitudes entre documentos bávaros para depurar datasets de entrenamiento.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,2 GB en safetensors y 48,5 M de parámetros, es viable en CPU o GPU de gama baja para tareas de inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en precisión completa (fp32) para los pesos; menos aún en fp16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para inferencia por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (uso indicado en la model card), y en general cualquier runtime compatible con safetensors (por ejemplo, ONNX Runtime tras conversión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bar-16384 | 48,5 M | no disponible | bávaro | MIT |
| jhu-clsp/mmBERT-small (original) | 140,5 M | no disponible | multilingüe | no disponible en la información |
| Otros encoders multilingües recortados | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con su modelo base `jhu-clsp/mmBERT-small`: el recorte reduce parámetros un 65,49 % y vocabulario un 93,60 %, a cambio de perder cobertura multilingüe fuera del bávaro.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en bávaro; el modelo puede degradarse notablemente en otros idiomas.
- No es un modelo generativo: no debe usarse para generación de texto libre ni para tareas de razonamiento.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir predicciones erróneas en *fill-mask* fuera de dominio.
- Licencia MIT: permite uso comercial con atribución, según los términos estándar de la licencia.
- No se han publicado benchmarks que verifiquen el rendimiento tras el recorte; la afirmación de la model card de que "debería rendir de forma similar" al original no está cuantificada.
- El modelo tiene muy pocas descargas y likes en el Hub, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bar-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
