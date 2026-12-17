# changh95/auto_steer-p150

## Resumen

`auto_steer-p150` es un paquete de despliegue para Tenstorrent Blackhole p150 que ejecuta el modelo AutoSteer 2.0 (VisionPilot), una CNN de 8,2 millones de parámetros desarrollada por la Autoware Foundation para predecir la trayectoria del vehículo ego a partir de una única imagen de cámara frontal, sin detección explícita de carriles. El modelo original se entrenó sobre los conjuntos TUSimple, OpenLane y CurveLanes, y esta publicación redistribuye el fichero ONNX en fp32 con pesos sin modificar, empaquetado con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) para ejecutarse en una sola tarjeta p150 con activaciones bf16 y acumulación fp32.

La relevancia de esta ficha es doble: por un lado, muestra el patrón de publicación de modelos de robótica y conducción autónoma en hardware no-GPU (Tenstorrent Blackhole); por otro, expone el contrato HTTP propio del modelo (`POST /predict`, `GET /health`, `GET /info`), que no es compatible con la API de chat de OpenAI. El paquete ocupa 5,8 GB en el repositorio de Hugging Face y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLO con bloques de contexto, atención C2PSA, cuello FPN y cabeza row-wise |
| Parametros totales | 8,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 1024x512) |
| Tipos de cuantizacion | no disponible (ONNX fp32 publicado; ejecución en p150 con activaciones bf16 y acumulación fp32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fp32), empaquetado como contenedor tt-model |

## Arquitectura y entrenamiento

AutoSteer 2.0 (VisionPilot) es una red convolucional de 8,2 M de parámetros con backbone estilo YOLO, bloques de contexto, atención C2PSA, cuello FPN y una cabeza que opera fila a fila. La entrada es una única imagen de cámara frontal de 1024x512 (recorte superior a proporción 2:1 y redimensionado con interpolación bilineal, como hace VisionPilot). La salida son dos vectores de 64 valores: `xp`, que indica la posición horizontal de la trayectoria como fracción del ancho para cada una de las 64 filas, y `h_vector`, donde VisionPilot conserva una fila cuando el valor es mayor o igual que 0,5. El punto de ruta i se sitúa en la fila de red `i * 511 / 63` y la columna `xp[i] * 1024`.

El modelo se entrenó con los conjuntos TUSimple, OpenLane y CurveLanes, según indican los repositorios upstream de Autoware Foundation. Esta publicación no incluye detalles adicionales de entrenamiento (número de tokens o imágenes, composición exacta del dataset, uso de RLHF o DPO); para ello remite a los repositorios upstream. La innovación de este paquete no está en los pesos, que son idénticos al ONNX fp32 original, sino en el despliegue: ejecuta el grafo publicado en una Tenstorrent Blackhole p150 con una traza capturada por fotograma, compilando los kernels en el primer arranque (aproximadamente un minuto en una caché de kernels vacía) y arrancando en pocos segundos en arranques posteriores.

## Capacidades

- Predicción de trayectoria del vehículo ego a partir de una sola imagen de cámara frontal, sin detección explícita de carriles.
- Salida estructurada por filas: 64 valores de `xp` y 64 valores de `h_vector`, más metadatos de geometría (`input_hw`, `crop_top`, `scale_x`, `scale_y`) para mapear píxeles de red a píxeles de entrada.
- Servidor HTTP propio con `POST /predict` (una imagen en base64 PNG, JPEG o `.npy`), `GET /health`, `GET /info` y `GET /v1/models` como stub.
- Acepta imágenes RGB de cualquier tamaño: recorta la parte superior a proporción 2:1 y redimensiona a 1024x512 con `INTER_LINEAR`.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente ni multilingües; no es un modelo de lenguaje.
- Integración prevista con VisionPilot (stack ADAS solo-cámara de Autoware Foundation) y con tt-autoware mediante una cámara frontal virtual de 54 grados a 10 Hz.

## Casos de uso

