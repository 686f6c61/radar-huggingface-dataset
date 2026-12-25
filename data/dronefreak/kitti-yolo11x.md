# dronefreak/kitti-yolo11x

## Resumen

`dronefreak/kitti-yolo11x` es un modelo de deteccion de objetos YOLO11x (Ultralytics) afinado sobre el conjunto de datos KITTI para deteccion en escenas de calle y conduccion autonoma. Lo publica el usuario `dronefreak` en Hugging Face como parte de un zoo de modelos KITTI evaluados con una receta comun (DetectionBench). El modelo parte de `Ultralytics/YOLO11` y cuenta con 56.976.520 parametros, con pesos en formato `.pt` (PyTorch/Ultralytics) y `safetensors` en el repositorio.

Su relevancia practica es acotada pero clara: proporciona un checkpoint listo para usar en tareas ADAS y percepcion vial (coches, peatones, ciclistas, camiones, furgonetas, tranvias) con metricas declaradas y comparables frente a otras variantes YOLO del mismo zoo. No es un modelo de lenguaje: no tiene contexto de texto, capacidades linguisticas ni tool calling; su dominio es la vision por computador en escenas de carretera.

Los resultados reportados en el split de validacion son modestos y el propio autor advierte de las razones: el dataset KITTI de deteccion tiene solo 3.712 imagenes de entrenamiento, una relacion de aspecto inusual (~1242x375) y un fuerte desequilibrio de clases (`Car` supone el 70,8 % de las cajas). Ademas, la licencia del modelo hereda las restricciones de KITTI (CC BY-NC-SA 3.0, no comercial), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), red convolutional de deteccion de objetos en una etapa; variante `x` (extra large) |
| Parametros totales | 56.976.520 (~57.0 M declarados en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No se documentan cuantizaciones especificas del checkpoint; la latencia reportada usa un engine TensorRT en bf16. No hay conversiones GGUF/ONNX publicadas en la informacion disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | agpl-3.0 para el modelo; el dataset KITTI subyacente es CC BY-NC-SA 3.0 (no comercial, share-alike) |
| Formato de pesos | `.pt` de Ultralytics (PyTorch); etiqueta `safetensors` en el repo. Tamano del repo: 0.2 GB |
| Tarea (pipeline) | `object-detection` |
| Framework / libreria | Ultralytics |
| Resolucion de entrada recomendada | 1280 px (usada en entrenamiento y evaluacion) |
| Coste computacional | 784.0 BFLOPs a 1280 px |

## Arquitectura y entrenamiento

Se trata de un fine-tuning del detector YOLO11x de Ultralytics, una arquitectura convolucional de deteccion en una sola etapa con cabeza de prediccion multiple y asignacion de etiquetas propia de la familia YOLO11. El checkpoint original se afina sobre el conjunto KITTI de deteccion en escenas de calle (8 clases: `Car`, `Cyclist`, `Misc`, `Pedestrian`, `Person_sitting`, `Tram`, `Truck`, `Van`). No hay componentes linguisticos, capas de atencion de largo alcance ni mecanismos de razonamiento por texto.

El autor documenta la receta de entrenamiento: 100 epocas con parada temprana a las 34 (paciencia 20), batch de 4, resolucion de entrada de 1280 px, optimizador AdamW con learning rate 0,001 y semilla 0. La division de datos sigue la convencion 3DOP de Chen et al. (2015) sobre KITTI: 3.712 imagenes de entrenamiento y 3.769 de validacion, sin test publico etiquetado. Todas las metricas declaradas se calculan sobre el split de validacion con la funcion `val` de Ultralytics (confianza 0,001, IoU 0,7), y la precision/recall se reportan con la confianza de mejor F1. La exactitud se midio en PyTorch, no sobre el engine TensorRT bf16 con el que se midio la latencia.

## Capacidades

- Deteccion de objetos por caja delimitadora en 8 clases de escenas de calle: coche, ciclista, miscelaneo, peaton, persona sentada, tranvia, camion y furgoneta.
- Inferencia sobre fotogramas individuales de escenas de conduccion con la API `YOLO` de Ultralytics (`model.predict`).
- Evaluacion reproducible mediante la libreria Ultralytics (`val`) y visualizacion de resultados (`results[0].show()`).
- Integracion directa en pipelines PyTorch/TensorRT; despliegue con la exportacion estandar de Ultralytics.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidad multilingue: es exclusivamente un modelo de vision.
- No se documentan capacidades de segmentacion, pose, clasificacion de imagen ni procesamiento de video integrado; el video de demo se pasa fotograma a fotograma por el modelo.

## Casos de uso

- **Deteccion de vehiculos y peatones en imagenes de carretera**: util como baseline de investigacion en percepcion vial, cargando `best.pt` con Ultralytics y llamando a `model.predict` a 1280 px. Apto para prototipos de deteccion de `Car` (mAP@50 de 69,04 en mAP@50-95) y `Pedestrian`, las dos clases mejor resueltas.
- **Evaluacion comparativa de arquitecturas YOLO**: integrado en el zoo KITTI de DetectionBench, permite contrastar YOLO11x frente a YOLO11s, YOLOv8, YOLOv9 y YOLO26 bajo la misma receta y division de datos.
- **Investigacion academica en ADAS**: sirve para estudios de deteccion de objetos en escenas urbanas con etiquetas KITTI, siempre que se respete el caracter no comercial del dataset.
- **Generacion de lineas base para modelos propios de percepcion**: punto de partida reproducible (seed 0, hiperparametros publicados) para afinar sobre otros datasets de conduccion propia.
- **Prototipos de aviso frontal o analisis de escenas a nivel de investigacion**: el coche, con alta mAP@50, puede usarse para conteo o localizacion aproximada de vehiculos en imagenes de calle.
- **Banco de pruebas de despliegue TensorRT bf16**: el modelo incluye una medicion de latencia de red (16,23 ms, 62 FPS a batch 1 en RTX 4070 SUPER, sin NMS) que permite replicar el pipeline de optimizacion y medir el coste real con postprocesado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI a 1280 px, con `val` de Ultralytics (conf 0.001, IoU 0.7):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 39.18 |
| mAP@50-95 (%) | 23.6 |
| Precision (%) | 46.28 |
| Recall (%) | 41.69 |
| Parametros | 57.0 M |
| FLOPs | 784.0 B @ 1280 px |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, red solo, sin NMS) | 16.23 ms (62 FPS) |

