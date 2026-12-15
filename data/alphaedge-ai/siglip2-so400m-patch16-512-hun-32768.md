# alphaedge-ai/siglip2-so400m-patch16-512-hun-32768

## Resumen

`siglip2-so400m-patch16-512-hun-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por el usuario `alphaedge-ai`. El modelo aplica la tecnica de reduccion de vocabulario conocida como trimming para adaptar el codificador al hungaro, pasando de un vocabulario de 256.000 tokens a 32.768 tokens. El resultado es un modelo un 22,63 % mas pequeno en parametros (879.392.434 frente a 1.136.555.698) y con una huella de memoria notablemente menor.

La reduccion de vocabulario se realizo minando 200.000 textos en hungaro del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente necesarios en ese idioma. El modelo conserva la funcionalidad de clasificacion de imagenes zero-shot y de similitud texto-imagen, pero pierde cobertura en otros idiomas cuyos tokens fueron eliminados. Esta pensado para despliegues en entornos de habla hungara donde el ahorro de memoria y el rendimiento en inferencia son criticos.

Es relevante porque demuestra una via practica de especializacion linguistica de modelos multimodales sin reentrenamiento completo: recortar el vocabulario reduce el coste de despliegue manteniendo el comportamiento del modelo base en el idioma objetivo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer de dos torres) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, sin ventana de contexto textual generativa) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | hungaro (hu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano de patch | 16 |
| Resolucion de imagen | 512 |
| Tamano de vocabulario | 32.768 tokens (original: 256.000) |
| Tamano del repositorio | 3,5 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-so400m-patch16-512`: un codificador vision-lenguaje de dos torres con atencion tipo transformer, disenado para producir embeddings conjuntos de imagen y texto. El modelo base fue entrenado por Google con mejoras en comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original, segun el paper arXiv:2502.14786.

La innovacion de esta variante es el proceso de trimming: se minaron 200.000 textos en hungaro del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original de 256.000 son relevantes en ese idioma. Los tokens no utilizados se eliminaron, reduciendo el vocabulario a 32.768 tokens (una reduccion del 87,20 %) y los parametros totales en un 22,63 %. No se especifica en la informacion disponible si hubo reentrenamiento adicional tras el recorte ni el numero total de tokens de entrenamiento del modelo base.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna etiquetas candidatas en hungaro a una imagen sin entrenamiento especifico.
- Similitud texto-imagen: genera embeddings conjuntos para busqueda y recuperacion multimodal.
- Codificacion de imagenes y textos en un espacio vectorial compartido mediante sentence-transformers.
- Procesamiento de imagenes a resolucion 512 con patches de 16.
- Soporte limitado al idioma hungaro: el vocabulario recortado prioriza tokens hungaros.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en catalogo hungaro: el modelo permite etiquetar productos, fotos o documentos con categorias en hungaro sin entrenar un clasificador especifico, usando la pipeline `zero-shot-image-classification`.
- Busqueda multimodal en hungaro: generar embeddings de imagenes y descripciones textuales para un motor de busqueda que recupere imagenes a partir de consultas en hungaro, aprovechando la similitud coseno entre embeddings.
- Moderacion de contenido visual con etiquetas hungaras: clasificar imagenes contra una lista de categorias de riesgo definidas en hungaro para filtrar contenido en plataformas locales.
- Organizacion de archivos fotograficos: indexar y agrupar imagenes por similitud con descripciones textuales en hungaro, util en archivos digitales o bibliotecas.
- Clasificacion de documentos escaneados: asignar tipos de documento (factura, contrato, recibo) mediante etiquetas en hungaro en pipelines de digitalizacion.
- Despliegue en entornos con memoria limitada: al ser un 22,63 % mas pequeno que el original, es adecuado para servidores o dispositivos con restricciones de VRAM donde el modelo base no cabe con holgura.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones de producto en hungaro para sugerir articulos relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo recortado "deberia comportarse de forma similar al modelo original" en hungaro, pero no aporta cifras concretas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 879 millones de parametros en precision fp32 se requeririan aproximadamente 3,5 GB de pesos; en fp16 unos 1,8 GB; en int8 unos 0,9 GB (estimaciones basadas en el numero de parametros, no en datos publicados).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 en fp16.
- Cabe en GPU consumer: si, por el tamano de parametros (menos de 1.000 millones).
- Opciones de despliegue: sentence-transformers y Transformers (pipeline `zero-shot-image-classification`), segun la model card. No se documentan opciones como vLLM, llama.cpp o Ollama, que no son aplicables a un codificador de embeddings de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Relacion |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-hun-32768` | 879.392.434 | 32.768 | hungaro | Apache 2.0 | Modelo analizado |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | Modelo base, 22,63 % mayor |
| Otros modelos SigLIP 2 recortados | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

El modelo analizado es una especializacion del base de Google: reduce parametros y vocabulario a cambio de perder cobertura multilingue. Frente al modelo base, ofrece menor huella de memoria pero no es adecuado para idiomas distintos del hungaro.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens no hungaros, por lo que el rendimiento en otros idiomas puede degradarse notablemente; la model card lo advierte explicitamente.
- No es un modelo generativo: no sirve para generacion de texto, razonamiento ni conversacion.
- Riesgo de alucinacion en clasificacion: al ser zero-shot, las etiquetas candidatas mal formuladas o fuera del dominio pueden producir asignaciones erroneas.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero hereda los del modelo base y del corpus de minado hungaro.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion.
- Caveat de produccion: el proceso de trimming puede afectar a la calibracion de las puntuaciones de similitud; no hay benchmarks publicados que validen el rendimiento tras el recorte.
- El modelo tiene muy pocas descargas (28) y ningun like, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-hun-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
