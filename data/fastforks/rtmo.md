# fastforks/rtmo

## Resumen

RTMO (Lu et al. 2024) es un modelo de estimacion de pose 2D multi-persona en una sola etapa y en tiempo real, desarrollado originalmente en OpenMMLab (mmpose) y empaquetado aqui por fastforks. A diferencia de los enfoques top-down clasicos, no necesita ejecutar un detector de personas ni recortar cada individuo: la red procesa la imagen completa y predice directamente, por cada celda de la rejilla, una puntuacion de persona, una caja y un vector de pose, que despues se decodifica a los 17 keypoints de COCO.

La arquitectura combina un backbone CSPDarknet estilo YOLOX, un cuello hibrido con una capa transformer sobre el mapa mas grueso y una cabeza que usa un clasificador de coordenadas dinamico con bins 1D dentro de la caja de cada persona. Existe en cuatro variantes: `rtmo-t` (416x416), `rtmo-s`, `rtmo-m` y `rtmo-l` (640x640 las tres), todas con licencia Apache-2.0 y uso comercial permitido.

Este repositorio de Hugging Face es solo una model card: no aloja pesos. fastforks descarga los pesos originales de OpenMMLab y los verifica contra hashes SHA-256. Su relevancia practica reside en el rendimiento: con el backend `kernels`, `rtmo-t` procesa una imagen 1080x1920 en 1,29 ms y `rtmo-l` en 3,63 ms, con menos de 180 MiB de memoria pico reservada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN one-stage (CSPDarknet estilo YOLOX + cuello hibrido con 1 capa transformer + cabeza con clasificador de coordenadas dinamico) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada H x W >= 32, multiplos de 32; letterbox a 640x640 o 416x416 para `rtmo-t`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo y pesos; uso comercial permitido) |
| Formato de pesos | checkpoint PyTorch `.pth` (no safetensors ni GGUF); exportacion a ONNX y TensorRT documentada |

**Variantes y pesos (enlaces del autor original, no alojados en este repo):**

| Variante | Resolucion | Pesos | SHA-256 (12 hex) | Licencia pesos |
|---|---|---|---|---|
| `rtmo-l@1` | 640x640 | `rtmo-l_16xb16-600e_body7-640x640-b37118ce_20231211.pth` | `b37118cee39b` | Apache-2.0 |
| `rtmo-m@1` | 640x640 | `rtmo-m_16xb16-600e_body7-640x640-39e78cc4_20231211.pth` | `39e78cc4afed` | Apache-2.0 |
| `rtmo-s@1` | 640x640 | `rtmo-s_8xb32-600e_body7-640x640-dac2bf74_20231211.pth` | `dac2bf749bbf` | Apache-2.0 |
| `rtmo-t@1` | 416x416 | `rtmo-t_8xb32-600e_body7-416x416-f48f75cb_20231219.pth` | `f48f75cbd59d` | Apache-2.0 |

## Arquitectura y entrenamiento

RTMO es un detector de pose de una sola etapa. El backbone CSPDarknet arranca desde un checkpoint de deteccion COCO de YOLOX; un cuello hibrido aplica una capa transformer sobre el mapa de caracteristicas mas grueso para capturar dependencias globales; y la cabeza predice, por celda de rejilla, una puntuacion de persona, una caja y un vector de pose. Un clasificador de coordenadas dinamico convierte cada vector en 17 keypoints COCO mediante bins 1D que abarcan la caja de la persona. El backbone se ejecuta una sola vez por imagen; la decodificacion y el NMS dependen de las detecciones.

El entrenamiento usa el conjunto `body7`, compuesto por COCO 2017 (anotaciones de instancia), AI Challenger Human Keypoints (2017), CrowdPose, MPII Human Pose, sub-JHMDB, Halpe-FullBody y PoseTrack 2018. El numero exacto de tokens o iteraciones no esta detallado, pero los nombres de fichero indican 600 epocas (600e): `16xb16` para `rtmo-l` y `rtmo-m`, `8xb32` para `rtmo-s` y `rtmo-t`. No se documenta RLHF ni DPO (no aplica a un modelo de vision).

El paquete incluye una implementacion "vendored" de mmpose sin dependencia de mmpose ni mmcv, con dos backends: `portable` (PyTorch puro, `module()` mapea la imagen letterboxed a las salidas de la cabeza) y `kernels` (kernel optimizados). Se documentan exportacion a ONNX y TensorRT y soporte de `torch.compile`.

## Capacidades

