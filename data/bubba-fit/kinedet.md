# bubba-fit/kinedet

## Resumen

KineDet (`kd-gym-tiny-640`) es un detector de objetos en tiempo real especializado en equipamiento de gimnasio y material deportivo, desarrollado por Bubba Fit. Está pensado para inferencia local en dispositivos móviles (ONNX Runtime, Core ML en iOS, LiteRT/TFLite en Android) sin dependencia de la nube, dentro de un caso de uso de análisis biomecánico y seguimiento de entrenamientos.

El modelo emplea la arquitectura YOLOX-Tiny con 5,03 millones de parámetros y un tamaño de 20,2 MB en formato ONNX (opset 17). Detecta 8 clases de equipamiento (`barbell_endcap`, `barbell_shaft`, `dumbbell`, `kettlebell`, `bench`, `pull_up_bar`, `cable_handle`, `plate`) sobre entradas RGB de 640×640 en formato NCHW, con una salida de tensor `(1, 8400, 13)`.

Su relevancia radica en que ofrece una alternativa con licencia Apache-2.0 a detectores genéricos como YOLOv8, YOLO11 o YOLO-World (bajo AGPL-3.0) en un dominio específico donde los modelos de propósito general rinden muy por debajo. Según los datos del autor, supera a esos modelos en el conjunto de test real de gimnasio con una fracción de los parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-Tiny (detector one-stage anchor-free) |
| Parametros totales | 5,03 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32; exportaciones Core ML, TFLite y LiteRT) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), PyTorch `.pth` (checkpoint EMA para Megvii YOLOX-Tiny), Core ML, TFLite, LiteRT |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOX-Tiny de Megvii, un detector one-stage anchor-free con decodificación de cajas basada en puntos de rejilla y sin anchors. La entrada es una imagen RGB en rango `[0..255]`, layout NCHW, resolución 640×640; la salida es un tensor `(1, 8400, 13)` que codifica las detecciones para las 8 clases más las coordenadas de caja y la puntuación de objeto.

Los datos de entrenamiento no están detallados en la model card. El autor referencia un dataset sintético generado con Blender ("Blender v2 Synthetic") y conjuntos reales de gimnasio ("Real v2" y "Legacy Real"), pero no se especifica el número de imágenes, la composición ni si se empleó destilación desde un modelo profesor. La comparativa del autor incluye a OWLv2-base como "960 px teacher", lo que sugiere un posible uso de pseudoetiquetado o destilación, aunque no se confirma en la documentación disponible. Tampoco se indica si hubo fases de RLHF, DPO o ajuste fino posterior.

## Capacidades

- Detección de objetos en tiempo real sobre imágenes RGB de 640×640, con 8 clases de equipamiento de gimnasio.
- Inferencia on-device en iOS (Core ML), Android (LiteRT/TFLite) y escritorio/servidor vía ONNX Runtime.
- Ejecución en CPU y GPU; el autor reporta 8,67 ms por imagen (115 FPS) en Apple M4 y 5,74 ms en RTX 3080 (batch 1, FP32).
- Sin dependencia de la nube: el modelo no requiere conexión externa para funcionar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de audio o texto.

## Casos de uso

