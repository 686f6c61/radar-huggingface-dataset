# alphaedge-ai/mmBERT-small-khm-16384

## Resumen

mmBERT-small-khm-16384 es una version recortada (trimmed) del modelo encoder multilingue jhu-clsp/mmBERT-small, especializada en el idioma jemer (khm, Khmer). El autor del derivado es alphaedge-ai, que aplica la tecnica de trimming de vocabulario para reducir el tokenizador de 256.000 a 16.384 tokens, eliminando los tokens poco frecuentes en jemer. El resultado es un modelo un 65,49% mas pequeno en parametros (48,48 millones frente a 140,49 millones) y con una huella de memoria mucho menor.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye para tareas de feature extraction y fill-mask en jemer. Su relevancia practica radica en que permite desplegar un encoder multilingue de calidad en entornos con recursos limitados cuando solo se necesita procesar texto en jemer, reduciendo el coste de almacenamiento y de computo asociado a un vocabulario de 256.000 tokens.

La reduccion de vocabulario implica que el modelo puede degradarse en otros idiomas distintos del jemer, ya que los tokens no frecuentes en el idioma objetivo fueron eliminados. El modelo se publica bajo licencia MIT y con formato safetensors compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). La innovacion principal de este derivado no esta en el entrenamiento desde cero, sino en la reduccion del vocabulario mediante la tecnica de trimming documentada por Hugging Face.

El proceso de trimming se realizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes en jemer. El vocabulario se recorto de 256.000 a 16.384 tokens (una reduccion del 93,60%), lo que se traduce en una reduccion del 65,49% en el numero total de parametros del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico un reentrenamiento posterior al recorte del vocabulario.

## Capacidades

- Generacion de representaciones (embeddings) para texto en jemer mediante feature extraction.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Procesamiento de texto en jemer como idioma principal.
- Compatibilidad con la libreria transformers y con endpoints de Hugging Face.
- No se documentan capacidades de generacion de texto autoregresiva, tool calling, agentes, vision ni audio.

## Casos de uso

- Clasificacion de texto en jemer: el modelo puede utilizarse como encoder para extraer embeddings y alimentar un clasificador de sentimiento, spam o categoria de documentos en jemer, aprovechando su reducido tamano para despliegues en produccion.
- Busqueda semantica en jemer: los embeddings generados permiten construir indices vectoriales para recuperacion de informacion en corpus en jemer con un coste de memoria inferior al del modelo original.
- Relleno de mascaras en edicion asistida: la tarea fill-mask permite sugerir palabras enmascaradas en textos en jemer, util en herramientas de correccion o autocompletado.
- Sistemas de moderacion de contenido: como encoder ligero, puede integrarse en pipelines de filtrado de contenido en jemer con requisitos de latencia bajos.
- Extraccion de caracteristicas para downstream tasks: sirve como backbone congelado o ajustado finamente para tareas de NER, analisis de opinion o similar en jemer.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,2 GB en el repositorio, es adecuado para servidores con poca memoria o para inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 48,48 millones de parametros en precision completa (fp32), el peso ocupa aproximadamente 0,19 GB; en fp16 aproximadamente 0,1 GB. La VRAM total dependera del tamano de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), endpoints de Hugging Face; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-khm-16384 | 48,48 M | no disponible | jemer | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140,49 M | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| Modelos encoder especializados en jemer | no disponible | no disponible | jemer | no disponible | no disponible |

## Limitaciones y advertencias

- La reduccion de vocabulario a 16.384 tokens puede degradar el rendimiento en idiomas distintos del jemer, ya que se eliminaron tokens poco frecuentes en el idioma objetivo.
- No se han publicado benchmarks que validen el rendimiento del modelo recortado frente al original.
- El modelo es un encoder para feature extraction y fill-mask; no genera texto de forma autoregresiva.
- Riesgo de alucinacion no aplica directamente a tareas de embedding, pero la calidad de las representaciones puede verse afectada por el recorte de vocabulario.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-small, no disponible en la informacion proporcionada.
- El numero de descargas (27) y likes (0) indica que es un modelo reciente con poca validacion comunitaria.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-khm-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
