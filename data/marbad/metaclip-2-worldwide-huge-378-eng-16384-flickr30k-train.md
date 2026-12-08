# MarBad/metaclip-2-worldwide-huge-378-eng-16384-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-huge-378-eng-16384-flickr30k-train es un derivado del modelo de vision-lenguaje MetaCLIP 2 worldwide huge (378 px) de Meta, en el que se ha aplicado una tecnica de recorte de vocabulario (vocabulary trimming). El autor, MarBad, reduce el vocabulario del tokenizador de texto a 16.384 tokens, seleccionados como los mas frecuentes en el split de entrenamiento del dataset Flickr30k. El resto de pesos del modelo se mantiene identico al modelo base.

El modelo resuelve un problema de eficiencia en el despliegue: al disminuir el tamano de la matriz de embeddings del codificador de texto, se reduce el numero de parametros y el coste de memoria, manteniendo la fidelidad de las representaciones para cualquier texto cuyos tokens esten cubiertos por el vocabulario reducido. Segun la model card, los textos completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo base.

Es relevante para escenarios de inferencia con recursos limitados o para pipelines de recuperacion imagen-texto donde el vocabulario efectivo es pequeno (por ejemplo, dominios cerrados o corpus en ingles). El modelo cuenta con 952.898.304 parametros segun los pesos en safetensors, un repositorio de 3,8 GB y esta publicado bajo la arquitectura MetaCLIP 2 con resolucion de imagen de 378 px. No se dispone de informacion sobre licencia ni idiomas en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MetaCLIP 2 (vision-lenguaje, dual encoder tipo CLIP) |
| Parametros totales | 952.898.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el vocabulario recortado se selecciono sobre Flickr30k, predominantemente en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base facebook/metaclip-2-worldwide-huge-378 es un modelo de alineamiento imagen-texto de tipo dual encoder, con un codificador de vision y un codificador de texto que proyectan ambas modalidades a un espacio comun. La variante "huge" con resolucion 378 px corresponde a la configuracion de mayor capacidad de la familia MetaCLIP 2. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que se trata de un modelo contrastivo y no generativo.

La innovacion de este derivado es el recorte de vocabulario: se conservan 16.384 tokens seleccionados a partir del split de entrenamiento de Flickr30k, eliminando el resto de entradas del tokenizador y de la matriz de embeddings de texto. El resto de pesos permanece congelado respecto al modelo base. La model card afirma que los textos integramente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que la base, lo que implica que la fidelidad se preserva solo para ese subconjunto de tokens.

## Capacidades

- Representacion conjunta de imagen y texto en un espacio vectorial comun (embedding multimodal).
- Recuperacion imagen-texto y texto-imagen (image-text retrieval) mediante similitud de embeddings.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Generacion de embeddings de imagen para busqueda semantica y sistemas de recomendacion visual.
- Generacion de embeddings de texto para indexacion y recuperacion en dominios cubiertos por el vocabulario recortado.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo contrastivo, no un LLM.
- Capacidades multilingues: no documentadas; el recorte de vocabulario se realizo sobre Flickr30k, de predominio ingles.

## Casos de uso

- Busqueda visual en catalogos cerrados: indexar imagenes de producto con el codificador de vision y consultar mediante texto en ingles, aprovechando que el vocabulario recortado cubre el lexico tipico de descripciones de producto.
- Moderacion de contenido asistida: calcular similitud entre imagenes y un conjunto fijo de etiquetas textuales para clasificar contenido en categorias predefinidas, con menor huella de memoria que el modelo base.
- Recuperacion en corpus de imagenes con leyendas en ingles: desplegar el modelo en un servicio de busqueda sobre datasets tipo Flickr30k, donde el vocabulario recortado fue seleccionado especificamente para ese dominio.
- Clasificacion zero-shot en pipelines de etiquetado: sustituir clasificadores supervisados por prompts textuales en ingles, reduciendo el coste de inferencia gracias al menor tamano de la matriz de embeddings.
- Sistemas de recomendacion visual: generar embeddings de imagen para calcular vecinos mas cercanos y sugerir items similares, con un modelo de 952 M de parametros que cabe en GPUs de gama media.
- Investigacion en eficiencia de modelos multimodales: usar este derivado como base para estudiar el impacto del recorte de vocabulario en tareas de retrieval, comparando con el modelo original.
- Despliegue en entornos con restricciones de memoria: al reducir el vocabulario, disminuye el tamano del repositorio (3,8 GB) y la memoria necesaria para el codificador de texto, facilitando la inferencia en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones; en fp16/bf16 se reduce a unos 1,9 GB para pesos.
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para lotes grandes y baja latencia; RTX 3090, RTX 4080 o RTX 4070 para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en 4-6 GB con cuantizacion a int8 si se aplica.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, ONNX Runtime, TensorRT; no se documenta soporte nativo para vLLM, llama.cpp u Ollama (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-16384-flickr30k-train | 952.898.304 | no disponible | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-huge-378 (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 77 tokens de texto | no disponible en esta ficha | MIT (segun publicacion original) | Hugging Face |
| SigLIP (Google) | variable por variante | no disponible | no disponible | Apache 2.0 en variantes publicas | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible en la informacion proporcionada; la diferencia principal de este derivado frente a su base es el vocabulario reducido a 16.384 tokens y el consiguiente ahorro de parametros y memoria.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar la calidad de los embeddings para textos que contengan tokens fuera del vocabulario conservado; la equivalencia con la base solo esta garantizada para textos integramente cubiertos.
- El vocabulario se selecciono sobre Flickr30k-train, de predominio ingles; el rendimiento en otros idiomas o dominios no esta documentado y puede ser inferior.
- Es un modelo contrastivo: no genera texto ni razona, por lo que no debe usarse para tareas generativas.
- No se dispone de informacion sobre sesgos; al derivar de MetaCLIP 2, hereda los sesgos del dataset de entrenamiento original (no documentados aqui).
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud de embeddings puede producir recuperaciones irrelevantes si los prompts no estan bien alineados con el dominio.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base facebook/metaclip-2-worldwide-huge-378.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- La model card esta redactada en frances y no documenta limitaciones ni evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-16384-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