Comparativa dentro del zoo KITTI del autor (mismas condiciones y misma evaluacion sobre el split de validacion):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43.73 | 25.96 | 64.17 | 41.28 | 16.35 |
| YOLO26n | 42.54 | 25.43 | 48.62 | 42.84 | 1.35 |
| YOLO11s | 42.00 | 25.10 | 47.27 | 43.71 | 2.49 |
| YOLOv8s | 41.99 | 25.20 | 49.02 | 43.66 | 2.54 |
| YOLO26m | 41.91 | 25.78 | 63.34 | 39.71 | 6.33 |
| YOLO26s | 41.79 | 26.54 | 59.64 | 42.42 | 2.65 |
| YOLOv9t | 41.60 | 25.73 | 48.30 | 44.20 | 1.96 |
| YOLOv9s | 40.84 | 25.92 | 54.27 | 41.51 | 3.32 |
| YOLOv8m | 40.48 | 25.37 | 50.81 | 39.86 | 6.51 |
| YOLOv8n | 40.11 | 24.75 | 46.05 | 41.85 | 1.18 |
| **YOLO11x (este modelo)** | **39.18** | **23.60** | **46.28** | **41.69** | **16.23** |
| YOLO11n | 38.77 | 23.97 | 52.84 | 40.19 | 1.29 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| Car | 91.27 | 69.04 |
| Pedestrian | 63.97 | 28.97 |
| Cyclist | 55.40 | 31.46 |
| Van | 39.06 | 24.75 |
| Truck | 32.02 | 20.85 |
| Tram | 14.92 | 7.48 |
| Person_sitting | 10.11 | 3.49 |
| Misc | 6.71 | 2.79 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no se publica de forma explicita; con 56.976.520 parametros en float32 los pesos ocupan aproximadamente 228 MB, y en bf16/fp16 unos 114 MB, mas el coste de activaciones a 1280 px, que domina el consumo. No se dispone de una cifra medida de VRAM.
- **GPU de referencia**: el autor reporta 16,23 ms (62 FPS) con TensorRT bf16, batch 1, en una RTX 4070 SUPER, midiendo solo la red y sin NMS.
- **Compatibilidad con GPU de consumo**: si cabe en GPU de gama media-alta como la RTX 4070 SUPER citada; no hay mediciones publicadas para GPU de gama baja o integradas.
- **Aceleracion para GPU de datacenter**: no se han publicado mediciones en A100, H100 ni similares.
- **Opciones de despliegue**: libreria Ultralytics con PyTorch, exportacion a TensorRT (medida en la model card) y las exportaciones estandar de Ultralytics (ONNX, etc.). No se distribuyen pesos GGUF ni se documenta despliegue con llama.cpp, Ollama, vLLM o TGI, que no son aplicables a un detector visual.
- **Latencia**: 16,23 ms por imagen a 1280 px en el entorno descrito; el coste de NMS y postprocesado no esta incluido. La exactitud se midio en PyTorch, no sobre el engine bf16, por lo que puede haber pequenas diferencias numericas.

