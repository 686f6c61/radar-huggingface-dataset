# alphaedge-ai/mmBERT-base-eng-16384

## Resumen

mmBERT-base-eng-16384 es una version podada (trimmed) del modelo encoder jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai. La poda se ha realizado mediante reduccion del vocabulario: se ha pasado de 256.000 tokens a 16.384, lo que reduce el numero total de parametros un 59,96% (de 306.939.648 a 122.914.560) y el tamano del repositorio a 0,5 GB. El modelo esta especializado exclusivamente en ingles, ya que los tokens no frecuentes en ese idioma se han eliminado del vocabulario.

Se trata de un modelo de tipo encoder basado en la arquitectura ModernBERT, orientado a tareas de extraccion de caracteristicas (feature-extraction) y fill-mask, no a generacion autoregresiva. Su relevancia radica en que permite desplegar un encoder multilingue de ultima generacion con una huella de memoria mucho menor en entornos donde solo se necesita ingles, manteniendo un rendimiento esperado similar al modelo original.

La ficha se basa en la informacion publicada en la model card y en los metadatos del Hub; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 corresponde al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica base_model:quantized, pero no se detallan esquemas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer moderno disenado para tareas de comprension y representacion textual. La innovacion principal de esta version no esta en el entrenamiento, sino en el proceso de trimming: se seleccionaron los 16.384 tokens mas relevantes para ingles a partir de un corpus de minado de 200.000 textos del dataset lbourdois/fineweb-2-trimming, y se recortaron las matrices de embeddings y de la capa de salida en consecuencia. El resultado es una reduccion del 93,60% en el vocabulario y del 59,96% en parametros totales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si se aplicaron tecnicas de RLHF o DPO (poco habituales en encoders). Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de las propias de ModernBERT.

## Capacidades

- Extraccion de caracteristicas (embeddings) para clasificacion, recuperacion y similitud semantica en ingles.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Representaciones contextuales de texto para tareas downstream (NER, QA extractivo, reranking).
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling ni agentes.
- Capacidad multilingue limitada: solo ingles; el rendimiento en otros idiomas puede degradarse por la eliminacion de tokens.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Clasificacion de texto en ingles: usar los embeddings del modelo como entrada para un clasificador ligero (regresion logistica o MLP) en tareas de moderacion de contenido o analisis de sentimiento, aprovechando su menor huella de memoria frente al modelo original.
- Busqueda semantica y recuperacion: generar embeddings de documentos y consultas en ingles para un motor de busqueda vectorial, con un coste de almacenamiento reducido gracias a los 122,9 millones de parametros.
- Reranking en pipelines RAG: puntuar pares consulta-documento en ingles con un encoder compacto que cabe en GPU de consumo.
- Relleno de mascaras para asistencia de escritura: predecir tokens enmascarados en herramientas de autocompletado o correccion en ingles.
- Extraccion de entidades y analisis de documentos: ajustar el modelo para NER o extraccion de relaciones en corpus en ingles, con despliegue sencillo via transformers.
- Sistemas de recomendacion basados en contenido: calcular similitud entre descripciones de productos o articulos en ingles usando embeddings del encoder.
- Prototipado e investigacion: evaluar tecnicas de trimming o servir como baseline ligero en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia rendir de forma similar al original" en ingles, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (122,9 M de parametros), menos de 0,25 GB en fp16/bf16; el repo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe sobradamente en GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (libreria principal), ONNX Runtime, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado oficialmente).
- Latencia y throughput estimados: no disponibles; por el tamano, se espera baja latencia en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-eng-16384 | 122,9 M | 16.384 | no disponible | en | MIT |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | no disponible | multilingue | no disponible en esta ficha |
| ModernBERT-base (referencia de arquitectura) | no disponible en esta ficha | no disponible | no disponible | en | no disponible en esta ficha |

La comparativa se limita al modelo base del que deriva, ya que no se proporcionan datos de otras alternativas en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del ingles por la eliminacion de tokens del vocabulario.
- Riesgo de alucinacion no aplica como modelo generativo, pero si puede producir predicciones erroneas en fill-mask.
- El sufijo 16384 se refiere al vocabulario, no a la longitud de contexto; no confundir.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El modelo tiene muy pocas descargas (26) y 0 likes, lo que sugiere poca validacion comunitaria.
- No se han publicado benchmarks que confirmen el rendimiento esperado.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-eng-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
