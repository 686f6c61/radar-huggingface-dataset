# MarBad/metaclip-2-worldwide-b16-384-eng-8192-coco-train

## Resumen

MarBad/metaclip-2-worldwide-b16-384-eng-8192-coco-train es un fine-tune del modelo multimodal MetaCLIP 2 de Meta (facebook/metaclip-2-worldwide-b16-384), en el que se ha aplicado una tecnica de recorte de vocabulario (vocabulary trimming). El autor, identificado como MarBad, ha reducido el vocabulario del tokenizador de texto a 8.192 tokens, seleccionados como los mas frecuentes en el conjunto de datos COCO-train en ingles. El resto de los pesos del modelo se mantiene identico a la version base.

La relevancia de esta variante es fundamentalmente practica: al reducir el tamano del vocabulario, disminuye el numero de parametros de la capa de embeddings de texto y, por tanto, el peso total del modelo, lo que puede facilitar su despliegue en entornos con recursos limitados. El modelo conserva la arquitectura CLIP de la base, con un codificador de vision ViT-B/16 y una resolucion de imagen de 384 pixeles, y un total de 128.809.984 parametros segun los datos de safetensors.

Se trata de un modelo de cero descargas y cero likes en el momento de la consulta, publicado el 8 de diciembre de 2026, sin model card extendida ni resultados de evaluacion publicados. La informacion disponible es muy limitada y se reduce a la descripcion del recorte de vocabulario y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (ViT-B/16 para vision + transformer de texto), base MetaCLIP 2 |
| Parametros totales | 128.809.984 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles (el recorte de vocabulario se hizo sobre COCO-train en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-b16-384 |
| Tamano del repositorio | 0,5 GB |
| Resolucion de imagen | 384 px (segun el nombre del modelo) |
| Vocabulario de texto | 8.192 tokens (recortado desde el de la base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2: un codificador de vision tipo ViT-B/16 con resolucion de entrada de 384 pixeles y un codificador de texto transformer, entrenados de forma contrastiva para alinear representaciones de imagen y texto en un espacio comun. La innovacion de esta variante no esta en la arquitectura ni en el entrenamiento, sino en el post-procesado del tokenizador: se ha recortado el vocabulario de texto a 8.192 tokens, seleccionados como los mas frecuentes en COCO-train en ingles, y se han eliminado las filas correspondientes de la matriz de embeddings de texto. Segun la model card, los textos cuyas palabras estan completamente cubiertas por el vocabulario recortado producen exactamente los mismos vectores que el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El unico dato de entrenamiento documentado es el criterio de seleccion del vocabulario (frecuencia en COCO-train en ingles, con objetivo de 8.192 tokens retenidos).

## Capacidades

- Generacion de embeddings multimodales alineados de imagen y texto (zero-shot classification, retrieval imagen-texto).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Busqueda y recuperacion imagen-texto (image-text retrieval).
- Similitud semantica entre imagenes y descripciones textuales.
- Capacidades multilingues: no documentadas; el recorte de vocabulario se baso en texto en ingles, por lo que el rendimiento en otros idiomas puede degradarse.
- Tool calling / function calling: no aplica (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades especiales (vision, audio, thinking mode): vision si (codificador ViT-B/16); audio y thinking mode no disponibles.

## Casos de uso

- Clasificacion zero-shot de imagenes en produccion: el modelo puede asignar etiquetas a imagenes sin entrenamiento especifico, comparando el embedding de la imagen con embeddings de prompts textuales, lo que resulta util en catalogacion automatica de contenido.
- Busqueda visual en bases de datos de imagenes: permite indexar imagenes por su embedding y recuperarlas mediante consultas en lenguaje natural, aprovechando el espacio compartido imagen-texto de CLIP.
- Moderacion de contenido asistida: puede puntuar la similitud entre imagenes y descripciones de categorias prohibidas para priorizar revision humana.
- Filtrado y deduplicacion de datasets multimodales: util para calcular similitud entre pares imagen-texto y descartar muestras mal emparejadas antes de entrenar otros modelos.
- Prototipado rapido en entornos con poca VRAM: al tener un vocabulario de texto reducido, el modelo pesa menos que la base y puede desplegarse en GPUs de gama media para experimentacion.
- Sistemas de recomendacion visual: generacion de embeddings de productos o imagenes de catalogo para similitud y recuperacion en motores de recomendacion.
- Investigacion en eficiencia de modelos: sirve como caso de estudio de recorte de vocabulario y su impacto en el rendimiento de un CLIP, comparandolo con la base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 128,8 M de parametros, en fp32 ocupa aproximadamente 0,5 GB; en fp16 unos 0,26 GB, mas el overhead de activaciones. Cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para inferencia en fp16.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con soporte CUDA.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, open_clip, ONNX Runtime, TensorRT; vLLM y llama.cpp no aplican (no es un modelo generativo autoregresivo).
- Latencia y throughput estimados: no disponibles; al ser un ViT-B/16 a 384 px, la latencia por imagen es baja en GPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-8192-coco-train | 128,8 M | no disponible | 384 px | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-b16-384 (base) | no disponible en la informacion | no disponible | 384 px | no disponible | Hugging Face (modelo base) |
| OpenAI CLIP ViT-B/32 | ~151 M | 77 tokens de texto | 224 px | no disponible en la informacion | Ampliamente disponible |
| OpenCLIP ViT-B/16 | ~149 M | 77 tokens de texto | 224 px | no disponible en la informacion | Hugging Face / open_clip |

La comparativa se limita a la arquitectura y el tamano, ya que no hay datos de rendimiento publicados para esta variante. Frente a la base de Meta, la diferencia principal es el vocabulario de texto reducido (8.192 tokens) y el menor tamano de la capa de embeddings.

## Limitaciones y advertencias

- El recorte de vocabulario a 8.192 tokens implica que palabras fuera de ese vocabulario no pueden representarse correctamente; los textos con terminos no cubiertos pueden producir embeddings distintos a los de la base.
- El rendimiento en idiomas distintos del ingles no esta documentado y probablemente se degrade, ya que el vocabulario se selecciono sobre COCO-train en ingles.
- No hay resultados de benchmarks publicados, por lo que no se puede verificar que el recorte no degrade la calidad en tareas de retrieval o clasificacion.
- Riesgo de sesgos heredados del modelo base MetaCLIP 2 y de los datos de preentrenamiento de Meta, no evaluados en esta variante.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse la licencia del modelo base antes de usarlo en produccion.
- Modelo con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- No es un modelo generativo de instrucciones; no soporta tool calling ni razonamiento multi-step.
- La model card esta en frances y es muy breve; no documenta el proceso exacto de recorte ni los criterios de seleccion mas alla de la frecuencia en COCO-train.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-8192-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
- Repositorio open_clip (referencia para CLIP): https://github.com/mlfoundations/open_clip
- Repositorio MetaCLIP: https://github.com/facebookresearch/MetaCLIP
