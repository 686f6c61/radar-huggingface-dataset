# lansing/MegaDetector-V6-apa-rtdetr-e-ONNX-fp16

## Resumen

MegaDetector V6 (variante `mdv6-apa-rtdetr-e`) es un modelo de deteccion de objetos orientado a fauna salvaje, personas y vehiculos en imagenes de camaras trampa (camera traps). Esta conversion ONNX en FP16 del export FP32 publicado por el usuario `lansing`, manteniendo los tipos de E/S del grafo original. Deriva del modelo upstream RT-DETR de lyuwenyu y se ha exportado con la herramienta `megadetector-v6-engine` en la revision `8497646`.

El modelo clasifica cada deteccion en tres clases: `0=animal`, `1=person` y `2=vehicle`, y devuelve hasta 300 predicciones por imagen. Se distribuye en 18 ficheros ONNX que cubren combinaciones de formato de entrada (uint8 NHWC y float32 NCHW), resolucion (320, 448 y 640 pixeles) y contrato de salida (`native` de dos tensores, `det` de seis columnas y `v9` estilo YOLOv9). Su relevancia practica reside en que permite desplegar un detector especializado en fauna en entornos de bajo coste y sin dependencias de framework, con cuantizacion FP16 para reducir huella en memoria.

El repositorio ocupa 2.7 GB y se publica bajo licencia Apache 2.0. No se proporcionan datos de parametros, contexto (no aplica a un detector), idiomas ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (detector transformer end-to-end, upstream lyuwenyu/RT-DETR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, deteccion de objetos) |
| Tipos de cuantizacion | FP16 (conversion del export FP32 original); E/S preservadas en uint8 o float32 segun variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (18 ficheros; entrada uint8 NHWC o float32 NCHW; salida float32) |
| Clases detectadas | 0=animal, 1=person, 2=vehicle |
| Predicciones maximas | 300 por imagen |
| Resoluciones de entrada | 320x320, 448x448, 640x640 |
| Contratos de salida | `native` (pred_logits [1,300,3] + pred_boxes [1,300,4]), `det` ([1,300,6]), `v9` ([1,7,300]) |
| Id de modelo | lansing/MegaDetector-V6-apa-rtdetr-e-ONNX-fp16 |
| Tamano del repositorio | 2.7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RT-DETR (Real-Time Detection Transformer), un detector end-to-end que emplea un encoder de imagen con interaccion hibrida y un decoder transformer que consulta directamente un conjunto fijo de queries de objeto. Frente a los detectores ancla-based clasicos, RT-DETR elimina NMS como paso post-procesado mediante matching bipartito durante el entrenamiento. En esta variante `apa-rtdetr-e`, el sufijo indica una configuracion especifica del backbone/decoder publicada en el ecosistema MegaDetector V6.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de refinamiento como RLHF/DPO (no aplicables habitualmente a un detector). El proceso conocido en este repositorio concreto es la conversion a ONNX FP16 a partir del export FP32 base (`lansing/MegaDetector-V6-apa-rtdetr-e-ONNX`) realizado con `megadetector-v6-engine` en la revision `8497646`, preservando los contratos de E/S del grafo. Los 18 ficheros se acompanan de un `manifest.json` con tamanos, SHA-256 y resultados de validacion.

## Capacidades

