# mobilint/rexnet_150_nav_in1k

## Resumen

`mobilint/rexnet_150_nav_in1k` es un clasificador de imagenes basado en la arquitectura ReXNet-150, publicado por Mobilint como artefacto compilado para su runtime propio. No es un modelo de lenguaje ni un modelo generativo: es un backbone convolucional de vision entrenado sobre ImageNet-1k que predice una de las 1000 clases estandar de dicha base de datos. El checkpoint original procede del proyecto `timm` (PyTorch Image Models) de Hugging Face, concretamente de la variante `rexnet_150.nav_in1k`.

El repositorio distribuye el modelo en formato MXQv7 (formato propietario de Mobilint, no safetensors ni GGUF), con un unico fichero de 14.678.910 bytes (aproximadamente 14 MB), lo que indica pesos cuantizados y compilados para el acelerador `aries-rb` de Mobilint. El modelo declara soporte para cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y una precision top-1 de 0,80014 sobre las 50.000 imagenes de validacion de ImageNet.

Su relevancia es acotada pero concreta: sirve como referencia de despliegue de un clasificador de imagenes compacto en hardware de borde de Mobilint, y como punto de comparacion frente al checkpoint `timm` original. La licencia declarada en la model card es MIT, aunque el codigo de `timm` del que deriva se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReXNet-150 (red convolucional con expansion lineal de canales y atencion por canal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en MXQv7 (14.678.910 bytes) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (model card); codigo upstream `timm` bajo Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); no se distribuyen safetensors ni GGUF |
| Entrada | imagen RGB, 1000 clases de salida (ImageNet-1k) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `52e954302786d8ed583f581e6caaf866f8ba7d441081717170089ec1e54ba23c` |

## Arquitectura y entrenamiento

ReXNet (Rank Expansion Network) es una familia de redes convolucionales disenada para mitigar el cuello de botella de representacion que aparece en las CNN profundas cuando los canales crecen de forma demasiado agresiva en las primeras capas. La idea central es una expansion lineal del numero de canales por etapa, combinada con mecanismos de atencion por canal (squeeze-and-excitation) y una planificacion de profundidad y anchura derivada de un analisis de rango de las activaciones. La variante `150` corresponde a la configuracion de mayor profundidad de la familia ReXNet publicada en `timm`.

El entrenamiento del checkpoint original `rexnet_150.nav_in1k` se realizo sobre ImageNet-1k con el pipeline de entrenamiento de `timm` (receta `nav_in1k`), que incluye aumentos de datos estandar como RandAugment, Mixup, CutMix y borrado aleatorio, junto con regularizacion por suavizado de etiquetas y decaimiento de pesos. No se dispone de informacion detallada sobre el numero exacto de epocas, el tamano de lote, la resolucion de entrenamiento ni el uso de destilacion en la informacion proporcionada.

El artefacto publicado por Mobilint no es el checkpoint de PyTorch, sino una compilacion realizada con su toolchain (hash `2ce0bc8a4676`, release 1.5.1) para el acelerador `aries-rb`. La compilacion usa el esquema de inferencia `all` y genera un unico fichero MXQv7. La evaluacion de la release se ejecuto con el run `20261205T111608Z-7a80fda7` sobre el conjunto de validacion completo de ImageNet.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con una precision top-1 reportada de 0,80014 sobre 50.000 muestras.
- Inferencia compilada para el acelerador `aries-rb` de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Retencion de precision del 99,624 % respecto al modelo de referencia tras la compilacion, segun el campo `retention_percent.top1_accuracy` de la ficha de release.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni modo de razonamiento extendido: es exclusivamente un clasificador de vision.
- No dispone de capacidades multilingues ni de procesamiento de audio.
- No se documentan capacidades de deteccion, segmentacion ni extraccion de embeddings, aunque el backbone podria reutilizarse como extractor de caracteristicas si el runtime lo permite (no disponible en la informacion proporcionada).

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware de borde: el modelo se despliega en el acelerador `aries-rb` mediante el runtime de Mobilint y devuelve una etiqueta ImageNet-1k por imagen, con un artefacto de 14 MB que cabe en memoria de dispositivos con recursos limitados.
- Filtrado previo en pipelines de vision: usar la salida top-1 como etapa de descarte rapido antes de un modelo mayor (deteccion, OCR o un VLM), reduciendo el coste computacional en las imagenes que no requieren analisis fino.
- Etiquetado automatico de conjuntos de datos: clasificar lotes de imagenes no etiquetadas con las 1000 clases de ImageNet para preanotar y acelerar la revision humana en tareas de curacion de datos.
- Monitorizacion de camaras en entornos controlados: clasificar fotogramas en categorias genericas (vehiculos, animales, objetos de interior) cuando las clases de interes coinciden con las de ImageNet-1k.
- Benchmark de despliegue y validacion de toolchain: emplear el modelo como caso de prueba reproducible (SHA-256 y run_id documentados) para verificar que una instalacion del runtime de Mobilint reproduce la precision top-1 de 0,80014.
- Comparativa de cuantizacion y modos de ejecucion: medir el impacto de los modos `single`, `multi`, `global4` y `global8` sobre latencia y precision en el acelerador `aries-rb`, usando la retencion del 99,624 % como referencia.
- Prototipado de clasificadores personalizados: partir del backbone ReXNet-150 y reentrenar la cabeza de clasificacion para un dominio especifico, aprovechando que el checkpoint original de `timm` esta disponible bajo licencia permisiva.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,80014 | ImageNet-1k (val) | 50.000 |
| Retencion top-1 tras compilacion | 99,624 % | ImageNet-1k (val) | 50.000 |

