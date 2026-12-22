# IC-HF/rfdetr-large-objects-1024

## Resumen

RF-DETR-Large 4-class ONNX es un modelo de deteccion de objetos en imagenes desarrollado por el usuario IC-HF, basado en la arquitectura RF-DETR-Large de Roboflow. Se trata de un ajuste fino (fine-tuning) especializado en cuatro clases de objetos cotidianos: pantallas (`screen`), portatiles (`laptop`), microfonos (`microphone`) y telefonos moviles (`phone`). El modelo se distribuye unicamente en formato ONNX (Opset-17, FP32) con un unico fichero de pesos de 119,12 MiB, pensado para inferencia con ONNX Runtime sin dependencias del framework de entrenamiento.

La relevancia de este modelo radica en su enfoque de despliegue ligero: al exportarse a ONNX con una resolucion de entrada fija de 1024x1024 y un pipeline de pre/post-procesado bien documentado, permite integrar deteccion de objetos en produccion con solo `onnxruntime`, `opencv-python` y `numpy`. El modelo reporta metricas de validacion de mAP@50 del 86,93% y mAP@50:95 del 69,72% sobre un conjunto de 538 imagenes, con latencias de 23,4 ms en una GPU L40 en FP32.

Al ser un modelo de vision por computador especializado y no un modelo de lenguaje, las secciones de arquitectura y capacidades se adaptan a su naturaleza: no hay contexto textual, parametros activos ni capacidades multilingues en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Large (transformer de deteccion, DETR-like) |
| Parametros totales | no disponible (peso ONNX de 119,12 MiB en FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1024x1024) |
| Tipos de cuantizacion | no disponible (solo se distribuye FP32) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas en ingles y chino) |
| Licencia | MIT |
| Formato de pesos | ONNX (Opset-17, FP32) |
| Tamano del repo | 0,2 GB |
| Entrada | `input` `[1, 3, 1024, 1024]` float32, RGB, normalizacion ImageNet, NCHW |
| Salidas | `dets` `[1, 300, 4]` (cajas normalizadas cx,cy,w,h); `labels` `[1, 300, 5]` (logits) |
| Clases | `screen`, `laptop`, `microphone`, `phone` |
| Libreria | onnx, onnxruntime |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR-Large, una arquitectura de deteccion de objetos de la familia DETR (Detection Transformer) desarrollada por Roboflow. Los modelos DETR combinan un backbone convolucional con un transformer encoder-decoder que predice directamente conjuntos de cajas y etiquetas, evitando la necesidad de anclas (anchors) y de NMS obligatorio en el diseno original, aunque este modelo aplica NMS por clase con IoU 0,70 en el post-procesado. La entrada es una imagen cuadrada de 1024x1024 redimensionada directamente (sin letterbox) y normalizada con media y desviacion estandar de ImageNet.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de deteccion). El modelo se exporta a ONNX Opset-17 en FP32 y se distribuye con un script de inferencia autonomo (`infer_example.py`) que solo requiere `onnxruntime`, `opencv-python` y `numpy`. La salida `labels` contiene logits crudos; se aplica sigmoid a las cuatro primeras columnas (clases) y se ignora la columna 4 (fondo). Se documentan tres presets de umbrales (`balanced`, `high_recall`, `high_precision`) con NMS por clase a IoU 0,70.

## Capacidades

- Deteccion de objetos en imagenes para cuatro clases: pantallas, portatiles, microfonos y telefonos moviles.
- Prediccion de cajas delimitadoras normalizadas `[cx, cy, w, h]` en rango `[0, 1]` y puntuaciones por clase.
- Inferencia en CPU y GPU mediante ONNX Runtime (se recomienda `onnxruntime-gpu` en entornos CUDA).
- Post-procesado configurable por clase con umbrales ajustables y NMS por clase.
- Tres presets de umbral documentados (`balanced`, `high_recall`, `high_precision`) para ajustar el compromiso precision/recall.
- Capacidad de ejecutar en entornos sin framework de entrenamiento (solo ONNX Runtime, OpenCV y NumPy).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- **Inventario de equipos en oficina o aula**: el modelo puede detectar pantallas, portatiles, microfonos y telefonos en fotografias de espacios de trabajo para auditar activos tecnologicos. Su resolucion de 1024x1024 permite identificar objetos pequenos como microfonos en escenas amplias.
- **Control de presencia de dispositivos en salas de reunion**: integrado en un pipeline de vision con camaras fijas, permite verificar si hay portatiles o telefonos sobre la mesa antes de iniciar una reunion o durante una grabacion.
- **Analisis de accesibilidad en grabaciones de eventos**: detectar microfonos y pantallas en fotogramas de video para indexar o clasificar contenido audiovisual (por ejemplo, identificar ponentes con microfono o pantallas de proyeccion).
- **Moderacion o clasificacion de imagenes subidas por usuarios**: filtrar o etiquetar imagenes que contengan telefonos o portatiles en plataformas donde ciertos dispositivos estan restringidos o requieren revision.
- **Automatizacion de inventario en comercio electronico**: clasificar fotos de productos o entornos de tienda para detectar si aparecen pantallas o telefonos como elementos secundarios en la imagen.
- **Prototipado rapido de deteccion en produccion**: gracias a su formato ONNX y a las dependencias minimas, es adecuado para desplegar un detector en un servicio web o en un dispositivo edge con ONNX Runtime, sin necesidad de instalar PyTorch ni el framework de entrenamiento.
- **Analisis de escenas para robots o asistentes de sala**: como componente de percepcion en un sistema que necesita localizar pantallas y dispositivos para orientar una camara o un brazo roboticamente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 (Validation, 538 imagenes, NMS 0,70) | 86,93% |
| mAP@50:95 (Validation) | 69,72% |
| Macro F1 (Validation) | 84,19% |
| mAP@50 (Test, 525 imagenes, NMS 0,70) | 86,04% |
| mAP@75 (Test) | 73,41% |
| mAP@50:95 (Test) | 68,79% |
| Latencia (L40 CUDA FP32) | 23,4 ms |