- Estimacion de pose 2D multi-persona en una sola pasada sobre la imagen completa.
- Salidas: `keypoints`, `keypoint_scores`, `boxes` y `scores` (17 keypoints COCO por persona con puntuacion de confianza).
- No requiere detector de personas separado ni recorte por individuo.
- Entrada RGB de cualquier resolucion H x W >= 32, con padding a multiplo de 32 (esto es, puede procesar imagenes muy grandes, probadas hasta 3000x4000).
- Optimizaciones de inferencia: backend `kernels`, `torch.compile`, exportacion ONNX y TensorRT.
- No dispone de capacidad de generacion de lenguaje, tool calling, agentes, vision generalista ni audio: es un modelo especifico de keypoint detection.
- Soporte multilingue: no aplica.

## Casos de uso

- Analisis deportivo en tiempo real: con `rtmo-t` a 1,29 ms por fotograma en 1080x1920, se puede ejecutar sobre video a 30-60 FPS para seguimiento de atletas y extraccion de articulaciones sin detector previo.
- Videovigilancia y seguridad en interiores: la ventana de resolucion llega a 3000x4000 y el modelo localiza personas en toda la escena, util para detectar caidas o aglomeraciones en pasillos y salas con una unica pasada.
- Interaccion persona-maquina y control por gestos: la latencia sub-2 ms de `rtmo-t` y su salida de keypoints permite alimentar sistemas de control por postura o gestos en aplicaciones de escritorio y nubes de juegos.
- Reconstruccion 3D y avataring: combinado con modelos de "body mesh" (la card menciona `sam-3d-body-dinov3-h` y `gem-x-body`) acepta `intrinsics=K` para situar a las personas en coordenadas de camara, habilitando animacion y analisis biomecanico.
- Analisis ergonomico y de postura laboral: los 17 keypoints con confianza permiten medir angulos articulares en grabaciones o directo, aplicable a prevencion de riesgos en puesto de trabajo.
- Procesamiento de imagenes de alta resolucion en produccion: el modelo soporta 3000x4000 con ~0,5 GiB de memoria pico en fp16, apto para pipelines de archivado, analitica de multitudes o conteo peatonal.
- Integracion en aplicaciones con `portable` + `torch.compile`: un tiempo de compilacion de ~18-21 s y primera llamada de 0,16-0,41 s hacen viable el despliegue en servidores sin dependencias exoticas.
- Inferencia en GPU de gama consumidor: con picos de memoria de 84-208 MiB (backend `kernels`), cabe holgadamente en tarjetas como RTX 4060 o RTX 5060 Ti 16 GB, incluso con imagenes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; al tratarse de un modelo de pose, no aplican. La unica metrica oficial disponible es de velocidad y memoria, sobre imagen sintetica 1080x1920 (tiempo en ms; memoria pico en MiB, asignada/reservada):

| Variante | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable | Memoria pico kernels |
|---|---|---|---|---|---|---|---|
| `rtmo-l` | 17,1 | 21,4 | 9,84 | 3,63 | 4,7x | 208 / 246 | 179 / 238 |
| `rtmo-m` | 14,3 | 17,0 | 7,48 | 2,45 | 5,9x | 166 / 192 | 133 / 184 |
| `rtmo-s` | 11,4 | 15,5 | 6,38 | 1,66 | 6,9x | 142 / 160 | 103 / 150 |
| `rtmo-t` | 11,3 | 13,3 | 6,65 | 1,29 | 8,7x | 121 / 156 | 84 / 124 |

Tiempos con `torch.compile` y TensorRT (fp16; la red de TensorRT solo se ejecuta sobre recortes de persona):

| Variante | Portable (ms) | Compile (ms) | Kernels (ms) | TensorRT (ms) | Compile (cold, s) | ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `rtmo-l` | 9,84 | 7,07 | 3,63 | 2,90 | 18,9 | 39,6 |
| `rtmo-m` | 7,48 | 4,99 | 2,45 | 2,03 | 18,0 | 39,4 |
| `rtmo-s` | 6,38 | 6,74 | 1,66 | 1,21 | 21,1 | 36,7 |
| `rtmo-t` | 6,65 | 6,68 | 1,29 | 0,886 | 20,7 | 36,8 |

Tiempos de carga y primera llamada: carga entre 0,17 s y 0,70 s segun backend y variante; primera llamada entre 0,06 s (original fp32, `rtmo-l`) y 0,41 s (`portable`, `rtmo-t`).

No se proporcionan metricas de precision (AP) sobre COCO u otros conjuntos en esta informacion.

## Requisitos de hardware

