# alphaedge-ai/mmBERT-base-nld-32768

## Resumen

mmBERT-base-nld-32768 es una version reducida (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada especificamente para neerlandes mediante reduccion del vocabulario. El proceso de trimming recorta el vocabulario original de 256.000 tokens hasta 32.768 tokens, lo que reduce el numero de parametros un 55,86% (de 306.939.648 a 135.497.472) y disminuye de forma notable la huella de memoria sin reentrenar los pesos del modelo.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye como modelo de extraccion de caracteristicas y fill-mask para la libreria transformers, con pesos en safetensors y licencia MIT. Es relevante porque permite desplegar un encoder multilingue de calidad en entornos con recursos limitados cuando el caso de uso es exclusivamente en neerlandes, a costa de degradar el rendimiento en otros idiomas.

La reduccion se realizo a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, seleccionando los tokens mas frecuentes en neerlandes. El resultado es un modelo de 135 millones de parametros con un repositorio de aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el paper arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). No se ha reentrenado: el proceso de trimming elimina del vocabulario los tokens poco frecuentes en neerlandes y recorta las filas correspondientes de la matriz de embeddings, conservando intactos el resto de pesos.

El conjunto de mineria empleado para decidir que tokens conservar consta de 200.000 textos del dataset lbourdois/fineweb-2-trimming. El vocabulario resultante tiene 32.768 tokens frente a los 256.000 originales, una reduccion del 87,20%. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas (embeddings) para texto en neerlandes.
- Relleno de mascaras (fill-mask) mediante la cabeza de lenguaje enmascarado.
- Clasificacion de secuencias y tareas de comprension de lenguaje natural derivadas del encoder.
- Procesamiento de texto exclusivamente en neerlandes; el rendimiento en otros idiomas se degrada por la eliminacion de tokens.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Busqueda semantica en neerlandes: generar embeddings de documentos y consultas con el modelo para construir indices vectoriales, aprovechando su reducido tamano para desplegar en memoria limitada.
- Clasificacion de textos en produccion: ajustar una cabeza de clasificacion sobre las representaciones del encoder para tareas como moderacion de contenido o categorizacion de tickets en neerlandes.
- Relleno de huecos en edicion asistida: usar la tarea fill-mask para sugerir palabras en herramientas de escritura o correccion en neerlandes.
- Extraccion de entidades y rasgos: emplear los embeddings contextuales como entrada a modelos de NER o extraccion de relaciones en pipelines de procesamiento documental neerlandes.
- Reranking en sistemas de recuperacion: puntuar pares consulta-documento en neerlandes con un encoder ligero que cabe en CPU o GPU de gama baja.
- Analisis de sentimiento y resenas: clasificar opiniones de usuarios en neerlandes con un modelo de 135 millones de parametros facil de servir en contenedores pequenos.
- Prototipado en entornos con recursos limitados: sustituir el modelo base de 306 millones de parametros cuando el dominio es neerlandes y la memoria es una restriccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB solo para pesos; en fp16/bf16 alrededor de 0,27 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe en GPUs consumer como GTX 1650, RTX 3060 o superiores, y tambien en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX Runtime o servidores de inferencia compatibles con modelos de transformers; no se documentan recetas especificas para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nld-32768 | 135.497.472 | no disponible | neerlandes | MIT | Version trimmed del mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingue | no disponible en la informacion | Modelo base original con vocabulario de 256.000 tokens |
| Otros encoders neerlandeses | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del neerlandes se degrada porque se eliminaron tokens del vocabulario; no debe usarse como encoder multilingue general.
- Al ser un proceso de trimming sin reentrenamiento, pueden aparecer perdidas de calidad en dominios con vocabulario especializado o poco frecuente en el corpus de mineria.
- Riesgo de alucinacion no aplica como tal al ser un encoder, pero la tarea fill-mask puede producir predicciones poco fiables fuera de dominio.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-base, que no consta en la informacion proporcionada.
- No se documentan la longitud de contexto soportada ni los tipos de cuantizacion disponibles; es necesario consultar el modelo base para planificar despliegues.
- El modelo tiene un uso muy bajo en el Hub (38 descargas, 0 likes), por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nld-32768
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
