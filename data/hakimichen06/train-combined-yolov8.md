# hakimichen06/train-combined-yolov8

## Resumen

Train Combined YOLOv8n es un modelo de deteccion de objetos de una sola clase (tren) obtenido mediante fine-tuning de `yolov8n.pt`, el checkpoint nano de YOLOv8 preentrenado en COCO y distribuido por Ultralytics. Lo publica el usuario hakimichen06 en Hugging Face bajo licencia AGPL-3.0 y esta pensado como detector frontal para un pipeline de vision en estaciones ferroviarias: video a cajas 2D, de ahi a trayectoria y estimacion de distancia y velocidad.

El modelo parte de la arquitectura YOLOv8 en su variante nano (CSPDarknet como backbone, cuello PAN-FPN y cabeza de deteccion ancor-free con asignacion dinamica de etiquetas), reentrenada sobre un conjunto combinado de 1.426 imagenes de dos fuentes (Train Detector y Train.v1i) con una unica clase `train`. En validacion alcanza mAP50 de 0,849, mAP50-95 de 0,644, precision de 0,881 y recall de 0,794.

Su relevancia es acotada y practica: no es un modelo generalista sino un detector de dominio especifico, muy ligero y rapido, util para prototipos de monitorizacion ferroviaria o para desplegar en hardware modesto. El repositorio ocupa 0,0 GB en el momento de la consulta, lo que sugiere que los pesos no estan subidos o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (CNN, backbone CSPDarknet, cuello PAN-FPN, cabeza de deteccion ancor-free) |
| Parametros totales | no disponible (la variante YOLOv8n ronda 3,2 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato nativo PyTorch `.pt`; exportable a ONNX, TensorRT y otros segun Ultralytics, no documentado por el autor) |
| Idiomas soportados | no aplica (deteccion visual; la model card esta redactada en chino) |
| Licencia | AGPL-3.0 (heredada de Ultralytics YOLOv8) |
| Formato de pesos | PyTorch `.pt` (`best.pt`) |
| Tarea | Deteccion de objetos, 1 clase (`train`) |
| Tamano del repositorio | 0,0 GB |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

Se trata de un fine-tuning estandar de YOLOv8n sobre un dataset propio de una sola clase. La arquitectura es la de YOLOv8: extractor convolucional con bloques C2f, cuello de agregacion multi-escala tipo PAN-FPN y cabeza desacoplada que predice simultaneamente clases y cajas mediante asignacion dinamica de etiquetas (task-aligned assigner). No hay innovaciones arquitectonicas propias del autor; el valor esta en el ajuste al dominio ferroviario.

El entrenamiento parte de los pesos COCO de `yolov8n.pt` y usa un conjunto combinado de 1.426 imagenes procedentes de dos fuentes: Train Detector (con licencia CC BY 4.0 segun la model card) y Train.v1i. No se documentan hiperparametros, numero de epocas, resolucion de entrada, aumentos de datos ni si hubo congelacion de capas. Tampoco se indica la particion train/val/test ni el metodo de validacion empleado para obtener las metricas reportadas.

## Capacidades

