# alphaedge-ai/mmBERT-base-epo-16384

## Resumen

mmBERT-base-epo-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, especializada en esperanto. El recorte se ha realizado mediante reduccion del vocabulario: se ha pasado de 256.000 tokens a 16.384, eliminando los tokens poco frecuentes en esperanto. El resultado es un modelo un 59,96 % mas pequeno en parametros (122.914.560 frente a 306.939.648) y con una huella de memoria mucho menor, manteniendo la arquitectura ModernBERT original.

El modelo esta pensado para tareas de representacion de texto (feature-extraction) y fill-mask en esperanto, no como modelo generativo. Su principal atractivo es que permite desplegar un encoder multilingue de calidad en entornos con recursos limitados cuando solo se necesita procesar esperanto, a costa de perder cobertura en otros idiomas.

La relevancia actual radica en que el recorte de vocabulario es una tecnica sencilla y reproducible para reducir el coste de inferencia y almacenamiento de encoders grandes, y este modelo sirve como ejemplo practico aplicado a un idioma de bajos recursos como el esperanto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized en los metadatos del Hub) |
| Idiomas soportados | esperanto (eo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha reentrenado desde cero: la adaptacion consiste en reducir el vocabulario del tokenizer de 256.000 a 16.384 tokens y recortar las filas correspondientes de la matriz de embeddings, lo que explica la reduccion del 59,96 % en parametros.

El proceso de seleccion de tokens se realizo con 200.000 textos del dataset lbourdois/fineweb-2-trimming, que se usaron para identificar los tokens mas frecuentes en esperanto. No se dispone de informacion sobre el numero de tokens de entrenamiento original de mmBERT ni sobre si hubo fases de RLHF o DPO (los encoders de este tipo no suelen usarlas). La innovacion tecnica destacable es precisamente el metodo de trimming, documentado en el blog de Hugging Face "Introduction to Trimming".

## Capacidades

- Generacion de embeddings de texto para esperanto (feature-extraction), util para busqueda semantica, clustering y clasificacion.
- Relleno de mascaras (fill-mask), la tarea declarada en el pipeline del modelo.
- Codificacion contextual de frases y documentos en esperanto.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se ha documentado soporte de tool calling ni de agentes.
- Capacidad multilingue muy limitada: al haberse eliminado los tokens no frecuentes en esperanto, el rendimiento en otros idiomas se degrada notablemente.
- No se ha documentado modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Busqueda semantica en corpus en esperanto: el modelo genera embeddings que pueden indexarse en una base vectorial para recuperar documentos por similitud, con un coste de memoria muy inferior al del mmBERT original.
- Clasificacion de textos en esperanto: fine-tuning ligero de la cabeza de clasificacion sobre el encoder para tareas como deteccion de spam o categorizacion de articulos.
- Rellenado de huecos en herramientas linguisticas: el pipeline fill-mask permite sugerir palabras en ejercicios o correctores para la comunidad esperantista.
- Sistemas de recomendacion de contenido: embeddings de articulos o publicaciones en esperanto para calcular similitud entre elementos.
- Deduplicacion y agrupamiento de documentos: clustering de un corpus en esperanto usando los embeddings del modelo, reduciendo el espacio de almacenamiento frente al modelo completo.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,5 GB en el repositorio, puede ejecutarse en CPU o en GPUs de gama baja para servicios de procesamiento de texto en esperanto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parametros), mas el overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), y en principio compatible con servidores de inferencia que soporten ModernBERT (vLLM, TGI) aunque no se ha verificado en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-epo-16384 | 122.914.560 | no disponible | esperanto | MIT | Version recortada del mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | no disponible | multilingue | no disponible en la informacion | Modelo original, vocabulario de 256.000 tokens |
| Otros encoders para esperanto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en esperanto, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- Al ser un encoder y no un modelo generativo, no sirve para tareas de generacion de texto ni de chat.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si puede producir predicciones de fill-mask poco fiables en contextos especializados.
- La licencia MIT permite uso comercial sin restricciones significativas, aunque conviene revisar la licencia del modelo base jhu-clsp/mmBERT-base, que no se detalla en la informacion proporcionada.
- No se han publicado benchmarks que validen la calidad tras el recorte; el autor indica que "deberia rendir de forma similar" al original, pero no lo demuestra con numeros.
- El modelo tiene muy pocas descargas (28) y ningun like, lo que sugiere una validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-epo-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
