# alphaedge-ai/mmBERT-small-bel-16384

## Resumen

mmBERT-small-bel-16384 es una versión recortada (trimmed) del modelo encoder multilingüe jhu-clsp/mmBERT-small, especializada para el idioma bielorruso (código `be`) mediante reducción del vocabulario. El autor del recorte es alphaedge-ai y el modelo base original procede de la Universidad Johns Hopkins (jhu-clsp). El proceso reduce el vocabulario de 256.000 a 16.384 tokens, lo que disminuye el número de parámetros de 140.493.696 a 48.481.152 (un 65,49% menos) y el tamaño del repositorio a 0,2 GB.

El modelo está pensado para tareas de extracción de características y fill-mask en bielorruso, con una huella de memoria mucho menor que el original, lo que facilita su despliegue en entornos con recursos limitados. La reducción se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes del idioma. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

Es relevante ahora porque demuestra una técnica práctica de compresión de vocabulario para modelos multilingües de gran vocabulario: mantiene la arquitectura y el conocimiento del modelo base mientras reduce drásticamente el coste de almacenamiento y de cálculo en la capa de embeddings, a cambio de perder cobertura en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 hace referencia al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bielorruso (be) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el artículo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). ModernBERT incorpora mejoras sobre BERT clásico como atención con rotaciones posicionales (RoPE), alternancia de capas de atención local y global, y activaciones GeGLU, aunque la model card no detalla la configuración concreta de capas ni dimensiones ocultas.

No se ha realizado un reentrenamiento completo: el modelo es un recorte del vocabulario del original. Se usaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar qué tokens del vocabulario original de 256.000 son relevantes en bielorruso, y se conservaron 16.384. Los embeddings de los tokens eliminados se descartan, reduciendo el número de parámetros en un 65,49%. No se documentan fases de RLHF, DPO ni ajuste fino adicional tras el recorte.

## Capacidades

- Extracción de características (feature-extraction): genera representaciones vectoriales de texto en bielorruso para tareas downstream como clasificación, NER o similitud semántica.
- Fill-mask: predicción de tokens enmascarados, útil para modelos de lenguaje enmascarado y para evaluar calidad lingüística.
- Comprensión de texto en bielorruso: el vocabulario está optimizado para este idioma, por lo que la tokenización es más eficiente que con el vocabulario multilingüe original.
- No soporta generación de texto autoregresiva (es un encoder, no un decoder).
- No dispone de soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües muy limitadas: la model card advierte explícitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en bielorruso.

## Casos de uso

- Clasificación de textos en bielorruso: usar los embeddings del modelo como entrada de un clasificador (por ejemplo, detección de spam o categorización de noticias) aprovechando su tamaño reducido de 48 millones de parámetros para entrenar y servir el clasificador en CPU.
- Búsqueda semántica en corpus bielorrusos: generar embeddings de documentos y consultas para un motor de recuperación vectorial; el menor tamaño del vocabulario reduce el coste de la capa de embeddings y acelera la tokenización.
- Sistemas de pregunta-respuesta extractiva: combinar el encoder con una cabeza de QA para localizar respuestas en pasajes en bielorruso, un caso típico de uso de encoders tipo BERT.
- Etiquetado de entidades nombradas (NER) en bielorruso: ajustar una cabeza token-classification sobre las representaciones del modelo para extraer personas, organizaciones y lugares de textos administrativos o periodísticos.
- Evaluación de calidad lingüística mediante fill-mask: usar la tarea de predicción de tokens enmascarados para comprobar coherencia gramatical o completar fragmentos en herramientas de corrección.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB en safetensors y tener 48 millones de parámetros, es viable ejecutarlo en CPU o en GPUs de gama baja para servicios de inferencia de baja latencia en procesamiento de texto bielorruso.
- Filtrado y deduplicación de corpus: calcular similitudes entre documentos bielorrusos con los embeddings para depurar conjuntos de datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 48,5 millones de parámetros en fp32, los pesos ocupan aproximadamente 0,19 GB; en fp16 alrededor de 0,1 GB. Con activaciones y overhead de runtime, el consumo típico se sitúa por debajo de 1 GB de VRAM en inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona sin problema en RTX 3060, RTX 4090, T4 o L4.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), y por su formato safetensors es compatible con servidores de inferencia basados en transformers como TGI o vLLM para tareas de embedding; también puede exportarse a ONNX para despliegue en CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bel-16384 | 48,48 M | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140,49 M | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Modelos encoder bielorrusos tipo BERT/RoBERTa | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base: el recorte reduce parámetros un 65,49% y vocabulario un 93,60%, manteniendo la arquitectura ModernBERT. No se dispone de datos de otros encoders específicos para bielorruso en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de un modelo entrenado con datos web multilingües, puede heredar sesgos del corpus original.
- Riesgo de alucinación: bajo en sentido estricto porque es un encoder y no genera texto libre, pero la tarea fill-mask puede producir predicciones incorrectas en contextos ambiguos.
- Limitaciones de idioma: el modelo está optimizado solo para bielorruso; la model card advierte de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en bielorruso.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación habitual de incluir el aviso de copyright.
- Caveats para producción: no se han publicado benchmarks que confirmen que el rendimiento se mantiene respecto al modelo base; conviene validar en la tarea concreta antes de desplegar. El sufijo "16384" del nombre alude al tamaño de vocabulario, no a la longitud de contexto, que no está documentada. El modelo tiene muy pocas descargas (29) y ningún like en el momento de la consulta, por lo que su validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bel-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Artículo mmBERT (arXiv): https://arxiv.org/abs/2509.06888
- Blog sobre trimming de Hugging Face: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