- Deteccion de objetos en imagenes con salida de cajas delimitadoras y puntuaciones de clase para las tres categorias `animal`, `person` y `vehicle`.
- Hasta 300 predicciones por imagen en una sola pasada.
- Tres contratos de salida intercambiables (`native`, `det`, `v9`) compatibles con pipelines que esperan distintos formatos de post-procesado.
- Tres resoluciones de inferencia (320, 448 y 640) para intercambiar precision y coste computacional.
- Dos formatos de entrada (uint8 NHWC para integracion directa con imagenes y float32 NCHW para pipelines en frameworks DL).
- Ejecucion agnostica de framework mediante runtime ONNX (ONNX Runtime, OpenVINO, TensorRT, etc.).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Monitorizacion ecologica con camaras trampa: el modelo clasifica cada disparo como animal, persona o vehiculo en una unica inferencia y permite filtrar masivamente miles de imagenes antes de revision humana, gracias a las 300 detecciones maximas por imagen y a la salida ya normalizada sin NMS.
- Deteccion de intrusion en reservas naturales: la variante de 640 pixeles ofrece mayor sensibilidad en objetos pequenos; la salida `det` con seis columnas (clase, confianza y caja) se integra directamente en sistemas de alerta.
- Recuento de fauna en estudios de biodiversidad: combinando los tres formatos de salida con las resoluciones 448 y 640 se ajusta el compromiso precision/velocidad segun el presupuesto de computo del estudio.
- Analisis de trafico y presencia humana en zonas remotas: la clase `vehicle` y `person` permite distinguir intrusiones antropicas frente a fauna autoctona.
- Despliegue en borde (edge): los ficheros FP16 en resolucion 320 con entrada uint8 NHWC estan optimizados para dispositivos con memoria limitada y runtime ONNX sin framework de deep learning, reduciendo el coste de despliegue en campo.
- Integracion en pipelines de vision artificial: los contratos `v9` (estilo YOLOv9) y `native` (dos tensores RT-DETR) permiten sustituir otros detectores sin reescribir el postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella en disco: el repositorio completo ocupa 2.7 GB; cada fichero ONNX individual pesa bastante menos (no se detalla su tamano en la informacion, pero el `manifest.json` lo documenta).
- VRAM estimada para inferencia: no disponible de forma explicita; con FP16 y entradas de hasta 640x640 y salidas de 300 predicciones, es adecuado para GPUs consumer con 4-8 GB de VRAM, aunque no se dispone de cifra oficial.
- GPU recomendadas: no disponible en la informacion; al ser ONNX, puede ejecutarse en CPU, GPU integrada, NVIDIA/AMD/Intel mediante ONNX Runtime o TensorRT/OpenVINO.
- Compatibilidad con GPU consumer: previsiblemente si, dado el regimen FP16 y la resolucion maxima de 640; no hay confirmacion oficial.
- Opciones de despliegue: ONNX Runtime, OpenVINO, TensorRT, u otros runtimes ONNX; no se indica soporte especifico para vLLM (no aplica), llama.cpp (no aplica) ni Ollama (no aplica).
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Los modelos de la familia MegaDetector (versiones previas V5, V6) y otros detectores de fauna como SpeciesNet no aparecen con metricas en las fuentes consultadas, por lo que la comparativa no puede establecerse con rigor.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MegaDetector V6 apa-rtdetr-e FP16 (este) | no disponible | no aplica | no disponible | Apache 2.0 | ONNX (18 ficheros) |
| MegaDetector V6 apa-rtdetr-e FP32 (base) | no disponible | no aplica | no disponible | Apache 2.0 (heredada) | ONNX |
| MegaDetector versiones previas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser un detector entrenado especificamente para camaras trampa, su rendimiento fuera de ese dominio (escenas urbanas densas, imagenes medicas, documentos) no esta garantizado.
- Solo reconoce tres clases (`animal`, `person`, `vehicle`); no distingue especies de fauna ni subtipos de vehiculos o personas.
- Riesgo de falsos positivos y falsos negativos en condiciones de baja iluminacion, oclusion o animales parcialmente visibles no cuantificado en la informacion disponible.
- La conversion a FP16 puede introducir una pequena degradacion numerica frente al export FP32 original; el `manifest.json` reporta validacion pero no se detallan metricas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no obstante, conviene revisar la licencia y condiciones del modelo upstream RT-DETR y de los datos originales de MegaDetector antes de un despliegue comercial.
- El modelo ha sido publicado por un usuario (`lansing`) con 0 descargas y 0 likes el 2026-12-24; no hay validacion comunitaria ni soporte oficial visible.
- No dispone de version cuantizada a INT8 ni de contrato de inferencia por lotes (batch fijo en 1 segun los tensores mostrados).

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-e-ONNX-fp16
- Modelo base (FP32): https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-e-ONNX
- Repositorio upstream RT-DETR: https://github.com/lyuwenyu/RT-DETR
- Exporter `megadetector-v6-engine`: https://github.com/lansing/megadetector-v6-engine
- Fichero de manifiesto (referenciado en la model card): `manifest.json` dentro del repositorio de Hugging Face