Los datos provienen de la release check 1.5.1 de Mobilint (run `20261205T111608Z-7a80fda7`, toolchain `2ce0bc8a4676`), con protocolo `imagenet/imagenet-top1@1` y conjunto de evaluacion `imagenet/val/all-50000`. No se han publicado en la informacion disponible resultados de top-5, latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 14.678.910 bytes en disco, pero no se especifica el consumo de memoria en el acelerador.
- GPU recomendadas: el modelo esta compilado para el acelerador `aries-rb` de Mobilint; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CPU.
- Cabe en GPU de consumo: no disponible; el despliegue previsto es sobre hardware de Mobilint, no sobre GPU generica.
- Opciones de despliegue: runtime de Mobilint con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet-1k | Licencia | Formato |
|---|---|---|---|---|---|
| `mobilint/rexnet_150_nav_in1k` | no disponible | imagen RGB, 1000 clases | 0,80014 | MIT (card) / Apache-2.0 (codigo timm) | MXQv7 |
| `timm/rexnet_150.nav_in1k` | no disponible | imagen RGB, 1000 clases | no disponible en la informacion | MIT segun model card upstream | PyTorch (safetensors) |
| Otras variantes ReXNet de `timm` (p. ej. `rexnet_100`, `rexnet_130`, `rexnet_200`) | no disponible | imagen RGB, 1000 clases | no disponible en la informacion | MIT / Apache-2.0 | PyTorch (safetensors) |

La comparativa se limita a la familia ReXNet porque no se han proporcionado datos de arquitecturas alternativas (EfficientNet, MobileNetV3, ConvNeXt) en la informacion disponible. La diferencia principal entre el artefacto de Mobilint y el checkpoint de `timm` es el formato y el runtime objetivo: MXQv7 compilado para `aries-rb` frente a pesos PyTorch genericos.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1000 clases de ImageNet-1k; no detecta objetos, no segmenta, no genera texto y no responde a instrucciones.
- La precision top-1 de 0,80014 implica una tasa de error cercana al 20 % en ImageNet-1k; no es adecuado para tareas donde un falso positivo o un falso negativo tenga consecuencias criticas sin una etapa de verificacion posterior.
- Riesgo de sesgo heredado del conjunto de entrenamiento ImageNet-1k: las clases y su distribucion reflejan la anotacion original y pueden penalizar categorias poco representadas o contextos culturales distintos.
- La licencia presenta una ambiguedad documentada: la model card declara MIT, mientras que el codigo de `timm` del que deriva se distribuye bajo Apache-2.0. La propia ficha indica que "the upstream license remains applicable; publication grants no additional rights". Conviene revisar ambas licencias antes de un uso comercial.
- El formato MXQv7 es propietario de Mobilint y no es portable a otros runtimes; el modelo no se puede cargar directamente en PyTorch, ONNX Runtime o TensorFlow sin el toolchain de Mobilint.
- No se documentan los terminos de uso del conjunto de datos de entrenamiento (ImageNet-1k); la ficha indica que no se registro ningun hallazgo sobre los terminos del dataset en el onboarding.
- No hay informacion sobre calibracion de la cuantizacion, sensibilidad a resolucion de entrada distinta de la de entrenamiento, ni comportamiento en dominios fuera de ImageNet.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/rexnet_150_nav_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/rexnet_150.nav_in1k
- Model card upstream (commit referenciado): https://huggingface.co/timm/rexnet_150.nav_in1k/blob/d8c6735808195e0af84bcbb28ec70a25840d1dc4/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/rexnet_150_nav_in1k
