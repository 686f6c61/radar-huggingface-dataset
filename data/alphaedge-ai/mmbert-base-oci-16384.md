# alphaedge-ai/mmBERT-base-oci-16384

## Resumen

mmBERT-base-oci-16384 es una version reducida por vocabulario del modelo codificador multilingue jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y especializada en el idioma occitano (codigo ISO `oc`). Se ha obtenido aplicando la tecnica de trimming, que elimina del vocabulario los tokens poco frecuentes en el idioma objetivo y reindexa las matrices de embeddings y de salida, lo que reduce el modelo un 59,96 % en parametros (de 306.939.648 a 122.914.560) y el vocabulario un 93,60 % (de 256.000 a 16.384 tokens).

El modelo mantiene la arquitectura ModernBERT del original y esta pensado para tareas de extraccion de caracteristicas y fill-mask en occitano, con una huella de memoria mucho menor (repositorio de 0,5 GB) que facilita el despliegue en entornos con recursos limitados. Su relevancia radica en que demuestra como adaptar un codificador multilingue de gran vocabulario a una lengua de bajos recursos sin reentrenar desde cero, manteniendo un rendimiento cercano al original segun el autor.

Al estar especializado en occitano, el modelo no es adecuado para otras lenguas: los tokens no frecuentes en el idioma seleccionado fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base_model jhu-clsp/mmBERT-base) |
| Parametros totales | 122.914.560 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica relacion "quantized" con el modelo base por reduccion de vocabulario) |
| Idiomas soportados | occitano (oc) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 256.000) |
| Pipeline | fill-mask / feature-extraction |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un codificador transformer multilingue presentado en el articulo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). No se ha realizado un reentrenamiento completo: la adaptacion consiste en un trimming de vocabulario guiado por frecuencia de tokens en occitano, que recorta las matrices de embedding y de proyeccion de salida a 16.384 entradas y reindexa los identificadores.

El proceso de minado de tokens se realizo sobre 70.426 textos del conjunto de datos lbourdois/fineweb-2-trimming. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset original ni si hubo fases de RLHF o DPO (en un codificador de este tipo no es habitual). Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio procedimiento de trimming descrito en el blog de Hugging Face "Introduction to Trimming".

## Capacidades

- Generacion de representaciones contextuales (feature-extraction) para texto en occitano.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Clasificacion de secuencias y tareas de comprension derivadas mediante fine-tuning.
- Busqueda semantica y similitud entre frases en occitano.
- Procesamiento de texto en occitano con un vocabulario compacto de 16.384 tokens.
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de documentos en occitano: el modelo puede afinarse para tareas de moderacion, etiquetado tematico o deteccion de spam en corpus occitanos, aprovechando su vocabulario especializado y su menor huella de memoria.
- Busqueda semantica en colecciones occitanas: generar embeddings de frases y documentos para sistemas de recuperacion de informacion en bibliotecas digitales o archivos en lengua occitana.
- Relleno de huecos para herramientas linguisticas: usar la cabeza fill-mask para sugerir palabras en correctores ortograficos o ejercicios de lengua.
- Analisis de sentimiento y opinion en resenas occitanas: fine-tuning sobre un conjunto etiquetado para monitorizar opiniones en plataformas locales.
- Extraccion de caracteristicas para pipelines de NLP de bajos recursos: integrar el modelo como encoder en sistemas de NER o analisis sintactico para occitano, donde los modelos multilingues grandes resultan sobredimensionados.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB en el repositorio y 122,9 M de parametros, es viable en CPU o en GPU consumer para inferencia por lotes de embeddings.
- Investigacion sobre trimming de vocabulario: servir como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma que el modelo "deberia rendir de forma similar al original" con 16.384 tokens, pero no se aportan metricas cuantitativas (MMLU, GLUE, evaluaciones en occitano, etc.) que lo confirmen.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parametros x 4 bytes), mas el overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en GPU de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre; tambien es viable en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y en general cualquier runtime compatible con safetensors; no se documentan recetas especificas para vLLM, llama.cpp, Ollama ni TGI (al ser un encoder, vLLM/TGI no son el objetivo tipico).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-oci-16384 | 122.914.560 | 16.384 | occitano | MIT | Version trimmed del mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingue | no disponible en la informacion | Modelo base original, mayor huella |
| Otros encoders multilingues (p. ej. XLM-R base) | no disponible en la informacion | no disponible | multilingue | no disponible | Alternativa generica, sin especializacion en occitano |

La comparativa se limita al modelo base y a encoders multilingues genericos; no se dispone de datos de rendimiento comparado en occitano.

## Limitaciones y advertencias

- Especializacion estricta en occitano: el rendimiento en otras lenguas sera degradado porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Riesgo de alucinacion en tareas generativas: al ser un encoder de fill-mask, no es un modelo de generacion libre y las predicciones de tokens enmascarados pueden ser incorrectas fuera de contexto.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de que el rendimiento se mantenga respecto al original.
- Longitud de contexto no documentada en la informacion disponible; conviene consultar la model card del modelo base para conocer el limite real.
- Sesgos: no se documentan analisis de sesgos; al derivar de un corpus web (fineweb-2), puede heredar sesgos del mismo.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no aparece en la informacion proporcionada.
- Uso en produccion: al ser un modelo con pocas descargas (27) y sin validacion externa, se recomienda evaluarlo en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-oci-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Articulo mmBERT: https://arxiv.org/abs/2509.06888
