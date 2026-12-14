# changh95/bevfusion-p150

## Resumen

`bevfusion-p150` es un paquete de despliegue del modelo BEVFusion-L (variante solo LiDAR) empaquetado para ejecutarse en hardware Tenstorrent p150. Deriva de `AutowareFoundation/bevfusion` (tag v2.0), la red de deteccion 3D de objetos LiDAR que TIER IV entreno para el nodo `autoware_bevfusion` de Autoware, con pesos sin modificar. El modelo original corresponde a BEVFusion de Liu et al. (arXiv:2205.13542), una arquitectura de fusion bird's-eye-view (BEV) para conduccion autonoma.

En esta variante solo se usa LiDAR: no hay entrada de camara. El paquete no expone una API de chat compatible con OpenAI, sino un servidor HTTP propio con un endpoint `/predict` que recibe una nube de puntos LiDAR en `base_link` y devuelve cajas 3D con etiquetas de clase (CAR, TRUCK, BUS, TRAILER, BICYCLE, PEDESTRIAN), puntuacion, centro, tamano y yaw. Es relevante para quienes quieran ejecutar deteccion 3D de objetos en aceleradores Tenstorrent sin portar manualmente el modelo.

El modelo tiene 8,3 millones de parametros, usa voxelizacion dura sobre una rejilla de 1440 x 1440 x 41 con vóxeles de 0,17 x 0,17 x 0,2 m, y produce un mapa BEV de 180 x 180. El repositorio ocupa 3,7 GB e incluye el codigo del servidor, los kernels compilados para p150 y una nube de puntos de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEVFusion-L: voxelizacion dura, encoder disperso 3D de 21 capas, backbone SECOND, cuello SECONDFPN y cabeza TransFusion (heatmap, 500 queries, un decoder transformer) |
| Parametros totales | 8,3 millones (segun `bevfusion_lidar.onnx` del repo de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de deteccion 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; salida con etiquetas de clase en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible; el paquete descarga los pesos de `AutowareFoundation/bevfusion` en el commit `e1bf164b909d3c6c2642012f9b5ee4d827753220` y compila kernels para p150 |
| Hardware objetivo | Tenstorrent p150 (mesh P150) |
| Entrada | nube de puntos LiDAR en `base_link` (x, y, z; una pasada o dos pasadas densificadas con columna `time_lag`; la intensidad se ignora) |
| Salida | cajas 3D equivalentes a `DetectedObjects` de Autoware: label, score, center, size (length, width, height), yaw |
| Clases detectadas | CAR, TRUCK, BUS, TRAILER, BICYCLE, PEDESTRIAN |
| Empaquetado | tt-model-manager 0.1.0, manifest schema 5.1 |

## Arquitectura y entrenamiento

BEVFusion-L es la variante solo LiDAR de BEVFusion. El pipeline comienza con voxelizacion dura de la nube de puntos sobre una rejilla de 1440 x 1440 x 41 con vóxeles de 0,17 x 0,17 x 0,2 m, seguida de un encoder de vóxeles por media y un encoder disperso 3D de 21 capas que reduce la representacion a un mapa bird's-eye-view de 180 x 180. Sobre ese mapa BEV se aplica un backbone SECOND con cuello SECONDFPN y una cabeza TransFusion compuesta por un heatmap, 500 queries de objeto y una capa de decoder transformer.

El preprocesado y postprocesado replican los del nodo `autoware_bevfusion`: voxelizacion, densificacion de dos pasadas, umbral de puntuacion, puerta de normalizacion de yaw, NMS circular y por IoU, y remapeo de clases por area. El entrenamiento original lo realizo TIER IV para Autoware; la model card remite al repositorio de pesos original para los detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO no aplican a un detector 3D). No se dispone de informacion sobre datos de entrenamiento en la documentacion proporcionada.

## Capacidades

