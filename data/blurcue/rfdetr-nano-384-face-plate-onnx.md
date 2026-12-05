# BlurCue/rfdetr-nano-384-face-plate-onnx

## Resumen

RF-DETR Nano for BlurCue es un modelo de deteccion de objetos exportado a ONNX, entrenado por el usuario BlurCue a partir de Roboflow RF-DETR Nano. No se trata de un modelo de lenguaje, sino de un detector de cajas (bounding boxes) orientado a la redaccion de video: sus canales de cara y matricula se emplean para anonimizar rostros y placas en material audiovisual. El resto de canales entrenados cubren bicicletas, personas y vehiculos.

El modelo consume un unico fotograma RGB de 384 × 384 pixeles y devuelve detecciones en formato de cajas, sin mascaras ni clasificacion densa. La arquitectura subyacente es RF-DETR (Real-Time Detection Transformer) en su variante Nano, un transformer de deteccion en tiempo real desarrollado por Roboflow. El repositorio contiene unicamente los pesos en formato ONNX (0,1 GB), con licencia Apache 2.0.

Su relevancia es acotada: es un artefacto de proposito especifico para un pipeline de redaccion de video, no un modelo generalista. Resulta util como referencia de despliegue ONNX de RF-DETR Nano y como ejemplo de ajuste fino de deteccion multitarea, pero carece de documentacion publica sobre datos de entrenamiento, metricas o procedencia exacta del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (Real-Time Detection Transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 384 × 384 RGB) |
| Tipos de cuantizacion | no disponible (solo se publica el grafo ONNX) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer (DETR-like) disenado para inferencia en tiempo real, con un backbone ligero en su variante Nano. El modelo aqui publicado es una exportacion ONNX de un ajuste fino realizado por BlurCue sobre el checkpoint RF-DETR Nano de Roboflow. La salida es exclusivamente de cajas (box-only), sin cabezas de segmentacion.

Los canales entrenados son cinco: cara, matricula, bicicleta, persona y vehiculo. No se especifican el numero de imagenes de entrenamiento, la composicion del dataset, la resolucion original de las muestras ni si se aplicaron tecnicas de aumento o destilacion. El autor remite a `pack/manifest.toml` para los detalles de preprocesado y decodificacion, e incluye un hash SHA-256 del grafo (`b724d1bf...`) para verificar la integridad del artefacto. No hay informacion sobre el proceso de optimizacion (funcion de perdida, epochs, learning rate) ni sobre validacion.

## Capacidades

- Deteccion de objetos por cajas en imagenes RGB de 384 × 384.
- Cinco clases entrenadas: cara, matricula, bicicleta, persona y vehiculo.
- Enfoque especifico en redaccion de video: los canales de cara y matricula permiten localizar regiones a difuminar o cubrir.
- Inferencia via ONNX Runtime u otros runtimes compatibles con ONNX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion visual.

## Casos de uso

- Redaccion de rostros en video: el canal de cara permite localizar cada rostro por fotograma y aplicar difuminado o pixelado antes de publicar material audiovisual.
- Anonimizacion de matriculas: el canal de matricula detecta placas de vehiculos para su ocultacion en grabaciones de trafico, aparcamientos o dashcams.
- Cumplimiento de privacidad en datasets: util para preprocesar corpus de video antes de su publicacion o comparticion con terceros, reduciendo el riesgo de exponer datos personales.
- Moderacion de contenido audiovisual: la deteccion de personas y vehiculos permite indexar o filtrar escenas en plataformas de video.
- Analitica de trafico ligera: el canal de vehiculo y bicicleta sirve para contar objetos en escenas urbanas a resolucion baja, adecuado para dispositivos de borde.
- Prototipado de pipelines de vision en ONNX: sirve como referencia para integrar un detector DETR-like en entornos sin PyTorch, usando ONNX Runtime en CPU o GPU.
- Verificacion de integridad de modelos: el hash SHA-256 publicado permite auditar que el grafo desplegado coincide con el artefacto original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mAP, precision/recall por clase, latencia ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) y la variante Nano, es previsible que quepa en GPUs de gama baja, pero no hay medicion publicada.
- GPU recomendadas: no disponibles. La variante Nano de RF-DETR esta pensada para inferencia en tiempo real, lo que sugiere compatibilidad con GPUs consumer y posible ejecucion en CPU.
- Compatibilidad con GPU consumer: probable por el tamano del modelo, aunque no confirmada por el autor.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO u otros runtimes compatibles con ONNX. No se publican pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp u Ollama (no aplicables a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano for BlurCue (este) | Detector ONNX | 384 × 384 | 5 (cara, matricula, bicicleta, persona, vehiculo) | Apache 2.0 | Hugging Face |
| RF-DETR Nano (Roboflow, base) | Detector | configurable | COCO (80 clases) | Apache 2.0 (segun Roboflow) | Roboflow / GitHub |
| YOLOv8n | Detector | 640 × 640 | COCO (80 clases) | AGPL-3.0 | Ultralytics |
| YOLO11n | Detector | configurable | COCO (80 clases) | AGPL-3.0 | Ultralytics |

La comparacion con los modelos base es orientativa: este checkpoint esta ajustado a cinco clases concretas y no se han publicado metricas que permitan contrastar su precision frente a RF-DETR Nano original o frente a YOLO. La ventaja practica es la licencia Apache 2.0 (frente a la AGPL de Ultralytics) y el formato ONNX listo para despliegue.

## Limitaciones y advertencias

- No hay metricas de validacion publicadas: se desconoce la precision real por clase y el riesgo de falsos positivos o negativos.
- El modelo es box-only: no genera mascaras, por lo que la redaccion debe aplicarse sobre regiones rectangulares.
- La resolucion de entrada es fija a 384 × 384; rostros o matriculas pequenas o lejanas pueden no detectarse.
- El autor advierte explicitamente de que deben revisarse las detecciones antes de exportar el video redactado; no se garantiza una anonimizacion completa.
- No se documentan sesgos del dataset de entrenamiento (posibles sesgos de genero, etnia, iluminacion o geografia).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio no incluye el codigo de preprocesado/decodificacion en la model card; depende de `pack/manifest.toml`, que no se detalla en la informacion disponible.
- Sin informacion sobre el checkpoint base exacto de RF-DETR Nano utilizado, lo que dificulta la reproducibilidad.
- Riesgo de deriva si se usa fuera del dominio de entrenamiento (camaras, iluminacion o resoluciones distintas).

## Enlaces

- Hugging Face: https://huggingface.co/BlurCue/rfdetr-nano-384-face-plate-onnx
- RF-DETR (Roboflow, repositorio oficial): no disponible en la informacion proporcionada
- Documentacion de RF-DETR: no disponible en la informacion proporcionada
- Paper de RF-DETR: no disponible en la informacion proporcionada