- Deteccion de objetos de una unica clase: localiza trenes en imagenes y devuelve cajas delimitadoras con su confianza (clase 0 = `train`).
- Inferencia sobre imagen suelta mediante la API de Ultralytics: `model("imagen.jpg")`.
- Procesamiento de video frame a frame, apto para integrarse en pipelines de vision en tiempo real.
- Punto de partida para estimacion de trayectoria, distancia y velocidad cuando se combina con calibracion de camara y seguimiento multiobjeto (no incluido en el modelo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un detector visual.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Deteccion de trenes en estaciones: el modelo identifica la presencia y posicion de un tren en cada fotograma de una camara fija, sirviendo de entrada al sistema de seguimiento descrito por el autor (video a caja 2D a trayectoria a distancia y velocidad).
- Monitorizacion de andenes y zonas de riesgo: al detectar la caja del tren se pueden definir regiones de peligro y disparar avisos cuando el vehiculo entra en ellas.
- Prototipado rapido de sistemas de vision ferroviaria: su tamano reducido permite iterar en local sin GPU dedicada antes de invertir en un modelo mayor.
- Control de aforo y logistica de patio: conteo de trenes presentes en una imagen o secuencia para inventario de material rodante en depositos.
- Despliegue en dispositivos de borde: por su naturaleza nano puede ejecutarse en mini-PC, Jetson o Raspberry Pi con aceleracion adecuada para tareas de vigilancia de bajo coste.
- Etiquetado asistido: usar el detector para preanotar nuevas imagenes y acelerar la construccion de un dataset mayor antes de reentrenar.
- Integracion en pipelines de analitica de video: exportar a ONNX o TensorRT y encadenar con un tracker (por ejemplo ByteTrack) para generar metricas de trafico ferroviario.

## Benchmarks y rendimiento

Metricas reportadas por el autor en el conjunto de validacion:

| Metrica | Valor |
|---|---|
| mAP50 | 0,849 |
| mAP50-95 | 0,644 |
| Precision (P) | 0,881 |
| Recall (R) | 0,794 |

No se han publicado resultados comparativos con otros modelos ni detalles sobre el conjunto de validacion (tamano, composicion, resolucion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB para un modelo nano en FP32; no cuantificada por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; tambien funciona en CPU para imagenes sueltas.
- Cabe holgadamente en GPU consumer e incluso en dispositivos embebidos (Jetson Nano o superior) tras exportar a ONNX o TensorRT.
- Opciones de despliegue: Ultralytics Python (`ultralytics`), exportacion a ONNX, TensorRT, OpenVINO y TFLite segun el soporte estandar de la libreria; no se documenta integracion con vLLM, llama.cpp ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la resolucion de entrada y el backend de exportacion.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Train Combined YOLOv8n | no disponible (variante nano) | 1 (train) | 0,849 | AGPL-3.0 | Hugging Face |
| YOLOv8n COCO (Ultralytics) | ~3,2 M | 80 | ~0,37 (COCO val) | AGPL-3.0 | Ampliamente disponible |
| YOLOv8s COCO (Ultralytics) | ~11,2 M | 80 | ~0,45 (COCO val) | AGPL-3.0 | Ampliamente disponible |

La comparacion directa no es homogenea: el modelo del autor esta especializado en una clase y evaluado en su propio conjunto, mientras que los checkpoints COCO se miden sobre 80 clases. Los datos de los modelos COCO son de referencia general y no se han verificado en esta ficha; no se dispone de comparativas con otros detectores especificos de trenes.

## Limitaciones y advertencias

- Entrenado con solo 1.426 imagenes y una unica clase: la generalizacion a condiciones de iluminacion, clima, angulos de camara o tipos de tren no representados en el dataset es incierta.
- No se documenta la composicion ni el origen exacto de las imagenes de validacion, por lo que las metricas pueden estar sesgadas por solapamiento con el entrenamiento.
- Riesgo de falsos negativos en escenas con oclusion, trenes parcialmente visibles o a gran distancia; el recall de 0,794 indica que aproximadamente uno de cada cinco objetos reales puede no detectarse.
- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el codigo fuente derivado; conviene revisar las implicaciones antes de un despliegue comercial cerrado.
- No hay informacion sobre sesgos demograficos o geograficos, pero al ser un detector de un objeto industrial el riesgo principal es de dominio (ferrocarriles de un pais o tipo de tren concretos).
- El repositorio figura con 0,0 GB, por lo que debe verificarse que los pesos `best.pt` estan realmente disponibles antes de integrarlo en produccion.
- Sin garantias de mantenimiento ni soporte por parte del autor; es un modelo de un unico contribuidor con cero descargas en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hakimichen06/train-combined-yolov8
- Ultralytics YOLOv8 (documentacion y repositorio base): https://github.com/ultralytics/ultralytics
- Ultralytics (documentacion oficial): https://docs.ultralytics.com
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
