# alphaedge-ai/mmBERT-small-mkd-32768

## Resumen

mmBERT-small-mkd-32768 es una versión reducida mediante *trimming* de vocabulario del modelo jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma macedonio (código `mk`). El proceso de trimming elimina del vocabulario los tokens poco frecuentes en macedonio, reduciendo el tamaño del vocabulario de 256.000 a 32.768 tokens (un 87,20% menos) y el número total de parámetros de 140.493.696 a 54.772.608 (un 61,01% menos).

El modelo conserva la arquitectura ModernBERT del original y está pensado para tareas de *feature extraction* y *fill-mask* en macedonio, con una huella de memoria mucho menor que facilita su despliegue en entornos con recursos limitados. Es relevante porque demuestra cómo el trimming de vocabulario permite adaptar encoders multilingües grandes a un idioma concreto sin reentrenar desde cero, manteniendo un rendimiento esperado similar al original en ese idioma.

La selección de tokens se realizó a partir de 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming. El modelo se distribuye bajo licencia MIT y en formato safetensors, con un tamaño de repositorio de aproximadamente 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | macedonio (mk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer moderno presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). No se ha reentrenado el modelo desde cero: la adaptación consiste en un *trimming* de vocabulario que reduce el tamaño de la matriz de embeddings y de la capa de salida, eliminando los tokens no utilizados en macedonio.

El vocabulario se seleccionó minando 200.000 textos del conjunto lbourdois/fineweb-2-trimming. El resultado es un vocabulario de 32.768 tokens frente a los 256.000 del original. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo fases de RLHF o DPO, ya que el modelo es un encoder y no un modelo generativo.

## Capacidades

- Extracción de características (*feature extraction*): genera representaciones vectoriales de texto en macedonio para tareas posteriores como clasificación, búsqueda semántica o clustering.
- Relleno de máscaras (*fill-mask*): predice tokens enmascarados en una secuencia, útil para evaluación de modelos de lenguaje enmascarados.
- Procesamiento de texto en macedonio: el vocabulario está optimizado para este idioma, por lo que la tokenización es más eficiente que con el vocabulario multilingüe original.
- No soporta generación de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso, al tratarse de un encoder.
- No dispone de capacidades de visión, audio ni modo de razonamiento (*thinking*).

## Casos de uso

- Clasificación de textos en macedonio: el modelo puede usarse como backbone para fine-tuning en tareas de clasificación (análisis de sentimiento, detección de spam, categorización de noticias) gracias a sus representaciones contextuales y a su reducida huella de memoria.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en macedonio para sistemas de búsqueda vectorial, con la ventaja de que el vocabulario reducido acelera la tokenización.
- Sistemas de preguntas y respuestas extractivas: fine-tuning sobre datasets en macedonio para localizar respuestas en pasajes de texto.
- Análisis de reseñas y opiniones: procesar comentarios de usuarios en macedonio para extraer sentimiento y temas, con un modelo que cabe en GPU de consumo.
- Etiquetado de entidades nombradas (NER): adaptar el encoder para reconocer personas, organizaciones y lugares en textos macedonios.
- Filtrado y moderación de contenido: clasificar textos en macedonio para detectar contenido inapropiado, aprovechando el bajo coste de inferencia del modelo trimmed.
- Evaluación de modelos de lenguaje enmascarados: usar la tarea fill-mask para medir la calidad de representaciones lingüísticas en macedonio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en precisión completa (fp32) para los 54,8 millones de parámetros; menos de 0,1 GB en fp16 o int8. El tamaño del repositorio es de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como GTX 1050, RTX 2060, RTX 3060 o superiores.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), y por compatibilidad con safetensors y arquitectura ModernBERT, también es desplegable con TGI, vLLM (si soporta ModernBERT) y ONNX Runtime. No se indica soporte explícito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mkd-32768 | 54,8 M | 32.768 | Macedonio | MIT | no disponible |
| jhu-clsp/mmBERT-small (original) | 140,5 M | 256.000 | Multilingüe | no disponible en la información | no disponible |
| Otros encoders específicos para macedonio | no disponible | no disponible | Macedonio | no disponible | no disponible |

El modelo trimmed reduce un 61,01% los parámetros respecto al original, a costa de perder cobertura multilingüe: solo es adecuado para macedonio.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para macedonio; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Al ser un encoder, no genera texto libre ni soporta conversaciones multi-turno, tool calling ni razonamiento agéntico.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base jhu-clsp/mmBERT-small, no disponible en la información proporcionada.
- No se han publicado benchmarks que validen que el rendimiento en macedonio sea equivalente al del modelo original; la model card afirma que "debería rendir de forma similar", pero no aporta métricas.
- La longitud de contexto no está especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mkd-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
