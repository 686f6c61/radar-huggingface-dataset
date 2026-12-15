# mobilint/efficientdetv2_ds

## Resumen

EfficientDetV2-DS es un modelo de deteccion de objetos publicado por Mobilint en formato MXQv7, una representacion compilada y cuantizada disenada para ejecutarse en el acelerador de inferencia ARIES-RB de la propia compania. El modelo deriva de la implementacion de EfficientDet en PyTorch de Ross Wightman (`rwightman/efficientdet-pytorch`) y se distribuye bajo licencia Apache 2.0.

El artefacto principal es un fichero MXQ de 51.183.249 bytes (aproximadamente 48,8 MiB) con hash SHA-256 verificado, orientado a la tarea de deteccion de objetos con cajas delimitadoras (pipeline `object-detection`). No es un modelo de lenguaje ni un modelo multimodal generativo: es un detector de vision por computador de proposito especifico.

Su relevancia radica en que forma parte del catalogo de modelos verificados de Mobilint (`mblt-model-arxiv`), con resultados de evaluacion reproducibles sobre COCO val2017 (5000 muestras) y una retencion de precision del 98,08 % respecto al modelo de referencia tras la compilacion. Es un ejemplo de flujo de despliegue hardware-aware: entrenamiento en PyTorch, exportacion a ONNX y compilacion a un formato propietario con modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet (familia EfficientDetV2, implementacion `rwightman/efficientdet-pytorch`); variante DS no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye ya compilado en formato MXQv7; no se especifica el esquema de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (fichero MXQ de 51.183.249 bytes); el repositorio incluye tambien etiqueta `onnx` |
| Tamano del repositorio | 0,1 GB |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| SHA-256 del artefacto | `b8029719403b1e3dafc913e1d860a72e900ed889505f8a7cacb0dc3c5028c54c` |

## Arquitectura y entrenamiento

EfficientDet es una familia de detectores de objetos de una etapa (single-stage) que combina un backbone EfficientNet con un modulo de fusion de caracteristicas bidireccional (BiFPN) y cabezas de prediccion compartidas para clasificacion y regresion de cajas. La implementacion de referencia indicada por el autor es `rwightman/efficientdet-pytorch`, una reimplementacion en PyTorch de la arquitectura original.

El sufijo "DS" de `efficientdetv2_ds` no se explica en la informacion disponible, por lo que no es posible confirmar si se refiere a una variante de backbone, a una configuracion de destilacion o a una nomenclatura interna de Mobilint. Tampoco se detallan el numero de tokens de entrenamiento (no aplica en sentido estricto a vision), la composicion del dataset de entrenamiento ni si se emplearon tecnicas de aumento de datos o ajuste fino especificas. Lo que si se documenta es el proceso de compilacion: el modelo se exporta y compila a MXQv7 mediante el toolchain de Mobilint (hash `2ce0bc8a4676`, release 1.5.1) con el esquema de inferencia `all`, y se ofrecen cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que presumiblemente controlan el paralelismo o la agregacion de resultados en el acelerador ARIES-RB.

## Capacidades

