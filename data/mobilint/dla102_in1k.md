# mobilint/dla102_in1k

## Resumen

`dla102_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura DLA (Deep Layer Aggregation), originalmente implementado en la libreria `timm` (PyTorch Image Models) de Hugging Face y entrenado sobre ImageNet-1k. La publicacion que nos ocupa, `mobilint/dla102_in1k`, es un paquete de despliegue preparado por Mobilint que empaqueta los pesos en su formato propietario MXQv7 y los asocia al runtime `aries-rb` para su ejecucion en hardware de aceleracion de Mobilint.

No se trata, por tanto, de un modelo nuevo ni de un entrenamiento propio: es una conversion del checkpoint `timm/dla102.in1k` a un formato compilado para inferencia, con metadatos de verificacion de release (hash SHA-256, toolchain, modos de ejecucion soportados) y una evaluacion de exactitud top-1 sobre las 50.000 imagenes de validacion de ImageNet. El resultado reportado es 0,77926 de top-1 accuracy, con una retencion del 99,87 % respecto al modelo de referencia.

Su relevancia es acotada pero practica: sirve como artefacto listo para desplegar en el stack de Mobilint, con modos de ejecucion `single`, `multi`, `global4` y `global8`, y con trazabilidad completa del origen y la licencia. Para desarrolladores que evaluan modelos de vision para edge o aceleradores dedicados, es un ejemplo de empaquetado reproducible mas que un avance arquitectonico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), variante dla102 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; no se detallan precisiones) |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), tamano 35.804.771 bytes |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1000 clases) |
| Runtime | `mobilint` / `aries-rb` |
| Modos de ejecucion | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `1c5d6bb3b7ae4814bc4c345d781da0a3d61b13b5902b3f7c39a2f64075918fe0` |

## Arquitectura y entrenamiento

DLA (Deep Layer Aggregation) es una arquitectura de red convolucional para vision por computador que agrega caracteristicas a traves de niveles jerarquicos mediante bloques de agregacion iterativa y jerarquica. La variante `dla102` corresponde a una de las configuraciones mas profundas de la familia, pensada para tareas de clasificacion y como backbone de deteccion y segmentacion. El modelo fue entrenado sobre ImageNet-1k con el pipeline estandar de `timm`, que aplica aumentos de datos y recetas de entrenamiento habituales en la libreria.

La publicacion de Mobilint no aporta informacion adicional sobre el proceso de entrenamiento (numero de tokens o imagenes vistas, composicion exacta del dataset, uso de tecnicas como mixup, cutmix o destilacion). Lo que si documenta es el proceso de compilacion y verificacion: release check 1.5.1, run `20261205T111608Z-34eb0d71`, toolchain `2ce0bc8a4676`, con `inference_scheme: all` y evaluacion sobre el conjunto de validacion completo de ImageNet (50.000 muestras). El formato de salida es MXQv7, un formato compilado propietario que no es directamente interoperable con PyTorch, ONNX Runtime o llama.cpp.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelismo o batching sobre el runtime `aries-rb`.
- Uso como backbone convolucional para tareas derivadas (deteccion, segmentacion, extraccion de caracteristicas), aunque la publicacion solo valida clasificacion.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.
- No incluye capacidades de vision generativa ni multimodalidad: es un clasificador discriminativo.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Mobilint: el modelo se carga en el runtime `aries-rb` y se ejecuta en modo `single` o `multi` segun el throughput requerido, con la ventaja de que el artefacto ya esta compilado y verificado (hash y toolchain documentados).
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias ImageNet para descartar o etiquetar contenido antes de pasarlo a un pipeline posterior, aprovechando la latencia baja de un modelo convolucional de ~36 MB.
- Etiquetado automatico de datasets: pre-anotar grandes colecciones de imagenes con las 1.000 clases de ImageNet para acelerar la revision humana en proyectos de vision.
- Backbone para modelos de deteccion o segmentacion: reutilizar las caracteristicas de DLA-102 como extractor congelado o ajustable en tareas downstream, dado que DLA se diseno originalmente como backbone jerarquico.
- Clasificacion en edge o dispositivos con acelerador dedicado: el formato MXQv7 y los modos `global4`/`global8` apuntan a despliegues con memoria y computo restringidos donde no cabe un runtime generico de PyTorch.
- Validacion de pipelines de compilacion: usar este modelo como caso de prueba reproducible (release check 1.5.1, SHA-256 fijo) para verificar que una version del toolchain de Mobilint produce resultados consistentes antes de desplegar modelos mayores.
- Benchmark interno de aceleradores: comparar throughput y latencia entre los modos `single`, `multi`, `global4` y `global8` sobre el mismo modelo y conjunto de validacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,77926 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-34eb0d71` |
| Retencion top-1 | 99,87 % | ImageNet val | Respecto al modelo de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | Annotation SHA-256 y sample list SHA-256 documentados |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto pesa 35.804.771 bytes (~34,1 MiB) en formato MXQv7, por lo que la huella de memoria es del orden de decenas de MiB, muy inferior a la de un modelo de lenguaje.
- GPU recomendadas: no disponible. El runtime `aries-rb` y el formato MXQv7 estan orientados al hardware de aceleracion de Mobilint; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU consumer: previsiblemente si por tamano, pero no hay confirmacion de soporte en el runtime publicado.
- Opciones de despliegue: runtime `mobilint` con `aries-rb` (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `mobilint/dla102_in1k` | no disponible | no aplica | 0,77926 | BSD-3-Clause | MXQv7, runtime `aries-rb` |
| `timm/dla102.in1k` | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause (checkpoint) | Pesos PyTorch/timm |
| Otras variantes DLA de `timm` (dla60, dla169, etc.) | no disponible | no aplica | no disponible | BSD-3-Clause / Apache-2.0 | Pesos PyTorch/timm |

La comparativa se limita al ecosistema DLA de `timm`, ya que la informacion proporcionada no incluye resultados de modelos alternativos como ResNet, EfficientNet o ConvNeXt. El dato diferencial de esta publicacion frente a `timm/dla102.in1k` no es la precision sino el empaquetado: formato compilado, modos de ejecucion y trazabilidad de release.

## Limitaciones y advertencias

- Modelo puramente discriminativo: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso fuera de clasificacion de imagenes requiere adaptacion.
- Solo se evalua top-1 sobre ImageNet-1k; no hay datos de top-5, robustez ante corrupciones, sesgo por clase ni rendimiento en dominios fuera de ImageNet.
- Riesgo de confusion entre clases visualmente similares inherente a cualquier clasificador de 1.000 clases; no se documenta calibracion de confianza.
- Licencia dual en el origen: el checkpoint declara BSD-3-Clause y el codigo de `timm` es Apache-2.0. La publicacion indica que "la licencia upstream sigue siendo aplicable; la publicacion no concede derechos adicionales". Verificar antes de uso comercial.
- No se registraron terminos de dataset en el onboarding; el uso de ImageNet-1k puede estar sujeto a condiciones adicionales del dataset original.
- Formato MXQv7 propietario: no es portable a otros runtimes sin reconversion, lo que crea dependencia del toolchain y del hardware de Mobilint.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No se documenta cuantizacion ni precision numerica del artefacto compilado, lo que dificulta estimar degradacion respecto al checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dla102_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/dla102.in1k/tree/6a26488598c084da4499265c6dfe7f5682c09cf5
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- README upstream: https://huggingface.co/timm/dla102.in1k/blob/6a26488598c084da4499265c6dfe7f5682c09cf5/README.md
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla102_in1k
