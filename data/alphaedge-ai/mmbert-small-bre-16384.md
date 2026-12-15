# alphaedge-ai/mmBERT-small-bre-16384

## Resumen

mmBERT-small-bre-16384 es una version reducida del encoder multilingue moderno jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai mediante la tecnica de trimming de vocabulario. El modelo conserva la arquitectura ModernBERT del original pero reduce el vocabulario de 256.000 a 16.384 tokens, lo que rebaja el numero total de parametros de 140.493.696 a 48.481.152 (un 65,49% menos) y el tamano del repositorio a 0,2 GB. Esta especializado en el idioma breton (codigo `br`) y su tarea principal es feature-extraction y fill-mask.

La relevancia de este modelo radica en su eficiencia para despliegues en entornos con recursos limitados donde solo se necesita procesar texto en breton. Al eliminar del vocabulario los tokens poco frecuentes en ese idioma, se reduce tanto la huella de memoria como el coste computacional de la capa de embeddings, manteniendo un comportamiento esperado similar al del modelo original para el idioma objetivo. La mineria de tokens se realizo sobre 54.409 textos del dataset lbourdois/fineweb-2-trimming.

Al ser un derivado cuantizado por reduccion de vocabulario, su utilidad queda restringida al breton: el propio autor advierte que el rendimiento puede degradarse en otros idiomas porque se eliminaron tokens no frecuentes en la seleccion. La licencia es MIT, lo que facilita su uso comercial y su integracion en pipelines de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo es una version trimmed del original, no cuantizada en precision) |
| Idiomas soportados | breton (`br`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer moderno disenado para tareas de comprension y representacion de texto, con atencion de contexto largo y mejoras de eficiencia propias de la familia ModernBERT. No se trata de un modelo generativo ni de un MoE, sino de un encoder de doble proposito para feature-extraction y fill-mask.

El proceso de creacion no implica un reentrenamiento completo, sino un trimming de vocabulario: se identificaron los tokens relevantes para el breton mediante mineria sobre 54.409 textos del dataset lbourdois/fineweb-2-trimming y se recorto el vocabulario de 256.000 a 16.384 tokens (reduccion del 93,60%). Esto elimina la mayor parte de la matriz de embeddings y reduce el numero de parametros en un 65,49%. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo tecnicas de RLHF o DPO, ya que al ser un encoder no generativo estas tecnicas no aplican de forma estandar.

## Capacidades

- Generacion de embeddings de texto para el idioma breton (feature-extraction).
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Representaciones contextuales utiles para clasificacion, similitud semantica y recuperacion de informacion en breton.
- No soporta tool calling ni function calling (es un encoder, no un modelo de chat).
- No soporta agentes ni razonamiento multi-paso generativo.
- Capacidad multilingue limitada al breton; el rendimiento en otros idiomas puede degradarse.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de textos en breton: usar los embeddings del modelo como entrada para un clasificador ligero (por ejemplo, regresion logistica o una cabeza de clasificacion) en tareas de moderacion o etiquetado de contenido en breton, aprovechando su baja huella de memoria.
- Busqueda semantica en corpus bretones: generar embeddings de documentos y consultas para un motor de recuperacion vectorial, reduciendo costes de almacenamiento frente al modelo original de 140M de parametros.
- Relleno de mascaras en herramientas de asistencia editorial: completar palabras o tokens enmascarados en textos bretones para correccion o sugerencia linguistica.
- Extraccion de caracteristicas para downstream tasks: servir como backbone congelado en pipelines de NER, analisis de sentimiento o deteccion de topicos especificos de breton.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB y 48M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para servicios de procesamiento de texto en breton.
- Investigacion linguistica computacional: analizar representaciones internas del modelo para estudios sobre el breton, con un coste computacional reducido que facilita experimentos iterativos.
- Filtrado y deduplicacion de corpus: calcular similitudes entre documentos bretones mediante embeddings para limpiar datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (48M de parametros, aproximadamente 0,2 GB de pesos en safetensors); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documenta soporte oficial para estas ultimas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bre-16384 | 48.481.152 | no disponible | breton | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140.493.696 | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Hugging Face |

El modelo trimmed reduce un 65,49% los parametros respecto a mmBERT-small a costa de restringir el soporte idiomatico al breton. Frente a mmBERT-base, la comparativa no puede completarse porque no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del breton: el vocabulario reducido elimina tokens no frecuentes en la seleccion, por lo que no es adecuado para tareas multilingues.
- Riesgo de alucinacion: al ser un encoder y no un generador, el riesgo de alucinacion generativa es bajo, pero el fill-mask puede producir predicciones incorrectas en contextos ambiguos.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web (fineweb-2) puede heredar sesgos presentes en ese corpus.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no obstante, conviene revisar la licencia del modelo base jhu-clsp/mmBERT-small, no disponible en la informacion.
- Caveat para produccion: el modelo tiene solo 28 descargas y 0 likes, por lo que su validacion en produccion es limitada; se recomienda evaluar su rendimiento en la tarea concreta antes de adoptarlo.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar tareas con entradas largas sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bre-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
