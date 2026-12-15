# alphaedge-ai/mmBERT-small-lat-32768

## Resumen

mmBERT-small-lat-32768 es una version recortada (trimmed) del modelo de codificacion jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai. El modelo original es un encoder moderno multilingue de la familia ModernBERT, y en esta variante se ha reducido el vocabulario de 256.000 a 32.768 tokens para optimizarlo en latin, lo que disminuye el tamano total de 140.493.696 a 54.772.608 parametros (un 61,01% menos) y reduce el repositorio a 0,2 GB.

El modelo se distribuye con licencia MIT y pipeline de fill-mask, aunque su uso principal es la extraccion de caracteristicas (feature-extraction) mediante embeddings. La reduccion de vocabulario se realizo con el metodo de trimming sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. Es relevante para quienes necesitan un encoder ligero para latin con menor huella de memoria, aunque pierde cobertura en otros idiomas al haberse eliminado tokens poco frecuentes en la seleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; relacion base_model:quantized) |
| Idiomas soportados | latin (la) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT descrita en el paper arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). La innovacion de esta variante no es arquitectonica sino de tokenizacion: se aplica trimming, una tecnica que reduce el vocabulario eliminando los tokens menos relevantes para el idioma objetivo y ajustando las matrices de embedding y de salida en consecuencia.

El proceso de minado utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens a conservar. El vocabulario resultante es de 32.768 tokens frente a los 256.000 originales (reduccion del 87,20%). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si se aplicaron tecnicas de RLHF o DPO, ya que el modelo es un encoder y no un modelo generativo.

## Capacidades

- Extraccion de caracteristicas y generacion de embeddings de texto en latin.
- Relleno de mascaras (fill-mask) como tarea de pipeline declarada.
- Codificacion de texto para tareas downstream de clasificacion, similitud semantica y recuperacion.
- Compatible con la libreria transformers y con endpoints del Hub.
- No soporta generacion autoregresiva, tool calling ni razonamiento multi-paso, al ser un encoder.
- Capacidad multilingue limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del latin puede degradarse.

## Casos de uso

- Clasificacion de textos en latin: el modelo genera embeddings que pueden alimentar un clasificador ligero para categorizar documentos historicos o filologicos en latin con una huella de memoria reducida.
- Busqueda semantica en corpus latinos: los embeddings permiten construir indices vectoriales para recuperacion de pasajes en textos clasicos, con un coste de almacenamiento menor gracias a los 54,7 millones de parametros.
- Relleno de huecos en ediciones criticas: la tarea fill-mask permite sugerir tokens faltantes en fragmentos de texto latino, util en proyectos de transcripcion y restauracion.
- Similitud entre documentos: comparar la cercania semantica entre pasajes latinos para tareas de deduplicacion o agrupacion en archivos digitales.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB en el repositorio, puede ejecutarse en CPU o en GPUs de gama baja para servicios de inferencia de embeddings.
- Integracion en pipelines de NLP historico: servir como encoder base para tareas de etiquetado morfologico o analisis sintactico sobre latin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (54,7 millones de parametros, aproximadamente 0,22 GB en fp32); en fp16 o int8 el consumo es aun menor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel y AutoTokenizer), endpoints del Hub; no se indica compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-lat-32768 | 54.772.608 | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | no disponible | no disponible | Hugging Face |
| jhu-clsp/mmBERT | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La variante recortada reduce un 61,01% los parametros respecto al modelo base, a costa de perder cobertura en idiomas distintos del latin.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en latin, por lo que el rendimiento puede degradarse en otros idiomas.
- Al ser un encoder, no genera texto libre ni soporta razonamiento multi-paso ni tool calling.
- Riesgo de alucinacion en tareas fill-mask: las predicciones de tokens son probabilisticas y pueden ser incorrectas, especialmente en contextos especializados.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small.
- No se dispone de datos sobre sesgos, longitud de contexto ni benchmarks, lo que limita la evaluacion previa a produccion.
- El modelo tiene 26 descargas y 0 likes en el Hub, por lo que su validacion por la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-lat-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
