# alphaedge-ai/mmBERT-small-mon-32768

## Resumen

mmBERT-small-mon-32768 es una version recortada por vocabulario (trimming) del encoder multilingue jhu-clsp/mmBERT-small, publicada por alphaedge-ai y especializada en mongol. El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768, lo que disminuye el numero de parametros de 140.493.696 a 54.772.608 (un 61,01% menos) y deja un repositorio de 0,2 GB. El modelo mantiene la arquitectura ModernBERT del original y se distribuye con licencia MIT en formato safetensors para la libreria transformers.

El modelo resuelve el problema del coste de almacenamiento y despliegue de encoders multilingues de vocabulario muy grande cuando solo se necesita un idioma concreto. Al eliminar los tokens poco frecuentes en mongol, se obtiene un encoder de feature extraction y fill-mask mucho mas ligero que, segun el autor, deberia rendir de forma similar al original en ese idioma, aunque degrada su comportamiento en otros idiomas. Es relevante para equipos que despliegan embeddings o clasificacion de texto en mongol en entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como quantized) |
| Idiomas soportados | mn (mongol) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer multilingue presentado en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). No se ha entrenado desde cero: es un derivado del modelo base obtenido mediante trimming de vocabulario, una tecnica que elimina los tokens menos relevantes para el idioma objetivo y reindexa las matrices de embeddings y de salida.

El proceso de minado utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens conservar en mongol. La reduccion del vocabulario pasa de 256.000 a 32.768 tokens (87,20% menos), lo que explica la caida de parametros del 61,01%. No se dispone de informacion sobre datos de entrenamiento adicionales, fases de ajuste fino, RLHF/DPO ni innovaciones tecnicas propias mas alla del procedimiento de trimming descrito en el blog de Hugging Face.

## Capacidades

- Extraccion de caracteristicas (feature-extraction): genera representaciones vectoriales de texto en mongol para tareas downstream.
- Relleno de mascaras (fill-mask): prediccion de tokens enmascarados, util para evaluacion y para tareas de completado.
- Procesamiento de texto en mongol con un vocabulario optimizado para ese idioma.
- No soporta generacion de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de capacidades de vision, audio ni modo de razonamiento.
- Capacidad multilingue limitada: el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en mongol.

## Casos de uso

- Busqueda semantica en mongol: usar el modelo para generar embeddings de documentos y consultas y alimentar un indice vectorial; el reducido tamano (0,2 GB) facilita el despliegue en servidores modestos.
- Clasificacion de texto en mongol: extraer representaciones y anadir una cabeza de clasificacion para moderacion de contenido, deteccion de spam o categorizacion de noticias.
- Reranking en pipelines de recuperacion: puntuar pares consulta-documento en mongol con un encoder ligero que cabe en CPU o GPU consumer.
- Analisis de sentimiento y opinion: fine-tuning sobre resenas o comentarios en mongol para monitorizacion de marca.
- Extraccion de entidades y etiquetado de secuencias: usar las representaciones contextuales como base para NER o POS tagging en mongol.
- Evaluacion de calidad de texto y deteccion de duplicados: calcular similitud coseno entre embeddings para deduplicar corpus en mongol.
- Prototipado rapido en entornos con poca memoria: al ser un 61% mas pequeno que el original, permite iterar en portatiles o contenedores con limites estrictos de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,8 millones de parametros en safetensors (aproximadamente 0,2 GB en fp32), la inferencia cabe holgadamente en cualquier GPU consumer; en fp16 ocuparia del orden de 110 MB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin problemas de memoria.
- Cabe en consumer GPU: si, en practicamente todas, e incluso en CPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), y por ser un encoder ModernBERT es compatible con el ecosistema de sentence-transformers y con servidores de inferencia que soporten transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mon-32768 | 54.772.608 | 32.768 | mn | MIT | no disponible |
| jhu-clsp/mmBERT-small (original) | 140.493.696 | 256.000 | multilingue | no disponible en la ficha | no disponible |
| Otros encoders multilingues (p. ej. familia XLM-R) | no disponible | no disponible | multilingue | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base jhu-clsp/mmBERT-small: el derivado reduce parametros un 61,01% y vocabulario un 87,20%, a cambio de perder cobertura en idiomas distintos del mongol. No se dispone de datos de rendimiento comparado en benchmarks.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en mongol; el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo base.
- Es un encoder de feature extraction y fill-mask: no genera texto ni soporta conversaciones, tool calling o razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las representaciones pueden ser menos precisas en dominios o variantes del mongol poco representados en los 200.000 textos usados para el minado.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificarla antes de usarlo con secuencias largas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-small y del dataset lbourdois/fineweb-2-trimming.
- El modelo tiene muy poca traccion en el Hub (25 descargas, 0 likes) y fue creado en 2026; no hay evidencia publica de validacion en produccion.
- No se han publicado benchmarks que confirmen la afirmacion del autor de rendimiento similar al original en mongol.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mon-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
