# MarBad/siglip2-so400m-patch16-512-eng-16384-fineweb-2

## Resumen

SigLIP 2 SO400M Patch16 512 con vocabulario recortado es una variante del modelo vision-lenguaje SigLIP 2 de Google, publicada por el usuario MarBad en Hugging Face. Se trata de un fine-tuning del checkpoint `google/siglip2-so400m-patch16-512` en el que se ha reducido el vocabulario del tokenizer de texto a los 16.384 tokens mas frecuentes segun el corpus FineWeb-2 en ingles, manteniendo intacto el resto de la red. El objetivo es disminuir el coste computacional y de memoria asociado a la matriz de embeddings de texto sin degradar la representacion de los textos que quedan cubiertos por el vocabulario recortado.

El modelo conserva la arquitectura de doble torre (imagen y texto) de SigLIP 2, con un encoder de vision de aproximadamente 400 millones de parametros y un encoder de texto mas ligero, sumando 860.518.066 parametros totales en formato safetensors. El repositorio ocupa 3,4 GB. La innovacion declarada por el autor es puramente de vocabulario: los textos cuyos tokens estan todos presentes en el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que permite sustituir el modelo original en tareas en ingles sin reentrenar el resto de la red.

La relevancia de esta variante es acotada pero concreta: resulta util en despliegues donde el coste de la capa de embeddings de texto y del tokenizer es significativo, o donde se quiere reducir el espacio de tokens para tareas de recuperacion y clasificacion en ingles. Al tratarse de una publicacion reciente y con cero descargas, no hay evidencia publica de calidad aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble torre (vision + texto), SigLIP 2 |
| Parametros totales | 860.518.066 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje, no generativo de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (vocabulario recortado sobre FineWeb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Tamano de patch | 16 |
| Resolucion de imagen | 512 |
| Tamano de vocabulario | 16.384 tokens |
| Tamano del repositorio | 3,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-so400m-patch16-512`, un encoder de vision-lenguaje con arquitectura de dos torres: un Vision Transformer con patches de 16x16 y resolucion de entrada de 512 pixeles, y un encoder de texto independiente. SigLIP 2 se entrena con una funcion de perdida sigmoidea sobre pares imagen-texto, en lugar del contraste softmax de CLIP, lo que permite entrenamiento por lotes mas eficiente y mejora el rendimiento en tareas de recuperacion y clasificacion zero-shot. El checkpoint base tiene aproximadamente 400 millones de parametros en la torre de vision, coherente con la nomenclatura SO400M.

La intervencion de este checkpoint concreto es un recorte de vocabulario: se seleccionan los 16.384 tokens mas frecuentes del tokenizer original segun el corpus FineWeb-2 en ingles y se eliminan el resto, reindexando la matriz de embeddings de texto. El autor indica que el tokenizer pasa el texto a minusculas, replicando el preprocesado empleado en el entrenamiento original de SigLIP 2. No se documenta reentrenamiento adicional del resto de pesos, ni datos de RLHF, DPO o ajuste supervisado; la model card afirma que los textos completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base. No se especifica el numero de tokens de entrenamiento del modelo original ni la composicion del dataset mas alla de la referencia a FineWeb-2 para el recorte.

## Capacidades

- Representacion conjunta de imagenes y texto para tareas de recuperacion multimodal (image-text retrieval, text-image retrieval).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Similitud imagen-texto para busqueda semantica y filtrado de contenido.
- Extraccion de embeddings de imagen y de texto de forma independiente.
- Procesamiento de texto en ingles con tokenizer en minusculas.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No soporta tool calling ni function calling.
- No implementa razonamiento multi-paso ni modo de pensamiento.
- Capacidades multilingues limitadas al ingles por el recorte de vocabulario.

## Casos de uso

- Busqueda multimodal en ingles: indexar un catalogo de imagenes con embeddings de la torre de vision y consultar con texto en ingles, aprovechando la similitud imagen-texto de SigLIP 2 y el vocabulario reducido para abaratar el almacenamiento de embeddings de texto.
- Clasificacion zero-shot de imagenes: definir clases mediante prompts en ingles y asignar etiquetas a imagenes sin entrenamiento supervisado adicional, util en moderacion de contenido o etiquetado automatico.
- Filtrado de contenido en pipelines de datos: comparar pares imagen-texto para descartar muestras mal emparejadas en la construccion de datasets, usando la puntuacion de similitud del modelo.
- Recuperacion aumentada multimodal: generar embeddings de imagenes de una base documental y recuperar fragmentos visuales relevantes a partir de consultas textuales en ingles.
- Deduplicacion semantica de imagenes: calcular embeddings de vision y agrupar imagenes cercanas para eliminar duplicados en repositorios de gran tamano.
- Prototipado de sistemas de recomendacion visual: usar los embeddings de imagen y texto como caracteristicas en un modelo de ranking, con la ventaja de un vocabulario de texto mas pequeno que reduce el coste de la capa de embeddings.
- Evaluacion de alineamiento imagen-texto en ingles: medir la coherencia entre descripciones y capturas como metrica auxiliar en la validacion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,5 GB solo para pesos, mas activaciones; en fp16/bf16 alrededor de 1,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en fp16, como RTX 3060, RTX 4060, RTX 4090, A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en 4-6 GB con cuantizacion a int8.
- Opciones de despliegue: PyTorch con `transformers` (clase SigLIP 2), exportacion a ONNX, y servidores de inferencia como TorchServe o Triton; no se documenta soporte especifico en vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-so400m-patch16-512-eng-16384-fineweb-2 | 860.518.066 | imagen 512, patch 16 | no disponible | Hugging Face |
| google/siglip2-so400m-patch16-512 | aproximadamente 400M en vision | imagen 512, patch 16 | no disponible en la informacion | Hugging Face |
| CLIP ViT-L/14 | aproximadamente 428M | imagen 224, patch 14 | licencia MIT (segun publicacion original) | Hugging Face, OpenAI |
| SigLIP base (so400m) | aproximadamente 400M en vision | imagen 384, patch 14 | no disponible en la informacion | Hugging Face, Google |

La comparativa se limita a modelos de la misma familia y categoria (vision-lenguaje contrastivos). No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes; cualquier texto en ingles que contenga palabras fuera del vocabulario recortado se tokenizara de forma distinta al modelo base y puede degradar la representacion.
- El tokenizer pasa el texto a minusculas, lo que pierde informacion de mayusculas y puede afectar a tareas sensibles a la capitalizacion.
- El modelo esta orientado al ingles; no se garantiza un comportamiento correcto en otros idiomas tras el recorte.
- No es un modelo generativo: no debe usarse para generar texto, responder preguntas de forma abierta ni mantener dialogos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud imagen-texto puede producir falsos positivos en recuperacion y clasificacion.
- La licencia no esta declarada en la informacion disponible; antes de un uso comercial debe verificarse la licencia del modelo base y la del checkpoint derivado.
- Publicacion con cero descargas y sin validacion externa: no hay evidencia publica de calidad aguas abajo.
- El autor no documenta el proceso exacto de seleccion de tokens, el umbral de frecuencia ni el impacto medido del recorte.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-16384-fineweb-2
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Paper de SigLIP 2 (referencia de la familia): https://arxiv.org/abs/2502.14786
- Paper original de SigLIP: https://arxiv.org/abs/2303.15343
- Corpus FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
