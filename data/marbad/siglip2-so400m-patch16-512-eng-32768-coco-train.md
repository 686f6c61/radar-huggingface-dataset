# MarBad/siglip2-so400m-patch16-512-eng-32768-coco-train

## Resumen

SigLIP2-so400m-patch16-512-eng-32768-coco-train es una variante de la familia SigLIP 2 de Google, publicada por el usuario MarBad en Hugging Face. Se trata de un modelo de vision-lenguaje de tipo contrastivo (image-text matching) construido sobre `google/siglip2-so400m-patch16-512`, al que se le ha aplicado una poda de vocabulario: el tokenizer de texto se ha reducido a 32.768 tokens seleccionados a partir de las frecuencias observadas en el split de entrenamiento del dataset COCO. El resto de los pesos del modelo es identico al del modelo base.

La relevancia de esta variante es de eficiencia: al recortar el vocabulario del codificador de texto se reduce el tamano de la matriz de embeddings y de la capa de proyeccion, lo que disminuye el numero de parametros y puede acelerar ligeramente la inferencia. El autor afirma que los textos cuyos tokens estan completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo base, de modo que la poda es funcionalmente neutra para ese subconjunto de entradas.

El modelo conserva la arquitectura SigLIP 2 (ViT con atencion SigLIP y cabezas de texto y vision), con 879.392.434 parametros segun los pesos en safetensors, y un repositorio de 3,5 GB. Esta pensado para tareas de retrieval imagen-texto, zero-shot classification y alineamiento multimodal, no para generacion de texto libre. No se dispone de informacion sobre licencia ni sobre benchmarks propios de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT + codificador de texto, objetivo contrastivo sigmoide) |
| Parametros totales | 879.392.434 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa contexto de texto corto; no se especifica en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | ingles (vocabulario podado sobre COCO train; el autor indica que el tokenizer pasa el texto a minusculas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de SigLIP 2, un modelo dual de vision y texto con objetivo de contraste sigmoide (sigmoide loss en lugar de softmax sobre el batch), que combina un Vision Transformer con patch size 16 y resolucion de entrada de 512x512 (`so400m-patch16-512`) con un codificador de texto. El modelo base fue entrenado por Google con un objetivo de alineamiento imagen-texto a gran escala; esta variante no reentrena los pesos, sino que modifica unicamente el vocabulario del tokenizer y, en consecuencia, las filas correspondientes de la matriz de embeddings de texto.

La innovacion concreta es la poda de vocabulario (vocabulary trimming): se seleccionan 32.768 tokens a partir de las frecuencias de aparicion en el split de entrenamiento de COCO. El tokenizer resultante normaliza el texto a minusculas, siguiendo el preprocesado original de SigLIP 2. Segun el autor, para textos cuyos tokens estan todos dentro del vocabulario podado, la salida del codificador de texto es identica a la del modelo base. No se documentan datos sobre volumen de entrenamiento adicional, uso de RLHF/DPO ni tecnicas de decodificacion especulativa, ya que no es un modelo generativo autoregresivo.

## Capacidades

- Alineamiento imagen-texto mediante similitud coseno en un espacio compartido (retrieval imagen-a-texto y texto-a-imagen).
- Clasificacion zero-shot de imagenes usando prompts de texto como etiquetas.
- Extraccion de embeddings multimodales para indexacion y busqueda semantica.
- Procesamiento de texto en minusculas con vocabulario ingles reducido a 32.768 tokens.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo contrastivo, no un LLM.
- Capacidades multilingues limitadas: el vocabulario esta podado sobre un corpus en ingles (COCO train).
- No se documentan capacidades de vision densa (deteccion, segmentacion) ni de video en la informacion disponible.

## Casos de uso

- Busqueda semantica de imagenes por descripcion textual: se generan embeddings de imagen y de texto y se indexan en una base vectorial; el vocabulario reducido abarata la matriz de embeddings de texto y acelera el calculo de embeddings de consulta en produccion.
- Etiquetado zero-shot de catalogos de producto: se construyen prompts con las categorias y se clasifican imagenes sin entrenamiento adicional, aprovechando el alineamiento contrastivo del modelo base.
- Moderacion de contenido visual: comparacion de imagenes contra descripciones textuales de politicas para filtrar contenido, usando el modelo como scorer de similitud.
- Filtrado y deduplicacion de datasets multimodales: calculo de embeddings para agrupar pares imagen-texto similares y detectar duplicados o desalineamientos antes de entrenar otros modelos.
- Sistemas de recomendacion visual: generacion de embeddings de imagenes y de descripciones de usuario para recuperacion por similitud en un motor de recomendacion.
- Prototipado de asistentes de accesibilidad: descripcion de imagenes mediante retrieval sobre un banco de descripciones predefinidas, sin necesidad de un modelo generativo pesado.
- Investigacion en eficiencia de tokenizers: el propio modelo sirve como caso de estudio para medir el impacto de la poda de vocabulario en tareas de retrieval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de retrieval (por ejemplo, Recall@1 en COCO o Flickr30k) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB solo para pesos (879 millones de parametros), mas memoria para activaciones del ViT a 512x512.
- En fp32: alrededor de 3,5 GB de pesos, coherente con el tamano del repositorio.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16 con batch pequeno; A100, H100 o L40S para lotes grandes y extraccion masiva de embeddings.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; tambien en GPUs con 8 GB para batch 1-8.
- Opciones de despliegue: transformers (clase SiglipModel), ONNX Runtime, TorchScript; no se documentan pesos GGUF ni soporte explicito en llama.cpp u Ollama (no aplica a un modelo contrastivo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-so400m-patch16-512-eng-32768-coco-train | 879.392.434 | no disponible | no disponible | Hugging Face |
| google/siglip2-so400m-patch16-512 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| SigLIP original (so400m) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la unica diferencia documentada frente al modelo base es la reduccion del vocabulario de texto a 32.768 tokens.

## Limitaciones y advertencias

- Vocabulario restringido a ingles y a las frecuencias de COCO train: textos con tokens fuera del vocabulario podado no producen los mismos vectores que el modelo base, lo que puede degradar el rendimiento en dominios o idiomas no representados.
- El tokenizer pasa el texto a minusculas; puede afectar a tareas que dependen de la capitalizacion o de entidades sensibles a mayusculas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y la licencia del modelo base.
- Riesgo de sesgos heredados del corpus de entrenamiento de SigLIP 2 y de COCO, incluidos sesgos de genero, cultura y representacion geografica.
- No es un modelo generativo: no debe usarse para producir descripciones libres ni para tareas de razonamiento.
- Sin benchmarks publicados: el impacto real de la poda en retrieval no esta cuantificado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni garantias de mantenimiento.
- Fecha de creacion registrada en 2026-12-07, posterior a la mayoria de modelos de referencia; verificar la procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-32768-coco-train
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
