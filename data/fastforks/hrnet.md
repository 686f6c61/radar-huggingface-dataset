# fastforks/hrnet

## Resumen

HRNet (High-Resolution Network) es una arquitectura de red neuronal convolucional disenada especificamente para la estimacion de pose humana 2D, publicada originalmente por Sun et al. en 2019 (CVPR). Este repositorio, `fastforks/hrnet`, es una ficha de modelo (model card) mantenida por el proyecto fastforks que envuelve los pesos oficiales de mmpose para ofrecer una implementacion sin dependencias de mmpose ni mmcv, con backend portable y kernels optimizados. El modelo resuelve la deteccion de 17 keypoints COCO por persona en un pipeline top-down: recibe una imagen RGB y una caja delimitadora por persona, y devuelve keypoints con puntuaciones de confianza.

La innovacion central de HRNet frente a las redes encoder-decoder clasicas es que mantiene una rama de alta resolucion (1/4 de escala) a lo largo de toda la red, intercambiando caracteristicas repetidamente con tres ramas paralelas de menor resolucion. Esto preserva informacion espacial fina, critica para la localizacion precisa de articulaciones. El repositorio ofrece cuatro variantes: `hrnet-w32` y `hrnet-w48`, cada una en resoluciones de entrada 256x192 y 384x288, todas con licencia Apache-2.0 y uso comercial permitido.

Este repositorio no aloja pesos: es unicamente la ficha de modelo. fastforks descarga los pesos de los autores desde los enlaces oficiales de OpenMMLab y verifica su integridad mediante SHA-256. La libreria `fastforks` proporciona el codigo de inferencia, y el paquete `fastforks/kernels` ofrece kernels acelerados para el backend `kernels`. Es relevante para desarrolladores que necesitan estimacion de pose sin arrastrar el ecosistema completo de mmpose/mmcv, con benchmarks de latencia y memoria publicados sobre una RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con ramas paralelas multi-resolucion (HRNet), top-down 2D pose estimation |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16, fp32 (backend portable); TensorRT fp16 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `.pth` (PyTorch, enlaces oficiales de OpenMMLab); no se alojan en el repo |
| Variantes | hrnet-w32@1, hrnet-w32-384@1, hrnet-w48@1, hrnet-w48-384@1 |
| Resolucion de entrada | 256x192 y 384x288 (redimensionada al tamano de red); cualquier H x W >= 32, padding a multiplo de 32 |
| Keypoints | 17 keypoints COCO |
| Backends | `portable`, `kernels` |
| Salidas | `keypoints`, `keypoint_scores`, `boxes`, `scores` |
| Pipeline | keypoint-detection |

## Arquitectura y entrenamiento

HRNet mantiene una rama de alta resolucion (1/4 de escala) durante toda la red, con tres ramas paralelas adicionales de resoluciones mas gruesas. Las ramas intercambian caracteristicas de forma repetida, lo que permite que las representaciones de alta resolucion se enriquezcan con contexto semantico de las ramas mas profundas. Una convolucion 1x1 sobre la rama mas fina produce un mapa de calor por keypoint, que se decodifica tomando el maximo y desplazandolo un cuarto de pixel del mapa de calor hacia el vecino mayor. El backbone se inicializa con pesos de clasificacion de ImageNet-1k (ILSVRC 2012), y el modelo completo se entrena sobre COCO 2017 (anotaciones de instancias y keypoints).

El preentrenamiento de los checkpoints sigue el esquema de mmpose: 210 epocas, con batches de 8x64 (w32) o 8x32 (w48) en el caso de 256x192, y configuraciones equivalentes para 384x288. El repositorio envuelve estos pesos sin dependencia de mmpose/mmcv; la funcion portable `module()` mapea recortes de persona a mapas de calor. El paquete `fastforks/kernels` proporciona kernels optimizados que aceleran la inferencia entre 2x y 2.1x respecto al backend portable, y hasta 18x respecto al codigo original en fp32. No se documenta en la informacion disponible el uso de RLHF/DPO (no aplica a un modelo de vision) ni detalles adicionales sobre composicion del dataset mas alla de COCO 2017 e ImageNet-1k.

## Capacidades