- Seguimiento de entrenamiento en móvil: el modelo detecta discos, barras y mancuernas en la cámara del teléfono durante una serie, lo que permite contar repeticiones y estimar la carga sin enviar vídeo a la nube. Su tamaño de 20 MB y su latencia de 8,67 ms en Apple M4 lo hacen viable en tiempo real.
- Análisis biomecánico de levantamientos: al localizar los extremos de la barra (`barbell_endcap`) y el eje (`barbell_shaft`), se puede estimar la trayectoria de la barra en sentadilla o peso muerto y detectar desviaciones técnicas.
- Control de inventario en gimnasios: el detector identifica mancuernas, discos, kettlebells y bancos en una foto del almacén para auditar stock o localizar material extraviado.
- Asistencia en casa sin hardware dedicado: integrado en una app Android vía LiteRT o en iOS vía Core ML, permite al usuario recibir avisos sobre la colocación del material antes de empezar la serie.
- Monitorización de zonas de entrenamiento: en un entorno con cámara fija, el modelo puede verificar que el banco y la barra están en la posición esperada y detectar cuándo un equipo queda libre.
- Filtrado previo en pipelines de visión: como etapa rápida de detección de equipo, descarta fotogramas vacíos (el autor reporta 0 falsos positivos en 91 fotogramas vacíos con umbral 0,30) antes de pasar a modelos más pesados como OWLv2.
- Análisis de vídeo offline: procesar grabaciones de sesiones para generar métricas de uso de material por clase, aprovechando el rendimiento de 115 FPS en Apple M4.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente). Evaluación batch-1 FP32 sobre 494 imágenes de test bloqueadas (RTX 3080 para GPU, CPU sin especificar):

| Modelo | Licencia | Params | Tamano | GPU ms | CPU ms | Real v2 mAP50 | Legacy Real mAP50 | Blender v2 mAP50 | Empty FP (≥0,45 / ≥0,30) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `kd-gym-tiny-640` | Apache-2.0 | 5,03 M | 20,3 MB | 5,74 | 40,07 | 27,85 % | 31,51 % | 91,25 % | 0/91 / 0/91 |
| `YOLOv8s-OIV7` | AGPL-3.0 | 11,37 M | 23,0 MB | 6,13 | 53,72 | 11,33 % | 4,93 % | 4,11 % | 0/91 / 0/91 |
| `YOLOE-11S-seg` | AGPL-3.0 | 13,71 M | 27,8 MB | 12,71 | 63,71 | 10,18 % | 25,05 % | 11,26 % | 14/91 / 40/91 |
| `YOLO-World v2-S` | AGPL-3.0 | 12,76 M | 25,9 MB | 6,59 | 57,73 | 6,88 % | 19,70 % | 10,76 % | 12/91 / 22/91 |
| `YOLO11s` (COCO-80) | AGPL-3.0 | 9,46 M | 19,3 MB | 6,63 | 44,67 | 4,16 % | 1,68 % | 6,16 % | 0/91 / 0/91 |
| `OWLv2-base` (960 px teacher) | Apache-2.0 | 154,97 M | 619,9 MB | 108,03 | 1682,85 | 29,48 % | 52,14 % | 38,99 % | 0/91 / 22/91 |
| `OpenCLIP ViT-B/32` (presence) | MIT | 151,28 M | 354,0 MB | 3,32 | 25,71 | 0,00 % | 0,00 % | 0,00 % | — |

AP50 por clase en Real-Gym v2 (%):

| Modelo | `barbell_endcap` | `barbell_shaft` | `dumbbell` | `kettlebell` | `bench` | `pull_up_bar` | `cable_handle` | `plate` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `kd-gym-tiny-640` (5,0 M) | 13,96 | 39,57 | 50,27 | 0,00 | 78,00 | 7,87 | 0,00 | 33,10 |
| `YOLOv8s-OIV7` (11,4 M) | 0,00 | 0,00 | 32,25 | 0,00 | 58,42 | 0,00 | 0,00 | 0,00 |
| `YOLOE-11S` (13,7 M) | 2,03 | 3,43 | 0,00 | 1,19 | 31,48 | 3,98 | 0,53 | 38,82 |
| `YOLO-World v2-S` (12,8 M) | 0,00 | 0,00 | 0,23 | 1,26 | 49,93 | 0,14 | 0,00 | 3,47 |
| `OWLv2-base` (155 M teacher) | 16,69 | 66,41 | 18,43 | 20,35 | 40,17 | 14,72 | 8,99 | 50,07 |

