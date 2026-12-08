# MarBad/siglip2-giant-opt-patch16-384-eng-35794-flickr30k-train

## Resumen

SigLIP 2 giant-opt-patch16-384 con vocabulario recortado es una variante del modelo vision-lenguaje SigLIP 2 de Google, publicada por el usuario MarBad en Hugging Face. Se trata de un fine-tuning ligero en el que unicamente se ha reducido el vocabulario del tokenizer de texto a los 35.794 tokens mas frecuentes observados en el split de entrenamiento de flickr30k (ingles), manteniendo intactos el resto de pesos del modelo base. La arquitectura subyacente es un dual encoder SigLIP 2 (vision transformer con parches de 16x16 a 384 px y encoder de texto tipo transformer), con 1.618 millones de parametros totales.

El objetivo declarado es la eficiencia: al recortar el vocabulario se reduce el tamano de la matriz de embeddings de texto y, con ello, el coste de memoria y computo en tareas de retrieval o clasificacion zero-shot sobre dominios en ingles. El autor afirma que los textos completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que lo convierte en un sustituto directo cuando el corpus objetivo esta en ingles y limitado a dominios similares a flickr30k.

Es relevante ahora porque la poda de vocabulario es una tecnica barata de especializacion que permite desplegar modelos multimodales grandes en entornos con restricciones de memoria, sin reentrenar el backbone. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, no declara licencia y no publica resultados de evaluacion, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder SigLIP 2 (ViT patch16 a 384 px + encoder de texto transformer) |
| Parametros totales | 1.618.208.114 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (vocabulario recortado a flickr30k-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Vocabulario | 35.794 tokens (recortado) |
| Tokenizer | minusculas, como en el entrenamiento de SigLIP 2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 en su variante giant-opt-patch16-384: un encoder de vision con parches de 16x16 sobre imagenes de 384x384 y un encoder de texto basado en transformer, entrenados con la funcion de perdida sigmoidea de SigLIP. La innovacion de esta publicacion no esta en el backbone, sino en el tokenizer: se ha realizado una poda de vocabulario (vocabulary trimming) conservando los 35.794 tokens mas frecuentes del split de entrenamiento de flickr30k en ingles. El resto de pesos es identico al modelo base, segun declara el autor.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset mas alla de flickr30k-train, ni si hubo etapas de RLHF o DPO. Tampoco se documenta ningun proceso de reentrenamiento posterior a la poda: la model card indica que los textos totalmente cubiertos por el vocabulario reducido generan los mismos vectores que la base, lo que sugiere que la matriz de embeddings se ha recortado por filas sin reajustar los pesos restantes. El tokenizer aplica minusculas, coherente con el preprocesamiento original de SigLIP 2.

## Capacidades

- Representacion conjunta imagen-texto para retrieval y similitud cross-modal.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Busqueda semantica de imagenes a partir de descripciones en ingles.
- Generacion de embeddings de imagen y de texto por separado.
- Funcionamiento en ingles exclusivamente, dado el vocabulario recortado.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo thinking: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda de imagenes por texto en ingles: indexar un catalogo de imagenes con el encoder visual y consultar con el encoder de texto, aprovechando que el vocabulario reducido cubre el ingles general de flickr30k.
- Filtrado y moderacion de contenido visual: calcular similitud entre imagenes y etiquetas textuales en ingles para clasificar o descartar contenido en pipelines automatizados.
- Etiquetado zero-shot de datasets: asignar categorias a imagenes nuevas sin entrenamiento adicional, usando prompts de texto en ingles.
- Deduplicacion semantica de imagenes: comparar embeddings visuales para detectar near-duplicates en repositorios de imagenes.
- Prototipado de sistemas de recomendacion visual: construir un ranking inicial por similitud imagen-texto antes de incorporar un modelo mas costoso.
- Investigacion sobre poda de vocabulario: servir como punto de comparacion frente al modelo base para medir el impacto del recorte en tareas de retrieval en ingles.
- Despliegue con restricciones de memoria: al reducir la matriz de embeddings de texto, el modelo ocupa menos que la base (6,5 GB en safetensors) y puede caber en GPUs de gama alta de consumo con cuantizacion, aunque esta no se documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,2 GB solo para pesos (1.618 millones de parametros), mas activaciones y buffers; en la practica se recomienda al menos 8-12 GB para lotes pequenos a 384x384.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090 o RTX 3090 para inferencia y fine-tuning ligero.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y posiblemente 3080 con lotes reducidos; en GPUs de 8 GB conviene bajar el tamano de lote.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, o servidores de embeddings propios; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos, no a dual encoders).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-35794-flickr30k-train | 1.618 M | no disponible | ingles | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 (base) | 1.618 M | no disponible | multilingue | no disponible en la informacion | Hugging Face, modelo oficial de Google |
| CLIP ViT-L/14 | ~428 M | 77 tokens de texto | multilingue (variantes) | MIT en la version abierta de OpenAI | Ampliamente disponible |

La comparativa se limita a parametros y disponibilidad porque no hay datos de rendimiento publicados para la variante recortada. Frente al modelo base, la diferencia principal es el vocabulario reducido y la consiguiente perdida de cobertura multilingue.

## Limitaciones y advertencias

- Vocabulario limitado a 35.794 tokens de flickr30k-train: cualquier texto fuera de ese vocabulario puede tokenizarse de forma distinta o degradarse.
- Solo ingles: no es adecuado para retrieval multilingue.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base de Google.
- Sin resultados de benchmarks: no hay evidencia publicada de que iguale al modelo base en tareas fuera de flickr30k.
- Riesgo de sesgo: hereda los sesgos del dataset flickr30k y del entrenamiento original de SigLIP 2, con posible infrarepresentacion de ciertos dominios visuales.
- Cero descargas y cero likes: artefacto sin validacion comunitaria.
- Modelo de embeddings, no generativo: no produce texto ni responde instrucciones.
- El recorte de vocabulario puede afectar a la tokenizacion de terminos tecnicos, nombres propios y jerga no presente en flickr30k.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-35794-flickr30k-train
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset flickr30k: https://huggingface.co/datasets/nlphuji/flickr30k (referencia habitual del corpus citado)
