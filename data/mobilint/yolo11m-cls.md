# mobilint/YOLO11m-cls

## Resumen

YOLO11m-cls es la variante de clasificacion de imagenes del modelo YOLO11 de Ultralytics, empaquetada y cuantizada por Mobilint para su despliegue sobre su acelerador NPU "aries-rb". El modelo original pertenece a la familia YOLO11 (You Only Look Once, version 11), desarrollada por Ultralytics, y esta variante concreta se publica en formato MXQv7, un formato propietario de Mobilint derivado de ONNX, con el objetivo de ejecutarse de forma optimizada en hardware de inferencia dedicado.

La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje, sino de un clasificador de imagenes de vision por computador con 12,8 MB de pesos cuantizados, pensado para tareas de clasificacion de imagen a gran escala en entornos de borde o aceleradores especificos. La model card reporta una precision top-1 de 0,77268 sobre las 50 000 imagenes de validacion de ImageNet, con una retencion del 99,92 % respecto al modelo de referencia, lo que indica una cuantizacion muy agresiva en tamano pero con perdida de precision minima.

Se trata, por tanto, de un artefacto de despliegue mas que de un modelo de proposito general: su utilidad esta ligada al ecosistema Mobilint y a los modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`), y su licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia YOLO11 (variante de clasificacion, `m` de medium); arquitectura interna exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | Cuantizacion propietaria Mobilint en formato MXQv7; niveles exactos (INT8/INT4) no disponibles |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin etiquetas de idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (derivado de ONNX); tamano del fichero 12 794 173 bytes (SHA-256 `20d7ac70...b51c89`) |
| Tamano del repositorio | 0,1 GB |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Modelo base | Ultralytics/YOLO11 (relacion: quantized) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo base es YOLO11 de Ultralytics, una familia de redes neuronales convolucionales de una sola etapa orientada a deteccion, segmentacion y clasificacion de imagenes. Esta variante `YOLO11m-cls` corresponde a la cabeza de clasificacion del modelo de tamano medio (`m`). No se dispone en la informacion proporcionada de detalles sobre el numero de capas, bloques (C3k2, C2PSA u otros propios de YOLO11) ni de la composicion exacta del backbone de esta variante de clasificacion.

El proceso de entrenamiento del modelo original corresponde a Ultralytics (no documentado en esta ficha). Lo que si documenta la model card es el proceso de cuantizacion y compilacion de Mobilint: el modelo se convierte a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`), con `inference_scheme: all`, y se valida mediante un "release check" version 1.5.1 con identificador de ejecucion `20261205T091500Z-db045268`. La evaluacion se realiza sobre el conjunto de validacion completo de ImageNet (50 000 muestras, protocolo `imagenet/imagenet-top1@1`), con hashes de anotaciones y de lista de muestras documentados para trazabilidad. La retencion de precision top-1 respecto al modelo sin cuantizar es del 99,9224 %, lo que sugiere que la cuantizacion apenas degrada la precision del modelo original.

## Capacidades

- Clasificacion de imagenes en 1 000 clases de ImageNet (top-1 de 0,77268 sobre el conjunto de validacion).
- Inferencia optimizada sobre el acelerador NPU "aries-rb" de Mobilint mediante el formato MXQv7.
- Ejecucion en cuatro esquemas de inferencia: `single`, `multi`, `global4` y `global8`, que permiten distintos modos de paralelizacion o procesamiento por lotes sobre el hardware objetivo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de lenguaje natural.
- No se documentan capacidades multimodales mas alla de la vision (sin audio, sin video explicito, sin texto).
- No se documenta soporte multilingue (no aplica a un clasificador de imagenes).

## Casos de uso

