# mobilint/tf_efficientdet_lite3

## Resumen

`tf_efficientdet_lite3` es una variante de EfficientDet-Lite3, una familia de detectores de objetos de una sola etapa disenada por Google Research para dispositivos con recursos limitados, empaquetada y publicada por Mobilint en su formato propietario MXQv7 para su plataforma de aceleracion `aries-rb`. El modelo original procede del repositorio `rwightman/efficientdet-pytorch` y esta disponible bajo licencia Apache 2.0.

La ficha corresponde a un artefacto compilado (no a pesos en formato estandar como safetensors o GGUF): el repositorio contiene un binario MXQ de 18.961.638 bytes (aproximadamente 18,1 MiB) con SHA-256 `ec9e6cbde6d4e3d68f8df7f4397539a313dc70d4a1e37794bd873b6a3b393504`, validado mediante una comprobacion de release (version 1.5.1, run `20261205T102018Z-4fd14318`, toolchain `2ce0bc8a4676`) sobre el conjunto COCO val2017 completo (5000 muestras), con un mAP@[0.5:0.95] de 0,39412.

Su relevancia es acotada: no es un modelo de proposito general sino un artefacto de despliegue para el hardware de Mobilint, con soporte explicito de cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y una retencion de precision del 99,54 % respecto al modelo de referencia. Resulta util para quien integre deteccion de objetos en la plataforma Aries-RB, pero no para inferencia generica en GPU o CPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite3 (detector de objetos de una etapa, backbone EfficientNet-Lite, con BiFPN y cabezas de clasificacion y regresion de cajas) |
| Parametros totales | no disponible (el paquete MXQ ocupa 18.961.638 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato MXQv7 compilado) |
| Idiomas soportados | no disponible (no aplica; modelo de deteccion de objetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint; el tag del repo indica `onnx` como origen) |
| Variante | baseline |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| Tamano del artefacto | 18.961.638 bytes (~18,1 MiB) |
| SHA-256 | `ec9e6cbde6d4e3d68f8df7f4397539a313dc70d4a1e37794bd873b6a3b393504` |
| Libreria | `mobilint` |
| Pipeline | `object-detection` |

## Arquitectura y entrenamiento

EfficientDet-Lite3 es un detector de objetos de una etapa basado en un backbone EfficientNet-Lite y una red de fusion bidireccional de caracteristicas (BiFPN) que agrega informacion de multiples escalas antes de las cabezas de clasificacion y regresion de cajas. La variante "Lite" reduce el coste computacional mediante operaciones compatibles con aceleradores de bajo consumo (convoluciones separables en profundidad, activaciones ReLU6 y ausencia de operaciones no cuantizables), lo que la hace adecuada para inferencia en el borde.

El artefacto publicado no es el modelo entrenado original, sino una compilacion a MXQv7 realizada con la toolchain de Mobilint (`2ce0bc8a4676`) dentro de una comprobacion de release (version 1.5.1). No se proporcionan en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de ajuste fino o destilacion. La unica metrica de entrenamiento o validacion reportada es la evaluacion sobre COCO val2017 (5000 muestras) con protocolo `coco/coco-bbox-map@1`, que arroja un mAP@[0.5:0.95] de 0,39412 y una retencion del 99,5403 % respecto al modelo de referencia.

## Capacidades

- Deteccion de objetos en imagenes con salida de cajas delimitadoras y etiquetas de clase (protocolo COCO bbox).
- Inferencia en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelismo o reparto de carga en la plataforma Aries-RB.
- Esquema de inferencia `all`, lo que implica que el grafo compilado cubre el pipeline completo del modelo.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni multilingues: es exclusivamente un detector de objetos.
- No se documentan capacidades de segmentacion, estimacion de pose ni deteccion de puntos clave.

## Casos de uso

