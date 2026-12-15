# alphaedge-ai/mmBERT-small-lao-16384

## Resumen

mmBERT-small-lao-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-small, adaptada especificamente al idioma lao mediante reduccion del vocabulario. El modelo lo publica la organizacion alphaedge-ai y deriva del trabajo original de JHU CLSP sobre mmBERT, un encoder moderno de tipo ModernBERT disenado para tareas multilingues de comprension. El recorte reduce el vocabulario de 256.000 a 16.384 tokens, lo que disminuye el numero de parametros de 140.493.696 a 48.481.152 (un 65,49% menos) y el tamano del repositorio a unos 0,2 GB.

El modelo resuelve el problema del coste de almacenamiento y computo de encoders multilingues con vocabularios enormes cuando solo se necesita un idioma concreto. Al eliminar los tokens poco frecuentes en lao, se obtiene un encoder ligero con una huella de memoria mucho menor que, segun la model card, deberia rendir de forma similar al original en lao, aunque previsiblemente empeora en otros idiomas. Es relevante para despliegues en produccion con recursos limitados (edge, CPU, contenedores pequenos) que necesiten representaciones o prediccion de tokens enmascarados en lao.

La tarea declarada en el Hub es fill-mask y la libreria es transformers, con pesos en safetensors y licencia MIT. El modelo tiene un uso muy incipiente (29 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-small |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo 16384 del nombre alude al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (el Hub lo marca como relacion "quantized" respecto al base, pero no se detallan metodos de cuantizacion) |
| Idiomas soportados | lao (lo) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mmBERT-small, un encoder transformer de la familia ModernBERT orientado a tareas multilingues de representacion y comprension. Sobre ese checkpoint base se aplica la tecnica de trimming descrita en el blog de Hugging Face: se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en lao y se recorta el vocabulario de 256.000 a 16.384 entradas. El resultado es un modelo con un 93,60% menos de vocabulario y un 65,49% menos de parametros totales.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un encoder de tipo fill-mask, esos procesos no son habituales. La innovacion tecnica destacable es precisamente el recorte de vocabulario, que reduce el coste de la capa de embeddings y de la cabeza de salida, que en vocabularios multilingues grandes suele dominar el conteo de parametros.

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) en lao.
- Extraccion de caracteristicas (feature-extraction) para obtener representaciones vectoriales de texto en lao.
- Clasificacion de secuencias y tareas derivadas de encoder (si se anade cabeza), segun el uso tipico de ModernBERT.
- Soporte multilingue limitado: la model card advierte que puede no rendir bien en otros idiomas porque se eliminaron tokens no frecuentes en lao.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion de textos en lao: usar las representaciones del encoder para tareas de moderacion, deteccion de spam o categorizacion de documentos en lao con un modelo de 48 millones de parametros que cabe en CPU.
- Busqueda semantica y recuperacion en lao: generar embeddings con feature-extraction para indexar y recuperar documentos en lao con baja latencia y bajo coste de memoria.
- Relleno de huecos y correccion asistida: emplear la cabeza fill-mask para sugerir palabras enmascaradas en herramientas de edicion o autocompletado en lao.
- Analisis de sentimiento y encuestas: fine-tuning ligero sobre el encoder para procesar respuestas abiertas en lao en entornos con recursos limitados.
- Despliegue en edge o contenedores pequenos: el repositorio de 0,2 GB y los 48 millones de parametros permiten servir el modelo en dispositivos con poca RAM o en funciones serverless.
- Preprocesamiento en pipelines de NLP en lao: usar el modelo como extractor de caracteristicas dentro de un pipeline mayor (NER, clustering, deduplicacion) donde el coste por inferencia es critico.
- Investigacion sobre trimming de vocabularios: servir como referencia reproducible para estudiar el impacto del recorte de vocabulario en un idioma de bajos recursos como el lao.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB para los pesos (48,5 millones de parametros), mas el overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16 el modelo ocupa alrededor de 0,1 GB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer y en dispositivos edge con RAM modesta.
- Opciones de despliegue: transformers (libreria declarada), y en principio exportable a ONNX o ejecutable con infraestructura de inferencia estandar de encoders; no se detallan integraciones especificas como vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-lao-16384 | 48.481.152 | 16.384 | lao | MIT | Version recortada de mmBERT-small |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | multilingue | no disponible en la informacion | Modelo base original |
| Otros encoders multilingues (p. ej. familia XLM-R o mBERT) | no disponible | no disponible | multilingue | no disponible | Alternativas de la misma categoria, sin datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en lao, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si puede producir predicciones de fill-mask poco fiables fuera del dominio de lao.
- No se dispone de datos sobre sesgos del modelo base ni sobre evaluaciones de sesgo en lao.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la informacion proporcionada.
- El modelo tiene muy poca traccion (29 descargas, 0 likes) y no se han publicado benchmarks que validen la afirmacion de rendimiento similar al original.
- La longitud de contexto no esta documentada en la informacion disponible; el sufijo 16384 del nombre corresponde al tamano de vocabulario, no al contexto.
- Uso previsto como encoder (fill-mask, feature-extraction); no es un modelo generativo de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-lao-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
