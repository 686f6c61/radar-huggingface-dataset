# giocrisrai/duckiebot-yolo26n

## Resumen

Duckiebot-yolo26n es un detector de objetos pequeno (2,4 M de parametros) desarrollado por Giocrisrai Godoy, afinado a partir de YOLO26n de Ultralytics para la percepcion de robots Duckiebot DB21-J4 en entornos Duckietown. El modelo identifica tres clases relevantes: patos de goma (duckies), conos de trafico y otros Duckiebots (vehiculos), a partir de la camara frontal del robot.

El modelo forma parte del stack de autonomia duckietown-db21j4-autonomy y esta pensado para ejecutarse en hardware de borde, concretamente en una Jetson Nano con TensorRT. Se distribuye en dos formatos: pesos PyTorch (`.pt`) para Ultralytics y un export ONNX con entrada fija de 416x416 que no requiere NMS posterior, lo que simplifica su integracion en pipelines de inferencia embebidos.

Su relevancia radica en que demuestra un flujo completo de afinado y despliegue en un dominio muy acotado (Duckietown) con un modelo de menos de 3 millones de parametros, alcanzando un mAP50 de 0,937 en el split de validacion declarado por el autor. No obstante, se trata de un modelo experimental con limitaciones importantes en cuanto a evaluacion y generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 2,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se menciona export ONNX para TensorRT; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (opset 12) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa basado en la arquitectura YOLO26n de Ultralytics. El export ONNX tiene una entrada de `1x3x416x416` y una salida de `1x300x6` con el formato `[x1, y1, x2, y2, score, class]`, sin necesidad de aplicar NMS posterior, lo que indica que la arquitectura incorpora la supresion de cajas duplicadas en el propio grafo.

El afinado se realizo sobre el checkpoint base `yolo26n.pt` durante 50 epocas a 416 px, con batch 16, en un Apple M1 Pro. Los datos provienen del dataset oficial de deteccion de objetos de Duckietown (1.956 fotogramas de 640x480), dividido en 1.663 imagenes de entrenamiento y 293 de validacion, estratificado por clase. No se redistribuyen las imagenes. El codigo de entrenamiento y el script de conversion del dataset a formato YOLO estan publicados en el repositorio de GitHub del autor.

## Capacidades

- Deteccion de objetos en imagenes de camara frontal de robot: clases duckie (0), cone (1), truck (2, usado como "otro vehiculo" / Duckiebot) y bus (3, sin ejemplos de entrenamiento, debe ignorarse).
- Inferencia en tiempo real sobre hardware de borde (Jetson Nano con TensorRT) gracias al tamano reducido del modelo (2,4 M de parametros) y a la entrada fija de 416x416.
- Export ONNX sin NMS integrada, apto para ONNX Runtime y TensorRT.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni multilingue; es exclusivamente un detector de objetos.

## Casos de uso

- Percepcion en robot Duckiebot DB21-J4: el modelo se ejecuta sobre la camara frontal para detectar duckies, conos y otros Duckiebots, alimentando el stack de autonomia duckietown-db21j4-autonomy en una Jetson Nano con TensorRT. Su tamano (2,4 M de parametros) y la entrada de 416x416 lo hacen adecuado para inferencia embebida con latencia baja.
- Navegacion y evitacion de obstaculos en circuitos Duckietown: la deteccion de conos y otros vehiculos permite al robot planificar trayectorias y frenar o esquivar obstaculos en el carril.
- Deteccion de otros Duckiebots para comportamiento cooperativo: la clase 2 (truck, reservada para "otro vehiculo") alcanza 0,987 mAP50 en validacion, lo que la hace fiable para mantener distancia de seguridad entre robots.
- Prototipado rapido en educacion e investigacion: el modelo se puede cargar con Ultralytics en pocas lineas de codigo (`YOLO(weights)("frame.jpg", imgsz=416)`) y probar en el Space de Hugging Face del autor sin infraestructura propia.
- Benchmark de referencia para experimentos de dominio acotado: sirve como linea base para comparar tecnicas de afinado, aumento de datos o cuantizacion en un dominio con clases bien definidas y un dataset publico.
- Integracion en pipelines ONNX Runtime / TensorRT: el export ONNX con opset 12 y salida sin NMS simplifica el despliegue en sistemas embebidos y en aplicaciones de vision por computador fuera del ecosistema PyTorch.
- Deteccion de patos y conos en demos interactivas: el Space del autor permite subir imagenes y ver las detecciones en el navegador, util para validar rapidamente el comportamiento del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de Duckietown (293 imagenes, 785 objetos, tamano de imagen 416, re-medidos antes de publicar):

