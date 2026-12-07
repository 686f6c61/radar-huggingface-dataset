# fastforks/wd-eva02-large-tagger-v3-fp16

## Resumen

wd-eva02-large-tagger-v3-fp16 es una conversion a float16 del modelo de etiquetado automatico de imagenes SmilingWolf/wd-eva02-large-tagger-v3, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo conjunto de pesos del tagger original de SmilingWolf, transformado de float32 a float16 para reducir a la mitad el espacio en disco y la memoria de inferencia en GPU. El repositorio pesa 633,5 MB frente a los 1260,8 MB del original.

El modelo base es un clasificador de imagenes multietiqueta basado en la arquitectura EVA-02 (familia de vision transformers), orientado al etiquetado de imagenes de estilo anime y arte digital con el vocabulario de Danbooru. Genera un vector de probabilidades sobre miles de etiquetas (personajes, atributos, composicion, calidad), lo que lo hace util para pipelines de curacion de datasets, filtrado y anotacion automatica.

La relevancia de esta publicacion es practica: permite ejecutar el tagger en GPUs de consumo con menor huella de VRAM y cargas mas rapidas, manteniendo, segun las comprobaciones del autor de la conversion, salidas identicas a las del modelo original. No obstante, es un artefacto de conversion con 0 descargas y 0 likes en el momento de la consulta, y su ecosistema (libreria fastforks) es poco extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer EVA-02 (clasificacion multietiqueta), heredada del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | float16 (170 de 464 tensores flotantes en fp16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (etiquetas en ingles del vocabulario Danbooru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`wd-eva02-large-tagger-v3-fp16.safetensors`, 633.466.932 bytes) |

## Arquitectura y entrenamiento

El modelo es un vision transformer de la familia EVA-02 configurado como clasificador multietiqueta. La conversion no altera la arquitectura: mantiene nombres de claves, formas e tensores enteros del original. El proceso, implementado en `convert_fp16.py` del repositorio fastforks (commit `8041d39f4`), es determinista y convierte a float16 unicamente 170 de los 464 tensores flotantes; conserva en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraria de forma apreciable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3).

No hay entrenamiento ni ajuste adicional: los pesos proceden del checkpoint `model.safetensors` en float32 del repositorio SmilingWolf/wd-eva02-large-tagger-v3 (revision `b25b82a03f7282e41aa2f257a52c7583b710bd1c`). La verificacion del autor compara la salida del archivo fp16 con la del original en CUDA (RTX 5060 Ti, torch 2.14.1+cu130): en modo portable el error medio/maximo de logits es 0,01004/0,03439 y en modo kernels 0,009469/0,03264, con salidas identicas entre ambos ficheros y dentro de los limites del test golden. Los detalles de datos de entrenamiento del modelo base (numero de imagenes, composicion del dataset, regimen de ajuste) no se incluyen en la informacion disponible.

## Capacidades

- Etiquetado multietiqueta de imagenes: produce probabilidades sobre el vocabulario de etiquetas de Danbooru (personajes, rasgos, vestimenta, composicion, calidad).
- Clasificacion de imagenes de estilo anime y arte digital, el dominio para el que fue entrenado el modelo base.
- Puntuacion de calidad y deteccion de atributos utiles para filtrar y curar datasets.
- Inferencia en float16 sobre CUDA con la libreria fastforks, o como safetensors estandar con `load_state_dict`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada textual.
- Capacidades multilingues: no aplicables; las etiquetas de salida estan en ingles.

## Casos de uso

- Curacion de datasets de imagenes: puntuar cada imagen con el tagger y filtrar por etiquetas de calidad o por atributos indeseados antes de entrenar modelos generativos.
- Anotacion automatica de galerias: generar metadatos y tags para bibliotecas de ilustracion, facilitando busqueda y organizacion por personaje, estilo o composicion.
- Preetiquetado para revision humana: usar las probabilidades del modelo como primera pasada y reservar el esfuerzo manual para los casos de baja confianza.
- Filtrado en pipelines de scraping: descartar imagenes que no cumplen criterios (por ejemplo, ausencia de ciertas etiquetas o presencia de marcas de agua) antes de almacenarlas.
- Moderacion y clasificacion de contenido: detectar categorias de contenido sensible segun el vocabulario Danbooru para enrutar imagenes a revision.
- Despliegue en GPUs de consumo: al ocupar la mitad que el original en float16, encaja en entornos con VRAM limitada para servicios de etiquetado por lotes.
- Investigacion sobre representaciones visuales: extraer las probabilidades de etiqueta como features para analisis de distribucion de estilos o estudios de sesgo en datasets de arte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada es la verificacion de equivalencia numerica frente al modelo original:

| Modo | Error medio / maximo de logits (este fichero) | Error medio / maximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,01004 / 0,03439 (limite 0,015 / 0,052) | 0,01004 / 0,03439 (limite 0,015 / 0,052) | identica | PASS |
| kernels | 0,009469 / 0,03264 (limite 0,015 / 0,052) | 0,009469 / 0,03264 (limite 0,015 / 0,052) | identica | PASS |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 633,5 MB; en inferencia conviene prever alrededor de 1-2 GB de VRAM contando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; el autor verifico en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPUs de consumo: si, incluidas gamas de entrada con suficiente VRAM; en CPU tambien es viable, aunque mas lento.
- Opciones de despliegue: libreria fastforks (ruta principal, con modo portable y modo kernels), o carga directa como safetensors con PyTorch (`load_state_dict` castea los tensores fp16 al dtype del modelo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| fastforks/wd-eva02-large-tagger-v3-fp16 | no disponible | safetensors fp16 | 633,5 MB | Apache-2.0 | Conversion sin reentrenamiento; salida identica al original |
| SmilingWolf/wd-eva02-large-tagger-v3 | no disponible | safetensors fp32 | 1260,8 MB | Apache-2.0 | Modelo base original, mayor huella de memoria |
| SmilingWolf/wd-vit-tagger-v3 | no disponible | safetensors | no disponible | Apache-2.0 | Variante con backbone ViT de la misma familia de taggers |

La comparativa con alternativas de otros autores (por ejemplo, taggers basados en ConvNeXt o Swin) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversion, no un modelo entrenado: hereda todas las limitaciones del tagger original de SmilingWolf.
- El vocabulario de etiquetas es el de Danbooru, sesgado hacia anime y arte digital; el rendimiento en fotografia real o dominios fuera de distribucion puede degradarse.
- Riesgo de falsos positivos y negativos en etiquetas poco representadas; conviene umbralizar y revisar las predicciones de baja confianza.
- La conversion deja 294 tensores flotantes en float32, por lo que la ganancia de memoria es parcial (aproximadamente la mitad del peso en disco, no un cuarto).
- Dependencia de la libreria fastforks para el flujo de inferencia previsto; fuera de ella, el fichero funciona como safetensors estandar, pero no se documentan otros runners.
- Repositorio sin descargas ni likes y mantenido por un tercero no afiliado a los autores; para produccion conviene evaluar el original en float32 o validar la equivalencia en el propio hardware.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; el repositorio incluye el texto de licencia upstream y un NOTICE con el cambio.
- No apto para tareas de generacion de texto, razonamiento o dialogo: es exclusivamente un clasificador de imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/wd-eva02-large-tagger-v3-fp16
- Modelo base: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3/tree/b25b82a03f7282e41aa2f257a52c7583b710bd1c
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Evidencia de licencia citada por el autor: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