Metricas por clase en Validation (preset `balanced`, NMS IoU 0,70):

| Clase | Umbral | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| `screen` | 0,45 | 92,9% | 92,3% | 92,6% |
| `laptop` | 0,45 | 90,6% | 88,1% | 89,3% |
| `microphone` | 0,50 | 80,5% | 69,8% | 74,8% |
| `phone` | 0,55 | 79,8% | 78,5% | 79,2% |

La clase `microphone` es la de menor rendimiento (F1 74,8% en Validation, 79,6% en Test segun la model card). No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el peso ONNX ocupa 119,12 MiB en FP32; la memoria total en GPU depende del runtime y del tamano de las activaciones a 1024x1024, pero es previsible que quepa en GPUs consumer con 4-8 GB de VRAM.
- **GPU recomendadas**: la model card reporta 23,4 ms de latencia en una NVIDIA L40 con CUDA en FP32. No se reportan datos para A100, H100 ni RTX 4090.
- **Cabe en GPU consumer**: si, el peso es de ~119 MiB y la entrada es de 1024x1024; cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutarlo con `onnxruntime-gpu`.
- **Opciones de despliegue**: ONNX Runtime (CPU o GPU), con el script `infer_example.py` incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- **Latencia y throughput estimados**: 23,4 ms por imagen en L40 CUDA FP32. No se reportan datos de throughput ni latencia en CPU.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia conceptual, el modelo pertenece a la familia RF-DETR de Roboflow, por lo que podria compararse con otras variantes de RF-DETR (Small, Medium, Large) o con detectores DETR-like como DETR, Deformable DETR o RT-DETR, pero no se han incluido datos de rendimiento de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR-Large 4-class ONNX (este) | no disponible (119,12 MiB FP32) | 1024x1024 | mAP@50 86,93% (Val) | MIT | ONNX en Hugging Face |
| Otras variantes RF-DETR | no disponible | no disponible | no disponible | no disponible | no disponible |
| DETR / RT-DETR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Solo cuatro clases**: el modelo unicamente detecta `screen`, `laptop`, `microphone` y `phone`; no es un detector generico y no reconocera otras categorias.
- **Resolucion de entrada fija**: la entrada debe ser exactamente 1024x1024 con redimensionado cuadrado directo (sin letterbox); no admite resoluciones variables sin reexportar o adaptar el modelo.
- **Rendimiento desigual por clase**: `microphone` tiene un recall notablemente inferior (69,8% en Validation con umbral 0,50) frente a `screen` (92,3%) y `laptop` (88,1%).
- **Riesgo de falsos positivos y negativos**: como todo detector, puede confundir objetos similares (por ejemplo, telefonos con otros dispositivos rectangulares) o fallar en condiciones de baja iluminacion, oclusion o angulos extremos; no se documentan analisis de sesgo.
- **Umbrales especificos por clase**: es necesario aplicar los umbrales recomendados por clase y NMS por clase a IoU 0,70; usar un umbral unico degrada el rendimiento.
- **Licencia MIT**: permite uso comercial y modificacion, pero se recomienda revisar las condiciones de la licencia MIT y la atribucion a Roboflow RF-DETR.
- **Sin datos de entrenamiento**: no se documenta el dataset de ajuste fino, por lo que no se puede evaluar el sesgo de dominio (por ejemplo, si el modelo funciona igual de bien en escenas nocturnas o en distintos paises).
- **Formato unico ONNX FP32**: no se ofrecen versiones cuantizadas (INT8, FP16) ni pesos en otros formatos, lo que limita optimizaciones de despliegue en edge.
- **Idiomas**: las etiquetas estan en ingles y chino; no hay soporte multilingue en el sentido de modelos de lenguaje (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/IC-HF/rfdetr-large-objects-1024
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
