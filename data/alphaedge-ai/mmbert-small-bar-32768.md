# alphaedge-ai/mmBERT-small-bar-32768

## Resumen

mmBERT-small-bar-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, especializada en bávaro (código ISO `bar`) mediante reducción del vocabulario. El modelo lo publica alphaedge-ai y se apoya en la técnica de trimming descrita en el blog de Hugging Face, que elimina los tokens poco relevantes para un idioma concreto y conserva el resto de la arquitectura intacta. El resultado es un modelo un 61,01 % más pequeño en número de parámetros (54.772.608 frente a 140.493.696) y con un vocabulario de 32.768 tokens frente a los 256.000 originales (reducción del 87,20 %).

La arquitectura subyacente es ModernBERT, un encoder transformer con atención de longitud completa y contexto largo, pensado para tareas de extracción de características y fill-mask. Al mantener la arquitectura del modelo base y solo recortar el vocabulario, el modelo conserva el comportamiento del original para el bávaro con una huella de memoria mucho menor, lo que facilita su despliegue en entornos con recursos limitados.

Es relevante ahora porque demuestra una vía práctica de adaptación de encoders multilingües de gran vocabulario a lenguas de bajos recursos como el bávaro, sin reentrenamiento completo y con licencia MIT, lo que permite uso comercial sin restricciones. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors compatible con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo 32768 corresponde al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized en los metadatos) |
| Idiomas soportados | bar (bavaro) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small: un encoder transformer con atención de longitud completa, diseñado para tareas de comprensión y extracción de características. Sobre esa base, alphaedge-ai aplica trimming de vocabulario: se reduce el vocabulario de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en bávaro. El proceso de minería utilizó 88.675 textos del dataset lbourdois/fineweb-2-trimming para identificar qué tokens conservar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni sobre si hubo ajuste fino posterior con RLHF o DPO. La model card indica que el modelo recortado debería comportarse de forma similar al original para el bávaro, pero advierte de que puede rendir peor en otros idiomas porque se han eliminado tokens no comunes en la lengua seleccionada.

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en bávaro.
- Rellenado de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Codificación de texto con vocabulario reducido específico para bávaro.
- Compatible con la librería transformers mediante AutoModel y AutoTokenizer.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta soporte multilingüe más allá del bávaro; el recorte de vocabulario limita el rendimiento en otras lenguas.

## Casos de uso

- Clasificación de textos en bávaro: usar las representaciones del encoder como entrada para un clasificador ligero (por ejemplo, análisis de sentimiento o detección de temas) en corpus de baja disponibilidad lingüística.
- Búsqueda semántica y recuperación de documentos en bávaro: generar embeddings con el modelo y almacenarlos en un índice vectorial para consultas en esa lengua.
- Rellenado de máscaras en herramientas de asistencia lingüística: completar palabras en contextos de bávaro para correctores o sistemas de sugerencias.
- Etiquetado de entidades y análisis morfológico: aprovechar la ventana de contexto del encoder para tareas de secuencia en textos bávaros.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB y tener 54,7 millones de parámetros, cabe en CPU y en GPU de gama baja para inferencia por lotes.
- Filtrado y deduplicación de corpus: usar los embeddings para detectar documentos duplicados o similares en colecciones de texto en bávaro.
- Investigación sobre trimming de vocabulario: servir como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB en safetensors; con 54,7 millones de parámetros en precisión completa (fp32) se estiman aproximadamente 0,22 GB de pesos, y en fp16 alrededor de 0,11 GB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en GPU de datacenter como A100 o H100, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y por su tamaño reducido puede ejecutarse en CPU con ONNX Runtime o en pipelines de extracción de características; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bar-32768 | 54.772.608 | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140.493.696 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos trimmed de mmBERT-small | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base jhu-clsp/mmBERT-small es la referencia directa: tiene 2,56 veces más parámetros y un vocabulario 7,8 veces mayor, pero está orientado a multilingüe general, mientras que esta versión recortada está especializada en bávaro con menor huella de memoria. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco comunes en bávaro, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- El modelo está especializado únicamente en bávaro; no debe usarse como encoder multilingüe general.
- Riesgo de alucinación: no aplica directamente a un encoder de extracción de características, pero las representaciones pueden ser menos fiables en dominios alejados de los datos de minería.
- La minería de vocabulario se basó en 88.675 textos del dataset lbourdois/fineweb-2-trimming; la cobertura de dominios puede ser limitada.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la información proporcionada.
- No se documentan benchmarks ni métricas de calidad; la afirmación de que el modelo "debería comportarse de forma similar al original" no está respaldada por resultados publicados en esta ficha.
- El sufijo 32768 del nombre hace referencia al tamaño de vocabulario, no a la longitud de contexto; no se debe asumir una ventana de contexto de 32.768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bar-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT (arXiv): https://arxiv.org/abs/2509.06888
- Imagen de estadísticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mmBERT-small-32768.png
