# mobilint/NanoDet_m_416

## Resumen

NanoDet_m_416 es una variante del detector de objetos ligeros NanoDet, publicada por Mobilint como artefacto compilado para su acelerador ARIES-RB. El modelo original proviene del repositorio de código abierto RangiLyu/nanodet y se distribuye aquí en formato MXQv7, un formato propietario de pesos compilados para el hardware de Mobilint, no en safetensors ni GGUF. La variante "m" corresponde a la configuración de anchura media de NanoDet con resolución de entrada de 416x416 píxeles.

Su relevancia radica en que permite ejecutar detección de objetos en tiempo real sobre el acelerador ARIES-RB con un modelo muy compacto (3,17 MB de pesos compilados) y licencia Apache-2.0. La model card reporta un mAP 50-95 de 0,23268 sobre COCO val2017 (5000 muestras), con una retención del 99,04 % respecto al modelo de referencia tras el proceso de compilación. No es un modelo generativo ni un LLM: es un detector de bounding boxes de una sola etapa pensado para despliegue en borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa tipo NanoDet (familia anchor-free, cabeza acoplada ligera) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye compilado en MXQv7) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (compilado para ARIES-RB); el upstream NanoDet usa ONNX |
| Resolucion de entrada | 416x416 |
| Tarea | object-detection (COCO bbox) |
| Tamano del artefacto | 3.171.241 bytes (SHA-256 af521084ff9772377f4d3dd9014fae574a6c474dd7bfc13ea955a692e2b220ee) |
| Modos de nucleo soportados | single, multi, global4, global8 |
| Libreria | mobilint |
| Version de release check | 1.5.1 (run 20261205T091459Z-f581da40, toolchain 2ce0bc8a4676) |

## Arquitectura y entrenamiento

NanoDet es un detector de objetos de una sola etapa disenado para inferencia en dispositivos de borde. Su arquitectura combina un backbone ligero con una cabeza de deteccion anchor-free y una funcion de perdida de calidad de distribucion (GFL, Generalized Focal Loss) en las versiones mas recientes del proyecto. La variante "m" emplea una anchura intermedia de canales, y el sufijo 416 indica la resolucion de entrada. No se dispone en la informacion proporcionada de detalles sobre el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de aumento de datos especificas.

El artefacto publicado por Mobilint no es el modelo original entrenado, sino el resultado de compilar el NanoDet_m_416 al formato MXQv7 para el acelerador ARIES-RB. La model card documenta el proceso de "release check" con la herramienta de compilacion de Mobilint, que valida la retencion de precision tras la compilacion: el mAP 50-95 pasa de un valor de referencia (no explicitado) a 0,23268, lo que supone una retencion del 99,04 %. El artefacto soporta cuatro modos de ejecucion de nucleo (single, multi, global4 y global8), que permiten ajustar el paralelismo de inferencia segun el hardware disponible.

## Capacidades

- Deteccion de objetos en imagenes: prediccion de bounding boxes con clases COCO (80 categorias) sobre entradas de 416x416.
- Inferencia en borde: disenado para ejecutarse en el acelerador ARIES-RB de Mobilint con un artefacto de 3,17 MB.
- Modos de ejecucion configurables: single, multi, global4 y global8 para adaptar el paralelismo al hardware.
- Salida estandar de deteccion: cajas delimitadoras con puntuaciones de confianza y etiquetas de clase, evaluables con el protocolo COCO bbox mAP.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo de vision multimodal ni de etiquetas think.

## Casos de uso

