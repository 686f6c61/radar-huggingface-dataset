# mobilint/YOLO12m-seg

## Resumen

YOLO12m-seg es un modelo de segmentacion de instancias derivado de YOLOv12 (familia YOLO12, variante "m" de tamano medio), publicado por mobilint como un artefacto cuantizado y compilado para su acelerador ARIES-RB. El modelo original procede del repositorio de Ultralytics/YOLOv12 de Tianheng Cheng y colaboradores (sunsmarterjie/yolov12), y mobilint lo redistribuye en formato propietario MXQv7, no en los pesos originales PyTorch ni en ONNX estandar, pese a que la etiqueta del repositorio incluye "onnx".

La relevancia de esta ficha es acotada: no es un modelo de proposito general ni un checkpoint entrenable, sino un binario de inferencia ya compilado para un runtime y un hardware concretos (mobilint, modos `single`, `multi`, `global4` y `global8`). Su utilidad practica se limita a despliegues sobre el acelerador ARIES-RB; para cualquier otra plataforma conviene acudir al modelo base YOLO12m-seg de Ultralytics. El repositorio ocupa 0,2 GB y el fichero MXQ concreto pesa 30.717.151 bytes.

El dato de rendimiento publicado es un mAP@[0.50:0.95] de 0,41418 sobre COCO val2017 (5000 imagenes), con una retencion del 99,57 % respecto al modelo de referencia tras la cuantizacion y compilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO12 (detector/segmentador de una etapa con atencion en el backbone), variante "m" |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | cuantizacion incluida en el binario MXQv7 (esquema exacto no disponible); `base_model_relation: quantized` |
| Idiomas soportados | no aplica (vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (binario propietario de mobilint, 30.717.151 bytes); SHA-256 `3a003c5dab6fecd480a034255be36d138bf6b0f081285098aa2974b65a80dfcb` |

## Arquitectura y entrenamiento

El modelo base es YOLO12m-seg, un segmentador de instancias de una sola etapa de la familia YOLO12. YOLO12 introduce mecanismos de atencion (area attention y R-ELAN) en el backbone manteniendo el esquema de cabezas ancla-libre de Ultralytics; la variante `-seg` anade una rama de prediccion de mascaras de instancia junto a las cajas. La variante "m" es la de tamano medio de la familia (por debajo de "l" y "x", por encima de "n" y "s").

Los datos de entrenamiento del modelo original (numero de tokens no aplica; se trata de imagenes) no se detallan en la informacion disponible; el modelo base se entrena sobre COCO y datasets adicionales segun la receta publicada por Ultralytics, pero esta ficha no dispone de la composicion exacta. Lo que si documenta mobilint es el proceso posterior: cuantizacion del checkpoint y compilacion a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`), con verificacion de release 1.5.1 y run `20261205T091500Z-b9c909fa`. El esquema de inferencia compilado es `all` y se soportan cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.

## Capacidades

- Segmentacion de instancias: produce cajas delimitadoras y mascaras por instancia para las clases de COCO.
- Deteccion de objetos: la cabeza de segmentacion implica deteccion; el modelo reporta mAP de mascara, no de caja.
- Procesamiento de imagen individual (`single`) y por lotes (`multi`).
- Modos de ejecucion `global4` y `global8` para el runtime de mobilint (agrupacion de inferencias, segun la nomenclatura del fabricante).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente visual.
- No hay capacidades multilingues ni de vision-lenguaje.

## Casos de uso

- Segmentacion de instancias en produccion sobre hardware ARIES-RB: el binario MXQv7 esta compilado para ese acelerador, por lo que el caso natural es desplegar deteccion y mascara de objetos en edge con latencia predecible y sin dependencia de PyTorch.
- Conteo y medicion de objetos en linea de produccion industrial: las mascaras permiten estimar area y numero de piezas; el modo `multi` admite lotes de imagenes de camara.
- Analisis de imagenes de satelite o dron para inventario de objetos: la segmentacion de instancias separa objetos solapados, algo que la deteccion por cajas no resuelve.
- Automatizacion de anotacion (pre-etiquetado): usar el modelo para generar mascaras iniciales que un anotador revisa, acelerando la creacion de datasets propios.
- Vision para robotica o vehiculos autonomos en el borde: segmentacion de obstaculos y superficies con un modelo de tamano medio (variante "m") que equilibra precision y coste computacional.
- Control de calidad en agricultura: segmentacion de frutos, hojas o plagas en imagenes de campo, con el modo `global8` para maximizar ocupacion del acelerador en procesamiento por lotes.
- Moderacion de contenido visual: localizar y enmascarar regiones concretas de imagenes antes de su publicacion.

## Benchmarks y rendimiento

Datos publicados por mobilint en la model card (release check 1.5.1, run `20261205T091500Z-b9c909fa`, toolchain `2ce0bc8a4676`):

| Metrica | Valor | Dataset | Muestras |
|---|---|---|---|
| mAP@[0.50:0.95] (mascara) | 0,41418 | COCO val2017 | 5000 |
| Retencion de mAP@[0.50:0.95] | 99,57 % | COCO val2017 | 5000 |

Protocolo declarado: `coco/coco-mask-map@1`, conjunto `coco/val2017/all`. No se publican resultados de mAP de caja, latencia ni throughput en la informacion disponible, ni comparativas frente a otras variantes de YOLO12.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto es un binario compilado de 30,7 MB para el acelerador ARIES-RB de mobilint; no se ejecuta como checkpoint PyTorch generico.
- GPU recomendadas: el modelo esta compilado para ARIES-RB (NPU de mobilint). No hay soporte documentado para A100, H100, RTX 4090 ni otras GPU convencionales en este repositorio.
- Cabe en GPU de consumo: no aplica en el formato distribuido; para GPUs consumer habria que usar el modelo base YOLO12m-seg de Ultralytics en PyTorch/ONNX.
- Opciones de despliegue: runtime de mobilint (libreria `mobilint`, modos `single`, `multi`, `global4`, `global8`). No hay ficheros GGUF, ONNX ni safetensors en este repositorio, por lo que vLLM, llama.cpp, Ollama y TGI no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO12m-seg (este) | no disponible (variante "m") | imagen; modos single/multi/global4/global8 | mAP mascara 0,41418 en COCO val2017 | AGPL-3.0 | MXQv7 para ARIES-RB |
| YOLO12m-seg (Ultralytics, modelo base) | no disponible en esta ficha | imagen | no disponible en esta ficha | AGPL-3.0 | PyTorch/ONNX, multiplataforma |
| YOLOv8m-seg (Ultralytics) | no disponible en esta ficha | imagen | no disponible en esta ficha | AGPL-3.0 | PyTorch/ONNX, multiplataforma |
| YOLO11m-seg (Ultralytics) | no disponible en esta ficha | imagen | no disponible en esta ficha | AGPL-3.0 | PyTorch/ONNX, multiplataforma |

No se han publicado en la informacion disponible cifras de parametros ni benchmarks de los modelos comparables; la comparativa se limita a formato, licencia y plataforma de despliegue.

## Limitaciones y advertencias

- El artefacto solo es ejecutable en el runtime de mobilint y, presumiblemente, en hardware ARIES-RB; no es portable a GPU generica ni a CPU.
- La licencia AGPL-3.0 es copyleft fuerte: el uso en servicios de red puede obligar a liberar el codigo del servicio. Para uso comercial cerrado conviene revisar la licencia con asesoria legal o negociar licencia comercial con Ultralytics (titular del modelo base).
- El modelo hereda los sesgos y limitaciones de YOLO12m-seg y del dataset COCO: clases limitadas a las 80 categorias de COCO, sesgo hacia objetos frecuentes en ese dataset y rendimiento degradado en dominios muy distintos (imagen medica, satelite de alta resolucion, etc.).
- La cuantizacion introduce una perdida de precision del 0,43 % en mAP de mascara respecto al modelo de referencia; en dominios fuera de COCO la degradacion puede ser mayor.
- Riesgo de alucinacion en el sentido de falsos positivos y mascaras imprecisas en objetos pequenos u ocluidos; no hay umbrales de confianza documentados en la ficha.
- No hay informacion sobre el numero de parametros, el esquema exacto de cuantizacion ni la latencia; cualquier estimacion de coste computacional seria especulativa.
- El repositorio tiene 6 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.
- La fecha de creacion indicada (2026-02-24) y la de actualizacion (2026-12-16) son las que figuran en el repositorio; verificar su coherencia antes de citarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/YOLO12m-seg
- Codigo fuente del modelo base (YOLOv12): https://github.com/sunsmarterjie/yolov12
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO12m_seg
- Documentacion de mobilint: no disponible en la informacion proporcionada
