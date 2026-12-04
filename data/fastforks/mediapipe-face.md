# fastforks/mediapipe-face

## Resumen

MediaPipe Face Landmarker es un modelo de deteccion de puntos clave faciales (face mesh) desarrollado originalmente por Google dentro del ecosistema MediaPipe. Esta ficha corresponde al port `fastforks/mediapipe-face`, una implementacion en PyTorch puro que reproduce la logica de los dos grafos TFLite del bundle original `face_landmarker.task` sin necesidad de runtime TFLite. El pipeline combina un detector BlazeFace de corto alcance con una red de malla facial que devuelve 468 landmarks faciales, 10 landmarks de iris y una puntuacion de presencia facial.

El modelo resuelve el problema de la deteccion densa de puntos faciales en imagenes RGB, una tarea fundamental en analisis facial, animacion digital, seguimiento de cabeza y aplicaciones de realidad aumentada. La relevancia de este port radica en que elimina la dependencia del runtime TFLite, permitiendo exportacion a ONNX y ejecucion acelerada en CUDA con PyTorch, ademas de ofrecer paridad numerica verificada con el codigo original.

El repositorio es unicamente una model card: no aloja pesos. El runner `fastforks` descarga los pesos desde los enlaces del autor original y verifica su integridad mediante SHA-256. La licencia del codigo y de los pesos es Apache-2.0, con uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: detector BlazeFace (SSD anchors, stride 8/16, NMS ponderado) + red de malla facial (crop 256x256) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no texto) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32; pesos originales en float16 |
| Idiomas soportados | no disponible (no es modelo linguistico) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | TFLite original (`face_landmarker.task`); el port carga los grafos como operadores torch, exportable a ONNX |
| Entrada | Imagen RGB H x W >= 32 (multiplo de 32) + una caja por persona |
| Salidas | `keypoints` [P, K, 2], `keypoint_scores` [P, K], `boxes`, `scores` |
| Puntos clave | 468 landmarks faciales + 10 de iris |
| Backends | `portable` (torch puro), `kernels` |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de dos etapas de MediaPipe Tasks. La primera etapa, BlazeFace de corto alcance, opera sobre una entrada de 128x128 con anchors SSD en los mapas de stride 8 y 16 y NMS ponderado, y localiza las caras junto con seis puntos clave. Cada cara detectada se recorta a 1,5 veces su lado mayor y se rota para nivelar los ojos. La segunda etapa, una red de malla facial, procesa un recorte de 256x256 y devuelve 468 landmarks faciales, 10 de iris y una puntuacion de presencia facial.

Los datos de entrenamiento son de Google y no constituyen un dataset publico: aproximadamente 66.000 fotos geograficamente diversas para BlazeFace y alrededor de 30.000 fotos de camara movil mas renders sinteticos para la malla facial. El port `fastforks` no reentrena el modelo; reproduce los grafos originales como operadores torch, con deteccion, recortes rotados y proyeccion siguiendo los grafos de Tasks. La innovacion tecnica principal es la eliminacion del runtime TFLite y la posibilidad de exportacion ONNX parcial (la red de malla, no el detector).

## Capacidades

- Deteccion de caras en imagenes RGB con seis puntos clave por cara.
- Prediccion de 468 landmarks faciales por cara detectada.
- Prediccion de 10 landmarks de iris (5 por ojo).
- Puntuacion de presencia facial por cara.
- Salida de cajas delimitadoras y puntuaciones de deteccion.
- Ejecucion en CUDA con fp16 por defecto y en CPU con fp32.
- Exportacion ONNX del modulo de malla facial (`module()`).
- No soporta tool calling, agentes ni capacidades linguisticas (no es un modelo de texto).
- No devuelve profundidad relativa z, blendshapes ni matriz de transformacion facial (limitacion explicita del port).

## Casos de uso

- Analisis facial en produccion: el modelo devuelve 468 landmarks con puntuacion de presencia, adecuado para pipelines de verificacion de identidad o estimacion de pose de cabeza en tiempo real (3 ms por imagen 1080x1920 en RTX 5060 Ti).
- Animacion digital y avatares: los landmarks permiten mapear expresiones faciales a rigs de personajes; la ausencia de blendshapes obliga a derivar expresiones desde las coordenadas.
- Realidad aumentada: superposicion de filtros o mascaras faciales alineadas con los landmarks de ojos, cejas y boca, con latencia baja en GPU consumer.
- Seguimiento de atencion y analitica de audiencia: deteccion de orientacion de la cabeza y presencia facial en imagenes de camara, aprovechando el detector BlazeFace integrado.
- Preprocesado para otros modelos: recorte y alineacion de caras (rotacion para nivelar ojos) como etapa previa a reconocimiento facial o analisis de emociones.
- Investigacion en vision por computador: reproduccion fiel del modelo original de Google con paridad numerica verificada (max |diff| <= 0.05 en CPU fp32), util para comparaciones y ablaciones.
- Despliegue en entornos sin TFLite: el port permite integrar el face mesh en stacks PyTorch existentes y exportar la red de malla a ONNX para otros runtimes.

