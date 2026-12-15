# alphaedge-ai/mmBERT-base-glg-16384

## Resumen

mmBERT-base-glg-16384 es una versión podada (*trimmed*) del encoder multilingüe jhu-clsp/mmBERT-base, especializada en gallego mediante la reducción de su vocabulario de 256.000 a 16.384 tokens. La poda elimina el 93,60% de las entradas del vocabulario y reduce el tamaño del modelo un 59,96%, pasando de 306.939.648 a 122.914.560 parámetros. El resultado es un modelo de extracción de características y *fill-mask* con una huella de memoria mucho menor, pensado para despliegues en gallego donde el vocabulario multilingüe completo resulta innecesario.

El modelo lo publica alphaedge-ai bajo licencia MIT, se distribuye en formato safetensors para la librería transformers y mantiene la arquitectura ModernBERT del modelo base. El proceso de poda se documenta en el blog de Hugging Face sobre *trimming* y utiliza como corpus de minería 200.000 textos del conjunto lbourdois/fineweb-2-trimming. La relevancia actual radica en que permite reutilizar un encoder moderno de calidad con un coste de memoria y almacenamiento muy inferior, a cambio de perder cobertura léxica fuera del gallego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo 16384 del nombre alude al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como relacion "quantized" en el Hub) |
| Idiomas soportados | gallego (gl) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el artículo "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha entrenado desde cero: es el resultado de aplicar el método de *trimming* sobre el modelo base, reduciendo el vocabulario de 256.000 a 16.384 tokens y conservando los pesos asociados a los tokens seleccionados. El corpus de minería empleado para decidir qué tokens conservar consta de 200.000 textos de lbourdois/fineweb-2-trimming, orientados al gallego.

La reducción de vocabulario explica la caída de parámetros (de 306.939.648 a 122.914.560, un 59,96% menos), ya que la matriz de embeddings y la capa de salida dominan buena parte del cómputo en encoders de este tipo. No se dispone de información sobre el número de tokens de entrenamiento original de mmBERT, la composición detallada del dataset ni si hubo etapas de ajuste adicionales tras la poda.

## Capacidades

- Extracción de características (*feature-extraction*) para representaciones vectoriales de texto en gallego.
- Relleno de máscaras (*fill-mask*) mediante la cabecera de modelado de lenguaje enmascarado.
- Clasificación de secuencias y tareas de comprensión derivadas mediante *fine-tuning* sobre las representaciones del encoder.
- Búsqueda semántica y similitud entre textos gracias a los embeddings generados.
- Procesamiento de texto en gallego con un vocabulario reducido y especializado.
- No dispone de soporte de *tool calling*, agentes, razonamiento multi-paso ni generación de texto libre (es un encoder, no un modelo generativo).
- No incluye capacidades de visión ni audio.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica en gallego: el modelo genera embeddings de documentos y consultas que permiten indexar y recuperar contenido por similitud vectorial, con un coste de memoria muy inferior al del encoder multilingüe completo.
- Clasificación de textos en producción: tras un *fine-tuning* ligero, puede etiquetar noticias, reseñas o tickets en gallego con una huella de 122,9 millones de parámetros, adecuada para servir en CPU o GPU de gama media.
- Rellenado de huecos y corrección asistida: la cabecera *fill-mask* permite sugerir tokens en contextos incompletos, útil en herramientas de edición o autocompletado en gallego.
- Extracción de entidades y análisis de opiniones: las representaciones contextuales del encoder sirven de base para modelos de NER o análisis de sentimiento ajustados al gallego.
- Deduplicación y agrupamiento de documentos: los embeddings permiten detectar textos duplicados o agrupar documentos temáticamente en corpus gallegos.
- Filtrado de contenidos en pipelines de datos: al ser un encoder pequeño y rápido, puede ejecutarse en lote sobre grandes volúmenes de texto para clasificar o filtrar antes de etapas más costosas.
- Servicio de *embeddings* en entornos con recursos limitados: su reducido tamaño facilita el despliegue en contenedores o dispositivos con poca VRAM, siempre que el dominio sea gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB para los 122,9 millones de parámetros; en FP16/BF16, alrededor de 0,25 GB, más el coste de activaciones y del vocabulario reducido.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente orientado a entornos modestos.
- Cabe en GPU de consumo y también en CPU, dado su tamaño reducido.
- Opciones de despliegue: transformers (librería declarada), y en principio exportable a ONNX o a formatos compatibles con servidores de inferencia de encoders; no se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-glg-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Otros encoders especializados en gallego | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base: el podado reduce parámetros un 59,96% y vocabulario un 93,60%, a cambio de perder cobertura léxica fuera del gallego. No se dispone de datos de benchmarks que permitan comparar el rendimiento efectivo frente al base ni frente a otros encoders.

## Limitaciones y advertencias

- El modelo está especializado en gallego; los tokens poco frecuentes en ese idioma se eliminaron del vocabulario, por lo que su rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un encoder, no genera texto libre ni mantiene conversaciones; su uso se limita a representaciones y *fill-mask*.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir predicciones de máscara poco fiables en dominios alejados del corpus de minería.
- La poda se basa en 200.000 textos de fineweb-2-trimming; dominios especializados (técnico, jurídico, biomédico) podrían estar infrarrepresentados.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información proporcionada.
- No se documentan sesgos específicos ni evaluaciones de seguridad; en producción conviene validar el comportamiento en el dominio concreto.
- El sufijo "16384" del nombre hace referencia al tamaño de vocabulario, no a la longitud de contexto; no confundir ambos parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-glg-16384
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
