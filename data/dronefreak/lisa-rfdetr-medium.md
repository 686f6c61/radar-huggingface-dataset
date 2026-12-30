# dronefreak/lisa-rfdetr-medium

## Resumen

`dronefreak/lisa-rfdetr-medium` es un modelo de deteccion de objetos especializado en semaforos de trafico, obtenido mediante fine-tuning de `Roboflow/rf-detr-medium` sobre el dataset LISA Traffic Lights (recuento de parametros reportado por el autor: 33,7 M). Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, un banco de pruebas que aplica una receta comun de entrenamiento y evaluacion a varias familias de detectores.

El modelo resuelve la deteccion y clasificacion de estados de semaforo en siete clases (`go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning`, `warningLeft`), un componente habitual en sistemas de ayuda a la conduccion (ADAS) y conduccion autonoma. Su relevancia practica esta en la latencia: 2,21 ms por imagen (453 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER a 576 px, sin necesidad de NMS.

Es un modelo de vision pura, no un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. La ficha se centra, por tanto, en deteccion de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (Real-Time Detection Transformer, DETR con backbone DINOv2) |
| Parametros totales | 33,7 M (dato declarado por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 576 px en evaluacion) |
| Tipos de cuantizacion | No disponible; la evaluacion de latencia usa TensorRT bf16 y la de precision, PyTorch |
| Idiomas soportados | No disponibles (no aplica: modelo de vision) |
| Licencia | Apache-2.0 (pesos del modelo); el dataset LISA Traffic Lights es CC BY-NC-SA 4.0 (no comercial) |
| Formato de pesos | `.pth` (PyTorch, `checkpoint_best_total.pth`); el repo tiene 0,3 GB |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer (DETR) de la familia Real-Time Detection Transformer desarrollada por Roboflow, con backbone DINOv2 y deteccion en una sola pasada sin NMS. La variante Medium parte de los pesos preentrenados `Roboflow/rf-detr-medium` y se ajusta al dataset LISA Traffic Lights mediante DetectionBench.

El entrenamiento declarado en la model card es: 500 epocas maximas (detenido en la epoca 103), paciencia 100, batch 4, resolucion 576 px, optimizador AdamW con `lr = 1e-4` y semilla 42. No se detalla el numero total de tokens ni la composicion exacta del dataset mas alla de su origen en el dataset LISA Traffic Lights de `dronefreak`. No se reporta uso de RLHF ni DPO (no aplica a un detector). La innovacion destacable es el coste computacional muy bajo: 2,21 ms por imagen en red neuronal pura, sin postprocesado NMS.

## Capacidades

- Deteccion de objetos en imagenes con bounding boxes y clase, en pipeline `object-detection`.
- Clasificacion de semaforos en 7 clases: `go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning`, `warningLeft`.
- Inferencia en tiempo real: 453 FPS reportados en TensorRT bf16 (batch 1, RTX 4070 SUPER, solo red).
- Predicciones sin NMS (end-to-end, propio de DETR).
- Integracion mediante la libreria `rfdetr` con `model.predict(image, threshold=...)`.
- Capacidades multilingues: no aplica (modelo de vision).
- Tool calling / function calling: no aplica.
- Agentes y razonamiento multi-paso: no aplica.

## Casos de uso

- **ADAS en vehiculo**: deteccion en tiempo real de estado del semaforo (alto, precaucion, sigue) a partir de camara frontal. Los 2,21 ms por imagen a 453 FPS y la ausencia de NMS permiten integrarlo en bucle de control con presupuesto de latencia muy ajustado.
- **Sistemas de frenado de emergencia a baja velocidad**: la clase `stop` alcanza 63,34 mAP@50 y la precision general es 69,37 %, suficiente para disparar avisos de alto en el carril propio.
- **Grabacion y analisis de flota (dashcam)**: procesado offline de videos de conduccion para etiquetar semaforos encontrados y auditar incidentes; el modelo es lo bastante rapido para procesar flotas enteras en tarjetas consumer.
- **Generacion de datos sinteticos o etiquetado asistido**: pre-etiquetado de imagenes de semaforos con `threshold` configurable para revisar manualmente solo las detecciones con confianza baja.
- **Pruebas de percepcion en simuladores y bancos de pruebas**: validar pipelines de vision antes de pasar a modelos mas grandes; la API `rfdetr.RFDETRMedium` permite sustituir el detector en pruebas A/B.
- **Monitorizacion de cruces en camaras fijas (no critica)**: conteo de semaforos visibles y estado a partir de imagenes a 576 px, siempre que las condiciones de instalacion se parezcan a las del dataset de San Diego.

## Benchmarks y rendimiento

Resultados declarados por el autor (splits de test de LISA Traffic Lights, 576 px, metrica Supervision, PyTorch; no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 33,01 |
| mAP@50-95 | 14,12 |
| Precision (mejor F1, IoU 0,5) | 69,37 |
| Recall (mejor F1, IoU 0,5) | 58,28 |

Comparativa del zoo LISA Traffic Lights (test split, datos declarados):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **RF-DETR Medium (este)** | **33,01** | **14,12** | **69,37** | **58,28** | **2,21** |
| RF-DETR Small | 32,7 | 15,11 | 69,7 | 53,9 | 1,62 |
| YOLO26m | 29,08 | 13,68 | 43,79 | 29,71 | 1,73 |
| YOLO26x | 28,92 | 14,09 | 43,59 | 26,96 | 4,31 |
| RF-DETR Nano | 27,47 | 12,16 | 74,96 | 52,57 | 1,20 |
| YOLO26l | 27,28 | 13,54 | 41,42 | 27,99 | 2,23 |
| YOLO26s | 26,91 | 12,82 | 42,47 | 26,43 | 0,85 |
| YOLO11x | 26,4 | 13,09 | 53,98 | 24,38 | 4,32 |
| YOLOv8m | 25,07 | 11,91 | 38,16 | 25,15 | 1,93 |
| YOLO26n | 23,74 | 10,57 | 37,23 | 25,7 | 0,53 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| go | 65,38 | 32,49 |
| goForward | 0,0 | 0,0 |
| goLeft | 16,93 | 5,68 |
| stop | 63,34 | 23,78 |
| stopLeft | 15,85 | 6,68 |
| warning | 53,7 | 25,46 |
| warningLeft | 15,88 | 4,73 |

## Requisitos de hardware

- El autor no publica requisitos de VRAM. El repo ocupa 0,3 GB y el recuento de parametros declarado es de 33,7 M; con pesos en bf16 el modelo cabe ampliamente en cualquier GPU consumer moderna.
- Latencia medida por el autor: 2,21 ms/imagen (453 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, a 576 px, solo red.
- GPU recomendadas: cualquier RTX 30/40/50 de escritorio o portatil; tambien GPU de datacenter (A100, H100) si se busca throughput masivo de video.
- Caba en GPU consumer: si, el autor mide directamente sobre una RTX 4070 SUPER. No hay datos para GPUs integradas ni CPU.
- Opciones de despliegue: libreria `rfdetr` (PyTorch) con `RFDETRMedium`; el autor usa exportacion a TensorRT bf16 para la medicion de latencia. No se documenta soporte de llama.cpp, Ollama ni TGI (no aplica).
- Throughput estimado: 453 FPS (solo red, batch 1) en el hardware citado.

## Comparativa con modelos similares

| Modelo | Params | Contexto | mAP@50 (LISA) | Licencia de pesos | Disponibilidad |
|---|---:|---|---:|---|---|
| RF-DETR Medium (este) | 33,7 M | No aplica | 33,01 | Apache-2.0 (dataset CC BY-NC-SA 4.0) | Hugging Face via `rfdetr` |
| RF-DETR Small | No disponible | No aplica | 32,7 | No disponible en esta ficha | Zoo LISA de `dronefreak` |
| YOLO26m | No disponible | No aplica | 29,08 | No disponible en esta ficha | Zoo LISA de `dronefreak` |
| YOLO11x | No disponible | No aplica | 26,4 | No disponible en esta ficha | Zoo LISA de `dronefreak` |

La comparativa con modelos de proposito general fuera del zoo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia del dataset**: LISA Traffic Lights es CC BY-NC-SA 4.0 (no comercial, share-alike). El autor advierte que esta restriccion aplica a cualquier modelo entrenado con ese dataset, aunque los pesos se publiquen como Apache-2.0. Verificar antes de uso comercial.
- **Clases raras**: `goForward` (0,0 mAP@50), `goLeft` (16,93), `stopLeft` (15,85) y `warningLeft` (15,88) tienen muy pocos ejemplos y precision baja; el resto de la zoo tambien falla en ellas.
- **Fuga entre splits**: al tratarse de video de dashcam, hay fotogramas consecutivos casi identicos en train y test; el rendimiento en escenas nuevas puede ser inferior al reportado.
- **Dominio limitado**: entrenado y evaluado solo en secuencias de San Diego (Pacific Beach y La Jolla), dia y noche. No se ha probado con otros tipos de semaforo, trazados de carretera ni camaras.
- **Objetos pequenos y lejanos**: deteccion poco fiable, como es habitual en deteccion de objetos pequenos.
- **Riesgo de falsos positivos**: precision 69,37 % y recall 58,28 % en el punto de maximo F1; insuficiente para decisiones de seguridad sin fusion con otros sensores.
- **No verificado**: todos los resultados del model-index figuran con `verified: false`.
- **Sin capacidades de texto ni linguistica**: no es un LLM; no generar respuestas a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/lisa-rfdetr-medium
- Dataset: https://huggingface.co/datasets/dronefreak/LISA-Traffic-Lights
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