El conjunto de evaluación "Locked Real-Gym v2 Holdout" comprende 79 escenas amplias, 371 cajas y 19 negativos. El autor reporta además 8,67 ms por imagen (115 FPS) en Apple M4.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,03 M de parámetros en FP32 el modelo ocupa unos 20 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3080 (referencia del autor, 5,74 ms por imagen a batch 1) y Apple M4 (8,67 ms, 115 FPS). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB de VRAM. También funciona en CPU (40,07 ms por imagen según el autor).
- Opciones de despliegue: ONNX Runtime (escritorio y servidor), Core ML (iOS), LiteRT/TFLite (Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput: 5,74 ms GPU y 40,07 ms CPU en RTX 3080 (batch 1, FP32); 8,67 ms (115 FPS) en Apple M4.

## Comparativa con modelos similares

| Modelo | Licencia | Params | Tamano | Real v2 mAP50 | Contexto / dominio | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `kd-gym-tiny-640` | Apache-2.0 | 5,03 M | 20,3 MB | 27,85 % | 8 clases de gimnasio | Hugging Face (ONNX, Core ML, TFLite, LiteRT) |
| `OWLv2-base` | Apache-2.0 | 154,97 M | 619,9 MB | 29,48 % | Detección abierta por texto | Hugging Face |
| `YOLOv8s-OIV7` | AGPL-3.0 | 11,37 M | 23,0 MB | 11,33 % | 600 clases de objetos comunes | Ultralytics |
| `YOLOE-11S-seg` | AGPL-3.0 | 13,71 M | 27,8 MB | 10,18 % | Detección abierta con segmentación | Ultralytics |
| `YOLO-World v2-S` | AGPL-3.0 | 12,76 M | 25,9 MB | 6,88 % | Detección abierta por vocabulario | Ultralytics |
| `YOLO11s` (COCO-80) | AGPL-3.0 | 9,46 M | 19,3 MB | 4,16 % | 80 clases COCO | Ultralytics |

Frente a OWLv2-base, que obtiene un mAP50 ligeramente superior (29,48 % frente a 27,85 %) a costa de 30 veces más parámetros y 108 ms por imagen en GPU, KineDet ofrece un rendimiento cercano con una huella 30 veces menor. Frente a los detectores Ultralytics (AGPL-3.0), KineDet combina una licencia permisiva con un rendimiento entre 2 y 6 veces superior en el dominio de gimnasio.

## Limitaciones y advertencias

- Las clases `kettlebell` y `cable_handle` obtienen 0 % de AP50 en el split real bloqueado (frente al 100 % en sintético y `real_val`), y `pull_up_bar` solo alcanza 7,87 %. El autor reconoce que la variedad de fondos reales para estas tres clases es insuficiente en la versión 0.1.
- El mAP50 real (27,85 %) es notablemente inferior al sintético (91,25 %), lo que indica una brecha de dominio considerable y riesgo de degradación en gimnasios con condiciones de iluminación o fondo distintas a las del entrenamiento.
- No se han publicado mediciones verificadas externamente: todas las métricas proceden del autor y llevan la marca `verified: false`.
- El repositorio no incluye imágenes personales de entrenamiento ni de evaluación, por lo que no es posible reproducir los resultados sin acceso al dataset privado.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo depende de YOLOX-Tiny (Megvii), por lo que conviene revisar `THIRD_PARTY_NOTICES.md` para confirmar las obligaciones de atribución.
- Al ser un modelo de visión sin componente de texto, no ofrece capacidades multilingües, de razonamiento ni de tool calling; cualquier lógica de negocio debe implementarse por separado.
- La detección se limita a 8 clases fijas: no es un detector abierto y no reconocerá equipamiento fuera de ese vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/bubba-fit/kinedet
- Repositorio GitHub: https://github.com/bubba-fit/kinedet
- Benchmark completo (7 modelos): https://github.com/bubba-fit/kinedet/blob/main/BENCHMARK.md
- YOLOX (arquitectura base, Megvii): https://github.com/Megvii-BaseDetection/YOLOX