## Comparativa con modelos similares

Alternativas del mismo zoo KITTI publicadas por el mismo autor con la misma receta y evaluacion:

| Modelo | Parametros / familia | Contexto | mAP@50 (%) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| YOLO11x (este modelo) | 57.0 M, YOLO11 | No aplica (vision) | 39.18 | 16.23 | agpl-3.0 (+ KITTI CC BY-NC-SA) | Hugging Face, repo 0.2 GB |
| YOLO26x | No disponible en la informacion | No aplica | 43.73 | 16.35 | agpl-3.0 (familia Ultralytics) | Zoo del autor |
| YOLO11s | No disponible | No aplica | 42.00 | 2.49 | agpl-3.0 (familia Ultralytics) | Zoo del autor |
| YOLOv8s | No disponible | No aplica | 41.99 | 2.54 | agpl-3.0 (familia Ultralytics) | Zoo del autor |
| YOLOv9s | No disponible | No aplica | 40.84 | 3.32 | No disponible en la informacion | Zoo del autor |

En este zoo, el modelo afinado mas grande (YOLO11x) obtiene el mAP@50 mas bajo y la mayor latencia; variantes mucho mas pequenas (YOLO26n, YOLO11s, YOLOv8s) superan su mAP@50 con una latencia entre 1,35 y 2,54 ms. No se dispone de comparativas frente a otros modelos KITTI ajenos al DetectionBench en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia no comercial del dato subyacente**: KITTI es CC BY-NC-SA 3.0 y el autor advierte de que esa restriccion se traslada a los modelos entrenados con el. Esto limita el uso comercial del checkpoint.
- **Desequilibrio severo de clases**: `Car` concentra el 70,8 % de las cajas; `Person_sitting` tiene solo 222 instancias (0,5 %) en 7.481 imagenes. Las clases `Misc` (mAP@50 6,71), `Person_sitting` (10,11) y `Tram` (14,92) son practicamente inservibles en produccion y sus metricas se calculan sobre muy pocos ejemplos.
- **Tamano del dataset de entrenamiento**: solo 3.712 imagenes para una tarea de deteccion en escenas reales; los resultados absolutos son bajos en comparacion con datasets mayores.
- **Resolucion inusual**: los fotogramas de KITTI miden ~1242x375 (relacion ~3,3:1), por lo que el padding cuadrado desperdicia resolucion efectiva; el entrenamiento a 1280 px solo compensa parcialmente esa perdida.
- **Riesgo de alucinacion / falsos positivos**: con precision del 46,28 % y recall del 41,69 %, las detectones incumplidas o duplicadas son frecuentes; es probable que las clases raras generen falsos positivos o ausencias de deteccion.
- **Sin test publico oficial**: KITTI no tiene etiquetas publicas de su conjunto de test; todas las metricas provienen del split de validacion, que tambien se uso como senal de parada temprana, lo que puede sobreestimar el rendimiento real.
- **Diferencias entre precision medida y despliegue**: la exactitud se midio en PyTorch y la latencia en TensorRT bf16; no se ha verificado la exactitud del engine bf16.
- **Latencia sin NMS**: los 16,23 ms corresponden solo a la red; en un pipeline real hay que sumar NMS y pre/postprocesado, y el rendimiento real sera menor que los 62 FPS declarados.
- **Modelo solo vision**: no tiene capacidad de lenguaje, razonamiento, agentes ni tool calling; no es adecuado para cualquiera de las tareas tipicas de un modelo de lenguaje.
- **Baja adopcion**: 136 descargas y 0 likes en el Hub; las metricas no estan verificadas (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11x
- Dataset KITTI del autor: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Demo banner (video): https://huggingface.co/dronefreak/kitti-yolo11x/resolve/main/assets/demo_banner.mp4
- Demo banner (poster): https://huggingface.co/dronefreak/kitti-yolo11x/resolve/main/assets/demo_banner_poster.jpg
- Articulo arXiv referenciado (2410.17725): https://arxiv.org/abs/2410.17725
- KITTI Vision Benchmark Suite (Geiger et al., 2012): https://www.cvlibs.org/kitti/
- DOI del paper KITTI: https://doi.org/10.1109/CVPR.2012.6248074
- Ultralytics (libreria y documentacion): https://docs.ultralytics.com/
