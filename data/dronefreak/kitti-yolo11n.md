# dronefreak/kitti-yolo11n

## Resumen

`dronefreak/kitti-yolo11n` es un modelo de deteccion de objetos obtenido mediante ajuste fino (*fine-tuning*) de YOLO11n de Ultralytics sobre el conjunto de datos KITTI, orientado a escenas de trafico urbano y a sistemas avanzados de asistencia a la conduccion (ADAS). Lo publica el usuario `dronefreak` dentro de su proyecto DetectionBench, que agrupa una familia de detectores YOLO reentrenados con la misma receta sobre KITTI para permitir comparaciones homogeneas.

El modelo es una red convolucional de deteccion en una sola etapa, muy ligera: 2,6 millones de parametros y 26,4 GFLOPs a 1280 px de resolucion de entrada. Detecta ocho clases de KITTI (coche, ciclista, miscelaneo, peaton, persona sentada, tranvia, camion y furgoneta) y esta pensado para entornos con restricciones de computo, como sistemas embebidos o vehiculos.

Su relevancia practica radica en que ofrece un punto de partida ya entrenado y evaluado sobre KITTI con metricas publicadas (mAP@50 de 38,77 %), lo que ahorra el coste de entrenar desde cero. No obstante, la licencia del conjunto de datos (CC BY-NC-SA 3.0) limita el uso comercial del modelo resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector convolucional en una etapa, familia YOLO11 de Ultralytics) |
| Parametros totales | 2.606.776 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | agpl-3.0 (codigo/modelo); el dataset KITTI es CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors (metadatos del Hub) y `best.pt` (PyTorch, usado en el quick start) |

## Arquitectura y entrenamiento

El modelo parte de YOLO11n de Ultralytics, un detector de objetos convolucional de una sola etapa que predice cajas delimitadoras y clases en una pasada. No se ha publicado articulo oficial de YOLO11 por parte de Ultralytics; la model card cita como referencia el analisis independiente de Khanam y Hussain (arXiv:2410.17725). El modelo consume imagenes de ~1242x375 px (relacion de aspecto ~3,3:1) y se evalua a 1280 px.

El ajuste fino se realizo con DetectionBench sobre el split de entrenamiento de KITTI (3.712 imagenes) y se valido sobre el split valid (3.769 imagenes), siguiendo la convencion de la literatura de deteccion en KITTI (split 3DOP de Chen et al. 2015). El entrenamiento duro un maximo de 100 epocas, con parada temprana en la epoca 43 y paciencia 20, batch automatico, resolucion de 1280 px, optimizador AdamW con learning rate 0,001 y semilla 0. No se menciona uso de RLHF/DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes de escenas de trafico, con cajas delimitadoras y etiquetas de clase.
- Ocho clases de KITTI: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en una sola pasada con la libreria Ultralytics (`YOLO.predict`).
- Funciona a resoluciones altas (1280 px), adecuado para objetos pequenos y lejanos.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).
- No dispone de modo de razonamiento (thinking) ni de vision-lenguaje; unicamente vision por computador.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas ADAS: el modelo puede ejecutarse sobre fotogramas de camara para localizar coches, peatones y ciclistas, gracias a su bajo coste computacional (26,4 GFLOPs a 1280 px) que permite inferencia en tiempo real en hardware modesto.
- Prototipado rapido de pipelines de conduccion autonoma: sirve como baseline preentrenado sobre KITTI para validar arquitecturas de percepcion antes de invertir en entrenamientos mayores.
- Analisis de trafico urbano en imagenes de camaras fijas: puede detectar y contar vehiculos, tranvias y furgonetas en secuencias de video para estudios de congestion.
- Investigacion academica en deteccion sobre KITTI: al compartir receta y evaluacion con el resto del zoo de DetectionBench, permite comparar familias YOLO de forma homogenea.
- Sistemas embebidos y edge computing: con 2,6 M de parametros, el modelo cabe en dispositivos con poca memoria y puede desplegarse en plataformas con GPU integrada o CPU.
- Generacion de etiquetas preliminares (pseudoetiquetado): las detecciones del modelo pueden usarse para preanotar imagenes de trafico y acelerar la creacion de nuevos conjuntos de datos.
- Demostraciones y prototipos de vision en vehiculo: la model card incluye un video de demostracion sobre secuencias de tracking de KITTI, util para validar visualmente el comportamiento antes de integrar en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split valid de KITTI a 1280 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). Todos los valores estan marcados como no verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 38,77 % |
| mAP@50-95 | 23,97 % |
| Precision | 52,84 % |
| Recall | 40,19 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,53 | 67,3 |
| Pedestrian | 58,64 | 27,81 |
| Truck | 44,22 | 28,73 |
| Cyclist | 43,88 | 25,04 |
| Van | 37,83 | 25,34 |
| Tram | 21,32 | 11,5 |
| Misc | 9,56 | 4,77 |
| Person_sitting | 4,19 | 1,28 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,6 M de parametros y 26,4 GFLOPs a 1280 px, el modelo es muy ligero y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual.
- Opciones de despliegue: libreria Ultralytics (PyTorch), exportacion a formatos como ONNX o TensorRT (soportados por Ultralytics, no detallados en la model card); no se menciona vLLM, llama.cpp ni Ollama, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

El autor publica un zoo de modelos KITTI entrenados con la misma receta, lo que permite comparar directamente:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 |
| YOLO11n (este modelo) | 38,77 | 23,97 | 52,84 | 40,19 |

YOLO11n obtiene el mAP@50 mas bajo del zoo, pero a cambio es el modelo mas ligero (2,6 M de parametros). Las alternativas de la misma categoria (modelos `n` de otras familias, como YOLOv8n, YOLOv9t o YOLO26n) logran mAP@50 entre 40,11 y 42,54, a costa de mayor tamano. No se dispone de comparativas con modelos fuera de este zoo.

## Limitaciones y advertencias

- Sesgo de clases: `Car` representa el 70,8 % de todas las cajas del dataset, mientras que `Person_sitting` solo tiene 222 instancias (0,5 %) en 7.481 imagenes; sus metricas por clase deben interpretarse con cautela.
- Riesgo de alucinacion/falsos positivos: precision y recall moderados (52,84 % y 40,19 %) implican tanto detecciones erroneas como objetos no detectados, especialmente en clases minoritarias.
- Limitacion de contexto/resolucion: las imagenes de KITTI tienen una relacion de aspecto inusual (~3,3:1), por lo que el relleno cuadrado en entrenamiento e inferencia desperdicia resolucion efectiva.
- Tamano de dataset reducido: solo 3.712 imagenes de entrenamiento, lo que explica unos resultados absolutos modestos.
- Restriccion de licencia: el modelo se publica bajo AGPL-3.0, pero el dataset KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike), lo que se aplica a cualquier modelo entrenado con el; no es apto para uso comercial sin revisar la licencia.
- Sin etiquetas oficiales de test: KITTI no tiene ground truth publico para su conjunto de test, por lo que todas las metricas se calculan sobre el split valid.
- Demo no verificada: el video de demostracion usa secuencias de tracking no etiquetadas y las cajas mostradas son predicciones sin comprobar contra ground truth.
- Metricas no verificadas: los resultados del model-index estan marcados como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11n
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia YOLOv11 (Khanam y Hussain): https://arxiv.org/abs/2410.17725
- Paper original de KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