| Clase | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|
| all | 0,909 | 0,891 | 0,937 | 0,648 |
| duckie | 0,874 | 0,851 | 0,935 | 0,621 |
| cone | 0,914 | 0,867 | 0,891 | 0,536 |
| Duckiebot (clase 2) | 0,938 | 0,956 | 0,987 | 0,786 |

El export ONNX obtiene 0,933 mAP50 y 0,651 mAP50-95 en el mismo split. Estos resultados no estan verificados de forma independiente (`verified: false` en el model-index). No se han publicado resultados de benchmarks en otros datasets ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,4 M de parametros y entrada 416x416, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, aunque el autor no publica cifras de memoria.
- GPU recomendadas: Jetson Nano (objetivo declarado, con TensorRT); cualquier GPU consumer moderna (por ejemplo, RTX 4090) puede ejecutarlo sobradamente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer y tambien en CPU para inferencia no critica en tiempo real.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT (via export ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo indica que se ejecuta en Jetson Nano con TensorRT.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros detectores en la informacion proporcionada. Como referencia cualitativa, el modelo se basa en YOLO26n de Ultralytics (modelo base declarado), pero no se han publicado metricas comparativas con otras variantes de YOLO ni con detectores alternativos en este dominio.

| Modelo | Parametros | Contexto | Rendimiento (mAP50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duckiebot-yolo26n | 2,4 M | no aplica | 0,937 (validacion Duckietown) | AGPL-3.0 | Hugging Face |
| YOLO26n (base) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El mismo split de validacion se uso para seleccionar el mejor checkpoint; no existe un conjunto de test separado, por lo que las metricas pueden estar optimistamente sesgadas.
- Los fotogramas provienen de grabaciones de video, por lo que pueden aparecer fotogramas muy similares en entrenamiento y validacion; se esperan puntuaciones mas bajas en un circuito nuevo.
- Los conos son la clase mas debil (0,536 mAP50-95) y solo cuentan con 49 ejemplos de validacion.
- Entrenado exclusivamente en escenas Duckietown; no esta pensado para trafico real ni para ningun uso critico para la seguridad.
- La clase 3 (bus) no tiene ejemplos de entrenamiento y debe ignorarse.
- Licencia AGPL-3.0 heredada de Ultralytics YOLO26: impone obligaciones de copyleft para uso comercial y distribucion, lo que puede ser restrictivo en productos propietarios.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en detecciones fuera de la distribucion de entrenamiento.
- No se han verificado de forma independiente los resultados declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giocrisrai/duckiebot-yolo26n
- Demo en el navegador (Space): https://huggingface.co/spaces/giocrisrai/duckiebot-detector
- Repositorio de autonomia: https://github.com/Giocrisrai/duckietown-db21j4-autonomy
- Codigo de entrenamiento: https://github.com/Giocrisrai/duckietown-db21j4-autonomy/tree/main/training
- Script de conversion del dataset: https://github.com/Giocrisrai/duckietown-db21j4-autonomy/blob/main/tools/convert_dtod_to_yolo.py
- Dataset oficial de Duckietown: https://duckietown-public-storage.s3.amazonaws.com/assets/mooc/2022/duckietown_object_detection_dataset.zip
- Web del autor: https://www.giocrisrai.com
- GitHub del autor: https://github.com/Giocrisrai
- LinkedIn del autor: https://www.linkedin.com/in/giocrisrai/
