# alphaedge-ai/mmBERT-base-ces-16384

## Resumen

mmBERT-base-ces-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, publicada por alphaedge-ai y optimizada exclusivamente para checo (cs). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 16.384, lo que rebaja el numero de parametros de 306.939.648 a 122.914.560 (un 59,96 % menos) y el peso del repositorio a 0,5 GB en safetensors.

El modelo hereda la arquitectura ModernBERT del modelo base: un encoder transformer con atencion de longitud variable y contexto extendido, orientado a tareas de extraccion de caracteristicas y fill-mask. Su interes practico reside en que permite desplegar un encoder multilingue moderno en entornos con memoria muy limitada, a costa de perder cobertura lexica fuera del checo.

La ficha se apoya en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks especificos para esta variante recortada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun el sufijo del nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | checo (cs) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 256.000 del original) |
| Modelo base | jhu-clsp/mmBERT-base |
| Pipeline | fill-mask / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, derivado de jhu-clsp/mmBERT-base, un encoder multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora atencion con rotacion posicional y soporte de contexto largo, lo que lo hace adecuado para tareas de comprension y representacion de texto.

La variante aqui descrita no se ha reentrenado desde cero: se ha aplicado la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings del encoder. Para seleccionar los tokens que se conservan se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientados al checo. El resultado es un modelo con un 93,60 % menos de vocabulario y un 59,96 % menos de parametros, que conserva el resto de pesos del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento original ni sobre si se aplico RLHF o DPO (en encoders de este tipo no es habitual).

## Capacidades

- Extraccion de caracteristicas (embeddings) para texto en checo, util para similitud semantica, recuperacion y clasificacion.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Comprension de contexto largo gracias a la ventana de 16.384 tokens heredada de la arquitectura ModernBERT.
- Representaciones densas adecuadas para tareas downstream (clasificacion, NER, reranking) mediante fine-tuning.
- No es un modelo generativo: no soporta generacion de texto libre, tool calling ni razonamiento multi-paso.
- Capacidad multilingue muy limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del checo sera pobre.

## Casos de uso

- Clasificacion de documentos en checo: usar los embeddings del modelo como entrada a un clasificador ligero (regresion logistica o una cabeza entrenada) para categorizar noticias, tickets o correos; el bajo tamano del modelo permite ejecutarlo en CPU.
- Busqueda semantica y recuperacion (RAG) en corpus checos: generar embeddings de fragmentos y consultas con el modelo y almacenarlos en un indice vectorial; la ventana de 16.384 tokens permite indexar documentos largos sin trocear en exceso.
- Reranking de resultados de busqueda: puntuar pares consulta-documento en checo con la salida del encoder y reordenar los candidatos de un motor de busqueda lexico.
- Extraccion de entidades nombradas (NER): hacer fine-tuning de una cabeza de clasificacion de tokens sobre las representaciones del modelo para detectar personas, organizaciones y lugares en textos checos.
- Deteccion de similitud y deduplicacion: comparar embeddings de articulos o registros para identificar duplicados o contenido casi identico en bases de datos checas.
- Relleno de texto en herramientas de edicion: usar la tarea fill-mask para sugerir palabras enmascaradas en correctores o asistentes de redaccion en checo.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en safetensors, el modelo cabe en instancias pequenas o en dispositivos edge para tareas de inferencia de embeddings en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" para checo, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parametros), mas memoria para activaciones segun la longitud de secuencia.
- En fp16/bf16: alrededor de 0,25 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y en principio cualquier runtime compatible con safetensors; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama (orientados a modelos generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-ces-16384 | 122,9 M | 16.384 | 16.384 (segun nombre) | cs | MIT |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | no disponible en la informacion | multilingue | no disponible en la informacion |
| Otros encoders checos (p. ej. variantes de mBERT o XLM-R) | no disponible | no disponible | no disponible | cs / multilingue | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de alternativas equivalentes.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en checo; el rendimiento en otros idiomas sera significativamente peor que el del modelo base.
- No es un modelo generativo: no debe usarse para chat, generacion de codigo ni tareas de razonamiento.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las predicciones fill-mask y los embeddings pueden reflejar sesgos presentes en los datos de entrenamiento originales.
- La longitud de contexto de 16.384 tokens se deduce del nombre del modelo y no esta confirmada explicitamente en la model card.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-base, no indicada en la informacion disponible.
- El modelo tiene muy pocas descargas (24) y ningun like en el momento de la consulta, lo que sugiere una validacion comunitaria escasa.
- No se han publicado benchmarks que confirmen el rendimiento tras el trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-ces-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
