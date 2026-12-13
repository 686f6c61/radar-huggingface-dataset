# changh95/transfusion-p150

## Resumen

transfusion-p150 es un paquete de despliegue del detector 3D TransFusion-L sobre hardware Tenstorrent p150, no un modelo de lenguaje. Deriva de `AutowareFoundation/lidar_transfusion` (etiqueta v2.1), la red TransFusion-L que TIER IV entrenó para el nodo `autoware_lidar_transfusion` de Autoware, con pesos sin modificar. El autor del paquete es changh95 y se publica con tt-model-manager 0.1.0 (esquema de manifiesto 5.1).

El modelo resuelve detección 3D de objetos sobre nubes de puntos LiDAR en configuraciones de sensores tipo Autoware: recibe una nube en `base_link` (x, y, z e intensidad 0-255) y devuelve cajas 3D de las clases CAR, TRUCK, BUS, TRAILER, BICYCLE y PEDESTRIAN, equivalentes a los `DetectedObjects` de Autoware. Incluye el preprocesado y postprocesado del nodo original: voxelización, decoración, decodificación, NMS circular, NMS por IoU y remapeo de clases por área.

Su relevancia es acotada pero concreta: permite ejecutar un detector LiDAR de referencia de Autoware sobre un acelerador Tenstorrent p150, con un servidor HTTP propio en el puerto 20000 (no compatible con la API de chat de OpenAI). El repositorio ocupa 3,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TransFusion-L: encoder de pilares PointPillars (11 características decoradas, PFN 32-64) sobre rejilla de 768x768, backbone SECOND, cuello SECONDFPN y cabeza TransFusion (mapa de calor denso, máximo local 3x3, 500 consultas de objeto, una capa de decodificador transformer sobre BEV 192x192, cabezas de cajas) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de detección, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos de `AutowareFoundation/lidar_transfusion` en el commit `8f07eb93038bfd62e35d1f78e56a6b3fb76b12aa`, descargados aparte de la imagen Docker; formato concreto no disponible |

## Arquitectura y entrenamiento

La red es TransFusion-L (`t4xx1_90m`), la variante solo LiDAR del detector TransFusion de Bai et al. (arXiv:2203.11496). El pipeline es: nube de puntos en `base_link` (una pasada o la nube densificada de 2 pasadas de Autoware), voxelización y decoración en pilares, encoder PointPillars con rejilla de 768x768, backbone SECOND, cuello SECONDFPN y cabeza TransFusion que genera un mapa de calor denso, selecciona máximos locales 3x3, produce hasta 500 consultas de objeto y aplica una capa de decodificador transformer sobre el BEV de 192x192 para refinar las cajas.

Los detalles de entrenamiento (número de tokens o muestras, composición del dataset, uso de RL o ajuste fino) no están disponibles en la información proporcionada; la model card remite a la ficha original de `AutowareFoundation/lidar_transfusion`. La innovación destacable del paquete no está en el modelo, sino en el empaquetado: kernels compilados para el dispositivo Tenstorrent p150 en el primer arranque (varios minutos) y un servidor HTTP que replica el pre y postprocesado del nodo de Autoware, incluida la emulación opcional del barajado de puntos y del salto de fotograma del nodo cuando hay menos de 5.000 o más de 60.000 pilares.

## Capacidades

