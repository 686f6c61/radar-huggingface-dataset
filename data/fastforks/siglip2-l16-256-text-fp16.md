# fastforks/siglip2-l16-256-text-fp16

## Resumen

`siglip2-l16-256-text-fp16` es una conversion de precision del checkpoint `google/siglip2-large-patch16-256` de Google DeepMind, publicada por el usuario fastforks para su uso con la libreria FastForks. No se trata de un modelo reentrenado, sino de una version cuantizada a FP16 de los pesos del codificador de texto SigLIP 2, manteniendo en FP32 los tensores sensibles a la precision y los vectores. El objetivo es reducir el peso del checkpoint de 3526,20 MB a 1765,12 MB (aproximadamente la mitad) sin alterar las salidas de inferencia en CUDA FP16.

SigLIP 2 es una familia de modelos de vision-lenguaje de tipo contrastivo (sigmoide en lugar de softmax) que aprende representaciones conjuntas de imagen y texto. La variante `large-patch16-256` usa parches de 16x16 píxeles y resolucion de entrada de 256x256. Este repositorio contiene unicamente la parte de texto del modelo, empaquetada para el runtime de FastForks, que descarga automaticamente esta copia cuando se solicita una descarga CUDA FP16.

La relevancia de esta ficha es limitada: es un artefacto de distribucion derivado, con 0 descargas y 0 likes en el momento de la consulta, y su uso esta ligado al ecosistema FastForks. Para evaluar SigLIP 2 en si, debe consultarse el modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje contrastivo (SigLIP 2, codificador de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (tensores sensibles y vectores en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,8 GB en el repo; 1765,12 MB el archivo de pesos) |

## Arquitectura y entrenamiento

El modelo base, `google/siglip2-large-patch16-256`, es un modelo de vision-lenguaje de la familia SigLIP 2 de Google DeepMind. SigLIP 2 emplea una funcion de perdida sigmoide por pares en lugar del softmax usado en CLIP, lo que permite entrenar con lotes mas grandes y mejora el rendimiento en tareas de recuperacion imagen-texto y clasificacion zero-shot. La variante `large-patch16-256` procesa imagenes de 256x256 con parches de 16x16.

Este repositorio concreto no contiene entrenamiento nuevo: es una conversion de precision realizada el 2026-12-17 sin reentrenamiento. Los embeddings de tokens de texto se almacenan en FP16 porque el runner CUDA los convierte antes de usarlos, mientras que los vectores y ciertos tensores sensibles a la precision permanecen en FP32. La validacion se hizo en una NVIDIA RTX 5060 Ti, comparando el checkpoint original y el convertido en inferencia CUDA FP16: en los modos "portable" (794 tensores) y "kernels" (698 tensores) se obtuvieron tensores materializados y salidas de referencia identicos.

## Capacidades

- Representaciones conjuntas de imagen y texto para tareas contrastivas (recuperacion, clasificacion zero-shot, similitud).
- Codificador de texto de SigLIP 2: genera embeddings de texto compatibles con el codificador de vision del modelo base.
- Inferencia en CUDA FP16 con el runtime FastForks.
- No dispone de generacion de texto autoregresiva, tool calling, agentes ni modo de razonamiento: es un modelo de embeddings, no un LLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el componente de texto por si solo no procesa imagenes; requiere el codificador de vision del modelo base.

## Casos de uso

- Recuperacion imagen-texto en buscadores internos: usar los embeddings de texto de este checkpoint junto al codificador de vision de SigLIP 2 para indexar y consultar un catalogo de imagenes por descripcion textual.
- Clasificacion zero-shot de imagenes: calcular la similitud entre embeddings de texto de etiquetas candidatas y embeddings de imagen para clasificar sin entrenamiento adicional.
- Filtrado de contenido en pipelines de moderacion: comparar descripciones textuales con imagenes para detectar coincidencias o discrepancias en un flujo automatizado.
- Sistemas de recomendacion visual: generar embeddings de texto de descripciones de producto y emparejarlos con embeddings de imagen para sugerir articulos similares.
- Anotacion automatica de datasets: asignar etiquetas textuales a imagenes mediante similitud coseno en el espacio conjunto, reduciendo el trabajo manual de etiquetado.
- Integracion en el runtime FastForks: desplegar inferencia CUDA FP16 con un checkpoint de menor tamano (1765,12 MB frente a 3526,20 MB) en equipos con VRAM limitada, como una RTX 5060 Ti.
- Busqueda multimodal en aplicaciones de escritorio: embeber consultas de texto en local y compararlas con un indice de imagenes precalculado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia de salidas entre el checkpoint original y el convertido en CUDA FP16 sobre una RTX 5060 Ti (modos portable con 794 tensores y kernels con 698 tensores, una llamada de referencia cada uno).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo de pesos ocupa 1765,12 MB en FP16, por lo que la inferencia requiere al menos esa cantidad mas el overhead del runtime y del codificador de vision si se usa el modelo completo.
- GPU recomendadas: no disponible; la unica GPU mencionada en la validacion es una NVIDIA RTX 5060 Ti.
- Cabe en GPU de consumo: si, segun la validacion en RTX 5060 Ti.
- Opciones de despliegue: runtime FastForks (libreria `fastforks`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/siglip2-l16-256-text-fp16 | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| google/siglip2-large-patch16-256 | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base oficial) |
| SigLIP 2 otras variantes (base, so400m, etc.) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base oficial y a otras variantes de la familia SigLIP 2; no se dispone de datos de parametros, contexto ni benchmarks para establecer una comparacion cuantitativa con alternativas como CLIP o OpenCLIP.

## Limitaciones y advertencias

- Es un artefacto derivado de un modelo base: no incluye reentrenamiento ni mejoras de capacidades.
- Contiene solo la parte de texto; para tareas imagen-texto requiere los archivos complementarios del modelo original, que FastForks descarga por separado.
- Los embeddings de tokens de texto estan en FP16, lo que puede introducir diferencias minimas frente al checkpoint original en precision completa; el autor recomienda usar los pesos originales para precision completa.
- Uso ligado al ecosistema FastForks: la model card indica que debe usarse una version de FastForks que liste este archivo.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion en la documentacion disponible.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; debe revisarse el archivo NOTICE incluido.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/siglip2-l16-256-text-fp16
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-256
- Checkpoint fuente: https://huggingface.co/google/siglip2-large-patch16-256/resolve/787800c8990e6f058423089178e718139608408c/model.safetensors
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/41615d216a64c6692268d61e4db7f10fc5137f86/tools/convert_fp16.py
- Repositorio FastForks: https://github.com/kleinicke/fastforks
