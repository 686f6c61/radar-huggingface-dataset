# MarBad/siglip2-so400m-patch16-512-eng-8192-fineweb-2

## Resumen

`siglip2-so400m-patch16-512-eng-8192-fineweb-2` es una variante de `google/siglip2-so400m-patch16-512` publicada por el usuario MarBad en la que se ha reducido el vocabulario del tokenizer de texto a 8.192 tokens, seleccionados a partir de frecuencias extraidas del corpus FineWeb-2 en ingles. El resto de los pesos del modelo se mantiene identico al modelo base de Google, por lo que se trata de un ajuste fino del tokenizer y de la matriz de embeddings asociada, no de un reentrenamiento completo.

El modelo base es SigLIP 2, una familia de modelos vision-lenguaje de tipo contrastivo (emparejamiento imagen-texto) que mejora sobre SigLIP original incorporando objetivos de entrenamiento adicionales como captioning y localizacion, y que se distribuye en varias escalas. Esta variante concreta corresponde a la configuracion "so400m" (shape-optimized, aproximadamente 400 millones de parametros en el encoder de vision), con parches de 16x16 y resolucion de entrada de 512x512, y suma unos 851 millones de parametros totales contando el encoder de texto.

La relevancia de esta ficha es acotada: el modelo apenas tiene descargas ni interaccion en el momento de su publicacion, no declara licencia ni idiomas, y su interes principal es tecnico, como ejemplo de compresion de vocabulario orientada a reducir el tamano del embedding de texto y el coste de tokenizacion en tareas de recuperacion o clasificacion imagen-texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (transformer dual encoder vision-lenguaje, objetivo contrastivo con sigmoid loss) |
| Parametros totales | 851.080.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de emparejamiento imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes GGUF/INT8) |
| Idiomas soportados | no disponible (el vocabulario se ha recortado sobre FineWeb-2 en ingles; el modelo base es multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Resolucion de entrada | 512x512, parches de 16x16 |
| Tamano del vocabulario | 8.192 tokens (recortado desde el vocabulario original) |
| Tamano del repositorio | 3,4 GB |

## Arquitectura y entrenamiento

La arquitectura es la de SigLIP 2: dos encoders transformer independientes, uno de vision (ViT con parches de 16x16 a 512x512 de resolucion) y otro de texto, entrenados con una funcion de perdida sigmoide sobre pares imagen-texto en lugar del softmax contrastivo de CLIP. SigLIP 2 anade a ese objetivo tareas auxiliares de captioning, localizacion y destilacion de caracteristicas, lo que mejora el rendimiento en retrieval, clasificacion zero-shot y grounding. El autor no documenta el numero de tokens de entrenamiento ni la composicion del dataset del modelo base; esa informacion debe consultarse en la model card de `google/siglip2-so400m-patch16-512`.

La modificacion introducida por MarBad es un recorte de vocabulario: se conservan 8.192 tokens seleccionados por frecuencia sobre FineWeb-2 en ingles y se descartan el resto, reajustando la matriz de embeddings de texto en consecuencia. Segun la model card, el tokenizer pasa el texto a minusculas, igual que en el entrenamiento original de SigLIP 2, y los textos cuyos tokens estan completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo base. No se documenta ningun reentrenamiento adicional de los encoders ni ajuste de la torre de vision.

## Capacidades

- Emparejamiento imagen-texto (retrieval) en ambas direcciones: imagen a texto y texto a imagen.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Similitud coseno entre embeddings de imagen y de texto.
- Extraccion de caracteristicas visuales y textuales por separado para pipelines propios.
- Tokenizacion de texto en minusculas con vocabulario reducido a 8.192 tokens.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo thinking ni de salida de audio.
- Capacidad multilingue: no disponible; el vocabulario recortado esta orientado a ingles.

## Casos de uso

- Busqueda de imagenes por descripcion textual: se indexan los embeddings de imagen de un catalogo y se consultan con embeddings de texto en ingles, usando la similitud coseno para ordenar resultados. El vocabulario reducido abarata el preprocesado textual.
- Etiquetado automatico de imagenes con categorias predefinidas: se construyen prompts del tipo "a photo of a {clase}" y se elige la clase con mayor similitud, aprovechando la capacidad zero-shot de SigLIP 2.
- Filtrado y deduplicacion de datasets multimodales: se calcula la similitud entre pares imagen-texto y se descartan los pares con puntuacion baja antes de entrenar otro modelo.
- Moderacion de contenido asistida: comparacion de imagenes subidas por usuarios contra descripciones textuales de categorias prohibidas, con umbral calibrado sobre un conjunto de validacion propio.
- Sistemas de recomendacion visual: generacion de embeddings de producto y de descripcion de usuario para recuperacion aproximada por vecino mas cercano en una base vectorial.
- Prototipado de investigacion en vision-lenguaje: sustituto ligero del modelo base cuando el coste de memoria o el tamano del vocabulario de texto es un factor limitante, siempre que el corpus sea en ingles y el vocabulario recortado cubra el dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval, clasificacion zero-shot ni comparaciones con el modelo base, y no se dispone de evaluaciones independientes de esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,4 GB solo para los pesos, mas activaciones; en fp16/bf16, alrededor de 1,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas en fp16 y con 8 GB o mas en fp32.
- Opciones de despliegue: transformers con `AutoModel` y `AutoProcessor`, exportacion a ONNX Runtime u OpenVINO para inferencia en CPU, y servicios de embeddings vectoriales. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen del hardware y del tamano del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / parches | Vocabulario de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/siglip2-so400m-patch16-512-eng-8192-fineweb-2 | 851.080.882 | 512 / 16x16 | 8.192 | no disponible | Hugging Face, 0 descargas |
| google/siglip2-so400m-patch16-512 | aproximadamente 877 M (no verificado) | 512 / 16x16 | vocabulario original | no disponible en la informacion proporcionada | Hugging Face |
| google/siglip-so400m-patch14-384 | aproximadamente 877 M (no verificado) | 384 / 14x14 | vocabulario original | no disponible en la informacion proporcionada | Hugging Face |
| openai/clip-vit-large-patch14 | aproximadamente 428 M | 224 / 14x14 | 49.152 | licencia MIT (segun el repositorio original) | Hugging Face |

Los datos de parametros de las alternativas no se han verificado en la informacion proporcionada y se indican como aproximados; deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos fuera del dominio de FineWeb-2 en ingles; las palabras no cubiertas se fragmentan o se descartan segun la implementacion del tokenizer.
- El modelo base es multilingue, pero esta variante esta orientada a ingles; su comportamiento en castellano no esta documentado.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido. Antes de usarlo en produccion debe verificarse la licencia del modelo base y la del autor.
- No hay resultados de benchmarks ni evaluaciones independientes que permitan cuantificar la perdida de rendimiento respecto al modelo base.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos en clasificacion y retrieval cuando los prompts no se calibran con datos propios.
- Sesgos conocidos: no documentados; hereda los del corpus de entrenamiento del modelo base, no especificados en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, sin mantenimiento ni validacion por parte de la comunidad.
- No es adecuado para generacion de texto, codigo, agentes ni tareas de razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-8192-fineweb-2
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset FineWeb-2 (referencia del corpus usado para el recorte): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper de SigLIP 2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible
- Demo: no disponible