- Prototipado de asistencia a la conducción solo-cámara: el modelo predice la trayectoria ego fotograma a fotograma a partir de una cámara frontal, lo que permite validar algoritmos de fusión lateral y control sin depender de detección de carriles.
- Procesamiento offline de grabaciones de conducción: se puede alimentar el servidor `/predict` con secuencias de vídeo ya grabadas para analizar el comportamiento del modelo en carreteras rectas y curvas, comparando la curvatura predicha con la trayectoria registrada.
- Demostraciones en vivo junto a Autoware: el paquete expone un servidor HTTP en el puerto 20000 que tt-autoware puede consumir con su cámara frontal virtual de 54 grados a 10 Hz, útil para demos de integración en hardware Tenstorrent.
- Evaluación de hardware no-GPU para robótica: sirve como referencia para medir la viabilidad de desplegar CNN de percepción en una Blackhole p150 frente a la ejecución fp32 en CPU con onnxruntime, comparando fotograma a fotograma.
- Investigación en predicción de trayectoria end-to-end: al no requerir detección explícita de carriles, el modelo es adecuado como línea base para experimentos de conducción autónoma basada en aprendizaje profundo sobre conjuntos como TUSimple, OpenLane o CurveLanes.
- Validación de pipelines de percepción en vehículos de pruebas: la salida `xp` y `h_vector` con umbral 0,5 y los metadatos de geometría permiten reconstruir waypoints en coordenadas de imagen y alimentar módulos de fusión lateral (RANSAC cuadrático y corredor de 2 m, como en `lateral_fusion.cpp` de VisionPilot).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una comprobación de concordancia con la ejecución fp32 en onnxruntime sobre 12 escenas de KITScenes Multimodal (4.210 fotogramas), pero el texto proporcionado está truncado y no contiene la tabla completa de resultados. Sí se mencionan dos datos parciales: en carreteras rectas, la curvatura conducida se desvía más de 0,01 1/m en el 3,4 % de 2.540 fotogramas rectos; en giros de intersección con radio menor de 50 m, el modelo acierta la dirección conducida en el 59 % de 637 fotogramas.

## Requisitos de hardware

- VRAM: no disponible; el modelo no se ejecuta en GPU, sino en una Tenstorrent Blackhole p150.
- Hardware obligatorio: una tarjeta Tenstorrent p150 (malla `P150`).
- No cabe en GPU de consumo: no hay soporte GPU documentado en esta publicación; la ejecución de referencia alternativa es onnxruntime en CPU con el fichero ONNX fp32.
- Despliegue: `tt serve changh95/auto_steer-p150` (requiere Tenstorrent CLI `tt`, instalable con `uv tool install tenstorrent`) o `tt-model serve changh95/auto_steer-p150`; también requiere Docker.
- Arranque: la primera ejecución compila kernels para el dispositivo (varios minutos); los arranques posteriores están listos en unos segundos. El servidor escucha en el puerto 20000 o en el siguiente libre.
- Latencia y throughput: no disponible; la demo de KITScenes se grabó a 1280x720 y 10 fps, pero no se publican cifras de latencia por fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| auto_steer-p150 (este paquete) | 8,2 M | Imagen 1024x512 | Predicción de trayectoria ego | Apache 2.0 | Hugging Face, requiere p150 |
| AutoSteer 2.0 (ONNX fp32 upstream) | 8,2 M | Imagen 1024x512 | Predicción de trayectoria ego | Apache 2.0 | Repositorio Autoware Foundation |
| AutoDrive (mencionado en la model card) | no disponible | no disponible | Predicción de trayectoria ego | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas; la única comparación documentada es la concordancia fotograma a fotograma entre este paquete en p150 y el ONNX fp32 en CPU.

## Limitaciones y advertencias

- El modelo sigue carriles marcados y se entrenó con carreteras de EE. UU. y China (AutoSteer) o con la flota ZOD (AutoDrive); su comportamiento en otros países o señalización es incierto.
- En giros de intersección con radio menor de 50 m solo acierta la dirección conducida en el 59 % de los fotogramas evaluados; el ONNX fp32 en CPU muestra el mismo comportamiento, por lo que no es un artefacto del hardware.
- No es un modelo de lenguaje: no admite chat, tool calling ni instrucciones en lenguaje natural; la API es propia y no compatible con OpenAI.
- La licencia Apache 2.0 cubre el paquete, pero el vídeo de demostración usa fotogramas de KITScenes Multimodal bajo CC BY-NC 4.0 con los términos de KITScenes, lo que restringe su uso a fines no comerciales.
- Requiere hardware Tenstorrent p150 y Docker; no hay despliegue documentado en GPU.
- El primer arranque compila kernels y puede tardar varios minutos; hay que esperar al mensaje `Application startup complete` antes de enviar peticiones.
- No se han publicado métricas de latencia, throughput ni benchmarks completos en la información disponible.
- La publicación tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/auto_steer-p150
- Repositorio upstream AutoSteer: https://github.com/autowarefoundation/auto_steer
- Repositorio upstream VisionPilot: https://github.com/autowarefoundation/vision_pilot
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- KITScenes Multimodal: https://kitscenes.com
- Vídeo de demostración: https://huggingface.co/changh95/auto_steer-p150/resolve/main/media/auto_steer_p150_kitscenes_demo.mp4
- Atribución de medios: https://huggingface.co/changh95/auto_steer-p150/blob/main/media/ATTRIBUTION.md
