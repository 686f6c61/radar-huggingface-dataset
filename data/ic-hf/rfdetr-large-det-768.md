# IC-HF/rfdetr-large-det-768

## Resumen

RF-DETR-Large 讲师检测 ONNX es un modelo de deteccion de objetos derivado de Roboflow RF-DETR-Large y ajustado para una tarea muy concreta: localizar y delimitar en una imagen a la persona que esta hablando en ese momento (el "ponente activo"). Lo publica el usuario IC-HF en Hugging Face como un unico archivo ONNX de 123,78 MiB, con entrada fija de 768x768, y con un ejemplo minimo de inferencia que solo requiere `onnxruntime`, `opencv-python` y `numpy`.

El modelo resuelve un problema de vision aplicada: distinguir al hablante activo del resto de personas presentes en la escena y devolver una unica caja (Top-1) con su puntuacion de confianza. Su relevancia practica esta en que elimina la dependencia de frameworks de entrenamiento en produccion y ofrece una latencia de 10,4 ms en una GPU L40 con FP32, con metricas de validacion de AP@50 = 98,62% y AP@50:95 = 77,01% sobre 1.500 imagenes.

Al estar basado en RF-DETR (un detector DETR con backbone DINOv2), hereda una arquitectura transformer de deteccion sin NMS, pero su ambito es de un solo concepto: no es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector transformer tipo DETR, sin NMS) |
| Parametros totales | no disponible (peso ONNX de 123,78 MiB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 768x768) |
| Tipos de cuantizacion | FP32 (unico formato publicado; no se ofrecen variantes INT8/FP16) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT (repositorio); pesos derivados de RF-DETR-Large bajo Apache-2.0 |
| Formato de pesos | ONNX (Opset-17), un unico archivo `speaker_rfdetr_l_768_v2.onnx` |

## Arquitectura y entrenamiento

El modelo es un RF-DETR-Large, es decir, un detector de objetos basado en transformer (familia DETR) con backbone DINOv2, exportado a ONNX Opset-17 en precision FP32. La entrada es un tensor `input` de forma `[1, 3, 768, 768]` en `float32`, RGB, normalizado con media y desviacion de ImageNet y en formato NCHW. La salida consta de dos tensores: `dets` de forma `[1, 300, 4]` con cajas normalizadas `[cx, cy, w, h]` en `[0, 1]`, y `labels` de forma `[1, 300, 3]` con logits crudos, donde la columna 0 corresponde al ponente activo, la columna 1 es auxiliar y la columna 2 es fondo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector). El autor indica que el modelo se ha ajustado a partir de Roboflow RF-DETR-Large para la tarea de deteccion de ponente activo. El preprocesado es relevante y no trivial: se exige un redimensionado cuadrado directo con interpolacion bilineal (sin letterbox), conversion BGR a RGB, division por 255 y normalizacion con `mean = [0.485, 0.456, 0.406]` y `std = [0.229, 0.224, 0.225]`. En postprocesado se aplica sigmoide a `labels[0, :, 0]`, se toma el maximo (Top-1, sin NMS) y se reescala la caja a las dimensiones de la imagen original.

## Capacidades

- Deteccion de objetos de una sola clase: localiza al ponente activo en una imagen y devuelve una unica caja delimitadora (Top-1) con su puntuacion de confianza.
- Discriminacion entre hablante activo y personas no hablantes presentes en la escena.
- Deteccion sobre imagenes degradadas: el autor reporta metricas en un conjunto "Test Set B - Degraded" con precision cercana a la del conjunto limpio.
- Inferencia sin NMS: la salida ya viene ordenada por confianza, lo que simplifica el postprocesado.
- Ejecucion con ONNX Runtime en CPU o GPU (requiere `onnxruntime-gpu` para CUDA).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo "thinking", vision generativa ni audio.

## Casos de uso

- Deteccion automatica del ponente en grabaciones de clase o conferencias: el modelo recibe cada fotograma y devuelve la caja del hablante activo, lo que permite generar recortes o seguimiento de camara centrados en quien habla sin intervencion manual.
- Sistemas de videoconferencia con encuadre inteligente: integrar la inferencia por fotograma (10,4 ms en L40) para reencuadrar dinamicamente la vista principal hacia el participante que esta interviniendo.
- Indexacion y etiquetado de material audiovisual docente: procesar lotes de imagenes clave para anotar quien aparece hablando en cada momento y construir metadatos de busqueda o resumenes.
- Control de calidad de grabaciones: detectar fotogramas en los que no hay ningun ponente activo (por debajo del umbral) para marcar pausas, cortes o incidencias tecnicas.
- Automatizacion de montaje de video educativo: usar la caja Top-1 para aplicar recortes o transiciones hacia el hablante en pipelines de edicion automatica.
- Analisis de participacion en aulas o reuniones: contar cuantas veces y durante cuanto tiempo aparece cada persona como ponente activo a lo largo de una secuencia de imagenes.
- Despliegue en entornos sin framework de entrenamiento: al ser un unico ONNX con dependencias minimas (`onnxruntime`, `opencv-python`, `numpy`), se puede empaquetar en contenedores ligeros o en dispositivos con ONNX Runtime.

