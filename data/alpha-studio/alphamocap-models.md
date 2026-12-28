# alpha-studio/alphamocap-models

## Resumen

AlphaMocap model pack es un repositorio de modelos ONNX que constituye el conjunto de pesos que utiliza el solver AlphaMocap para convertir un video de una persona en movimiento corporal (motion capture). Lo publica alpha-studio, pero no es un modelo propio: agrupa y, en parte, reexporta modelos de terceros (YOLOX de OpenMMLab, GEM-X de NVIDIA, SAM 3D Body de Meta, MediaPipe Face Landmarker de Google, DINOv2 y RTMO) para que funcionen con ONNX Runtime sin PyTorch.

El pack ocupa 18,9 GB e incluye detectores de personas, modelos de estimacion de pose 2D y 3D, un regresor de movimiento, decodificadores de mano y rostro, y utilidades para distinguir personas dentro de un grupo. No es un modelo de lenguaje: no genera texto ni dispone de ventana de contexto en el sentido habitual de los LLM, por lo que varias filas de especificaciones no aplican o no estan disponibles.

Su relevancia es practica: permite ejecutar un pipeline completo de captura de movimiento por video sobre GPU NVIDIA usando unicamente ONNX Runtime, algo util para desarrolladores de animacion y vision por computador que quieran integrar o inspeccionar los componentes sin depender de PyTorch. Los archivos estan pensados para el instalador de AlphaMocap y, segun el autor, carecen de utilidad fuera del solver sin su codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de modelos ONNX: detectores de objetos, estimadores de pose 2D/3D y regresores de movimiento (no es un unico transformer ni un LLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de vision) |
| Tipos de cuantizacion | No documentados formalmente; variantes "light" con encoder en FP16 y recorte de superficie corporal; los pesos se distribuyen en ONNX |
| Idiomas soportados | no disponible |
| Licencia | Paquete bajo licencia propia "alphamocap-model-pack"; cada archivo tiene su licencia individual (Apache-2.0, NVIDIA Open Model License, SAM License, MHR Apache-2.0) |
| Formato de pesos | ONNX (`.onnx` + `.data`), `videomocap.bin`, `face_mesh.bin`, `manifest.json` |

Componentes principales del pack:

| Archivo | Funcion | Origen | Licencia |
|---|---|---|---|
| `yolox.onnx` | Detector de personas YOLOX-X | OpenMMLab / MMPose RTMPose SDK | Apache-2.0 |
| `yolox_raw.onnx` | YOLOX-X antes de non-maximum suppression | Recortado por alpha-studio | Apache-2.0 |
| `vitpose.onnx` (+ `.data`) | Modelo de pose GEM-X de 77 keypoints | NVIDIA GEM-X | NVIDIA Open Model License |
| `gem.onnx` (+ `.data`) | Regresor de movimiento GEM-X con cabeza de contactos restaurada | NVIDIA GEM-X | NVIDIA Open Model License |
| `sam3d.onnx` (+ `.data`) | SAM 3D Body: pose token y 70 keypoints (3D y 2D), con modelo corporal MHR | Meta SAM 3D Body + MHR | SAM License; MHR Apache-2.0 |
| `sam3d_hand.onnx` (+ `.data`) | Decodificador de mano | SAM 3D Body | SAM License; MHR Apache-2.0 |
| Variantes `*.light.onnx` | Versiones para GPU de poca memoria (encoder en FP16, superficie recortada) | Modificadas por alpha-studio, sin reentrenar | Heredan licencia del archivo original |
| `videomocap.bin` | Estadisticas del decodificador, esqueleto y modelo de esqueleto en reposo | Derivado de GEM-X y NVIDIA SOMA | Apache-2.0 |
| `face_detector.onnx`, `face_landmarks.onnx`, `face_blendshapes.onnx`, `face_mesh.bin` | Deteccion facial, landmarks, 52 pesos de expresion ARKit y malla facial canonica | Google MediaPipe Face Landmarker (convertido desde TFLite) | Apache-2.0 |
| `person_look.onnx` | Caracteristicas de imagen DINOv2 ViT-S/14 sobre recorte de persona | Meta DINOv2 | Apache-2.0 |
| `people_pose.onnx` | Esqueleto de todas las personas en una pasada (17 keypoints COCO y caja) | OpenMMLab RTMO (COCO) | Apache-2.0; COCO CC BY 4.0 |

## Arquitectura y entrenamiento

El pack no es un modelo entrenado por alpha-studio, sino una integracion de pipelines de vision. La cadena tipica combina la deteccion de personas (YOLOX-X o RTMO en `people_pose.onnx`), la estimacion de pose 2D/3D (GEM-X 77 keypoints, SAM 3D Body con 70 keypoints y modelo corporal MHR), el decodificador de manos, un bloque facial basado en MediaPipe Face Landmarker con 52 pesos de expresion ARKit, y un regresor de movimiento (`gem.onnx`) que produce el movimiento corporal final a partir de la pose. Para distinguir personas en un mismo fotograma se usan ademas descriptores DINOv2 ViT-S/14 y el esqueleto de `people_pose.onnx`.

No se documentan volumenes de entrenamiento, composiciones de dataset ni fases de RLHF o DPO, porque cada componente proviene de un trabajo independiente con su propio entrenamiento. Las modificaciones de alpha-studio son de ingenieria de despliegue: reexportacion a ONNX sin PyTorch, restauracion de la cabeza de contactos en GEM-X, recorte de la salida de YOLOX antes de NMS, y generacion de variantes "light" con encoder en FP16 y superficie corporal reducida (script `make_light.py`), sin reentrenamiento. Tambien aporta un `manifest.json` con tamano y SHA-256 de cada archivo.

