# mobilint/dla102x2_in1k

## Resumen

`dla102x2_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura DLA (Deep Layer Aggregation) con factor de expansion x2, originalmente entrenado sobre ImageNet-1k por el proyecto `timm` (pytorch-image-models) de Hugging Face. Mobilint publica esta variante empaquetada y compilada en su formato propietario MXQv7 dentro del repositorio `mobilint/dla102x2_in1k`, orientada a su runtime `mobilint` y a su familia de aceleradores `aries-rb`.

El modelo resuelve la tarea clasica de clasificacion de imagenes en 1.000 clases (ImageNet-1k) con un rendimiento de 0,79208 de top-1 accuracy medido sobre las 50.000 imagenes de validacion, lo que supone una retencion del 99,71 % respecto al checkpoint de referencia. Su relevancia practica radica en que no es un modelo generativo ni un LLM, sino un clasificador convolucional empaquetado para despliegue en hardware especifico de Mobilint, con modos de ejecucion `single`, `multi`, `global4` y `global8`.

El repositorio ocupa 0,3 GB y el artefacto principal tiene un tamano exacto de 286.919.061 bytes. No se publican datos sobre idiomas (no aplica a un clasificador de imagenes), numero de parametros ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), variante x2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no disponible (clasificador de imagenes, sin componente linguistico) |
| Licencia | BSD-3-Clause (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (empaquetado para runtime `mobilint`); el origen es un checkpoint timm en PyTorch |
| Tarea | Image classification (ImageNet-1k, 1.000 clases) |
| Tamano del artefacto | 286.919.061 bytes (aprox. 0,3 GB) |
| SHA-256 | `d7e9d502708318a7046e74359ca6f0c7a53452966567c33535f58bf97ac20652` |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| Dataset de entrenamiento | ImageNet-1k |
| Dataset de evaluacion | ImageNet val (50.000 muestras) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DLA (Deep Layer Aggregation), una red convolucional que agrega caracteristicas de forma jerarquica mediante bloques de fusion entre etapas y dentro de cada etapa. La variante `x2` indica un factor de expansion del doble en los canales de los bloques. El checkpoint original procede de `timm` (`timm/dla102x2.in1k`) y fue entrenado sobre ImageNet-1k; no se detallan en la informacion disponible el numero de tokens (no aplica), el numero de epocas, el optimizador ni si hubo tecnicas de aumento de datos especificas.

La innovacion relevante de esta publicacion no esta en el entrenamiento sino en el empaquetado: Mobilint convierte el checkpoint timm a su formato MXQv7 y lo valida con su toolchain (release 1.5.1, toolchain hash `2ce0bc8a4676`, run `20261205T111608Z-85ec9bc3`). El modelo compilado soporta cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que corresponden a distintas estrategias de paralelismo o agregacion en el hardware `aries-rb`. La retencion de precision tras la compilacion es del 99,71 % en top-1, lo que indica que la conversion a MXQv7 apenas degrada el rendimiento del checkpoint original.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en el runtime `mobilint` sobre hardware `aries-rb`.
- Ejecucion en cuatro modos (`single`, `multi`, `global4`, `global8`) segun la configuracion de despliegue.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Mobilint: el modelo se despliega en el runtime `mobilint` con el artefacto MXQv7 y clasifica imagenes en las 1.000 clases de ImageNet con 0,792 de top-1, adecuado para pipelines de etiquetado automatico en hardware `aries-rb`.
- Filtrado y moderacion de contenido visual: al ser un clasificador ligero (0,3 GB) puede ejecutarse en el borde para descartar o etiquetar imagenes antes de enviarlas a un modelo mayor, reduciendo coste de computo.
- Organizacion automatica de bibliotecas de imagenes: clasificacion de fotos en categorias de ImageNet para indexacion y busqueda en aplicaciones de gestion de medios.
- Validacion de calidad en lineas de inspeccion visual: uso como clasificador base para detectar categorias de objeto en imagenes de camara industrial, siempre que las clases de interes coincidan con las de ImageNet-1k.
- Benchmarking de hardware y toolchain: el modelo sirve como referencia reproducible (SHA-256 y run ID publicados) para medir latencia y throughput de los aceleradores `aries-rb` en los distintos modos de ejecucion.
- Prototipado de pipelines de vision en el borde: al ser un checkpoint timm conocido, permite comparar el rendimiento del modelo original en PyTorch frente a la version compilada MXQv7 para decidir si merece la pena la conversion.
- Clasificacion previa en sistemas de recuperacion de imagenes: generar etiquetas top-k para alimentar un indice vectorial o un motor de busqueda multimodal.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,79208 | ImageNet val | 50.000 |
| Retencion top-1 tras compilacion | 99,71 % | ImageNet val | 50.000 |

Protocolo de evaluacion: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`. No se han publicado resultados de otros benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 286.919.061 bytes (aprox. 0,3 GB), por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponible; el modelo esta orientado al hardware `aries-rb` de Mobilint y al runtime `mobilint`, no a GPU genericas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: runtime `mobilint` con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/dla102x2_in1k` | DLA x2 | no disponible | no aplica | 0,79208 | BSD-3-Clause | Hugging Face (formato MXQv7) |
| `timm/dla102x2.in1k` | DLA x2 | no disponible | no aplica | no disponible en la info | BSD-3-Clause (checkpoint) | Hugging Face (PyTorch) |
| Otras variantes DLA de timm (p. ej. `dla102.in1k`, `dla169.in1k`) | DLA | no disponible | no aplica | no disponible en la info | BSD-3-Clause / Apache-2.0 | Hugging Face |

La comparativa se limita a la familia DLA de `timm`, ya que no se han proporcionado datos de modelos alternativos como ResNet, EfficientNet o ConvNeXt. El modelo de Mobilint se diferencia del checkpoint original de timm por el empaquetado MXQv7 y la validacion en hardware `aries-rb`, no por una mejora de precision.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo generativo ni un LLM, por lo que no debe evaluarse con criterios de contexto, idioma o razonamiento.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de clasificacion erronea en clases fuera de la distribucion de ImageNet.
- La licencia declarada es BSD-3-Clause para el checkpoint, mientras que el codigo de timm es Apache-2.0; el autor advierte de que la publicacion no concede derechos adicionales y que la licencia upstream sigue siendo aplicable.
- No se registraron terminos de dataset en el onboarding; el entrenamiento se hizo sobre ImageNet-1k, cuyos terminos de uso deben verificarse por separado para uso comercial.
- El modelo esta acoplado al runtime `mobilint` y al hardware `aries-rb`; no se documenta portabilidad a otros backends.
- No se dispone de datos sobre sesgos, latencia, throughput ni comportamiento en dominios distintos de ImageNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dla102x2_in1k
- Checkpoint original timm: https://huggingface.co/timm/dla102x2.in1k/blob/6972f7294f2e15599023e2ed5497851451792f0e/README.md
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla102x2_in1k