- Deteccion de objetos con cajas delimitadoras sobre imagenes, en el pipeline `object-detection`.
- Evaluacion estandarizada sobre COCO val2017 con la metrica COCO bbox mAP@[0.50:0.95].
- Ejecucion en el acelerador ARIES-RB de Mobilint mediante el formato MXQv7 y la libreria `mobilint`.
- Cuatro modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`) para adaptar el despliegue al hardware disponible.
- No se documentan capacidades de segmentacion, estimacion de pose, vision-lenguaje, tool calling, agentes ni generacion de texto: el modelo es exclusivamente un detector de objetos.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos edge con acelerador ARIES-RB: el modelo se distribuye ya compilado en MXQv7, lo que elimina la necesidad de exportar y compilar en el dispositivo y permite cargar el artefacto directamente con la libreria `mobilint`.
- Control de calidad en lineas de produccion industrial: deteccion de piezas defectuosas o ausentes en imagenes de camara, con un mAP@[0.50:0.95] de 0,491 sobre COCO como referencia de precision generalista antes de ajuste fino.
- Videovigilancia y analitica de aforo: conteo y localizacion de personas u objetos en flujos de video, aprovechando los modos `multi` y `global4`/`global8` para procesar lotes o agregar detecciones entre fotogramas.
- Sistemas de asistencia a la conduccion o robotica movil: deteccion de peatones, vehiculos y obstaculos en imagenes de camara, con la ventaja de un artefacto de menos de 50 MiB apto para memoria limitada.
- Automatizacion de inventario y logistica: localizacion de articulos en estanterias o cintas transportadoras a partir de imagenes fijas o secuencias.
- Validacion de pipelines de vision antes de entrenar un detector propio: el modelo sirve como linea base reproducible (release check 1.5.1, run `20261205T091500Z-42808172`) para comparar la retencion de precision tras la compilacion a MXQ.
- Investigacion en cuantizacion y compilacion hardware-aware: el paquete incluye metadatos de evaluacion (hashes de anotaciones y de lista de muestras) que permiten reproducir la medicion de retencion del 98,08 %.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo | Conjunto de evaluacion |
|---|---|---|---|
| mAP@[0.50:0.95] | 0,49098 | `coco/coco-bbox-map@1` | `coco/val2017/all` (5000 muestras) |
| Retencion de mAP@[0.50:0.95] | 98,08 % | respecto al modelo de referencia | mismo conjunto |

Los datos provienen del release check 1.5.1, run `20261205T091500Z-42808172`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados desglosados por clase, por tamano de objeto (AP small/medium/large) ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQ ocupa 51.183.249 bytes (aproximadamente 48,8 MiB), lo que sugiere un modelo compacto, pero no se especifica el pico de memoria de activaciones durante la inferencia.
- GPU recomendadas: no disponible. El modelo esta orientado al acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA, AMD ni con CPU.
- Cabe en GPU consumer: no disponible. No se indica si el formato MXQv7 puede ejecutarse en GPUs de consumo; el formato es propietario y depende de la libreria `mobilint`.
- Opciones de despliegue: libreria `mobilint` sobre hardware ARIES-RB. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni TensorRT, que ademas no son herramientas orientadas a este tipo de detector.
- Latencia y throughput: no disponibles. No se publican mediciones de FPS ni de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientDetV2-DS (Mobilint) | no disponible | no aplica | mAP@[0.50:0.95] 0,491 (val2017, 5000 muestras) | Apache 2.0 | MXQv7 en Hugging Face, orientado a ARIES-RB |
| EfficientDet (familia original, Google) | no disponible en esta ficha | no aplica | no disponible en esta ficha | Apache 2.0 | Checkpoints en TensorFlow/PyTorch |
| `rwightman/efficientdet-pytorch` (implementacion de referencia) | no disponible en esta ficha | no aplica | no disponible en esta ficha | Apache 2.0 | Repositorio GitHub |

La comparativa se limita a senalar la relacion de linaje: el modelo de Mobilint deriva de la implementacion de `rwightman/efficientdet-pytorch`. No se dispone de cifras de los modelos alternativos en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El formato MXQv7 es propietario y requiere la libreria `mobilint` y, presumiblemente, hardware ARIES-RB; no es un checkpoint portable a otros frameworks sin un proceso de conversion no documentado.
- No se detalla el esquema de cuantizacion aplicado, por lo que no se puede evaluar el impacto de la perdida de precision mas alla de la retencion global del 98,08 % en mAP@[0.50:0.95].
- El sufijo "DS" y la variante `vision-preset-reeval-b2` no se explican; no se conoce el backbone exacto ni el numero de parametros.
- La evaluacion se limita a COCO val2017 con la metrica bbox mAP; no hay datos de rendimiento en dominios especificos (industrial, medico, conduccion) ni por tamano de objeto.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos propio de cualquier detector: un mAP de 0,491 indica que la precision es moderada y requiere umbrales de confianza calibrados por caso de uso.
- No se documentan sesgos del dataset de entrenamiento (COCO tiene una distribucion de clases y contextos concreta) ni su comportamiento en imagenes fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de uso del hardware y del toolchain de Mobilint no se detallan en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion publica muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientdetv2_ds
- Repositorio de modelos verificados de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/efficientdetv2_ds
- Implementacion de referencia en PyTorch: https://github.com/rwightman/efficientdet-pytorch
