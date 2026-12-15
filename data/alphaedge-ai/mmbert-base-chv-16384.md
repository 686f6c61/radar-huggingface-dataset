# alphaedge-ai/mmBERT-base-chv-16384

## Resumen

mmBERT-base-chv-16384 es una versión podada (trimmed) por vocabulario del codificador multilingüe jhu-clsp/mmBERT-base, publicada por alphaedge-ai y optimizada para el idioma chuvasio (código ISO `cv`). Mediante la técnica de trimming de Hugging Face, se reduce el vocabulario original de 256.000 tokens a 16.384 tokens (una reducción del 93,60%), lo que rebaja el tamaño del modelo de 306.939.648 a 122.914.560 parámetros, un 59,96% menos.

El modelo mantiene la arquitectura ModernBERT del original y está pensado para tareas de extracción de características (feature-extraction) y fill-mask en chuvasio, con una huella de memoria mucho menor que el modelo base. Es relevante para despliegues en entornos con recursos limitados que necesiten procesamiento de texto en esta lengua minoritaria de la familia túrquica, aunque su rendimiento en otros idiomas se degrada al haberse eliminado los tokens poco frecuentes en chuvasio.

El repositorio ocupa 0,5 GB y se distribuye en formato safetensors bajo licencia MIT, con compatibilidad con endpoints de inferencia y la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized en los metadatos) |
| Idiomas soportados | cv (chuvasio) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un codificador multilingüe basado en ModernBERT descrito en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). La innovación principal de esta versión concreta no está en la arquitectura, sino en el proceso de trimming: se minaron 77.005 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el chuvasio y eliminar del vocabulario los 239.616 tokens restantes, reduciendo el vocabulario de 256.000 a 16.384 entradas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo fases de RLHF o DPO. El modelo base mmBERT incorpora aprendizaje de idiomas con annealing, pero no se detallan los hiperparámetros específicos de este proceso en la información disponible.

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales de texto en chuvasio.
- Relleno de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Procesamiento de texto en chuvasio con un vocabulario especializado de 16.384 tokens.
- Compatibilidad con la librería transformers mediante AutoModel y AutoTokenizer.
- Compatible con endpoints de inferencia del Hub.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de textos en chuvasio: el modelo genera embeddings contextuales que pueden alimentar clasificadores de noticias, reseñas o documentos administrativos en esta lengua, aprovechando su vocabulario especializado y su menor huella de memoria.
- Búsqueda semántica en corpus chuvasios: los embeddings del modelo permiten indexar y recuperar documentos por similitud semántica en aplicaciones de recuperación de información para lenguas minoritarias.
- Relleno de máscaras para corrección o autocompletado: la tarea fill-mask nativa permite sugerir tokens faltantes en textos chuvasios, útil en herramientas de edición o asistencia ortográfica.
- Análisis de sentimiento y moderación de contenido: con un fine-tuning ligero sobre las representaciones del encoder, se pueden construir clasificadores de toxicidad o sentimiento para plataformas que sirvan contenido en chuvasio.
- Extracción de entidades nombradas (NER): el modelo sirve como base para etiquetado de secuencias en documentos chuvasios, con la ventaja de un checkpoint de 0,5 GB desplegable en infraestructura modesta.
- Investigación lingüística computacional: el modelo facilita estudios de similitud léxica, análisis de vocabulario y experimentos de probing sobre representaciones en una lengua túrquica con pocos recursos.
- Despliegue en entornos con recursos limitados: al ser un 59,96% más pequeño que el original, es adecuado para servir embeddings en CPUs o GPUs de gama baja donde mmBERT-base completo no cabría con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB para los pesos (122,9 M de parámetros); en FP16/BF16 alrededor de 0,25 GB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para su tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas de baja latencia.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), endpoints de inferencia del Hub; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, aunque al ser un encoder ModernBERT podría servirse con TGI o infraestructura de embeddings estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-chv-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos trimmed de mmBERT-base | no disponible | no disponible | no disponible | no disponible | Hugging Face (familia trimming) |

La comparativa principal es frente al modelo base jhu-clsp/mmBERT-base: esta versión reduce parámetros un 59,96% y vocabulario un 93,60%, a costa de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo ni de otros modelos específicos para chuvasio en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para chuvasio; el rendimiento en otros idiomas se degrada porque se eliminaron los tokens no frecuentes en la lengua seleccionada.
- Riesgo de alucinación y errores en fill-mask cuando el contexto contiene tokens fuera del vocabulario reducido.
- No se han publicado benchmarks que validen la calidad de las representaciones tras el trimming.
- La longitud de contexto no está documentada; no debe asumirse la del modelo base sin verificación.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de trimming por si imponen restricciones adicionales.
- El modelo es un encoder (no generativo): no sirve para tareas de generación de texto libre, tool calling ni razonamiento multi-paso.
- El repositorio tiene pocas descargas (24) y ningún like, lo que indica un modelo reciente y poco validado por la comunidad.
- Aunque los metadatos indican una relación "quantized" con el modelo base, no se detallan los esquemas de cuantización aplicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-chv-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
