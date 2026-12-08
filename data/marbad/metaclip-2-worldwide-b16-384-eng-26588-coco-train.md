# MarBad/metaclip-2-worldwide-b16-384-eng-26588-coco-train

## Resumen

MarBad/metaclip-2-worldwide-b16-384-eng-26588-coco-train es un fine-tuning derivado de facebook/metaclip-2-worldwide-b16-384, el modelo de vision-lenguaje contrastivo (CLIP) de Meta AI. La modificacion aplicada no altera los pesos visuales ni los del codificador de texto mas alla de la capa de embedding: se ha recortado el vocabulario del tokenizador de texto a 26.588 tokens, seleccionados a partir de las frecuencias observadas en el split coco-train. El resto de la arquitectura permanece identica al modelo base.

El modelo conserva la arquitectura ViT-B/16 (vision transformer de parche 16x16) con resolucion de entrada de 384x384 y un codificador de texto transformer, con un total de 138.228.736 parametros. Su proposito es ofrecer una variante de MetaCLIP 2 con un vocabulario reducido, lo que disminuye el tamano del embedding de texto y puede acelerar el calculo de similitudes en recuperacion multimodal, a costa de perder cobertura en tokens poco frecuentes.

Es relevante para desarrolladores que necesiten un CLIP de 384 px con menor huella de vocabulario para tareas de retrieval, clasificacion zero-shot o filtrado de datos, siempre que el dominio de textos este alineado con COCO. El autor advierte que los textos integramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-B/16 vision + text transformer), MetaCLIP 2 |
| Parametros totales | 138.228.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (CLIP, contexto de texto corto, tipicamente 77 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (vocabulario recortado sobre coco-train; tag eng) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base facebook/metaclip-2-worldwide-b16-384 es un CLIP de Meta AI con vision transformer ViT-B/16 a 384x384 y un codificador de texto transformer entrenado con aprendizaje contrastivo sobre pares imagen-texto a gran escala. MetaCLIP 2 extiende el enfoque de curado de datos de MetaCLIP a un corpus multilingue ("worldwide"). El modelo derivado de MarBad no reentrena el codificador visual ni el de texto: unicamente aplica un recorte de vocabulario (vocabulary trimming) al tokenizador y a la matriz de embeddings de texto, reduciendo el vocabulario a 26.588 tokens seleccionados por frecuencia en coco-train.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo contrastivo de este tipo). La innovacion tecnica destacable es precisamente el recorte de vocabulario: los textos cuyos tokens estan todos presentes en el vocabulario reducido generan embeddings identicos a los del modelo base, lo que permite sustituir el tokenizador sin degradar la representacion en esos casos.

## Capacidades

- Representacion conjunta imagen-texto para similitud coseno y recuperacion multimodal (image-to-text y text-to-image).
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Extraccion de embeddings visuales y de texto para indexacion y busqueda vectorial.
- Filtrado y curado de datasets imagen-texto por similitud.
- Deteccion de alineamiento imagen-texto para control de calidad.
- Capacidades multilingues limitadas: el vocabulario recortado esta orientado a ingles y a coco-train.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo contrastivo, no generativo.

## Casos de uso

- Busqueda semantica de imagenes: indexar embeddings visuales de un catalogo y recuperar por consultas de texto en ingles, aprovechando el menor tamano del embedding de texto.
- Clasificacion zero-shot en produccion: etiquetar imagenes con categorias descritas en texto sin reentrenar, usando el ViT-B/16 a 384 px para mayor detalle.
- Curado de datasets: puntuar pares imagen-texto por similitud y descartar los de baja alineacion antes de entrenar otros modelos.
- Moderacion y filtrado de contenido: comparar imagenes contra descripciones textuales de politicas para marcar candidatos a revision.
- Recomendacion visual: generar embeddings de producto y de consulta para sistemas de recomendacion basados en similitud.
- Investigacion en representaciones multimodales: usar la variante de vocabulario reducido para estudiar el impacto del recorte de vocabulario en tareas de retrieval, dado que los textos cubiertos producen vectores identicos al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los 138 M de parametros; en fp16 alrededor de 0,3 GB, mas memoria para activaciones segun el tamano de lote y la resolucion 384x384.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para lotes grandes o despliegue a escala.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM para inferencia por lotes.
- Opciones de despliegue: transformers (AutoModel), ONNX Runtime, TorchScript, y servidores de embeddings vectoriales; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama (no aplicables a un CLIP).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-26588-coco-train | 138.228.736 | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-b16-384 | no disponible | no disponible | no disponible | Hugging Face |
| CLIP ViT-B/16 (OpenAI) | ~150 M | 77 tokens de texto | MIT (pesos publicados) | Hugging Face / GitHub |
| SigLIP base (Google) | ~203 M (ViT-B) | 64 tokens de texto | Apache 2.0 | Hugging Face |

Los datos de licencia y contexto del modelo base y del derivado no estan disponibles en la informacion proporcionada; las cifras de los modelos alternativos son orientativas y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar o romper la tokenizacion de textos con tokens fuera de los 26.588 retenidos; solo los textos integramente cubiertos garantizan vectores identicos al modelo base.
- El vocabulario esta sesgado hacia coco-train e ingles; el rendimiento en otros dominios o idiomas puede caer de forma notable.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base y del derivado.
- Riesgo de sesgos heredados del corpus de entrenamiento de MetaCLIP 2 (representacion desigual de culturas, generos y contextos).
- No es un modelo generativo: no produce texto ni razonamiento; su uso esta limitado a representaciones y similitud.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha; no hay validacion externa de su calidad.
- No se documentan cuantizaciones ni formatos alternativos; solo safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-26588-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
