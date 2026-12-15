# alphaedge-ai/siglip2-so400m-patch16-512-jav-16384

## Resumen

`alphaedge-ai/siglip2-so400m-patch16-512-jav-16384` es una version recortada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, concretamente del checkpoint `google/siglip2-so400m-patch16-512`, adaptada al javanes mediante reduccion de vocabulario. El autor del ajuste es alphaedge-ai y el modelo se publica bajo licencia Apache 2.0 en Hugging Face, con pipeline de clasificacion de imagenes zero-shot y soporte en `sentence-transformers`.

El modelo conserva la arquitectura SigLIP 2 (encoder de vision y encoder de texto entrenados de forma contrastiva con perdida sigmoidea) pero reduce el vocabulario de 256.000 a 16.384 tokens, un 93,60 % menos, lo que se traduce en 860.518.066 parametros frente a los 1.136.555.698 del original, una reduccion del 24,29 %. El objetivo es disminuir la huella de memoria y acelerar la inferencia en tareas de similitud imagen-texto y clasificacion zero-shot en javanes, a costa de degradar el rendimiento en otros idiomas cuyos tokens se han eliminado.

Es relevante porque demuestra una tecnica de compresion de vocabulario aplicada a un modelo multimodal moderno, util para despliegues en entornos con recursos limitados y para lenguas de bajos recursos como el javanes. El repositorio ocupa 3,4 GB y el modelo se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje contrastivo, patch 16, resolucion 512) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `quantized` indica relacion con el modelo base por trimming) |
| Idiomas soportados | javanes (jv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-so400m-patch16-512`, un codificador SigLIP 2 con tamano "so400m" (small/optimized 400M aprox.) y parches de 16x16 a 512 pixeles de resolucion. SigLIP 2 emplea dos torres (vision y texto) entrenadas con una funcion de perdida sigmoidea en lugar de softmax, lo que permite escalar el entrenamiento contrastivo. El modelo base fue entrenado por Google con datos multilingues y objetivos mejorados de comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786.

Sobre ese checkpoint, alphaedge-ai aplico el metodo de trimming descrito en el blog de Hugging Face: se minaron 172.668 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en javanes y se recorto el vocabulario del tokenizador y de la matriz de embeddings de 256.000 a 16.384 tokens. No se especifica si hubo reentrenamiento adicional tras el recorte; la model card indica que el modelo recortado "deberia comportarse de forma similar al original" en el idioma objetivo. No se dispone de datos sobre numero de tokens de entrenamiento del modelo base ni sobre fases de RLHF/DPO (no aplicables a un modelo contrastivo).

## Capacidades

- Clasificacion de imagenes zero-shot: asigna etiquetas candidatas en javanes a una imagen dada y devuelve puntuaciones de probabilidad.
- Similitud imagen-texto: genera embeddings alineados de imagenes y textos para busqueda y recuperacion multimodal.
- Recuperacion y ranking multimodal: permite ordenar textos por relevancia respecto a una imagen o viceversa.
- Soporte en `sentence-transformers` mediante `encode()` y `similarity()`.
- Soporte en `transformers` mediante el pipeline `zero-shot-image-classification`.
- Capacidad multilingue limitada al javanes; el recorte de vocabulario elimina tokens de otros idiomas.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en javanes: etiquetar fotos de producto, documentos escaneados o imagenes de redes sociales con categorias definidas por el usuario en javanes, sin necesidad de entrenamiento especifico.
- Busqueda multimodal en javanes: indexar un catalogo de imagenes y recuperarlas a partir de consultas textuales en javanes usando los embeddings de ambas torres.
- Moderacion de contenido visual: filtrar imagenes que coincidan con descripciones de contenido no permitido expresadas en javanes, aprovechando la clasificacion zero-shot.
- Organizacion de archivos y bibliotecas de imagenes: agrupar y etiquetar automaticamente imagenes por similitud con descripciones en javanes en entornos con poca memoria disponible.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones de productos en javanes para ordenar resultados.
- Investigacion en lenguas de bajos recursos: servir como punto de partida para experimentos de vision-lenguaje en javanes con un modelo mas ligero que el original.
- Despliegue en dispositivos con recursos limitados: al reducir un 24,29 % los parametros, es viable en GPUs de gama media o en entornos edge donde el modelo base no cabria con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de tamano (vocabulario y parametros) y no incluye metricas de exactitud, recuperacion o comparativas numericas frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB en fp16 (860M parametros x 2 bytes) mas overhead de activaciones y del encoder de vision; en torno a 1 GB con cuantizacion a 8 bits y menos con 4 bits, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y potencialmente `optimum` o exportacion a ONNX; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de embeddings contrastivo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-jav-16384 | 860.518.066 | 16.384 | javanes | Apache 2.0 | Version trimmed del SigLIP 2 so400m |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | Modelo base original |
| Otros SigLIP 2 trimmed para lenguas de bajos recursos | no disponible | no disponible | segun variante | Apache 2.0 | Familia de recortes publicados por la comunidad |

La comparativa se limita al modelo base y a la familia de versiones trimmed, ya que no se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas; el rendimiento fuera del javanes puede degradarse notablemente.
- Al ser un modelo contrastivo, no genera texto ni razona; no debe usarse para tareas generativas.
- No se han publicado benchmarks que validen la degradacion real frente al modelo original en javanes.
- Riesgo de sesgos heredados del dataset de entrenamiento del modelo base (datos web multilingues) y del dataset de minado `lbourdois/fineweb-2-trimming`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de minado pueden tener condiciones adicionales que conviene revisar.
- El tag `quantized` en los metadatos indica la relacion con el modelo base por trimming, no una cuantizacion numerica de pesos; no hay versiones GGUF ni int8/int4 oficiales.
- El modelo tiene pocas descargas (34) y ningun "like", por lo que no hay validacion comunitaria extensa.
- No se especifica si el modelo fue reentrenado tras el recorte, lo que introduce incertidumbre sobre su calibracion en javanes.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-jav-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
