# anan19990108/efficientdet-lite0-qcs8550-htp

## Resumen

EfficientDet-Lite0 320 es un modelo de deteccion de objetos derivado del checkpoint oficial `1.tflite` de TensorFlow (familia EfficientDet, variante Lite0), publicado por el usuario anan19990108 en Hugging Face. No es un modelo de lenguaje: es un detector convolucional que identifica las 90 categorias de COCO sobre imagenes de 320 x 320 pixeles. Su interes no esta en la arquitectura en si, sino en el empaquetado: el autor distribuye el mismo modelo en tres formatos (ONNX, TFLite y contexto nativo QNN) listos para ejecutarse en la NPU Hexagon (HTP v73) del SoC Qualcomm QCS8550 bajo Android.

El repositorio esta pensado para despliegues de edge AI en dispositivos con acelerador Qualcomm, con artefactos de 13,53 MB (ONNX), 4,56 MB (TFLite) y 9,45 MB (contexto QNN compilado con QAIRT 2.47). El preprocesado de imagen, la decodificacion de cajas y la supresion no maxima (NMS) se ejecutan en el host, no en la NPU, lo que simplifica la integracion pero traslada parte del coste a la CPU.

La relevancia actual es acotada pero concreta: permite medir el rendimiento real de EfficientDet-Lite0 sobre HTP con latencias p50 de 3,1-3,4 ms por inferencia, algo util para quien disene pipelines de vision en tiempo real sobre hardware Qualcomm. La licencia Apache-2.0 heredada del checkpoint original facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite0 (detector convolucional con backbone tipo MobileNetV2 y BiFPN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 320 x 320) |
| Tipos de cuantizacion | TFLite cuantizado (precision exacta no disponible); contexto QNN compilado para HTP v73 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN (`context_qnn.bin`) |

## Arquitectura y entrenamiento

Se trata de EfficientDet-Lite0, la variante mas pequena de la familia EfficientDet orientada a dispositivos moviles. Combina un backbone convolucional ligero con una red de fusion de caracteristicas multi-escala (BiFPN) y cabezas de clasificacion y regresion de cajas. La resolucion de entrada es 320 x 320 y la salida cubre las 90 clases de COCO. El modelo original incluye NMS en el grafo TFLite; en este empaquetado la decodificacion de cajas y la NMS se trasladan al host.

No se aportan datos sobre el entrenamiento original (numero de imagenes, regimen de aumentos, hiperparametros) mas alla de que proviene del checkpoint `1.tflite` de TensorFlow en Kaggle, revision 1. No hay indicios de fine-tuning ni de RLHF/DPO (no aplica). La innovacion tecnica del repositorio es la compilacion del grafo a un contexto QNN nativo para el Hexagon Tensor Processor del QCS8550 mediante QAIRT 2.47, con verificacion de integridad por SHA-256 documentada en `evaluation/results.json`.

## Capacidades

- Deteccion de objetos en imagenes de 320 x 320 con las 90 categorias de COCO.
- Salida de identificadores de categoria, puntuaciones de confianza y cajas en formato `[x, y, width, height]` sobre la imagen original.
- Ejecucion en CPU via ONNX Runtime o TFLite, y en NPU via delegado QNN o contexto QNN nativo.
- Preprocesado, decodificacion y NMS en el host (no acelerados por la NPU).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision generativa: es exclusivamente un detector.

## Casos de uso

- Vision en tiempo real en dispositivos Android con QCS8550: el modelo se ejecuta sobre la HTP con latencias p50 de 3,1-3,4 ms, adecuado para deteccion por fotograma en camaras de vigilancia o robots moviles.
- Moderacion de contenido visual en el borde: al ejecutarse localmente sin enviar imagenes a la nube, permite filtrar contenido en aplicaciones de mensajeria o redes sociales con requisitos de privacidad.
- Automatizacion industrial y control de calidad: deteccion de piezas o defectos en lineas de produccion donde el computo debe residir en el propio equipo por latencia o conectividad.
- Robots de servicio y AGV: percepcion basica de obstaculos y personas integrada en el bucle de navegacion, aprovechando el bajo consumo de la NPU.
- Analitica de aforo y conteo: procesamiento de video de camaras fijas para contar personas u objetos por clase, con el modelo embebido en el propio dispositivo de captura.
- Prototipado y evaluacion de hardware Qualcomm: referencia reproducible para comparar TFLite+delegado QNN frente a ONNX Runtime+QNN EP y contexto nativo en el mismo SoC.
- Aplicaciones de realidad aumentada movil: deteccion de objetos en el flujo de camara del telefono con latencia inferior a 4 ms en la NPU.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre COCO val2017:

| Runtime | Imagenes | AP | AP50 |
|---|---|---|---|
| TFLite CPU original (NMS integrada) | 5.000 | 0,260 | 0,421 |
| ONNX CPU publicado | 5.000 | 0,262 | 0,423 |
| TFLite + delegado QNN (HTP) | 100 | 0,296 | 0,468 |
| ONNX Runtime + QNN EP (HTP) | 100 | 0,308 | 0,472 |
| Contexto QNN nativo (HTP) | 100 | 0,308 | 0,472 |

El subconjunto de 100 imagenes corresponde a los primeros 100 identificadores de imagen de COCO val2017. Latencias medidas en Android sobre HTP: p50/p95 de 3,387/11,504 ms para `Invoke` de TFLite (un calentamiento por inicializacion) y 3,131/3,439 ms para `Session.Run` de ONNX tras 10 calentamientos. La estimacion del log nativo es provisional segun el autor.

## Requisitos de hardware

- Inferencia en CPU: cualquier maquina capaz de ejecutar ONNX Runtime o TFLite; el modelo ONNX ocupa 13,53 MB y el TFLite 4,56 MB.
- Inferencia en NPU: SoC Qualcomm QCS8550 con Hexagon Tensor Processor v73 y QAIRT 2.47 para el contexto nativo; el delegado QNN de TFLite debe coincidir con la version del runtime.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el modelo no esta pensado para aceleracion CUDA y no se documentan rutas de ejecucion en GPU de escritorio.
- Cabe holgadamente en cualquier dispositivo movil o embebido; el cuello de botella es la NPU objetivo, no la memoria.
- Opciones de despliegue: ONNX Runtime (CPU o QNN EP), TFLite con delegado QNN, o contexto QNN nativo en Android.
- Latencia: p50 de 3,1-3,4 ms y p95 de 3,4-11,5 ms en HTP segun runtime; no se publican cifras de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP (COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientDet-Lite0 320 (este) | no disponible | 320 x 320 | 0,260-0,308 | Apache-2.0 | ONNX, TFLite, QNN |
| EfficientDet-Lite0 original (TensorFlow) | no disponible | 320 x 320 | 0,260 | Apache-2.0 | TFLite |
| YOLOv8n | no disponible en la informacion | 640 x 640 | no disponible en la informacion | AGPL-3.0 | ONNX, TFLite, PyTorch |
| SSD MobileNetV2 | no disponible en la informacion | 300 x 300 | no disponible en la informacion | Apache-2.0 | TFLite |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; la comparacion se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de deteccion, no de lenguaje: no genera texto, no razona y no soporta instrucciones.
- Precision moderada: AP de 0,26-0,31 en COCO, insuficiente para aplicaciones que requieran deteccion fina o de objetos pequenos.
- El subconjunto de evaluacion en HTP es de solo 100 imagenes, por lo que las cifras de AP en NPU tienen alta varianza y no son directamente comparables con las de 5.000 imagenes.
- El contexto QNN esta compilado para QCS8550 (HTP v73) y QAIRT 2.47; no es portable a otros SoC ni a otras versiones del runtime sin recompilar.
- El delegado QNN de TFLite debe coincidir con la version del modelo; una discrepancia puede provocar fallos de carga.
- Preprocesado, decodificacion y NMS en el host anaden latencia de CPU no contabilizada en las cifras de NPU.
- La estimacion de latencia del log nativo es provisional segun el propio autor.
- Riesgo de sesgo heredado del dataset COCO: clases desbalanceadas y peor rendimiento en categorias poco representadas.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/efficientdet-lite0-qcs8550-htp
- Checkpoint original en Kaggle: https://www.kaggle.com/models/tensorflow/efficientdet/TfLite/lite0-detection-default/1
- Resultados completos de evaluacion: https://huggingface.co/anan19990108/efficientdet-lite0-htp/blob/f4ed53c94ac624c774c173477d5d43efe21aedd3/evaluation/results.json
- README detallado con configuracion de placa y comandos HTP: https://huggingface.co/anan19990108/efficientdet-lite0-htp/blob/f4ed53c94ac624c774c173477d5d43efe21aedd3/README.md
- Licencia: https://huggingface.co/anan19990108/efficientdet-lite0-htp/blob/main/LICENSE
- Aviso legal: https://huggingface.co/anan19990108/efficientdet-lite0-htp/blob/main/NOTICE