- Detección 3D de objetos sobre nubes de puntos LiDAR en el marco `base_link`, en metros y radianes, con convención de Autoware (z es el centro de la caja, yaw en sentido antihorario desde +x).
- Clases detectadas: CAR, TRUCK, BUS, TRAILER, BICYCLE y PEDESTRIAN, con `label_id` según `autoware_perception_msgs` `ObjectClassification` y remapeo de clases por área.
- Entrada en formatos npz, npy, pcd, bin o lista, codificada en base64; campos x, y, z e intensidad 0-255; columna `time_lag` para marcar nubes ya densificadas.
- Densificación de 2 pasadas: en cliente mediante `sweeps` (con `time_lag_s` y transformación) o en servidor mediante `stream` (con id, marca temporal y `T_world_from_ego`).
- Muestreo configurable: `clean` (por defecto, primeros 20 puntos de cada pilar en orden de entrada) o `autoware_compat` (emula el barajado del nodo y su salto de fotograma).
- Parámetros de postprocesado ajustables: `score_threshold` (0,1 por defecto), `circle_nms_dist_threshold` (0,5), `iou_nms_threshold` (0,1), `iou_nms_search_distance_2d` (10,0), `remap_classes` (true) y `max_detections`.
- Salida en JSON (por defecto) o npz con arrays sin pérdida; detecciones ordenadas por puntuación.
- Endpoints `GET /health` y `GET /info` para estado del servidor y del dispositivo; `GET /v1/models` es un stub, no una API de chat.
- No devuelve velocidad en las detecciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Procesamiento offline de datos LiDAR grabados: enviar nubes en `base_link` al endpoint `/predict` para obtener cajas 3D y revisar detecciones sobre secuencias ya capturadas, útil en investigación y prototipado con el pipeline exacto del nodo de Autoware.
- Validación de percepciones en configuraciones de sensores tipo Autoware: comparar la salida del paquete con la del nodo `autoware_lidar_transfusion` original usando el modo `sampling: autoware_compat`, que emula el barajado y el salto de fotograma del nodo.
- Prototipado de detección 3D sobre Tenstorrent p150: medir latencias reales del dispositivo (el ejemplo de la model card reporta 23,8 ms en dispositivo y 49,3 ms totales para una nube de 48.048 puntos) antes de comprometer hardware en un vehículo o banco de pruebas.
- Integración en pipelines de percepción con densificación de 2 pasadas: usar el campo `stream` para que el servidor densifique con la transformación `T_world_from_ego`, replicando el comportamiento de Autoware sin implementar la lógica en el cliente.
- Ajuste de umbrales por escenario: variar `score_threshold`, `circle_nms_dist_threshold` y `iou_nms_threshold` para reducir falsos positivos en entornos con oclusión o para aumentar recall en zonas abiertas, sin reentrenar.
- Extracción de detecciones en formato npz para análisis posterior: el `output_format: npz` añade arrays sin pérdida que facilitan el cálculo de métricas de evaluación o la visualización en herramientas propias.
- Empaquetado y despliegue reproducible en borde: el flujo `tt serve changh95/transfusion-p150` descarga imagen y pesos y arranca el servidor en el puerto 20000 (o el siguiente libre), lo que simplifica la puesta en marcha en un banco con p150.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una medición de latencia sobre la nube de ejemplo (48.048 puntos, 13.058 pilares): preprocesado 5,539 ms, dispositivo 23,802 ms, postprocesado 0,7 ms, decodificación 19,009 ms, llamada al modelo 30,066 ms y total 49,308 ms. En esa misma nube se generan 500 propuestas, 6 tras el umbral, 6 tras NMS circular y 5 tras NMS por IoU.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (malla `P150`). No se contemplan GPU convencionales en la información disponible.
- VRAM estimada: no disponible; el modelo se ejecuta sobre el acelerador Tenstorrent, no sobre memoria de GPU.
- GPU recomendadas: no aplica; no hay soporte documentado para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: CLI de Tenstorrent (`uv tool install tenstorrent`, comando `tt serve changh95/transfusion-p150`) o `tt-model serve changh95/transfusion-p150`; requiere Docker y el hardware p150. El primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia: la reportada en el ejemplo es de 49,308 ms totales para una nube de 48.048 puntos; no hay datos de throughput agregado.
- Almacenamiento: repositorio de 3,7 GB más los pesos descargados en la caché de Hugging Face (no incluidos en la imagen).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Licencia | Despliegue |
|---|---|---|---|---|---|
| transfusion-p150 (este paquete) | TransFusion-L empaquetado | LiDAR en `base_link` | CAR, TRUCK, BUS, TRAILER, BICYCLE, PEDESTRIAN | apache-2.0 | Tenstorrent p150, servidor HTTP propio |
| AutowareFoundation/lidar_transfusion | TransFusion-L original | LiDAR en `base_link` | Las mismas | apache-2.0 (según el paquete derivado) | Nodo de ROS 2 en Autoware, hardware no especificado |
| Otros detectores LiDAR 3D (PointPillars, CenterPoint) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas de la misma categoría (por ejemplo, CenterPoint o PointPillars estándar) no está disponible en la información proporcionada; no se dispone de parámetros, contexto ni cifras de rendimiento de esos modelos para contrastar.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso, y `GET /v1/models` es un stub, no una API de chat compatible con OpenAI.
- Solo detecta las seis clases indicadas; cualquier otro objeto (señalización, animales, escombros) queda fuera del conjunto de etiquetas.
- No devuelve velocidad en las detecciones, lo que limita su uso directo en predicción de trayectorias.
- Requiere hardware Tenstorrent p150; no hay ruta de despliegue documentada en GPU, CPU ni otros aceleradores.
- El primer arranque compila kernels y tarda varios minutos, lo que complica despliegues efímeros o escalado rápido.
- Los pesos se descargan aparte de la imagen Docker (commit fijado), por lo que el arranque depende de la disponibilidad de Hugging Face.
- Los umbrales por defecto (score 0,1, NMS circular 0,5, NMS IoU 0,1) pueden producir falsos positivos en escenas densas; requieren calibración por escenario.
- El modo `clean` de muestreo no replica el barajado del nodo de Autoware; para comparaciones fieles hay que usar `autoware_compat`.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de detecciones espurias o cajas mal ajustadas en nubes con oclusión, lluvia o sensores descalibrados.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un dataset de entrenamiento de Autoware, es previsible un sesgo hacia escenas y sensores de ese dominio.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos originales antes de producción.
- No hay métricas de precisión o recall publicadas en esta ficha, por lo que no se puede avalar su rendimiento en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/transfusion-p150
- Modelo base: https://huggingface.co/AutowareFoundation/lidar_transfusion
- Paper de TransFusion: https://arxiv.org/abs/2203.11496
- Nodo de Autoware: https://github.com/autowarefoundation/autoware_universe/tree/9ceaccf026c31ffc5319bc9eeb4bd7bede0af3fd/perception/autoware_lidar_transfusion
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent (requisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Nube de ejemplo: https://huggingface.co/changh95/transfusion-p150/resolve/main/code/tt_transfusion/samples/test_pcd.npz