- Estimacion de pose humana 2D top-down: detecta 17 keypoints COCO por persona a partir de una imagen RGB y una caja delimitadora.
- Devuelve keypoints con puntuaciones de confianza por persona, ademas de las cajas y scores de entrada.
- Procesamiento multi-persona: una caja por persona, con recorte a la resolucion de red.
- Entrada de tamano arbitrario: cualquier H x W >= 32, con padding a multiplo de 32; probado hasta 3000x4000 en fp16.
- Backend portable (PyTorch) y backend kernels optimizado con aceleracion significativa.
- Compatible con torch.compile y TensorRT (fp16) para despliegue de baja latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Analisis deportivo automatizado: el modelo puede extraer la pose de atletas en secuencias de video (una caja por persona por frame) para calcular angulos articulares, trayectorias de movimiento y deteccion de posturas incorrectas, aprovechando su rama de alta resolucion para keypoints precisos en 256x192 o 384x288.
- Control de calidad en ergonomia industrial: integrado en camaras de planta, estima la postura de operarios para detectar posturas de riesgo (flexion de tronco, elevacion de brazos) en tiempo real; el backend kernels ofrece latencias de 9.75 ms para w32 en 1080x1920, adecuado para flujos a mas de 30 FPS.
- Motion capture de bajo coste: sustituye sistemas de captura con marcadores por una camara RGB; el pipeline top-down con cajas de `fastforks.detection` permite reconstruir el esqueleto de multiples personas en escenas grabadas.
- Rehabilitacion y fisioterapia: seguimiento de ejercicios en casa comparando keypoints contra plantillas de movimiento correcto, con puntuaciones de confianza para filtrar detecciones poco fiables.
- Animacion y VFX: extraccion de esqueletos 2D para rigging automatico o retargeting en pipelines de produccion; la licencia Apache-2.0 permite uso comercial sin restricciones de atribucion mas alla de la licencia.
- Analisis de video de seguridad: deteccion de caidas o posturas anomalas en entornos controlados, usando la variante w48-384 para mayor precision cuando la latencia no es critica (34.2 ms con kernels).
- Investigacion en vision por computador: linea base reproducible para experimentos de estimacion de pose, con hashes SHA-256 verificables y sin dependencia de mmcv.

## Benchmarks y rendimiento

Rendimiento de inferencia sobre imagen sintetica 1080x1920, medido en RTX 5060 Ti 16 GB (sm_120), fp16:

| Modelo | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| hrnet-w32 | 176 | 20.3 | 9.75 | 18.0x | 195 / 238 | 155 / 194 |
| hrnet-w32-384 | 216 | 39.2 | 19.7 | 9.7x | 341 / 414 | 250 / 294 |
| hrnet-w48 | 200 | 32.0 | 15.6 | 12.8x | 262 / 302 | 222 / 262 |
| hrnet-w48-384 | 276 | 70.7 | 34.2 | 7.1x | 408 / 458 | 317 / 360 |

Rendimiento con torch.compile y TensorRT:

| Modelo | Portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compilacion en frio (s) | Build ONNX + engine (s) |
|---|---|---|---|---|---|---|
| hrnet-w32 | 20.3 | 9.94 | 5.18 | 9.75 | 21.1 | 25.5 |
| hrnet-w32-384 | 39.2 | 19.6 | 10.7 | 19.7 | 21.5 | 26.3 |
| hrnet-w48 | 32.0 | 21.2 | 9.46 | 15.6 | 21.3 | 26.9 |
| hrnet-w48-384 | 70.7 | 46.0 | 22.3 | 34.2 | 22.6 | 28.3 |

Tiempos de carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| hrnet-w32 | 0.45 | 0.25 | 2.53 | 0.38 | 0.56 | 0.28 |
| hrnet-w32-384 | 0.42 | 0.25 | 2.04 | 0.23 | 0.57 | 0.25 |
| hrnet-w48 | 0.72 | 0.72 | 1.76 | 0.23 | 0.35 | 0.20 |
| hrnet-w48-384 | 0.53 | 0.39 | 2.16 | 0.24 | 0.35 | 0.21 |

No se han publicado resultados de benchmarks de precision (AP COCO, PCK, etc.) en la informacion disponible. Los datos anteriores son exclusivamente de latencia, memoria y tiempos de preparacion.

## Requisitos de hardware