- Deteccion de objetos en el borde sobre hardware Aries-RB: el modelo esta compilado especificamente para esta plataforma y su tamano (~18 MiB) permite cargarlo en memoria de dispositivos con recursos restringidos, ejecutando inferencia local sin dependencia de la nube.
- Sistemas de videovigilancia o analisis de video: al ser un detector de una etapa con backbone EfficientNet-Lite, es adecuado para procesar fotogramas en tiempo real en camaras IP o unidades de borde, siempre que el despliegue se realice sobre el acelerador soportado.
- Automatizacion industrial y control de calidad: deteccion de piezas, defectos o presencia de componentes en lineas de produccion, aprovechando los modos `multi`, `global4` y `global8` para repartir la carga entre varios nucleos o dispositivos.
- Robotica movil y vehiculos autonomos de baja velocidad: percepcion de obstaculos y objetos cercanos en plataformas con presupuesto energetico limitado, donde el formato MXQ evita la sobrecarga de un runtime generico.
- Analisis de inventario y comercio minorista: conteo y localizacion de productos en estanterias a partir de imagenes capturadas por camaras fijas, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones de atribucion mas alla de las habituales.
- Validacion de pipelines de vision antes de integrar un modelo propio: el artefacto incluye metadatos de evaluacion reproducibles (hashes de anotaciones y de lista de muestras, protocolo y run_id), lo que facilita usarlo como referencia de linea base al comparar compilaciones o cuantizaciones alternativas en la misma plataforma.
- Prototipado de sistemas de conteo de personas o vehiculos en entornos urbanos: el mAP@[0.5:0.95] de 0,394 sobre COCO es suficiente para escenarios de conteo aproximado, aunque no para aplicaciones que exijan localizacion de alta precision.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Protocolo |
|---|---|---|---|---|
| mAP@[0.5:0.95] | 0,39412 | COCO val2017 | 5000 | `coco/coco-bbox-map@1` |
| Retencion de mAP@[0.5:0.95] | 99,5403 % | COCO val2017 | 5000 | respecto al modelo de referencia |

Datos de la comprobacion de release 1.5.1, run `20261205T102018Z-4fd14318`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados de mAP@0.5, mAP@0.75, latencia, throughput ni comparativas con otras variantes de EfficientDet.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto es un binario MXQv7 de ~18,1 MiB destinado a la plataforma Aries-RB de Mobilint; no se documenta el consumo de memoria en GPU convencional.
- GPU recomendadas: no disponible. El modelo no esta publicado en formatos estandar (safetensors, GGUF, ONNX exportado) que permitan ejecutarlo directamente en A100, H100, RTX 4090 u otras GPU comerciales; requiere el runtime de Mobilint y el hardware Aries-RB.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: libreria `mobilint` con el runtime asociado a Aries-RB. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni TensorRT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/tf_efficientdet_lite3` | no disponible (~18,1 MiB en MXQv7) | no aplica | mAP@[0.5:0.95] 0,39412 en COCO val2017 | Apache 2.0 | Solo en formato MXQv7 para Aries-RB |
| EfficientDet-Lite3 original (Google Research / `rwightman/efficientdet-pytorch`) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache 2.0 | Pesos en PyTorch/TFLite |
| Otras variantes EfficientDet-Lite (Lite0, Lite1, Lite2, Lite4) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache 2.0 | Pesos en PyTorch/TFLite |

La comparativa se limita a la familia de origen, ya que la informacion proporcionada no incluye resultados de otros detectores (YOLO, SSD, etc.) ni datos de parametros de las variantes. La diferencia principal frente al EfficientDet-Lite3 original es el formato: el artefacto de Mobilint esta compilado para su acelerador, mientras que el original se distribuye en formatos estandar.

## Limitaciones y advertencias

- El artefacto esta acoplado a la plataforma Aries-RB y a la libreria `mobilint`; no es ejecutable en GPU o CPU convencionales sin una conversion previa que no se documenta.
- No se dispone de informacion sobre sesgos del modelo, clases concretas detectadas ni comportamiento fuera de la distribucion de COCO.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: el mAP@[0.5:0.95] de 0,39412 implica una precision moderada, insuficiente para aplicaciones criticas de seguridad sin validacion adicional.
- No se documenta el numero de parametros, el esquema de cuantizacion ni el consumo de memoria, lo que dificulta estimar el rendimiento en escenarios distintos al reportado.
- La licencia Apache 2.0 permite uso comercial, pero el formato MXQv7 y el runtime asociado pueden estar sujetos a condiciones adicionales de Mobilint no reflejadas en la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo no cuenta con documentacion de soporte fuera de la model card y el repositorio `mblt-model-arxiv`.
- No se proporcionan datos de latencia ni throughput, por lo que no es posible evaluar su idoneidad para tiempo real sin medirlo en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_lite3
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_lite3
- Repositorio de origen del modelo: https://github.com/rwightman/efficientdet-pytorch.git
