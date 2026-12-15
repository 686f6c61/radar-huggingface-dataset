# anan19990108/efficientdet-lite0-htp

## Resumen

EfficientDet-Lite0 320 es un modelo de detección de objetos derivado del checkpoint oficial EfficientDet-Lite0 de TensorFlow (versión `1.tflite`), empaquetado por el usuario anan19990108 en tres formatos: ONNX, TFLite y contexto nativo QNN para aceleración en el HTP (Hexagon Tensor Processor) de Snapdragon. Detecta las 80 categorías de COCO sobre imágenes de 320 × 320 píxeles, con el preprocesado, la decodificación de cajas y la NMS ejecutados en el host.

El modelo está pensado para despliegue en el borde (edge AI), en particular en dispositivos Android con SoC Qualcomm QCS8550, donde se ofrecen artefactos precompilados con QAIRT 2.47. Su relevancia radica en que permite ejecutar detección de objetos en tiempo real (latencia p50 de ~3 ms en HTP) con un modelo de apenas 4,56 MB en TFLite, lo que lo hace apto para dispositivos con recursos muy limitados.

La ficha se basa en la información pública de la model card; los datos no presentes en ella se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite0 (detector de objetos de una etapa, backbone EfficientNet-Lite0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 320 × 320) |
| Tipos de cuantizacion | no disponible explícitamente; artefactos publicados en TFLite (4,56 MB), ONNX (13,53 MB) y QNN context (9,45 MB) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), TFLite (`model.tflite`), QNN native context (`context_qnn.bin`) |

## Arquitectura y entrenamiento

EfficientDet-Lite0 es un detector de objetos de una etapa basado en la familia EfficientDet de Google, con backbone EfficientNet-Lite0 y una red de características piramidales (BiFPN) ligera, seguida de cabeceras de clasificación y regresión de cajas. El modelo opera sobre entradas de 320 × 320 píxeles y produce detecciones para las 80 clases de COCO. En este repositorio no se reentrena el modelo: se redistribuye el checkpoint original `1.tflite` de TensorFlow (revisión `1`) convertido a ONNX, TFLite y contexto QNN.

El preprocesado de imagen, la decodificación de cajas y la supresión de no máximos (NMS) se ejecutan en el host, no dentro del grafo del modelo. Para el acelerador HTP se proporciona un contexto QNN compilado específicamente para QCS8550 HTP v73 con QAIRT 2.47, y el delegado QNN correspondiente para TFLite. La model card no detalla el dataset de entrenamiento original ni el proceso de entrenamiento (solo indica que la fuente es el checkpoint oficial de Kaggle), por lo que esos datos se consideran no disponibles en esta ficha.

## Capacidades

- Detección de objetos en imágenes de 320 × 320 píxeles sobre las 80 categorías de COCO.
- Devuelve identificadores de categoría COCO, puntuaciones de confianza y cajas en la imagen original en formato `[x, y, width, height]`.
- Ejecución en CPU mediante ONNX Runtime y TFLite.
- Aceleración en HTP de Qualcomm (QCS8550, HTP v73) mediante delegado QNN o contexto QNN nativo.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni capacidades de visión-lenguaje.

## Casos de uso

- Detección de objetos en dispositivos Android de borde: el modelo se integra en aplicaciones Android que ejecutan inferencia sobre el HTP de QCS8550 mediante el contexto QNN o el delegado QNN de TFLite, con latencias p50 de ~3 ms por imagen.
- Vigilancia y videovigilancia en tiempo real: al procesar fotogramas de 320 × 320 con latencia milisegundo, es adecuado para pipelines de vídeo en dispositivos embebidos donde el presupuesto de cómputo es muy reducido.
- Robótica y drones: detección de obstáculos o personas en plataformas con SoC Qualcomm, aprovechando el consumo energético bajo del HTP frente a la CPU.
- Automatización industrial: inspección visual básica (detección de presencia de objetos de las clases COCO) en cámaras conectadas a dispositivos de borde.
- Aplicaciones de accesibilidad: identificación de objetos en tiempo real en móviles para asistencia a personas con discapacidad visual, con un modelo de 4,56 MB que cabe en cualquier dispositivo.
- Prototipado y evaluación de pipelines de detección: al ofrecer el mismo modelo en ONNX CPU, TFLite CPU y QNN HTP, permite comparar rendimiento entre runtimes y validar el flujo de preprocesado y postprocesado en el host antes de portar a producción.
- Sistemas de conteo y analítica en retail: detección de personas y objetos en cámaras de tienda con inferencia local, evitando el envío de vídeo a la nube.

## Benchmarks y rendimiento

