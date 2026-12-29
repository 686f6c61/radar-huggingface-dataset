# dronefreak/brackish-yolo26m

## Resumen

brackish-yolo26m es un detector de objetos YOLO26m afinado por el usuario dronefreak sobre el conjunto de datos Brackish Underwater, un corpus de imagenes submarinas con visibilidad variable. El modelo parte de Ultralytics/YOLO26 y se entrena con la receta del framework DetectionBench, orientado a tareas de vision por computador en entornos acuaticos salobres. Su proposito es detectar seis clases de fauna marina: cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar.

El modelo cuenta con 21,8 millones de parametros y un coste de computo de 75,4 GFLOPs a 640 px. Es relevante porque ofrece un rendimiento muy alto en el split de test del dataset declarado por el autor (mAP@50 de 98,74 % y mAP@50-95 de 85,93 %) con una latencia de 1,73 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER, lo que lo hace apto para inferencia en tiempo real en aplicaciones de monitorizacion marina.

Su disponibilidad es abierta bajo licencia AGPL-3.0, con pesos publicados en formato PyTorch y safetensors, e integrable directamente en el ecosistema Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector end-to-end sin NMS, familia Ultralytics) |
| Parametros totales | 21.838.332 (~21,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | bf16 (TensorRT); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y safetensors; libreria Ultralytics |
| Tarea | Deteccion de objetos (object-detection) |
| Resolucion de entrada | 640 px (entrenamiento y evaluacion) |
| FLOPs | 75,4 GFLOPs a 640 px |
| Latencia | 1,73 ms por imagen (579 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |
| Clases | crab, fish, jellyfish, shrimp, small_fish, starfish |

## Arquitectura y entrenamiento

El modelo es un YOLO26m de Ultralytics, afinado sobre el conjunto Brackish Underwater. La arquitectura YOLO26 emplea una cabeza end-to-end sin NMS (evaluada con `nms=False` en Ultralytics `val`), lo que reduce la latencia de postprocesado. El entrenamiento se realizo con la receta de DetectionBench: 500 epocas, paciencia de 100, batch de 32, resolucion de 640 px con escalado automatico, tasa de aprendizaje de 0,001 y semilla 0.

El dataset Brackish Underwater es propiedad de terceros (CC BY-SA 4.0) y se convirtio a formato YOLO mediante una exportacion de Roboflow; las imagenes estan prerredimensionadas a 1920x1080. Las categorias estan fuertemente desbalanceadas: crab (34,6 %) y small_fish (30,4 %) concentran cerca de dos tercios de las cajas anotadas, mientras que shrimp (1,46 %) y jellyfish (1,82 %) son clases raras. Aproximadamente el 15 % de las imagenes no contienen objetos anotados (marcos solo de fondo), lo cual forma parte del diseno de visibilidad variable del dataset. Toda la captura proviene de una unica camara fija situada a 9 metros de profundidad en el puente de Limfjord (Dinamarca).

## Capacidades

- Deteccion de objetos en imagenes submarinas para seis clases de fauna marina: cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar.
- Deteccion end-to-end sin postprocesado NMS (cabeza YOLO26 con `nms=False`).
- Inferencia en tiempo real a 640 px con latencia de milisegundos.
- Integracion directa con el ecosistema Ultralytics (`YOLO(...).predict`).
- Ejecucion acelerada con TensorRT en precision bf16.
- Evaluacion por clase y matriz de confusion incluida en la model card.
- Soporte de entrenamiento y validacion mediante DetectionBench.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multimodalidad texto-imagen; es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Monitorizacion de fauna marina en tiempo real: con 1,73 ms por imagen en TensorRT bf16, el modelo puede procesar flujo de video de una camara subacuatica y alertar de la presencia de especies concretas con latencia imperceptible en pantalla.
- Seguimiento de poblaciones de peces en estuarios salobres: las clases small_fish y fish permiten cuantificar densidad de peces en marcos de visibilidad variable, util en estudios ecologicos longitudinales.
- Investigacion en biologia marina: el modelo sirve como punto de partida para analisis automatico de grabaciones de camaras fijas, sustituyendo el etiquetado manual de miles de fotogramas.
- Deteccion de medusas y especies raras en zonas de riesgo: aunque jellyfish y shrimp estan infrarrepresentadas en entrenamiento, el modelo puede emplearse como filtro previo en sistemas de alerta temprana que requieran revision humana.
- Prototipado rapido con Ultralytics: al integrarse en tres lineas de codigo (`hf_hub_download` + `YOLO` + `predict`), es adecuado para validar pipelines de deteccion en entornos de investigacion.
- Despliegue en drones o plataformas con GPU consumer: la baja huella de parametros (21,9 M) y el coste de 75,4 GFLOPs lo hacen viable en hardware de gama media para misiones de inspeccion subacuatica.
- Benchmark base para comparar detectores en el zoo de Brackish: los resultados por clase y por familia (YOLOv8, YOLO11, YOLO26) permiten usar el modelo como linea base en experimentos comparativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset Brackish Underwater, a 640 px, evaluados en PyTorch con la funcion `val` de Ultralytics (`nms=False`):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 98,74 |
| mAP@50-95 (%) | 85,93 |
| Precision (%) | 98,74 |
| Recall (%) | 97,32 |
| Parametros | 21,9 M |
| FLOPs | 75,4 B @ 640 px |
| Latencia | 1,73 ms (579 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| crab | 99,50 | 95,53 |
| fish | 99,44 | 89,89 |
| jellyfish | 96,31 | 73,13 |
| shrimp | 99,47 | 79,23 |
| small_fish | 98,21 | 78,42 |
| starfish | 99,50 | 99,40 |

Comparativa dentro del zoo de Brackish Underwater (mismos datos, misma receta, latencias en TensorRT bf16 a 640 px):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,30 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,10 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,30 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| **YOLO26m** | **98,74** | **85,93** | **98,74** | **97,32** | **1,73** |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

Nota: la latencia mide solo la red neuronal; no incluye el postprocesado NMS (aplicable a YOLOv8 y YOLO11). La precision y el recall se calculan en la confianza de mejor F1. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; con 21,9 M de parametros y precision bf16, el peso ronda los 44 MB, por lo que el modelo cabe en GPUs muy modestas.
- GPU recomendadas por el autor: se midio en una RTX 4070 SUPER con TensorRT bf16. Para produccion en tiempo real se recomienda cualquier GPU NVIDIA con soporte TensorRT (RTX 3060/4070/4090, A10, L4, A100, H100).
- Compatibilidad con GPU consumer: si; por tamano (21,9 M de parametros) cabe en cualquier GPU consumer moderna, incluidas RTX de gama de entrada.
- Opciones de despliegue: Ultralytics (PyTorch), TensorRT (medido por el autor), y exportacion estandar de Ultralytics a ONNX, OpenVINO u otros formatos compatibles con el framework.
- Latencia y throughput estimados: 1,73 ms por imagen y 579 FPS (batch 1, TensorRT bf16, RTX 4070 SUPER, solo red).
- Para entrenamiento o ajuste fino adicional se recomienda GPU con al menos 8-12 GB de VRAM por el batch de 32 a 640 px, aunque el dato no esta documentado por el autor.

## Comparativa con modelos similares

Alternativas dentro del propio zoo de Brackish Underwater (misma receta y evaluacion), y por tanto la comparativa mas directamente comparable:

| Modelo | Parametros | Contexto / resolucion | mAP@50-95 (%) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26m (este) | 21,9 M | 640 px | 85,93 | 1,73 | AGPL-3.0 | Hugging Face |
| YOLOv8s | no disponible | 640 px | 85,65 | 0,79 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLO11x | no disponible | 640 px | 86,30 | 4,32 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLO26s | no disponible | 640 px | 85,77 | 0,86 | AGPL-3.0 | Hugging Face |

Observaciones: YOLO26m queda en un punto intermedio del zoo: por debajo de YOLO11x y YOLOv8m en mAP@50-95, pero bastante mas rapido que YOLO11x (1,73 ms frente a 4,32 ms) y con mejor precision que YOLOv8m. No se dispone de datos comparativos con detectores de otras familias (por ejemplo, DETR o modelos de vision generalistas) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio severo: todos los datos provienen de una unica camara fija a 9 metros de profundidad en el puente de Limfjord (Dinamarca, agua salobre). La generalizacion a otras camaras, localizaciones o tipos de agua (marina o dulce) no esta probada.
- Desbalance de clases: crab (34,6 %) y small_fish (30,4 %) dominan las anotaciones; shrimp (1,46 %) y jellyfish (1,82 %) son clases raras, por lo que las metricas en clases minoritarias se calculan sobre pocos ejemplos y pueden ser fragiles (jellyfish obtiene 73,13 % en mAP@50-95, notablemente inferior al resto).
- Aproximadamente el 15 % de las imagenes no tienen objetos anotados; el modelo puede estar sesgado a predecir cajas en presencia de objetos genuinamente ausentes.
- Procedencia en dos saltos: el dataset fue convertido a formato YOLO mediante una exportacion de Roboflow, no directamente desde la fuente original, y las imagenes fueron prerredimensionadas a 1920x1080.
- Riesgo de alucinacion/sobredeteccion: como cualquier detector afinado con conjuntos pequenos y desbalanceados, puede generar falsos positivos en condiciones de visibilidad fuera de distribucion.
- Licencia AGPL-3.0: cualquier uso en red del modelo puede obligar a publicar el codigo fuente derivado; comprobar implicaciones para uso comercial.
- El dataset original tiene licencia CC BY-SA 4.0 (atribucion y compartir-igual), lo que debe verificarse en caso de redistribucion de datos o modelos derivados.
- Los valores de precision y recall corresponden a la confianza de mejor F1 en el split de test; en produccion con umbrales distintos pueden variar.
- Las metricas se midieron en PyTorch, no sobre el motor bf16, por lo que puede haber pequenas diferencias de exactitud al desplegar en TensorRT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26m
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLO26: https://arxiv.org/abs/2606.03748
- Paper Brackish (Pedersen et al., CVPR Workshops 2019): no disponible como enlace directo en la informacion proporcionada