## Benchmarks y rendimiento

Metricas de evaluacion reportadas por el autor:

| Metrica | Valor |
|---|---|
| AP@50 (validacion, 1.500 imagenes) | 98,62% |
| AP@50:95 (validacion, 1.500 imagenes) | 77,01% |
| Latencia (L40 CUDA, FP32) | 10,4 ms |

Rendimiento por umbral de confianza (Top-1):

| Preset | Umbral | Validacion (900 pos / 600 neg): Acc · Pos Hit · Neg FP | Test A (406 pos / 266 neg): Acc · Pos Hit · Neg FP | Test B degradado (406 pos / 266 neg): Acc · Pos Hit · Neg FP |
|---|---:|---|---|---|
| low_miss | 0,30 | 97,87% · 98,56% (887/900) · 3,17% | 97,02% · 97,29% (395/406) · 3,38% | 96,73% · 97,54% (396/406) · 4,51% |
| balanced (por defecto) | 0,35 | 97,87% · 98,33% (885/900) · 2,83% | 97,17% · 97,04% (394/406) · 2,63% | 96,73% · 97,04% (394/406) · 3,76% |
| low_false_alarm | 0,40 | 97,53% · 97,67% (879/900) · 2,67% | 97,17% · 97,04% (394/406) · 2,63% | 96,58% · 96,55% (392/406) · 3,38% |
| strict | 0,50 | 97,20% · 96,78% (871/900) · 2,17% | 96,43% · 95,57% (388/406) · 2,26% | 96,28% · 95,07% (386/406) · 1,88% |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso ONNX ocupa 123,78 MiB en FP32 y la entrada es de 768x768, por lo que el consumo de memoria es reducido (del orden de unos cientos de MiB incluyendo activaciones).
- GPU recomendadas: el autor reporta 10,4 ms en una NVIDIA L40 con CUDA en FP32. Por tamano, cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100, L40).
- Cabe en GPU consumer: si, dado el tamano del peso y la entrada fija de 768x768.
- Opciones de despliegue: ONNX Runtime (CPU con `CPUExecutionProvider`, GPU con `onnxruntime-gpu`). El autor proporciona un script `infer_example.py` con opciones `--self-test`, `--image`, `--save-vis`, `--device` y `--thr`.
- Latencia y throughput estimados: 10,4 ms por imagen en L40 CUDA FP32 (unos 96 fotogramas por segundo en ese hardware, segun el dato del autor). No se reportan cifras para CPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Contexto/Clase | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR-Large 讲师检测 ONNX (este) | Detector DETR especializado | 768x768 fija | 1 clase (ponente activo) | MIT (repo) / Apache-2.0 (upstream) | ONNX en Hugging Face |
| Roboflow RF-DETR-Large | Detector DETR generalista | configurable | multi-clase (COCO y otros) | Apache-2.0 | GitHub de Roboflow |
| Otros detectores ONNX de una clase (p. ej. YOLO fine-tuned) | Detector CNN | configurable | 1 clase | variable | amplia disponibilidad |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. Frente al RF-DETR-Large original, este modelo reduce el ambito a una unica clase y fija la resolucion de entrada, a cambio de un peso ONNX autocontenido y metricas especificas de la tarea.

## Limitaciones y advertencias

- Ambito muy restringido: solo detecta la clase "ponente activo" y devuelve Top-1; no sirve como detector general de personas ni de objetos.
- Dependencia de umbral: el equilibrio entre falsos negativos y falsos positivos depende del umbral elegido (0,30 a 0,50 segun preset); en el preset por defecto (0,35) hay un 2,83% de falsos positivos sobre negativos en validacion.
- Sensibilidad al preprocesado: exige redimensionado cuadrado directo sin letterbox y normalizacion ImageNet exacta; desviarse de ese pipeline degrada las metricas.
- No dispone de informacion sobre sesgos: no se documentan sesgos de genero, edad, tono de piel ni condiciones de iluminacion.
- Riesgo de alucinacion en el sentido de falsos positivos: en imagenes sin hablante activo puede devolver una caja con confianza superior al umbral, segun indican los porcentajes de Neg FP reportados.
- Licencia: el repositorio es MIT, pero los pesos derivan de RF-DETR-Large bajo Apache-2.0; al redistribuir hay que conservar `NOTICE` y `LICENSES/APACHE-2.0.txt`.
- Sin datos de entrenamiento publicados: no se conoce el dataset, el numero de imagenes ni el proceso de ajuste, lo que dificulta evaluar su generalizacion fuera del dominio del autor.
- No se ofrecen variantes cuantizadas (INT8, FP16) ni versiones para otros tamanos de entrada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IC-HF/rfdetr-large-det-768
- Repositorio upstream RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
