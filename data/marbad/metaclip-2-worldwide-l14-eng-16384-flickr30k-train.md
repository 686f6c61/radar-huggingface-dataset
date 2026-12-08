# MarBad/metaclip-2-worldwide-l14-eng-16384-flickr30k-train

## Resumen

metaclip-2-worldwide-l14-eng-16384-flickr30k-train es una variante derivada de facebook/metaclip-2-worldwide-l14, el modelo vision-lenguaje de tipo CLIP desarrollado por Meta. La modificacion introducida por el autor (MarBad) no afecta a la arquitectura ni a los pesos visuales: se limita a recortar el vocabulario del tokenizador de texto a 16.384 tokens, seleccionados a partir de los tokens mas frecuentes en el split de entrenamiento de Flickr30k. El resto del modelo permanece identico al original.

El objetivo es reducir el tamano de la matriz de embeddings de texto y, con ello, el coste de memoria y de computo en la torre de texto, manteniendo la calidad de representacion para los textos cuyo contenido cae dentro del vocabulario conservado. Segun la model card, los textos enteramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base.

El modelo es relevante para entornos de investigacion y despliegue donde se busca aligerar la torre de texto de un CLIP de gran tamano manteniendo el comportamiento del modelo original en dominios acotados (descripcion de imagenes, recuperacion imagen-texto). El repositorio tiene un tamano de 1,6 GB y 402.254.080 parametros totales segun los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (vision + texto), variante MetaCLIP 2, tamano L/14 |
| Parametros totales | 402.254.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el recorte de vocabulario se hace sobre Flickr30k, mayoritariamente en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es MetaCLIP 2 en configuracion L/14: dos codificadores independientes, uno visual (ViT con parches de 14x14) y otro de texto (transformer), entrenados con un objetivo contrastivo para alinear representaciones imagen-texto. El modelo no es generativo: produce embeddings para tareas de recuperacion, clasificacion zero-shot y similitud multimodal.

La modificacion de este repositorio es un recorte de vocabulario (vocabulary trimming). Se conservan 16.384 tokens del tokenizador original, elegidos por su frecuencia en el split de entrenamiento de Flickr30k, y se recorta en consecuencia la matriz de embeddings de la torre de texto. No se indica en la informacion disponible si hubo reentrenamiento, fine-tuning adicional, RLHF/DPO ni cambios en la torre visual; la model card afirma que el resto del modelo es identico al base. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de embeddings de imagen (torre visual sin modificar respecto al base).
- Generacion de embeddings de texto con vocabulario reducido a 16.384 tokens.
- Similitud imagen-texto y recuperacion (image retrieval y text retrieval) mediante producto escalar de embeddings.
- Clasificacion zero-shot de imagenes usando prompts de texto.
- Equivalencia exacta con el modelo base para textos cuyos tokens esten todos dentro del vocabulario conservado.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el recorte se ha calculado sobre un corpus predominantemente en ingles.

## Casos de uso

- Recuperacion imagen-texto en dominios acotados: indexar un catalogo de imagenes con descripciones en ingles y recuperar por similitud, aprovechando la torre visual intacta y un vocabulario de texto reducido que baja el coste de la matriz de embeddings.
- Clasificacion zero-shot de imagenes: construir clasificadores por prompt sobre categorias cuyo vocabulario cae dentro de los 16.384 tokens conservados, sin reentrenar.
- Filtrado y deduplicacion de datasets multimodales: calcular embeddings de pares imagen-texto para detectar duplicados o pares mal alineados en pipelines de curacion.
- Despliegue en memoria limitada: al recortar la matriz de embeddings de texto, la torre de texto ocupa menos y facilita servir el modelo en GPUs de gama media para tareas de similitud.
- Busqueda semantica en aplicaciones de comercio electronico: emparejar fotos de producto con descripciones breves en ingles, donde el vocabulario de las fichas suele ser reducido y estable.
- Investigacion sobre compresion de vocabularios: servir como referencia para estudiar el impacto del recorte de vocabulario en la calidad de los embeddings frente al modelo base.
- Moderacion de contenido asistida por imagen: puntuar la similitud entre imagenes y etiquetas de texto predefinidas para triaje previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,6 GB en safetensors; en fp16 el modelo ronda los 0,8 GB de pesos, mas activaciones. Con 4-6 GB de VRAM deberia ser suficiente para inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para inferencia; A100/H100 solo necesarias para lotes grandes o extraccion masiva de embeddings.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas de escritorio.
- Opciones de despliegue: transformers (carga directa desde safetensors), ONNX Runtime tras exportacion, o servicios de embeddings propios. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-16384-flickr30k-train | 402.254.080 | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-l14 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | no disponible en la informacion | no disponible | no disponible | Hugging Face / OpenAI |

La comparacion cuantitativa de rendimiento entre estas variantes no esta disponible en la informacion proporcionada. La diferencia principal frente al base es el vocabulario de texto reducido a 16.384 tokens.

## Limitaciones y advertencias

- El recorte de vocabulario degrada o invalida los embeddings de cualquier texto que contenga tokens fuera de los 16.384 conservados; la equivalencia con el base solo esta garantizada para textos totalmente cubiertos.
- El vocabulario se selecciono sobre Flickr30k, un corpus de descripciones de imagenes en ingles; su cobertura en otros dominios o idiomas puede ser insuficiente.
- No es un modelo generativo: no debe usarse para tareas de generacion de texto, codigo o razonamiento.
- No se dispone de informacion sobre licencia, por lo que el uso comercial no puede confirmarse y debe verificarse con el autor y con la licencia del modelo base.
- No hay datos de benchmarks ni de evaluacion de sesgos; se desconoce el comportamiento en dominios alejados de Flickr30k.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en similitud cuando el texto se tokeniza de forma incompleta.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni garantias de mantenimiento.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad y procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-16384-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