- Deteccion 3D de objetos LiDAR en coordenadas `base_link`, con cajas orientadas (centro, tamano y yaw).
- Clasificacion en seis clases: CAR, TRUCK, BUS, TRAILER, BICYCLE y PEDESTRIAN.
- Soporte de nube de una pasada o de dos pasadas densificadas (columna `time_lag`), y densificacion en cliente (`sweeps`) o en servidor (`stream`) como en Autoware.
- Parametros de postprocesado configurables: `score_threshold` (0,1 por defecto), `circle_nms_dist_threshold` (0,5 m), `iou_nms_threshold` (0,1), `iou_nms_search_distance_2d` (10 m), `remap_classes` y `max_detections`.
- Formatos de entrada aceptados: `npz`, `npy`, `pcd`, `bin` (con `fields`, por defecto `x, y, z, intensity`) y `list`.
- Formatos de salida: `json` (por defecto) o `npz` con los arrays de cajas en base64 sin perdida.
- Endpoints HTTP: `POST /predict`, `GET /health`, `GET /info`; `GET /v1/models` es un stub, no una API de chat.
- No acepta imagenes de camara ni entradas de planificador (devuelve 400).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Procesamiento offline de grabaciones de conduccion: el modelo procesa nubes de puntos de una o dos pasadas y devuelve detecciones 3D equivalentes a las del nodo `autoware_bevfusion`, adecuado para reevaluar datasets grabados sin ejecutar el stack completo de Autoware.
- Prototipado de percepcion LiDAR en Tenstorrent p150: permite validar el pipeline de deteccion 3D sobre hardware Tenstorrent con `tt serve changh95/bevfusion-p150`, sin portar manualmente el modelo.
- Integracion en pipelines de percepcion de vehiculos autonomos: el servidor HTTP en el puerto 20000 acepta nubes en `base_link` y devuelve cajas con la misma semantica que `DetectedObjects`, lo que facilita sustituir el nodo original en pruebas de integracion.
- Evaluacion comparativa de detectores LiDAR: al usar los pesos sin modificar de `AutowareFoundation/bevfusion`, sirve como referencia para comparar latencias y resultados frente a otras implementaciones.
- Investigacion en fusion BEV: la variante solo LiDAR es una linea base para estudios que anadan despues rama de camara u otras modalidades.
- Demostraciones y pruebas de concepto: el repositorio incluye `test_pcd.npz` (el `test.pcd` de Autoware, una pasada) y un cliente en `code/tt_bevfusion/server/client.py` que construye peticiones desde `.npy`, `.npz`, `.pcd` o `.bin`, util para validar rapidamente el despliegue.
- Procesado por lotes de nubes de puntos: el endpoint `/predict` admite `output_format: npz` con arrays sin perdida, adecuado para generar detecciones almacenables en pipelines de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye tiempos de inferencia para la nube de ejemplo: preprocesado 12,562 ms, dispositivo 18,116 ms, postprocesado 0,911 ms, espera 0,025 ms, total 57,68 ms, etapa 1,145 ms, decodificacion 24,546 ms y llamada al modelo 32,816 ms. La nube de ejemplo produce 5 detecciones (21.359 voxeles, sin desbordamiento de voxeles ni del bucket disperso).

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (mesh P150). No se documenta ejecucion en GPU convencional.
- VRAM estimada: no disponible; el modelo se ejecuta en el acelerador Tenstorrent, no en GPU.
- GPU recomendadas: no aplica; no hay soporte documentado para A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: no disponible; el paquete esta orientado exclusivamente a p150.
- Opciones de despliegue: `tt serve changh95/bevfusion-p150` (via Tenstorrent CLI, `uv tool install tenstorrent`) o `tt-model serve changh95/bevfusion-p150`. Requiere Docker. El primer arranque compila kernels para el dispositivo, lo que tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Latencia: segun los tiempos de la model card para la nube de ejemplo, aproximadamente 57,68 ms en total (18,116 ms en dispositivo). El throughput no esta documentado.
- Tamano del repositorio: 3,7 GB; los pesos se descargan aparte desde `AutowareFoundation/bevfusion` en el commit `e1bf164b909d3c6c2642012f9b5ee4d827753220`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bevfusion-p150 (este) | 8,3 M | LiDAR solo | Tenstorrent p150 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| AutowareFoundation/bevfusion | no disponible en la informacion | LiDAR (y variante con camara en el repo de pesos) | no especificado | no disponible en la informacion | Hugging Face |
| BEVFusion original (Liu et al., arXiv:2205.13542) | no disponible en la informacion | LiDAR + camara | GPU | no disponible en la informacion | paper |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo LiDAR: no acepta imagenes de camara; las peticiones con camara o entradas de planificador se rechazan con codigo 400.
- La columna `intensity` de la nube de puntos se acepta pero se ignora.
- No es un modelo de lenguaje: no tiene API de chat compatible con OpenAI, no soporta tool calling ni agentes, y `GET /v1/models` es un stub.
- Requiere hardware Tenstorrent p150; no hay soporte documentado para GPU, lo que limita su portabilidad.
- El primer arranque compila kernels y tarda varios minutos; hay que esperar a `Application startup complete`.
- Los pesos no estan incluidos en la imagen Docker: se descargan de `AutowareFoundation/bevfusion` en un commit concreto, por lo que la reproducibilidad depende de ese commit.
- Uso previsto declarado: investigacion, prototipado y procesamiento offline de grabaciones; no se documenta validacion para uso en produccion en vehiculo.
- No hay informacion sobre sesgos, tasas de alucinacion (no aplica) ni limitaciones de idioma (las etiquetas de clase estan en ingles).
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se documentan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia publica de uso ni de soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/bevfusion-p150
- Modelo base: https://huggingface.co/AutowareFoundation/bevfusion
- Paper BEVFusion: https://arxiv.org/abs/2205.13542
- Nodo Autoware BEVFusion: https://github.com/autowarefoundation/autoware_universe/tree/9ceaccf026c31ffc5319bc9eeb4bd7bede0af3fd/perception/autoware_bevfusion
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisites): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Nube de puntos de ejemplo: https://huggingface.co/changh95/bevfusion-p150/resolve/main/code/tt_bevfusion/samples/test_pcd.npz