- Vigilancia y seguridad en borde: el modelo puede ejecutarse en el acelerador ARIES-RB de forma continua para detectar personas, vehiculos y objetos en flujos de camara, con un consumo de memoria minimo gracias a sus 3,17 MB de pesos compilados.
- Automatizacion industrial: inspeccion visual de lineas de produccion para localizar piezas o defectos en tiempo real, aprovechando la baja latencia de un detector de una etapa con entrada de 416x416.
- Vehiculos y robots autonomos de bajo coste: deteccion de obstaculos y peatones en plataformas embebidas donde no cabe un modelo de mayor tamano, con la ventaja de los modos multi/global4/global8 para escalar el paralelismo.
- Analisis de aforo y trafico: conteo de personas o vehiculos en imagenes o video mediante post-procesado de las bounding boxes generadas, con precision suficiente para aplicaciones de conteo agregado (mAP 50-95 de 0,23268 sobre COCO).
- Sistemas de inventario y logistica: localizacion de paquetes o productos en imagenes de almacen, integrando el detector en un pipeline de vision clasico con NMS y reglas de negocio.
- Prototipado rapido en investigacion: punto de partida ligero y con licencia Apache-2.0 para experimentar con deteccion de objetos en el hardware de Mobilint sin coste de licencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| COCO bbox | mAP 50-95 | 0,23268 | coco/val2017/all (5000 muestras) | Release check 1.5.1, run 20261205T091459Z-f581da40 |
| Retencion tras compilacion | mAP 50-95 | 99,038 % | coco/val2017/all | Respecto al modelo de referencia previo a la compilacion |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, mAP 50 o mAP 75, ni metricas de latencia o throughput).

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 esta compilado para el acelerador ARIES-RB de Mobilint, no para GPU generica; el consumo de memoria del dispositivo no se documenta en la model card.
- GPU recomendadas: no aplica para el artefacto MXQv7, que requiere hardware ARIES-RB. Para ejecutar el NanoDet original en ONNX serian necesarias GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100 o H100), aunque no hay datos de rendimiento en la informacion proporcionada.
- Cabe en GPU consumer: no disponible para el artefacto MXQv7; el modelo original NanoDet es lo suficientemente ligero para GPUs consumer, pero no se aportan mediciones.
- Opciones de despliegue: libreria mobilint sobre ARIES-RB con los modos single, multi, global4 y global8. Para el modelo upstream, ONNX Runtime o el propio repositorio RangiLyu/nanodet.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDet_m_416 (Mobilint, MXQv7) | no disponible | 416x416 | mAP 50-95 0,23268 en COCO val2017 | Apache-2.0 | Hugging Face (mobilint/NanoDet_m_416) |
| NanoDet upstream (RangiLyu/nanodet) | no disponible | configurable (320-416) | no disponible en esta ficha | Apache-2.0 | GitHub RangiLyu/nanodet |
| Otros detectores ligeros de una etapa (p. ej. YOLO-nano) | no disponible | 416x416 | no disponible | variable | no disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento con alternativas concretas; la comparativa se limita a la variante publicada y su upstream.

## Limitaciones y advertencias

- El artefacto distribuido esta en formato MXQv7, propietario de Mobilint, y solo es ejecutable en el acelerador ARIES-RB; no es portable a GPU generica sin reconvertir al modelo upstream en ONNX.
- La precision reportada (mAP 50-95 de 0,23268) es moderada y corresponde a un detector ligero; puede ser insuficiente para aplicaciones que exijan alta exactitud en objetos pequenos o clases poco frecuentes.
- No se documentan sesgos conocidos ni el dataset de entrenamiento del modelo original; el conjunto de evaluacion es COCO val2017, con las limitaciones de representatividad de ese benchmark.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente en condiciones de baja iluminacion u oclusion.
- La licencia Apache-2.0 permite uso comercial, pero el uso del artefacto compilado puede estar sujeto a los terminos del hardware y la herramienta de Mobilint, no detallados en la model card.
- No hay informacion sobre latencia, throughput ni consumo energetico en ARIES-RB, datos criticos para validar despliegues en produccion.
- El modelo no soporta texto ni multilingue; cualquier aplicacion que requiera descripciones en lenguaje natural debe combinarlo con otro componente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_m_416
- Repositorio upstream NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_m_416
