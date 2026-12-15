# alphaedge-ai/mmBERT-small-afr-16384

## Resumen

mmBERT-small-afr-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-small, especializada en afrikaans y publicada por alphaedge-ai. El modelo reduce el vocabulario original de 256.000 tokens a 16.384, lo que disminuye el numero de parametros de 140.493.696 a 48.481.152 (un 65,49% menos) y el tamano del repositorio a 0,2 GB. La operacion de trimming elimina los tokens poco frecuentes en afrikaans, de modo que el modelo conserva la arquitectura y el comportamiento del original para ese idioma con una huella de memoria mucho menor.

La relevancia practica esta en el despliegue: un encoder de 48 millones de parametros con contexto de 16.384 tokens (segun el sufijo del nombre) cabe en CPU y en GPU de gama baja, lo que facilita tareas de extraccion de caracteristicas, fill-mask y clasificacion en entornos con recursos limitados. El modelo se distribuye bajo licencia MIT, en formato safetensors y con integracion directa en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, segun tag `modernbert`) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | af (afrikaans) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer multilingue presentado en el paper arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). No se ha entrenado desde cero: es una version cuantizada/recortada del modelo base, con relacion `base_model_relation: quantized` en los metadatos del Hub.

El proceso de trimming consistio en reducir el vocabulario de 256.000 a 16.384 tokens mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. Segun la model card, el modelo recortado deberia comportarse de forma similar al original en afrikaans, pero puede degradarse en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) y generacion de embeddings de texto en afrikaans.
- Relleno de mascaras (fill-mask), pipeline declarado en el Hub.
- Clasificacion de texto y tareas de comprension encoder-only (sentiment analysis, NER, similarity) mediante fine-tuning.
- Procesamiento de secuencias largas gracias a la ventana de contexto de 16.384 tokens indicada en el nombre.
- No soporta generacion autoregresiva, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo causal.
- Capacidades multilingues limitadas al afrikaans; el resto de idiomas del modelo base pueden degradarse tras el recorte.

## Casos de uso

- Busqueda semantica en afrikaans: generar embeddings de documentos y consultas con el modelo y almacenarlos en una base vectorial para recuperacion por similitud, aprovechando el bajo coste de inferencia de 48 millones de parametros.
- Clasificacion de textos largos: con 16.384 tokens de contexto se pueden clasificar articulos, contratos o informes completos en una sola pasada sin truncar.
- Relleno de mascaras y correccion asistida: usar el pipeline fill-mask para sugerir palabras en herramientas de escritura en afrikaans.
- Moderacion de contenido: fine-tuning ligero sobre el encoder para detectar spam o contenido toxico en afrikaans, desplegable en CPU.
- Extraccion de entidades nombradas (NER): ajustar el modelo para identificar personas, organizaciones y lugares en corpus en afrikaans, con inferencia en lotes sobre GPU consumer.
- Sistemas de recomendacion de contenido: calcular embeddings de titulos y descripciones para similitud entre items, con latencia baja y memoria reducida.
- Analisis de resenas y encuestas: clasificacion de sentimiento en afrikaans en pipelines de procesamiento por lotes donde el coste por token es critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar" al original en afrikaans, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB de pesos (48,5 millones de parametros x 4 bytes); en fp16/bf16, unos 0,1 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes se puede usar cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: transformers (libreria declarada), y en general cualquier runtime compatible con safetensors (ONNX Runtime, Text Embeddings Inference para embeddings, etc.). No se menciona soporte nativo de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-afr-16384 | 48,5 M | 16.384 (segun nombre) | af | MIT | Version recortada de mmBERT-small |
| jhu-clsp/mmBERT-small | 140,5 M | no disponible en la informacion | multilingue | no disponible en la informacion | Modelo base original, vocabulario de 256.000 tokens |
| Otros encoders para afrikaans | no disponible | no disponible | af | no disponible | No se dispone de datos comparables en la informacion |

La ventaja principal frente al modelo base es el menor tamano (65,49% menos parametros) y un vocabulario 93,60% menor, a costa de perder cobertura multilingue.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en idiomas distintos del afrikaans; no usar como encoder multilingue general.
- Riesgo de alucinacion no aplica en sentido generativo, pero el modelo puede producir predicciones de fill-mask poco fiables en dominios especializados.
- La longitud de contexto de 16.384 tokens se deduce del nombre del modelo y no esta confirmada explicitamente en la model card.
- No se han publicado benchmarks que validen la equivalencia de rendimiento con el modelo base.
- Licencia MIT: permite uso comercial con atribucion; revisar los terminos del modelo base jhu-clsp/mmBERT-small por si imponen condiciones adicionales.
- Modelo con muy pocas descargas (30) y sin likes: no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-afr-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
