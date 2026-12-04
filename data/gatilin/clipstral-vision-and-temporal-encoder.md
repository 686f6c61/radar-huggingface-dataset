# gatilin/clipstral-vision-and-temporal-encoder

## Resumen

Clipstral vision and temporal encoder es un paquete de investigacion publicado por el usuario gatilin que extrae y aisla los componentes visuales del modelo Mistral Multimodal Embed 1B de Mistral AI. Concretamente, contiene los 222 tensores del codificador de vision y los 66 tensores del codificador temporal, preservando los nombres y valores originales en BF16 de la revision fijada del modelo base. No es un modelo entrenado de nuevo, sino una extraccion quirurgica de un submodulo de un sistema multimodal mayor.

El objetivo es facilitar el estudio y la reutilizacion del codificador visual (un ViT de 24 capas, anchura 1024 y 8 cabezas) y del transformador temporal (cuatro capas y ocho cabezas) de forma independiente, sin arrastrar el codificador de texto ni el sistema completo de recuperacion multimodal. Esto resulta util para investigadores que quieran analizar o reutilizar estas piezas en pipelines propios de embeddings de imagen y video.

El paquete pesa 0,9 GB, suma 458.937.344 parametros y se distribuye con licencia Apache-2.0, la misma del modelo base. Es relevante ahora porque permite experimentar con los componentes visuales de un modelo multimodal reciente de Mistral sin necesidad de cargar el sistema completo, aunque su validacion se limita a pruebas en CPU con imagenes COCO y una secuencia sintetica de dos fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (codificador visual) + transformador temporal, extraidos de Mistral Multimodal Embed 1B |
| Parametros totales | 458.937.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete contiene dos submodulos. El codificador visual es un ViT de 24 capas, anchura 1024 y 8 cabezas de atencion, e incluye la proyeccion de merge y de embedding. El codificador temporal es un transformador de cuatro capas y ocho cabezas que procesa secuencias de fotogramas preprocesados. Ambos se han extraido del checkpoint de Mistral Multimodal Embed 1B en la revision 4d0e936674cff0439f1727058fcf98fc15066090, conservando los nombres y valores BF16 originales.

No se ha realizado ningun entrenamiento adicional: se trata de una extraccion de pesos. El autor verifico la integridad de los rangos descargados mediante hash y comparacion con la metadata del espejo oficial en ModelScope, aunque reconoce que no descargo ni verifico de forma independiente el shard completo original de 2,48 GB. La validacion incluida comprueba la carga estricta de las clases nativas, la generacion de embeddings L2-normalizados para dos imagenes reales de COCO y la ruta de caracteristicas de video con una secuencia sintetica de dos fotogramas. Tambien se verifico que la atencion explicita coincide con SDPA en las capas visuales 0, 12 y 23 y en las temporales 0 y 3.

## Capacidades

- Generacion de embeddings de imagen L2-normalizados mediante el metodo image(pixels).
- Extraccion de caracteristicas de video para un unico clip de fotogramas preprocesados mediante el metodo video(frames).
- Codificacion visual basada en un ViT de 24 capas con proyeccion de merge y embedding incluida.
- Codificacion temporal mediante un transformador de cuatro capas para secuencias de fotogramas.
- No incluye codificador de texto ni ranking de recuperacion multimodal.
- No incluye tool calling, function calling ni capacidades de agente.
- No incluye modo thinking, vision generativa ni audio.
- El preprocesamiento de imagenes y la seleccion de fotogramas corren a cargo del usuario.

## Casos de uso

- Analisis academico del codificador visual de Mistral Multimodal Embed 1B: permite cargar solo el ViT y estudiar sus representaciones internas sin el resto del sistema multimodal.
- Extraccion de embeddings de imagen para busqueda por similitud: el metodo image(pixels) devuelve vectores L2-normalizados que pueden indexarse en una base vectorial para recuperacion visual.
- Prototipado de pipelines de video: el codificador temporal permite generar caracteristicas de un clip corto de fotogramas preprocesados para tareas de clasificacion o recuperacion de video.
- Investigacion en destilacion o adaptacion de submodulos: al estar aislados y con licencia Apache-2.0, los componentes pueden reutilizarse como inicializacion en experimentos propios.
- Comparacion de arquitecturas ViT y temporales: util para estudios que contrasten el diseno de Mistral con otros codificadores visuales.
- Construccion de sistemas de recuperacion multimodal personalizados: combinando estos embeddings visuales con un codificador de texto propio para montar un pipeline de busqueda imagen-texto a medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La validacion incluida se limita a pruebas funcionales de carga y generacion de embeddings, sin metricas de recuperacion ni de rendimiento aguas abajo.

## Requisitos de hardware

- VRAM estimada: al tratarse de 458,9 millones de parametros en BF16, los pesos ocupan aproximadamente 0,9 GB; en FP32 serian unos 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para inferencia en BF16 o FP32.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: el paquete se carga mediante component.load_model(snapshot_path) anadiendo el directorio del snapshot a sys.path; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la validacion se realizo en CPU en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clipstral vision and temporal encoder (este) | 458,9 M | no disponible | Apache-2.0 | Hugging Face |
| Mistral Multimodal Embed 1B (modelo base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| CLIP ViT-L/14 | ~428 M | 77 tokens de texto | MIT (variante OpenAI) | Hugging Face |
| SigLIP ViT-SO400M | ~877 M | no disponible | Apache-2.0 | Hugging Face |

La comparacion con CLIP y SigLIP es orientativa por categoria (codificadores visuales para embeddings); no se dispone de datos de rendimiento de este paquete que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo completo: carece de codificador de texto y de sistema de recuperacion, por lo que no puede usarse directamente para busqueda imagen-texto.
- La validacion se limita a dos imagenes COCO y una secuencia sintetica de dos fotogramas; no se ha probado con video real ni con datos aguas abajo.
- El autor no verifico de forma independiente el shard completo original de 2,48 GB, solo los rangos descargados.
- El preprocesamiento de imagenes y la seleccion de fotogramas son responsabilidad del usuario, lo que puede introducir inconsistencias respecto al modelo original.
- Al ser una extraccion de pesos de un modelo de investigacion, no hay garantias de mantenimiento ni soporte.
- Riesgo de sesgos heredados del modelo base Mistral Multimodal Embed 1B, no documentados en esta ficha.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero los embeddings pueden reflejar sesgos del dataset de entrenamiento original.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/clipstral-vision-and-temporal-encoder
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revision del modelo base: 4d0e936674cff0439f1727058fcf98fc15066090
- Espejo en ModelScope: revision a7209d956e156fbb829e30421d84d4e5d308407c (referenciado en la model card)