- VRAM estimada: muy baja. En fp16 con el backend `kernels`, el pico reservado es de 84-179 MiB para 1080x1920; en imagenes 3000x4000, ~0,4-0,5 GiB asignados y hasta 0,6 GiB reservados.
- GPUs recomendadas: cualquier GPU CUDA moderna. Las mediciones se hicieron en RTX 5060 Ti 16 GB; H100 o A100 sobredimensionadas para este modelo.
- Cabe en GPU de gama consumidor: si, incluso en tarjetas con 4-8 GiB (RTX 3050, RTX 4060), y probablemente en GPUs integradas con CUDA si se admite fp16.
- Opciones de despliegue: backend `portable` (PyTorch, sin mmpose/mmcv), backend `kernels` (kernel optimizados), `torch.compile`, exportacion ONNX y TensorRT. No hay soporte documentado para llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: 1,29-3,63 ms por imagen 1080x1920 con `kernels` (709-775 FPS teoricos para `rtmo-t`/`rtmo-l`), y 0,886-2,90 ms con TensorRT. En imagenes 3000x4000 no se reporta tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Requiere detector | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RTMO (fastforks) | One-stage multi-person 2D | no disponible | hasta 3000x4000 | No | Apache-2.0 | `.pth` via OpenMMLab |
| RTMPose (OpenMMLab) | Top-down (requiere detector) | no disponible | crops por persona | Si | Apache-2.0 | mmpose |
| YOLOX-pose (Ultralytics) | One-stage 2D | no disponible | 640x640 por defecto | No | AGPL-3.0 / Enterprise | Ultralytics |
| MediaPipe Pose | One/two-stage ligero | no disponible | imagenes estandar | No (optimizado para 1 persona) | Apache-2.0 | Google |

La comparativa es cualitativa: la informacion disponible no incluye parametros ni metricas de precision de los modelos alternativos. RTMO destaca frente a enfoques top-down por eliminar el detector y frente a modelos de una persona por manejar multi-persona en imagen completa.

## Limitaciones y advertencias

- Este repositorio no contiene pesos; es solo model card y codigo de descarga. Requiere descargar los `.pth` desde OpenMMLab y verificar los SHA-256.
- Precision no documentada: no hay AP ni metricas sobre COCO en la informacion disponible, por lo que no se puede validar la calidad frente a otros modelos sin probarlo.
- Orientado a 17 keypoints COCO (cuerpo completo, no manos ni cara detallada, salvo que Halpe aporte esos puntos; la documentacion no lo aclara).
- La entrada se letterboxea a 640x640 (416x416 en `rtmo-t`), lo que puede degradar personas muy pequenas en escenas muy pobladas.
- Modelo puramente de vision: sin capacidad de lenguaje, tool calling ni agentes; no sirve para tareas de razonamiento textual.
- Posibles sesgos heredados de COCO, CrowdPose, MPII y PoseTrack en cuanto a demografia, vestimenta y condiciones de iluminacion.
- Riesgo de falsos positivos en escenas con objetos antropomorficos o multitudes densas; el NMS externo debe calibrarse.
- Licencia Apache-2.0 con uso comercial permitido, pero la model card advierte de "research-use package; check them before any other use" en cadenas de licencia del codigo original; conviene revisar `LICENSE` antes de produccion.
- TensorRT en los benchmarks solo ejecuta la red sobre recortes de persona, no sobre la imagen completa; no extrapolar tiempos de TensorRT al pipeline completo.
- Requiere GPU CUDA: no hay backend CPU documentado.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rtmo
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Codigo original mmpose (commit): https://github.com/open-mmlab/mmpose/tree/5408bc76f5b8
- Evidencia de licencia mmpose: https://github.com/open-mmlab/mmpose/blob/5408bc76f5b848cf925a0d1857899011d8c5b497/README.md#license
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/rtmo/card.toml
- Pesos `rtmo-l`: https://download.openmmlab.com/mmpose/v1/projects/rtmo/rtmo-l_16xb16-600e_body7-640x640-b37118ce_20231211.pth
- Pesos `rtmo-m`: https://download.openmmlab.com/mmpose/v1/projects/rtmo/rtmo-m_16xb16-600e_body7-640x640-39e78cc4_20231211.pth
- Pesos `rtmo-s`: https://download.openmmlab.com/mmpose/v1/projects/rtmo/rtmo-s_8xb32-600e_body7-640x640-dac2bf74_20231211.pth
- Pesos `rtmo-t`: https://download.openmmlab.com/mmpose/v1/projects/rtmo/rtmo-t_8xb32-600e_body7-416x416-f48f75cb_20231219.pth
