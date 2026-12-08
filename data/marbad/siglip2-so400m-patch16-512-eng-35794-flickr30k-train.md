# MarBad/siglip2-so400m-patch16-512-eng-35794-flickr30k-train

## Resumen

`MarBad/siglip2-so400m-patch16-512-eng-35794-flickr30k-train` es una variante del modelo vision-lenguaje SigLIP 2 de Google, concretamente del checkpoint `google/siglip2-so400m-patch16-512`. El autor (MarBad) ha aplicado una tecnica de recorte de vocabulario (vocabulary trimming) sobre la torre de texto: se conservan unicamente los 35.794 tokens que aparecen en el split de entrenamiento del dataset Flickr30k, descartando el resto del vocabulario original del tokenizer.

El resto de la arquitectura permanece identica al modelo base: un encoder de vision ViT con parches de 16x16 y resolucion de 512x512, junto con un encoder de texto transformer, entrenados con la funcion de perdida sigmoide caracteristica de la familia SigLIP. El modelo tiene 882.878.386 parametros totales y un repositorio de 3,5 GB en formato safetensors.

La relevancia de esta variante es fundamentalmente practica: al reducir el vocabulario a los tokens efectivamente usados en un corpus concreto, se disminuye el tamano de la matriz de embeddings de la torre de texto y se acelera ligeramente la inferencia en tareas de recuperacion o clasificacion texto-imagen restringidas a ese dominio. Es un modelo de nicho, sin descargas ni validacion externa, orientado a experimentos de eficiencia mas que a uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT para vision + transformer para texto, perdida sigmoide) |
| Parametros totales | 882.878.386 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (el tokenizer opera en minusculas; vocabulario recortado sobre corpus en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de imagen | 512x512, parches de 16x16 |
| Vocabulario (recortado) | 35.794 tokens |
| Dataset de recorte | flickr30k-train |
| Modelo base | google/siglip2-so400m-patch16-512 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-so400m-patch16-512`: un encoder de vision tipo ViT con tamano "so400m" (aproximadamente 400 millones de parametros en la torre visual), parches de 16x16 y entrada de 512x512 pixeles, acoplado a un encoder de texto transformer. El entrenamiento original de SigLIP 2 emplea una perdida sigmoide sobre pares imagen-texto en lugar de softmax contrastivo, lo que permite escalar el entrenamiento con batches grandes y mejora el rendimiento en tareas de recuperacion.

La modificacion introducida por el autor es exclusivamente de tokenizer y embeddings: se ha recortado el vocabulario de texto a los 35.794 tokens que aparecen en el split de entrenamiento de Flickr30k, y se ha ajustado la matriz de embeddings de la torre de texto en consecuencia. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que preserva el comportamiento en ese subconjunto. El tokenizer pasa el texto a minusculas, coherente con el preprocesamiento de SigLIP 2. No se indica en la informacion disponible si hubo reentrenamiento adicional, RLHF/DPO ni ajuste fino mas alla del recorte de vocabulario.

## Capacidades

- Representaciones conjuntas imagen-texto para tareas de recuperacion (retrieval) y similitud cross-modal.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Generacion de embeddings de imagen y de texto para busqueda semantica multimodal.
- Procesamiento de texto en minusculas con un vocabulario restringido a 35.794 tokens del corpus Flickr30k.
- Compatible con el pipeline de SigLIP 2 del modelo base (procesador de imagen y tokenizer adaptados).
- No se documentan capacidades de generacion de texto, tool calling, agentes ni razonamiento multi-paso; SigLIP 2 es un modelo de representacion, no un modelo generativo de instrucciones.
- Capacidades multilingues: no disponibles; el recorte de vocabulario se ha hecho sobre un corpus en ingles.

## Casos de uso

- Recuperacion imagen-texto en dominios restringidos: para busquedas dentro de un corpus cuyos textos esten cubiertos por el vocabulario de Flickr30k, el modelo produce los mismos embeddings que el base con una matriz de embeddings de texto mas pequena.
- Clasificacion zero-shot de imagenes con etiquetas cortas en ingles: util para prototipos de etiquetado donde las clases se expresan con vocabulario comun.
- Filtrado y deduplicacion de datasets multimodales: calcular similitud imagen-texto para descartar pares mal alineados en pipelines de curacion de datos.
- Experimentos de eficiencia de tokenizer: servir como referencia para estudiar el impacto del recorte de vocabulario en el tamano del modelo y la latencia de la torre de texto.
- Sistemas de recomendacion visual: generar embeddings de imagenes y descripciones para emparejar productos o contenidos con consultas textuales breves.
- Investigacion academica sobre SigLIP 2: variante ligera para reproducir experimentos de retrieval sobre Flickr30k sin cargar el vocabulario completo.
- Moderacion de contenido asistida: comparar imagenes con descripciones textuales de referencia para detectar desalineaciones, siempre dentro del dominio cubierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,5 GB solo para pesos, mas activaciones; en fp16/bf16 alrededor de 1,8 GB para pesos.
- El repositorio ocupa 3,5 GB en safetensors, lo que sugiere pesos en fp32.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, entre otras, incluso en fp32 con margen para activaciones a 512x512.
- GPU profesionales recomendadas para alto throughput: A100, H100, L40S.
- Opciones de despliegue: transformers con el procesador de SigLIP 2, exportacion a ONNX, o servidores de embeddings; no se documenta soporte especifico para vLLM, llama.cpp u Ollama (orientados a modelos generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-so400m-patch16-512-eng-35794-flickr30k-train | 882,9 M | 512x512, vocabulario 35.794 | no disponible | Hugging Face, 0 descargas |
| google/siglip2-so400m-patch16-512 | ~877 M (base, sin recorte) | 512x512, vocabulario completo | no disponible en la informacion | Hugging Face (modelo base oficial) |
| google/siglip-so400m-patch14-384 | ~877 M | 384x384, parches 14x14 | Apache 2.0 (SigLIP 1) | Hugging Face |
| openai/clip-vit-large-patch14 | ~428 M | 224x224 | MIT | Hugging Face |

La comparativa con SigLIP 1 y CLIP se ofrece como referencia de categoria; los datos de licencia y parametros de esos modelos no proceden de la informacion proporcionada para este modelo y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El vocabulario de texto esta recortado a 35.794 tokens de Flickr30k; cualquier texto con tokens fuera de ese conjunto producira representaciones degradadas o no equivalentes a las del modelo base.
- El tokenizer pasa el texto a minusculas, lo que puede perder informacion en textos donde las mayusculas son significativas (nombres propios, siglas).
- Modelo de nicho con 0 descargas y 0 likes: no hay validacion externa ni reportes de uso en produccion.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; hay que remitirse a la licencia del modelo base de Google.
- Riesgo de sesgo heredado del corpus de entrenamiento original de SigLIP 2 y del subconjunto Flickr30k, que no es representativo de todos los dominios ni idiomas.
- No es un modelo generativo: no produce texto ni respuestas; solo embeddings y puntuaciones de similitud.
- Alucinacion en sentido estricto no aplica, pero si puede producir similitudes erroneas en pares fuera de distribucion.
- Sin datos de benchmarks ni de rendimiento; no se recomienda para decisiones de produccion sin evaluacion previa en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-35794-flickr30k-train
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset Flickr30k: no disponible en la informacion proporcionada
- Paper de SigLIP 2: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