## Capacidades

- Deteccion de personas en video mediante YOLOX-X y RTMO (17 keypoints COCO y caja por persona).
- Estimacion de pose 2D/3D de cuerpo completo: 77 keypoints (GEM-X) y 70 keypoints 3D/2D (SAM 3D Body con MHR).
- Captura de movimiento (mocap) corporal: el regresor `gem.onnx` convierte la pose en movimiento, con cabeza de contactos restaurada.
- Decodificacion de manos a partir de un recorte (`sam3d_hand.onnx`).
- Seguimiento facial: deteccion de rostro, landmarks, malla facial y 52 pesos de blendshapes ARKit.
- Distincion de personas dentro de un grupo mediante descriptores DINOv2 ViT-S/14 y esqueleto multi-persona.
- Ejecucion sobre ONNX Runtime en GPU NVIDIA; variantes ligeras para GPUs de poca memoria.
- No dispone de generacion de texto, tool calling, agentes ni capacidades linguisticas.

## Casos de uso

- Animacion 3D en Blender: el pack se integra en el solver AlphaMocap para convertir un video de una persona en un esqueleto animado utilizable en Blender; el tag `blender` del repositorio apunta a este flujo de trabajo.
- Prototipado de pipelines de mocap en investigacion: al estar en ONNX y no depender de PyTorch, permite inspeccionar y ejecutar cada etapa (deteccion, pose 2D, pose 3D, regresor de movimiento) de forma aislada.
- Analisis de interacciones con varias personas: `people_pose.onnx` y `person_look.onnx` permiten identificar y rastrear a los individuos de un grupo en una misma pasada.
- Captura facial con blendshapes: el bloque MediaPipe (detector, landmarks, malla y 52 pesos ARKit) sirve para sincronizar expresiones faciales en avatares o personajes animados.
- Aplicaciones de vision por computador con recursos limitados: las variantes `light` con encoder en FP16 y superficie recortada estan pensadas para GPUs de poca VRAM, manteniendo el mismo conjunto de modelos.
- Desarrollo de herramientas propias sobre `yolox_raw.onnx`: al exponer las cajas y puntuaciones antes de NMS, facilita la implementacion de un postprocesado de deteccion adaptado (por ejemplo, en captura en vivo).
- Benchmarking de reexportaciones ONNX: sirve como referencia de como se comportan modelos de terceros en ONNX Runtime frente a sus implementaciones en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision, latencia ni throughput; solo se indica que los archivos ONNX se ejecutan con ONNX Runtime en GPU NVIDIA y que las variantes `light` reducen el coste para GPUs de poca memoria, sin cuantificacion proporcionada.

## Requisitos de hardware

- Ejecucion sobre ONNX Runtime en GPU NVIDIA, segun la documentacion del pack.
- Tamano total del repositorio: 18,9 GB.
- VRAM estimada para inferencia: no disponible de forma detallada; las variantes `light` existen especificamente para GPUs de poca memoria (encoder en FP16 y superficie recortada).
- GPUs recomendadas: no disponible de forma especifica en la informacion proporcionada.
- Compatibilidad con GPU de consumo: las variantes `light` estan orientadas a tarjetas con memoria reducida, aunque no se listan modelos concretos.
- Opciones de despliegue: ONNX Runtime como unico runtime documentado; el pack esta pensado para el instalador y el solver de AlphaMocap.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es un ensamblaje de modelos de terceros y la informacion proporcionada no incluye comparativas con otros pipelines de mocap o packs equivalentes (por ejemplo, soluciones basadas en MediaPipe Pose, MMPose o RTMPose empleadas de forma aislada).

## Limitaciones y advertencias

- Los archivos estan disenados para el solver AlphaMocap y, segun el autor, no son utiles fuera de el sin su codigo.
- No son modelos propios de alpha-studio; cada archivo tiene su licencia y hay que leer `LICENSES/` antes de reutilizarlo por separado.
- La licencia SAM 3D Body (SAM License) prohibe usos militares y esta sujeta a controles comerciales; conviene verificarla antes de uso comercial.
- GEM-X (`vitpose`, `gem`) se distribuye bajo NVIDIA Open Model License, con condiciones propias.
- Las variantes `light` no estan reentrenadas: heredan los pesos originales con recortes y conversion a FP16, por lo que pueden perder precision frente a los archivos completos.
- El repositorio registra 0 descargas y 0 likes, sin documentacion adicional sobre el solver ni sobre soporte o mantenimiento.
- Idiomas soportados: no aplica, es un pack de modelos de vision.
- No se publican sesgos, tasas de error ni benchmarks, por lo que no es posible evaluar su robustez a priori.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alpha-studio/alphamocap-models
- Aviso de licencias del pack: https://huggingface.co/alpha-studio/alphamocap-models/blob/main/LICENSES/NOTICE.txt
- GEM-X (NVIDIA): https://huggingface.co/nvidia/GEM-X
- SAM 3D Body (Meta): https://github.com/facebookresearch/sam-3d-body
- DINOv2 (Meta): https://github.com/facebookresearch/dinov2
- MediaPipe Face Landmarker (Google): https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- RTMO (OpenMMLab): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmo
- MMPose / RTMPose SDK (OpenMMLab): https://github.com/open-mmlab/mmpose
- ONNX Runtime: https://onnxruntime.ai
