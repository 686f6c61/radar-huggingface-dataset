# lansing/MegaDetector-V6-apa-rtdetr-c-ONNX

## Resumen

MegaDetector V6 (variante `mdv6-apa-rtdetr-c`) es un modelo de deteccion de objetos orientado a imagenes de fauna salvaje, exportado a ONNX en precision FP32. Lo publica el usuario `lansing` en Hugging Face y deriva del checkpoint RT-DETR de la implementacion Apache de `lyuwenyu/RT-DETR`, exportado mediante la herramienta `megadetector-v6-engine`. Detecta tres clases: `animal`, `person` y `vehicle`, que es el contrato clasico de MegaDetector para filtrar y clasificar imagenes de camaras trampa.

El interes practico del repositorio no esta en el entrenamiento sino en el empaquetado: ofrece 18 ficheros ONNX que cubren dos formatos de entrada (uint8 NHWC y float32 NCHW), tres resoluciones (320, 448 y 640) y tres contratos de salida (`native`, `det` y `v9`). Esto permite desplegar el detector en pipelines de camaras trampa sin depender de PyTorch y adaptarse a distintos runtimes de inferencia.

La informacion disponible no incluye detalles de entrenamiento, numero de parametros, datos de benchmarks ni idiomas; esta ficha se limita a lo que la model card y los metadatos del repositorio declaran.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (detector transformer end-to-end, checkpoint Apache de lyuwenyu/RT-DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (unica precision publicada en este repo) |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (18 ficheros, repo de 1.4 GB) |

Resoluciones de entrada soportadas: 320x320, 448x448 y 640x640. Formatos de entrada: `uint8-nhwc` (pixeles 0-255, tensor `[1, S, S, 3]`) y `fp32-nchw` (float32 en [0, 1], tensor `[1, 3, S, S]`).

Contratos de salida:

| Variante | Salida |
|---|---|
| `native` | `pred_logits` `[1, 300, 3]` + `pred_boxes` `[1, 300, 4]` |
| `det` | float32 `[1, 300, 6]` (coordenadas en pixeles de entrada) |
| `v9` | float32 `[1, 7, 300]` (layout estilo YOLOv9) |

Clases: `0 = animal`, `1 = person`, `2 = vehicle`.

## Arquitectura y entrenamiento

El modelo se basa en RT-DETR, un detector de objetos transformer end-to-end que sustituye las heuristicas de NMS por un mecanismo de consultas (queries) que predice directamente un conjunto fijo de 300 detecciones por imagen. La model card indica que se trata de un export FP32 del checkpoint Apache RT-DETR, generado con `megadetector-v6-engine` en la revision `8497646`, y referencia el repositorio upstream `lyuwenyu/RT-DETR`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, la composicion de las clases, ni sobre si hubo ajuste fino, destilacion o tecnicas de aumento de datos. Tampoco se documenta ninguna innovacion adicional mas alla del propio export a ONNX y la normalizacion de contratos de salida (`native`, `det`, `v9`) para facilitar la integracion con distintos consumidores. El fichero `manifest.json` del repositorio contiene tamanos, hashes SHA-256 y resultados de validacion por fichero, pero esos datos no se han incluido en la informacion proporcionada.

## Capacidades

- Deteccion de objetos en imagenes con tres clases: animal, persona y vehiculo.
- Deteccion end-to-end sin NMS en la variante `native` (hasta 300 detecciones por imagen).
- Salida en coordenadas de pixel de la imagen de entrada en la variante `det`.
- Salida compatible con el layout YOLOv9 en la variante `v9`.
- Inferencia en ONNX Runtime y otros runtimes compatibles con ONNX, sin dependencia de PyTorch.
- Tres resoluciones de entrada (320, 448, 640) para intercambiar precision y coste computacional.
- Dos formatos de entrada (uint8 NHWC y float32 NCHW) para encajar con distintos preprocesados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de imagenes, no un modelo de lenguaje.
- No se documentan capacidades de vision adicionales (segmentacion, clasificacion de especie, etc.).

## Casos de uso

- Filtrado de imagenes de camaras trampa: el modelo descarta imagenes sin animal, persona ni vehiculo antes de pasarlas a un clasificador de especie, reduciendo el coste de almacenamiento y de inferencia aguas abajo. La clase `animal` actua como puerta de entrada.
- Monitorizacion de corredores de fauna y pasos de fauna: la clase `vehicle` permite contar trafico rodado en imagenes capturadas por camaras trampa y correlacionarlo con avistamientos de animales.
- Deteccion de intrusion humana en areas naturales protegidas: la clase `person` permite alertar de presencia humana en zonas de seguimiento de fauna, con la salida `det` directamente en pixeles para dibujar cajas sobre la imagen original.
- Despliegue en dispositivos de borde: los ficheros ONNX en FP32 con entrada uint8 NHWC a 320x320 son adecuados para ejecutarse en CPU o en aceleradores ligeros con ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- Integracion en pipelines existentes basados en YOLOv9: la variante `v9` reproduce el layout `[1, 7, 300]` y permite sustituir un detector YOLOv9 por este RT-DETR sin reescribir el postprocesado.
- Procesado por lotes en servidor: la variante `native` a 640x640 con entrada float32 NCHW encaja en pipelines de inferencia en servidor con ONNX Runtime o TensorRT, y la salida de 300 queries evita implementar NMS.
- Auditoria y validacion de modelos: el repositorio incluye `manifest.json` con hashes y resultados de validacion, lo que facilita verificar la integridad de los ficheros en despliegues reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 1.4 GB en total, pero ese tamano corresponde a los 18 ficheros ONNX agregados, no al peso de un unico modelo en memoria.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de deteccion de objetos, es ejecutable en CPU con ONNX Runtime; no se documentan GPU concretas.
- Cabe en GPU de consumo: no se especifica, pero el formato ONNX y las resoluciones de entrada (320 a 640) son compatibles con GPU de consumo mediante ONNX Runtime o TensorRT. No hay datos de consumo de memoria por fichero en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector de imagenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Resoluciones | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MegaDetector V6 `mdv6-apa-rtdetr-c` (este) | RT-DETR | animal, person, vehicle | 320, 448, 640 | ONNX FP32 | Apache-2.0 | Hugging Face (`lansing/MegaDetector-V6-apa-rtdetr-c-ONNX`) |
| MegaDetector V5 (referencia de la familia) | Detector CNN | animal, person, vehicle | no disponible en esta informacion | PyTorch / ONNX segun distribucion | no disponible en esta informacion | Repositorio oficial de MegaDetector |
| RT-DETR upstream (`lyuwenyu/RT-DETR`) | RT-DETR | clases COCO | multiples | PyTorch | Apache-2.0 | GitHub |

La comparativa se limita a lo que la model card referencia: el checkpoint upstream RT-DETR y la familia MegaDetector. No se dispone de datos de rendimiento de ninguno de los tres en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo detecta tres clases (animal, persona, vehiculo); no identifica especie, sexo, edad ni comportamiento.
- No se documenta el dataset de entrenamiento ni la distribucion de dominios, por lo que se desconoce el sesgo respecto a especies, condiciones de iluminacion, angulos de camara o regiones geograficas.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: no hay metricas de precision o recall publicadas en la informacion disponible.
- La precision publicada es FP32; no se ofrecen variantes cuantizadas (INT8, FP16) en este repositorio, lo que limita el despliegue en hardware con restricciones de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta validacion externa por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de un checkpoint upstream cuya licencia y condiciones deben verificarse en `lyuwenyu/RT-DETR` antes de un despliegue en produccion.
- El autor del repositorio es un usuario individual (`lansing`), no la organizacion oficial de MegaDetector; conviene contrastar el modelo con las distribuciones oficiales antes de adoptarlo.
- No se documenta el comportamiento con imagenes de gran resolucion ni con recortes; las entradas estan fijadas a 320, 448 o 640 pixeles cuadrados.

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-c-ONNX
- Exportador: https://github.com/lansing/megadetector-v6-engine (revision `8497646`)
- Modelo upstream RT-DETR: https://github.com/lyuwenyu/RT-DETR
