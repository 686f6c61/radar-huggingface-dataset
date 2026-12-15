# mobilint/sebotnet33ts_256_a1h_in1k

## Resumen

sebotnet33ts_256_a1h_in1k es un modelo de clasificacion de imagenes publicado por Mobilint como parte de su catalogo de modelos compilados para su acelerador Aries-RB. No es un modelo entrenado por Mobilint: se trata de una conversion del checkpoint original `sebotnet33ts_256.a1h_in1k` de la libreria timm (PyTorch Image Models), una variante de la familia SeBoNet con 256 px de resolucion de entrada y preentrenamiento en ImageNet-1k.

El modelo se distribuye en formato MXQv7, un formato propietario de Mobilint pensado para ejecutarse en su hardware, e incluye resultados de una verificacion de release sobre las 50.000 imagenes de validacion de ImageNet con una precision top-1 de 0,79904. Su relevancia es acotada: no es un modelo de proposito general ni un LLM, sino un artefacto de despliegue para un acelerador concreto, con soporte de cuatro modos de ejecucion (single, multi, global4 y global8).

Al tratarse de una publicacion con 0 descargas y 0 likes, sin model card extendida, la informacion disponible se limita a los metadatos del repositorio y al JSON de release check incluido en el README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SeBoNet (variante `sebotnet33ts`, red neuronal convolucional; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; no se detalla precision) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (tamano 20.429.192 bytes, SHA-256 `2b3fefce06b8d459c711d1f29faac6ba249088f0e1f087404d57e8428177903e`) |

## Arquitectura y entrenamiento

La arquitectura es SeBoNet, una familia de redes convolucionales para clasificacion de imagenes. La variante `sebotnet33ts_256` se entrena con entradas de 256x256 px y el sufijo `a1h_in1k` indica la configuracion de aumentos y el preentrenamiento en ImageNet-1k, segun la nomenclatura estandar de timm. No se proporciona informacion sobre numero de capas, canales, operaciones de atencion o mecanismos concretos de la red.

El entrenamiento no lo ha realizado Mobilint: el checkpoint proviene del repositorio `huggingface/pytorch-image-models` (timm) y fue entrenado con el dataset ImageNet-1k. No hay datos disponibles sobre numero de tokens, composicion del dataset, uso de tecnicas de regularizacion, destilacion o ajuste fino. La contribucion de Mobilint consiste en la compilacion del checkpoint a MXQv7 para el acelerador Aries-RB, con soporte para los modos `single`, `multi`, `global4` y `global8`, y en la ejecucion de una verificacion de release (version 1.5.1, run `20261205T111608Z-74f0dc87`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Cuatro modos de ejecucion declarados: `single`, `multi`, `global4` y `global8` (la semantica concreta de cada modo no esta documentada en la informacion disponible).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No se declaran capacidades de vision mas alla de la clasificacion (sin deteccion, segmentacion, OCR ni respuesta a preguntas visuales).

## Casos de uso

- Clasificacion de imagenes en el borde con hardware Mobilint: el modelo se ejecuta en el acelerador Aries-RB en formato MXQv7, lo que permite desplegar un clasificador de 1.000 clases en dispositivos con ese acelerador sin necesidad de recompilar desde PyTorch.
- Filtrado y moderacion de contenido en pipelines de ingesta: con una precision top-1 de ~0,80 en ImageNet, sirve como primera etapa de etiquetado automatico para descartar o enrutar imagenes antes de un modelo mayor.
- Etiquetado automatico de conjuntos de datos: generar pseudo-etiquetas de las 1.000 clases de ImageNet sobre imagenes no etiquetadas para preentrenar o filtrar otros modelos.
- Control de calidad en lineas de produccion industrial: clasificacion de piezas o defectos visuales reentrenando la cabeza sobre las clases propias del dominio.
- Clasificacion de productos en catalogos de comercio electronico: asignar categorias visuales a fotos de producto en lotes, usando el modelo como base y ajustando la capa final.
- Verificacion de pipelines de despliegue: el propio repositorio incluye un release check reproducible (SHA-256, run id, toolchain hash) que permite validar que la compilacion a MXQv7 mantiene la precision (retencion del 98,46 % de la precision top-1 respecto al checkpoint de referencia).

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,79904 | ImageNet val, 50.000 muestras (`imagenet/imagenet-top1@1`) |
| Retencion top-1 | 98,46 % | Respecto al checkpoint de referencia tras la compilacion |

No se han publicado resultados adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto pesa 20,4 MB en MXQv7, pero no se documenta la memoria de trabajo necesaria en el acelerador.
- GPU recomendadas: no aplica; el modelo esta compilado para el acelerador Aries-RB de Mobilint, no para GPU genericas.
- Compatibilidad con GPU de consumo: no disponible. No se indica si el checkpoint puede ejecutarse en CUDA, ROCm o CPU.
- Opciones de despliegue: runtime de Mobilint (libreria `mobilint`) sobre Aries-RB. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de imagenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| sebotnet33ts_256_a1h_in1k (este) | no disponible | 256x256 | 0,79904 (verificado por Mobilint) | apache-2.0 | MXQv7 |
| sebotnet33ts_256.a1h_in1k (timm) | no disponible | 256x256 | no disponible en esta ficha | apache-2.0 | safetensors/PyTorch |
| Otras variantes SeBoNet de timm | no disponible | variable | no disponible | apache-2.0 | safetensors/PyTorch |

La comparativa se limita al checkpoint original de timm, del que este artefacto es una conversion. No se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision cerrado a 1.000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario sin reentrenamiento.
- Precision top-1 de ~0,80: inadecuado para aplicaciones donde un error de clasificacion tenga consecuencias criticas sin una etapa de verificacion posterior.
- Formato MXQv7 propietario: no es portable a otros runtimes ni hardware; requiere el stack de Mobilint y el acelerador Aries-RB.
- La licencia apache-2.0 se hereda del checkpoint de timm; el README advierte de que la publicacion no concede derechos adicionales y que no se registraron terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene revisar para uso comercial.
- Sin model card extendida: no hay informacion sobre sesgos, robustez, comportamiento ante distribuciones fuera de dominio ni evaluacion en subconjuntos de ImageNet.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de uso en produccion ni soporte de la comunidad.
- No apto para tareas generativas, multimodales complejas ni de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/sebotnet33ts_256_a1h_in1k
- Checkpoint original en timm: https://huggingface.co/timm/sebotnet33ts_256.a1h_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/sebotnet33ts_256_a1h_in1k
