# alphaedge-ai/mmBERT-small-cat-32768

## Resumen

mmBERT-small-cat-32768 es una versión podada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, adaptada específicamente al catalán mediante reducción del vocabulario. El modelo lo publica el usuario alphaedge-ai y reduce el vocabulario original de 256.000 tokens a 32.768, lo que recorta el tamaño del modelo un 61,01% (de 140.493.696 a 54.772.608 parámetros) y reduce el repositorio a unos 0,2 GB. La poda se realizó con el método de trimming descrito por Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar qué tokens conservar.

Se trata de un encoder tipo ModernBERT (no un modelo generativo) orientado a feature-extraction y fill-mask, con licencia MIT y soporte exclusivo para catalán. Su relevancia práctica está en que permite desplegar un encoder multilingüe moderno con una huella de memoria mucho menor en entornos donde solo se necesita catalán, a costa de perder cobertura léxica para otros idiomas. El modelo base, mmBERT, se presenta en el artículo arXiv:2509.06888 como un encoder multilingüe moderno con aprendizaje de idiomas por annealing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica que es una versión "quantized" del base en metadatos, sin detallar esquema) |
| Idiomas soportados | catalán (ca) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small: un encoder transformer con atención moderna, pensado para tareas de representación y clasificación más que para generación autoregresiva. La modificación respecto al original es exclusivamente de vocabulario: se eliminaron los tokens poco frecuentes en catalán, pasando de 256.000 a 32.768 entradas, lo que arrastra también los parámetros de la matriz de embeddings y reduce el total en un 61,01%.

La selección de tokens se hizo mediante minería sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se indica en la información disponible si hubo reentrenamiento posterior a la poda, ni detalles de datos de entrenamiento, RLHF/DPO o innovaciones técnicas adicionales más allá del propio procedimiento de trimming. El artículo de referencia (arXiv:2509.06888) describe el modelo base mmBERT y su estrategia de annealed language learning, pero no se aportan cifras concretas de tokens de entrenamiento en la ficha.

## Capacidades

- Extracción de características (feature-extraction) y representaciones de texto en catalán.
- Relleno de máscaras (fill-mask) para tareas de predicción de tokens.
- Codificación de texto para clasificación, clustering, búsqueda semántica y reranking.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se menciona soporte de tool calling, function calling ni agentes.
- Capacidad multilingüe limitada: el vocabulario podado está optimizado para catalán y puede degradarse en otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Clasificación de textos en catalán: usar el encoder para generar embeddings y alimentar un clasificador ligero (por ejemplo, detección de spam o categorización de noticias) con un coste de memoria muy inferior al del modelo original.
- Búsqueda semántica y reranking en corpus catalanes: integrar el modelo en un pipeline de recuperación para vectorizar documentos y consultas, aprovechando su tamaño reducido para desplegarlo en CPU o GPU modestas.
- Rellenado de máscaras en herramientas de edición: emplear la cabeza fill-mask para sugerir palabras en correctores o asistentes de escritura en catalán.
- Análisis de sentimiento y moderación de contenido: fine-tuning sobre el encoder para tareas de clasificación de reseñas o comentarios, con un modelo de 0,2 GB fácil de servir.
- Extracción de entidades y etiquetado de secuencias: usar las representaciones contextuales como base para modelos token-classification en dominios catalanes (legal, administrativo, prensa).
- Despliegue en entornos con recursos limitados: servir el modelo en contenedores pequeños o dispositivos edge donde el mmBERT-small completo (140M parámetros) no cabría con holgura.
- Prototipado rápido de pipelines NLP en catalán: al ser un encoder pequeño y con licencia MIT, es adecuado para experimentación y validación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB en safetensors; en fp32 los 54,8M de parámetros rondan los 220 MB, y en fp16/bf16 unos 110 MB. Con overhead de activaciones, cabe holgadamente en menos de 1 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para cargas moderadas.
- Cabe en consumer GPU y en CPU: sí, en prácticamente cualquier GPU consumer y en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer, según el ejemplo de la model card), y por compatibilidad con safetensors y ModernBERT, cabría esperar soporte en frameworks de inferencia estándar, aunque la ficha no lo detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-cat-32768 | 54,8M | no disponible | catalán | MIT | Versión podada del mmBERT-small |
| jhu-clsp/mmBERT-small | 140,5M | no disponible | multilingüe | no disponible en la ficha | Modelo base original, vocabulario de 256.000 tokens |
| Encoders catalanes tipo RoBERTa/BERTa | no disponible | no disponible | catalán | variable | Alternativas clásicas, sin datos comparativos en la información disponible |

La comparativa directa más relevante es frente al modelo base: el podado reduce parámetros un 61,01% y vocabulario un 87,20%, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo con otros encoders catalanes.

## Limitaciones y advertencias

- El vocabulario podado está optimizado para catalán; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens poco frecuentes en la selección.
- Al ser un encoder y no un modelo generativo, no sirve para tareas de generación de texto, diálogo ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber errores en predicciones fill-mask o representaciones sesgadas según los datos de minería.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, que no se detalla en la ficha.
- El modelo tiene muy pocas descargas (32) y ningún like, lo que sugiere poca validación comunitaria; conviene evaluar su calidad en el dominio objetivo antes de usarlo en producción.
- No se especifica la longitud de contexto soportada, dato crítico para tareas con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-cat-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