| Runtime | Imágenes | AP / AP50 |
|---|---|---|
| TFLite CPU original de TensorFlow, con NMS integrada | 5.000 | 0,260 / 0,421 |
| ONNX CPU publicado | 5.000 | 0,262 / 0,423 |
| TFLite publicado + delegado QNN, HTP | 100 | 0,296 / 0,468 |
| ONNX Runtime publicado + QNN EP, HTP | 100 | 0,308 / 0,472 |
| Contexto QNN nativo publicado, HTP | 100 | 0,308 / 0,472 |

La comparación entre CPU y HTP se hace sobre subconjuntos distintos (5.000 imágenes frente a las primeras 100 de COCO val2017), por lo que las cifras no son estrictamente comparables entre sí. En Android HTP, la latencia de red fue p50/p95 de 3,387 / 11,504 ms para `Invoke` de TFLite con un warmup por inicialización, y de 3,131 / 3,439 ms para `Session.Run` de ONNX tras 10 warmups. La estimación del log nativo es provisional según la model card.

## Requisitos de hardware

- VRAM/RAM: el modelo TFLite ocupa 4,56 MB y el ONNX 13,53 MB; el contexto QNN 9,45 MB. La memoria de trabajo adicional depende del runtime y del tamaño de la imagen de entrada (320 × 320).
- GPU recomendadas: no aplica; el modelo está orientado a CPU y al HTP de Qualcomm. No se mencionan requisitos de GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en GPU de consumo.
- Acelerador específico: QCS8550 HTP v73 con QAIRT 2.47 para los artefactos QNN.
- Opciones de despliegue: ONNX Runtime (CPU o con QNN Execution Provider), TFLite (CPU o con delegado QNN), y contexto QNN nativo en Android.
- Latencia y throughput: p50/p95 de 3,387 / 11,504 ms (TFLite + QNN, `Invoke`) y 3,131 / 3,439 ms (ONNX Runtime + QNN EP, `Session.Run`) en HTP; no se reporta throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP / AP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientDet-Lite0 320 (este repo) | no disponible | 320 × 320 | 0,260–0,308 / 0,421–0,472 según runtime | Apache-2.0 | HF (ONNX, TFLite, QNN) |
| EfficientDet-Lite0 oficial (TensorFlow/Kaggle) | no disponible | 320 × 320 | 0,260 / 0,421 (TFLite CPU) | Apache-2.0 | Kaggle Models |
| EfficientDet-Lite1 / Lite2 | no disponible | 320 × 320 | no disponible en esta ficha | Apache-2.0 | Kaggle Models |

La comparativa se limita a las variantes de la misma familia EfficientDet-Lite, ya que la model card no proporciona datos de otros detectores (YOLO, SSD, etc.) que permitan una comparación numérica fiable. No se dispone de cifras de parámetros ni de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; no cubre categorías fuera de ese conjunto.
- Resolución de entrada fija de 320 × 320: objetos pequeños o lejanos tienen baja tasa de detección.
- El preprocesado, la decodificación de cajas y la NMS se ejecutan en el host, por lo que el rendimiento end-to-end depende también de esa parte del pipeline.
- Los artefactos QNN están compilados para QCS8550 HTP v73 con QAIRT 2.47; no son portables a otros SoC ni a otras versiones de QAIRT sin recompilación.
- Las métricas de HTP se han medido sobre solo 100 imágenes (primeras 100 de COCO val2017), no sobre el conjunto completo de 5.000, por lo que su comparación con las cifras de CPU no es directa.
- La estimación de latencia del log nativo es provisional según la propia model card.
- No se documentan sesgos específicos ni riesgos de alucinación (no es un modelo generativo), pero como detector entrenado sobre COCO hereda los sesgos de ese dataset en cuanto a clases y contextos representados.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia; el repositorio incluye ficheros LICENSE y NOTICE.
- El tamaño del repositorio aparece como 0,0 GB en los metadatos de Hugging Face, lo que puede indicar que los artefactos se almacenan en rutas externas o con LFS; conviene verificar las descargas antes de integrarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/efficientdet-lite0-htp
- Checkpoint original en Kaggle Models: https://www.kaggle.com/models/tensorflow/efficientdet/TfLite/lite0-detection-default/1
- Resultados completos de evaluación: https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn/blob/f4ed53c94ac624c774c173477d5d43efe21aedd3/evaluation/results.json
- Configuración de entrada/salida y postprocesado: https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn/blob/f4ed53c94ac624c774c173477d5d43efe21aedd3/config.json
- Instrucciones de configuración de placa y comandos HTP: https://huggingface.co/anan19990108/efficientdet-lite0-htp-onnx-tflite-qnn/blob/f4ed53c94ac624c774c173477d5d43efe21aedd3/README.md#quick-start
