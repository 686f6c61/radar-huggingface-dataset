# alphaedge-ai/mmBERT-base-nds-32768

## Resumen

mmBERT-base-nds-32768 es una versión recortada (trimmed) del modelo jhu-clsp/mmBERT-base, un encoder multilingüe moderno desarrollado por el grupo JHU-CLSP. La variante está optimizada específicamente para el bajo alemán (Low German, código `nds`), mediante la reducción del vocabulario original de 256.000 tokens a 32.768 tokens. El resultado es un modelo un 55,86 % más pequeño en parámetros (135,5 millones frente a 306,9 millones) y con una huella de memoria notablemente inferior, manteniendo un comportamiento esperado similar al original para el idioma objetivo.

La relevancia de esta ficha radica en que ilustra una técnica práctica de compresión de vocabulario para modelos de representación (feature extraction y fill-mask) orientada a idiomas de bajos recursos. Al eliminar los tokens poco frecuentes en bajo alemán, se reduce el tamaño del repositorio a aproximadamente 0,5 GB, lo que facilita el despliegue en entornos con recursos limitados. La arquitectura subyacente es ModernBERT, un encoder transformer con soporte para contextos largos.

La información disponible sobre entrenamiento, benchmarks y detalles de arquitectura es limitada y procede únicamente de la model card y los metadatos del Hub; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bajo alemán (nds) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La arquitectura base es un transformer encoder con atención bidireccional, adecuado para tareas de representación y fill-mask. La innovación principal de esta variante no es arquitectónica sino de vocabulario: se aplicó la técnica de "trimming" descrita en el blog de Hugging Face, que reduce el vocabulario de 256.000 a 32.768 tokens (una reducción del 87,20 %) seleccionando los tokens más relevantes para el bajo alemán.

El proceso de minería de vocabulario utilizó 64.948 textos del conjunto de datos lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original, ni si hubo etapas de RLHF o DPO (los encoders de este tipo normalmente no las emplean). Tampoco se detallan innovaciones técnicas adicionales específicas de esta variante más allá del recorte de vocabulario.

## Capacidades

- Extracción de características (feature extraction) para tareas de representación de texto en bajo alemán.
- Relleno de máscaras (fill-mask), tarea principal declarada en el pipeline del Hub.
- Codificación bidireccional de secuencias, adecuada para clasificación, NER y similitud semántica.
- Soporte multilingüe limitado: el recorte de vocabulario puede degradar el rendimiento en idiomas distintos del bajo alemán.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think).
- No se dispone de información sobre capacidades de visión o audio.

## Casos de uso

- Clasificación de textos en bajo alemán: el modelo puede usarse como encoder para tareas de clasificación (por ejemplo, análisis de sentimiento o detección de spam) en corpus de bajo alemán, aprovechando su vocabulario especializado y su menor huella de memoria.
- Reconocimiento de entidades nombradas (NER): al ser un encoder bidireccional, es adecuado para etiquetado de secuencias en textos en bajo alemán, con un coste computacional reducido frente al modelo original.
- Búsqueda semántica y recuperación de información: sus representaciones pueden alimentar índices vectoriales para búsqueda en documentación en bajo alemán, con un despliegue más ligero (0,5 GB de repositorio).
- Relleno de máscaras para asistencia de escritura: la tarea fill-mask permite sugerir palabras en contextos de bajo alemán, útil en herramientas de corrección o edición.
- Análisis de similitud semántica: comparación de pares de frases para deduplicación o agrupación de documentos en bajo alemán.
- Despliegue en entornos con recursos limitados: gracias a la reducción del 55,86 % en parámetros, puede ejecutarse en CPU o GPU de gama baja para inferencia por lotes de representaciones.
- Filtrado y moderación de contenido: clasificación de textos en bajo alemán en pipelines de moderación, con menor coste de memoria que el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 135,5 millones de parámetros en precisión completa (fp32) se estiman aproximadamente 0,54 GB de pesos, y en fp16 alrededor de 0,27 GB (estimación basada en el número de parámetros, no en datos publicados).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por su tamaño reducido (0,5 GB de repositorio), aunque no se especifican modelos concretos.
- Opciones de despliegue: la model card solo muestra uso con la librería `transformers` (AutoModel y AutoTokenizer); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nds-32768 | 135.497.472 | no disponible | bajo alemán (nds) | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingüe | no disponible en la información | Hugging Face |
| Otras variantes trimmed de mmBERT | no disponible | no disponible | según idioma | no disponible | no disponible |

La comparativa principal es con el modelo base jhu-clsp/mmBERT-base: la variante recortada reduce el vocabulario un 87,20 % y los parámetros un 55,86 %, a costa de un posible peor rendimiento en idiomas distintos del bajo alemán. No se dispone de datos de rendimiento para comparar con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: al ser un encoder para representación y fill-mask, el riesgo de generación libre es limitado, pero no se han publicado evaluaciones al respecto.
- Limitaciones de contexto o idioma: el recorte de vocabulario puede degradar el rendimiento en idiomas distintos del bajo alemán, ya que se eliminaron tokens poco frecuentes en el idioma objetivo. La longitud de contexto no está especificada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: no se han publicado benchmarks ni evaluaciones de robustez; el modelo tiene pocas descargas (6) y 0 likes, lo que sugiere una validación comunitaria muy limitada. Se recomienda validar su comportamiento en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nds-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