- VRAM estimada: entre 155 y 408 MiB de memoria pico asignada en inferencia segun variante y backend (kernels o portable); con reserva, entre 194 y 458 MiB. Probado hasta imagenes de 3000x4000 con 0.5-0.9 GiB pico asignado.
- GPU recomendadas: cualquier GPU con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120). Para maxima latencia, TensorRT fp16 sobre GPU dedicada.
- Cabe holgadamente en GPU de consumo: si, en cualquier GPU consumer moderna con al menos 1-2 GB de VRAM libre (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: libreria `fastforks` con backends `portable` (PyTorch) y `kernels`; torch.compile; exportacion a ONNX y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia: 9.75 ms (w32, kernels) a 34.2 ms (w48-384, kernels) para 1080x1920; con TensorRT fp16, 5.18 ms a 22.3 ms. Throughput no documentado explicitamente, pero la latencia sub-10 ms en w32 permite mas de 100 FPS en el caso mas rapido.
- Preparacion: compilacion en frio de 21-23 s con torch.compile; build de ONNX + engine TensorRT de 25-28 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HRNet w32 (este) | no disponible | 256x192 / 384x288 | 17 keypoints COCO | Apache-2.0 | Hugging Face (ficha) + pesos OpenMMLab |
| HRNet w48 (este) | no disponible | 256x192 / 384x288 | 17 keypoints COCO | Apache-2.0 | Hugging Face (ficha) + pesos OpenMMLab |
| OpenPose | no disponible | imagen completa | 18 keypoints (BODY_25) | no disponible en la informacion | repo oficial CMU |
| MediaPipe Pose | no disponible | imagen completa | 33 landmarks | Apache-2.0 | Google |
| YOLO-Pose (familia) | no disponible | imagen completa | 17 keypoints COCO | AGPL-3.0 (Ultralytics) | Ultralytics |

No se dispone de datos de precision (AP) en la informacion proporcionada para establecer una comparacion cuantitativa fiable. La comparativa anterior es cualitativa y se limita a aspectos de licencia, formato de salida y disponibilidad. Para precision, se recomienda consultar los resultados publicados de mmpose sobre COCO val2017.

## Limitaciones y advertencias

- Es un modelo top-down: requiere cajas de persona como entrada (por ejemplo, de `fastforks.detection`); la calidad de la caja afecta directamente a la precision de los keypoints.
- Solo detecta las 17 articulaciones del conjunto COCO; no cubre keypoints de manos, cara ni cuerpo completo (p. ej. BODY_25 de OpenPose).
- No es un modelo de texto: no soporta generacion, razonamiento, tool calling ni capacidades multilingues; las filas correspondientes de la tabla se marcan como no aplica.
- El repositorio no aloja pesos: la disponibilidad depende de los enlaces de OpenMMLab; si estos cambian o desaparecen, la verificacion SHA-256 falla y el modelo no se puede cargar.
- La model card advierte que el paquete original es de "uso en investigacion"; aunque la licencia es Apache-2.0 y el uso comercial esta permitido, se recomienda revisar los ficheros de licencia antes de desplegar en produccion.
- Riesgo de fallo en oclusiones severas, personas muy pequenas en la imagen o posturas extremas no representadas en COCO; las puntuaciones de confianza deben usarse para filtrar detecciones.
- Sesgos potenciales derivados de la distribucion de COCO 2017 (principalmente escenas cotidianas); no se documentan evaluaciones de equidad ni de sesgo demografico.
- El backend `kernels` tiene un tiempo de carga mayor (1.76-2.53 s) que el portable (0.25-0.72 s); en despliegues con arranque frecuente puede ser relevante.
- Los benchmarks publicados corresponden a una unica GPU (RTX 5060 Ti, sm_120) y a una imagen sintetica; el rendimiento en otro hardware puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/hrnet
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Codigo original mmpose (commit 5408bc76f5b8): https://github.com/open-mmlab/mmpose
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/hrnet/card.toml
- Pesos hrnet-w32 256x192: https://download.openmmlab.com/mmpose/v1/body_2d_keypoint/topdown_heatmap/coco/td-hm_hrnet-w32_8xb64-210e_coco-256x192-81c58e40_20220909.pth
- Pesos hrnet-w32 384x288: https://download.openmmlab.com/mmpose/v1/body_2d_keypoint/topdown_heatmap/coco/td-hm_hrnet-w32_8xb64-210e_coco-384x288-ca5956af_20220909.pth
- Pesos hrnet-w48 256x192: https://download.openmmlab.com/mmpose/v1/body_2d_keypoint/topdown_heatmap/coco/td-hm_hrnet-w48_8xb32-210e_coco-256x192-0e67c616_20220913.pth
- Pesos hrnet-w48 384x288: https://download.openmmlab.com/mmpose/v1/body_2d_keypoint/topdown_heatmap/coco/td-hm_hrnet-w48_8xb32-210e_coco-384x288-c161b7de_20220915.pth
- Evidencia de licencia mmpose: https://github.com/open-mmlab/mmpose/blob/5408bc76f5b848cf925a0d1857899011d8c5b497/README.md#license