## Benchmarks y rendimiento

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), torch 2.14.1+cu130, fastforks 7c774f5fe, 2026-11-30.

| Metrica | Original | Portable | Compile | TensorRT |
|---|---|---|---|---|
| Tiempo foto 1080x1920 (ms) | 7,86 | 3,04 | no disponible | no disponible |
| Memoria pico (MiB alloc/reserved) | no disponible | 35 / 98 | no disponible | no disponible |
| Entrada 256x256 (ms) | no disponible | 3,00 | 2,54 | falla (export ONNX traza la entrada 128x128) |
| Carga (s) | 0,04 | 0,35 | no disponible | no disponible |
| Primera llamada (s) | 0,01 | 0,00 | no disponible | no disponible |
| Preparacion compile (s) | no disponible | no disponible | 12,4 | no disponible |

Precision en LaPa test (2000 caras, seis esquinas ojo/boca, error relativo a distancia ojo externo % / caras encontradas %):

| Variante | Original fp32 | Portable | Portable fp32 |
|---|---|---|---|
| mediapipe-face-landmarker | 2,353 / 98,5 | 2,371 / 98,5 | 2,375 / 98,5 |

Paridad con el codigo original: CPU fp32 max |diff| <= 0,05; GPU fp16 media |diff| <= 0,05 y p99 <= 0,15 en `keypoints`.

## Requisitos de hardware

- VRAM estimada: 35 MiB pico asignados (98 MiB reservados) en fp16 para una foto 1080x1920; probado hasta 3000x4000 con 0,4 GiB pico.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; probado en RTX 5060 Ti 16 GB (sm_120).
- Cabe holgadamente en GPU consumer: si, incluidas gamas bajas por el reducido consumo de memoria.
- Opciones de despliegue: backend `portable` de fastforks (torch puro), `torch.compile`, exportacion ONNX de `module()`; el backend `kernels` no reporta mediciones para esta variante.
- Latencia: 3,04 ms por foto 1080x1920 en portable; 2,54 ms con compile en 256x256; primera llamada practicamente inmediata (0,00 s).
- Limitacion de despliegue: TensorRT no soportado por el fallo de exportacion ONNX del detector.

## Comparativa con modelos similares

| Modelo | Tipo | Puntos clave | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/mediapipe-face | Port PyTorch de MediaPipe Face Landmarker | 468 + 10 iris | Apache-2.0 | Hugging Face (card) + GitHub |
| MediaPipe Face Landmarker original (Google) | TFLite | 468 + 10 iris | Apache-2.0 | MediaPipe / Google AI Edge |
| MediaPipe Face Mesh (legacy) | TFLite | 468 | Apache-2.0 | MediaPipe |
| Modelos de face mesh alternativos (p. ej. basados en ONNX) | Variable | Variable | Variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de terceros en la informacion proporcionada; la unica comparacion numerica disponible es contra el codigo original de Google.

## Limitaciones y advertencias

- `module()` solo exporta la red de malla sobre recortes; deteccion, recortes y proyeccion quedan fuera del grafo exportado.
- Solo devuelve coordenadas x, y: no incluye profundidad relativa z, los 52 blendshapes ni la matriz de transformacion facial de la API Tasks.
- Detector de corto alcance: las caras menores de aproximadamente 1/10 del lado de la imagen no se detectan.
- Entrada de una sola imagen por llamada (batch 1).
- El repositorio no aloja pesos; requiere descarga externa y verificacion SHA-256.
- La model card original se marca como paquete de uso en investigacion; aunque la licencia es Apache-2.0, conviene revisar las condiciones antes de uso comercial.
- Riesgo de fallo en caras ocluidas, perfiles extremos o iluminacion adversa, inherente al detector BlazeFace de corto alcance.
- Sesgos potenciales derivados de los datos de entrenamiento de Google (fotos geograficamente diversas pero no auditadas publicamente).
- Sin soporte TensorRT por el fallo de exportacion ONNX del detector.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mediapipe-face
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Codigo original MediaPipe (commit cad7f3ab99eb): https://github.com/google-ai-edge/mediapipe
- Pesos originales: https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML con hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/mediapipe_face/card.toml
- Licencia original: https://github.com/google-ai-edge/mediapipe/blob/cad7f3ab99ebf175947e40c5252c642612aae927/LICENSE
