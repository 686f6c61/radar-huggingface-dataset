# michele-xilo/rtmpose-rs

## Resumen

RTMPose ONNX es un repositorio de exportaciones ONNX de los modelos RTMPose, RTMW y RTMDet, desarrollados originalmente por OpenMMLab dentro del proyecto MMPose. El paquete, publicado por el usuario michele-xilo, agrupa cinco ficheros: un detector de personas RTMDet nano, dos variantes RTMPose (m y l) para 17 puntos clave corporales del formato COCO, y dos variantes RTMW (m y l) para 133 puntos clave de cuerpo completo. El objetivo es facilitar el despliegue de estimacion de pose en entornos de inferencia ligeros sin requerir el framework completo de PyTorch/MMPose.

La relevancia de este repositorio radica en que ofrece los modelos en formato ONNX, lo que permite ejecutarlos con ONNX Runtime, OpenVINO o TensorRT en CPU, GPU o dispositivos edge. RTMPose es conocido por su buen equilibrio entre precision y coste computacional, y RTMW amplia la cobertura a manos y cara con 133 keypoints. El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (RTMPose/RTMW) y detector RTMDet; exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (solo se distribuyen ficheros ONNX en precision original) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los modelos incluidos son redes convolucionales para estimacion de pose. RTMPose emplea un backbone ligero con cabezas de prediccion basadas en SimCC (SimCC head), que discretiza las coordenadas en bins en lugar de usar mapas de calor completos, reduciendo el coste computacional. RTMDet nano actua como detector de personas previo, y RTMW extiende el esquema a 133 keypoints de cuerpo completo (incluyendo cara y manos). Las resoluciones de entrada indicadas en los nombres de fichero son 256x192.

Segun la model card, los checkpoints originales fueron entrenados por OpenMMLab sobre datasets publicos: COCO y AI Challenger para RTMPose, y Cocktail14 para RTMW. No se proporcionan en la informacion disponible detalles sobre numero de tokens, composicion exacta de los datasets, ni si hubo etapas de refinamiento o tecnicas especificas de aumento de datos. Tampoco se documenta el proceso de exportacion a ONNX (opset, simplificacion, etc.).

## Capacidades

- Deteccion de personas con RTMDet nano (clase person).
- Estimacion de pose corporal con 17 keypoints COCO (RTMPose-m y RTMPose-l).
- Estimacion de pose de cuerpo completo con 133 keypoints (RTMW-m y RTMW-l), incluyendo cara y manos.
- Inferencia en formato ONNX, compatible con ONNX Runtime, OpenVINO y TensorRT.
- Ejecucion en CPU y en dispositivos edge gracias al diseno ligero de los modelos.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues (es un modelo de vision puro).

## Casos de uso

- Analisis de movimiento deportivo: usar RTMW-l para extraer 133 keypoints de cuerpo completo en video y calcular angulos articulares en aplicaciones de biomecanica o entrenamiento.
- Control de calidad ergonomico en entornos industriales: RTMPose-m sobre flujos de camara para detectar posturas de riesgo en tiempo real en CPU o GPU de bajo coste.
- Aplicaciones de fitness en movil o edge: RTMPose-m a 256x192 con ONNX Runtime permite inferencia en dispositivos sin GPU dedicada.
- Seguimiento de personas en video: combinar RTMDet nano con RTMPose para un pipeline de deteccion y pose por fotograma en sistemas de videovigilancia.
- Animacion y captura de movimiento: RTMW-l con 133 keypoints para reconstruir poses de cara y manos en herramientas de animacion o avatares.
- Investigacion en vision por computador: punto de partida reproducible en ONNX para comparar tecnicas de post-procesado o cuantizacion sin depender de MMPose.
- Sistemas de interaccion gestual: RTMW-m para reconocimiento de gestos de manos en interfaces hombre-maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al tratarse de modelos CNN ligeros exportados a ONNX, el consumo es bajo (tipicamente por debajo de 1-2 GB en GPU para lotes pequenos), pero no se confirma con datos del repositorio.
- GPU recomendadas: no especificadas; por el tipo de modelo son adecuadas GPUs consumer (RTX 3060, RTX 4090) y aceleradores edge, aunque no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, pero no confirmado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), OpenVINO, TensorRT; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Keypoints | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMPose-m (este repo) | no disponible | 17 (COCO) | ONNX | Apache 2.0 | Hugging Face |
| RTMPose-l (este repo) | no disponible | 17 (COCO) | ONNX | Apache 2.0 | Hugging Face |
| RTMW-m/l (este repo) | no disponible | 133 (cuerpo completo) | ONNX | Apache 2.0 | Hugging Face |
| MMPose original (OpenMMLab) | no disponible | 17 / 133 | PyTorch checkpoints | Apache 2.0 | GitHub / MMPose |

No se dispone de datos de rendimiento ni de parametros para comparar con alternativas como YOLO-Pose o MediaPipe Pose en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte que los checkpoints se entrenaron sobre datasets publicos (COCO, AI Challenger, Cocktail14) cuyos terminos pueden ser distintos de Apache 2.0; conviene revisarlos antes de uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- No se especifica el opset de ONNX ni si los modelos estan simplificados, lo que puede afectar la compatibilidad entre runtimes.
- No hay datos de cuantizacion disponibles; el despliegue en edge requerira cuantizar manualmente si se necesita reducir el tamano.
- Al ser modelos de vision, no tienen capacidades de lenguaje, contexto ni multilingues.
- La resolucion de entrada esta fijada en los nombres de fichero (256x192); entradas de otra resolucion pueden requerir preprocesado adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/michele-xilo/rtmpose-rs
- Proyecto RTMPose en MMPose (OpenMMLab): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- Licencia Apache 2.0 de MMPose: https://github.com/open-mmlab/mmpose/blob/main/LICENSE