- Clasificacion de imagenes a gran escala en servidores con acelerador Mobilint aries-rb: el modelo procesa lotes de imagenes con los modos `global4`/`global8` para maximizar el rendimiento del NPU, adecuado para pipelines de etiquetado automatico o moderacion de contenido donde se requiere baja latencia y consumo reducido.
- Moderacion de contenido en plataformas UGC: clasificacion rapida de imagenes subidas por usuarios en categorias de ImageNet como filtro de primera linea, con 12,8 MB de pesos que caben en memoria de un acelerador de borde.
- Sistemas de vision en el borde (edge computing): despliegue en dispositivos con NPU aries-rb para tareas de inspeccion visual o clasificacion en fabrica, donde el modelo cuantizado de 12,8 MB permite inferencia local sin conexion a la nube.
- Pipeline de preetiquetado para entrenamiento de modelos mayores: uso del clasificador como generador de etiquetas iniciales sobre grandes volumenes de imagenes no etiquetadas, aprovechando su precision top-1 del 77,3 % y su bajo coste computacional.
- Clasificacion de productos en comercio electronico: categorizacion automatica de imagenes de catalogo en las clases de ImageNet, integrable en un backend con el runtime `mobilint`.
- Investigacion en cuantizacion y compilacion de modelos: el artefacto incluye hashes, protocolo de evaluacion y toolchain documentados, lo que lo convierte en un caso reproducible para estudiar la retencion de precision (99,92 %) tras cuantizacion agresiva a MXQv7.
- Benchmarking de aceleradores NPU: comparacion de los modos `single`, `multi`, `global4` y `global8` sobre el mismo modelo y conjunto de datos para caracterizar el rendimiento del aries-rb.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50 000 muestras) | Top-1 accuracy | 0,77268 | Release check 1.5.1, run `20261205T091500Z-db045268`, toolchain `2ce0bc8a4676` |
| Retencion tras cuantizacion | Top-1 accuracy retention | 99,9224 % | Respecto al modelo base sin cuantizar |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, latencia, throughput) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos MXQv7 ocupa 12 794 173 bytes (aproximadamente 12,8 MB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no aplica directamente; el modelo esta compilado para el acelerador NPU "aries-rb" de Mobilint. No se documenta soporte para GPU NVIDIA/AMD en la informacion proporcionada.
- Cabe en GPU consumer: no se documenta ejecucion sobre GPU consumer; el formato MXQv7 es propietario de Mobilint y requiere su runtime.
- Opciones de despliegue: libreria `mobilint` (runtime del fabricante) sobre hardware aries-rb. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11m-cls (Mobilint, MXQv7) | no disponible (pesos de 12,8 MB) | no aplica | Top-1 ImageNet 0,77268 | AGPL-3.0 | Hugging Face (mobilint/YOLO11m-cls) |
| Ultralytics YOLO11 (modelo base) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics / Hugging Face (Ultralytics/YOLO11) |
| Otras variantes YOLO11-cls (n, s, l, x) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables (ResNet, EfficientNet, ConvNeXt u otras variantes YOLO11) para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones copyleft. El uso en servicios en red puede requerir la publicacion del codigo fuente derivado; es una restriccion importante para integracion en productos comerciales cerrados.
- Dependencia de hardware propietario: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` estan ligados al acelerador aries-rb y a la libreria `mobilint`; no es portable a otros runtimes sin reconversion.
- Clasificador limitado a las 1 000 clases de ImageNet: no cubre categorias fuera de ese vocabulario ni tareas de deteccion, segmentacion o generacion.
- Precision top-1 del 77,3 %: implica un 22,7 % de errores top-1 en ImageNet; puede ser insuficiente para aplicaciones de alta criticidad sin una etapa de verificacion adicional.
- Riesgo de sesgo heredado del modelo base: no se documenta analisis de sesgos por clase, demografia o dominio en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas confiadas (falsos positivos) en imagenes fuera de distribucion.
- Documentacion escasa: no se detallan parametros totales, arquitectura interna, composicion del dataset de entrenamiento ni metricas de latencia/throughput.
- Repositorio con muy baja traccion (18 descargas, 0 likes): menor probabilidad de soporte comunitario o mantenimiento continuado.
- Idiomas: no aplica; no hay soporte linguistico al ser un modelo de vision.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11m-cls
- Repositorio de artefactos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO11m_cls
- Repositorio Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
