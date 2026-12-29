# dronefreak/brackish-yolo11x

## Resumen
brackish-yolo11x es un modelo de deteccion de objetos basado en YOLO11x de Ultralytics, afinado por el usuario dronefreak sobre el dataset Brackish Underwater de imagenes submarinas en agua salobre. El modelo detecta seis clases de fauna marina (cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar) en imagenes de 640 px capturadas en un entorno de visibilidad variable. La arquitectura es la de YOLO11x, un detector de una sola etapa con 56,97 M de parametros y 196,0 GFLOPs por inferencia a 640 px. El modelo se publica con licencia AGPL-3.0 y pesos en safetensors y PyTorch (.pt), con un tamano de repositorio de 0,2 GB.

El modelo es relevante para la investigacion en biologia marina porque el dataset Brackish es una referencia con condiciones de visibilidad variable y el zoo de modelos publica resultados comparativos entre familias (YOLOv8, YOLO11 y YOLO26) bajo la misma receta de entrenamiento. El ajuste fino se realizo con DetectionBench, un marco de evaluacion reproducible del propio autor. La ventana de contexto no aplica: es un modelo de vision por computador, no un modelo de lenguaje, y no tiene idiomas ni capacidades de generacion de texto. Los metadatos del Hub indican 349 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (detector de objetos de una sola etapa, familia Ultralytics YOLO11) |
| Parametros totales | 56.974.210 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors y .pt; el autor reporta latencias con TensorRT bf16) |
| Idiomas soportados | no disponible (no aplica: modelo de deteccion de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, PyTorch (.pt); compatible con exportacion a TensorRT (bf16) |
| Resolucion de entrenamiento | 640 px |
| Carga computacional | 196,0 GFLOPs por inferencia a 640 px |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de ajuste | dronefreak/Brackish |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura YOLO11x de Ultralytics, un detector de una sola etapa con extractor de caracteristicas troncal y cuello de agregacion multiescala, disenado para predeteccion de cajas y clases en una pasada. El autor cita como referencia arquitectonica el analisis independiente de Khanam y Hussain (arXiv:2410.17725), ya que Ultralytics no ha publicado un articulo oficial de investigacion sobre YOLO11. El ajuste fino se realizo con el marco DetectionBench sobre el dataset Brackish, que contiene imagenes de 1920x1080 capturadas por una camara fija situada a 9 metros bajo la superficie en el puente de Limfjords (Dinamarca).

El entrenamiento se ejecuto durante 500 epocas (detenido en la 477), con paciencia de 100, batch de 32, resolucion de 640 px, learning rate de 0,001 y semilla 0. El autor advierte de un fuerte desequilibrio de clases: crab (34,6 %) y small_fish (30,4 %) suman aproximadamente dos tercios de las cajas anotadas, mientras que shrimp (1,46 %) y jellyfish (1,82 %) son clases raras. Cerca del 15 % de las imagenes no contienen objetos anotados, por diseno del dataset. Los datos proceden de una exportacion de terceros a Roboflow que convirtio el dataset a formato YOLO y pre-redimensiono las imagenes a 1920x1080, por lo que la procedencia es de dos saltos y no directa de la liberacion original de video anotado.

## Capacidades
- Deteccion de objetos en imagenes submarinas de agua salobre para seis clases: crab, fish, jellyfish, shrimp, small_fish y starfish.
- Localizacion y clasificacion en una sola pasada con resolucion de entrada recomendada de 640 px.
- Evaluacion reproducible mediante el marco DetectionBench del autor.
- Exportacion a formatos de despliegue como TensorRT (bf16) para inferencia de baja latencia.
- No dispone de soporte de tool calling, function calling, agentes, generacion de texto, vision generativa, audio ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso
- Monitorizacion de fauna marina en acuicultura: el modelo permite contar y localizar cangrejos, peces y gambas en imagenes de camaras subacuaticas fijas, aprovechando su mAP@50-95 de 86,3 en el dominio de agua salobre del dataset Brackish.
- Seguimiento de biodiversidad en estudios ecologicos: un pipeline de inferencia por lotes puede procesar miles de fotogramas para estimar presencia y densidad de medusas y estrellas de mar, con la precaucion de que la clase jellyfish obtiene un mAP@50-95 de 74,85, inferior al resto.
- Investigacion sobre visibilidad variable en vision subacuatica: el modelo sirve como linea base reproducible bajo la receta DetectionBench para comparar YOLOv8, YOLO11 y YOLO26 en condiciones de turbidez.
- Prototipado rapido con Ultralytics: la integracion en una linea con `ultralytics.YOLO` y `hf_hub_download` permite cargar el modelo y ejecutar `predict` con un umbral de confianza de 0,25 en entornos de investigacion.
- Despliegue embebido o en borde con TensorRT: la latencia reportada de 4,32 ms (231 FPS) en una RTX 4070 SUPER con bf16 permite procesar video en tiempo real en estaciones de monitorizacion.
- Deteccion de especies raras con umbrales ajustados: precision y recall cercanos al 98,8 % y 98,25 % en el test split permiten calibrar umbrales para minimizar falsos negativos en clases poco representadas como shrimp y jellyfish, con cautela por el reducido numero de ejemplos de esas clases.
- Educacion y divulgacion: el modelo y su showcase pueden emplearse en demostraciones de vision por computador aplicada a biologia marina.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el test split del dataset Brackish Underwater a 640 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. La latencia es TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS). La precision se midio en PyTorch, no en el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 98,89 |
| mAP@50-95 (%) | 86,3 |
| Precision (%) | 98,84 |
| Recall (%) | 98,25 |
| Parametros | 57,0 M |
| FLOPs | 196,0 GFLOPs a 640 px |
| Latencia | 4,32 ms (231 FPS) |

Resultados por clase del mismo modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 95,63 |
| fish | 99,48 | 89,23 |
| jellyfish | 96,4 | 74,85 |
| shrimp | 99,43 | 80,17 |
| small_fish | 99,04 | 78,51 |
| starfish | 99,5 | 99,4 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 56,97 M de parametros y 0,2 GB de repositorio, la huella de pesos en precision completa es de aproximadamente 0,23 GB en FP32, pero el autor no reporta cifras de VRAM medidas.
- GPU recomendadas: el autor mide latencias en TensorRT bf16 sobre una RTX 4070 SUPER, donde obtiene 4,32 ms por imagen (231 FPS) sin NMS.
- Cabida en GPU de consumo: si, segun la medicion en RTX 4070 SUPER; el autor no publica resultados en otras GPU de consumo.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT en bf16 segun la medicion del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,32 ms por imagen, 231 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1, solo red y sin NMS.

## Comparativa con modelos similares
El autor publica un zoo de modelos afinados con la misma receta en el mismo dataset y test split. La latencia es TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, a 640 px.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x (este modelo) | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

YOLO11x obtiene el mejor mAP@50-95 del zoo (86,3), pero es el segundo mas lento (4,32 ms) y no lidera en mAP@50 ni en precision, donde YOLOv8s y YOLOv8n quedan por delante. La comparativa de licencias y disponibilidad de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos y desequilibrio de clases: crab (34,6 %) y small_fish (30,4 %) dominan las anotaciones; shrimp (1,46 %) y jellyfish (1,82 %) son raras, por lo que la exactitud en clases minoritarias se mide sobre muy pocos ejemplos.
- Riesgo de sobreajuste al dominio: todo el material procede de una unica camara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca). La generalizacion a otras camaras, ubicaciones o tipos de agua (salobre frente a marina o dulce) no esta probada.
- Alrededor del 15 % de las imagenes no tienen objetos anotados, por diseno del dataset; un sistema en produccion debe contemplar frames de fondo.
- Procedencia indirecta de los datos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros de Roboflow, no directamente desde la liberacion original de video anotado, y las imagenes estan pre-redimensionadas a 1920x1080.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de divulgacion del codigo fuente en caso de distribucion o de uso como servicio en red; conviene revisarla antes de uso comercial cerrado.
- El dataset Brackish se distribuye bajo CC BY-SA 4.0 (atribucion y compartir igual), con terminos independientes que deben respetarse.
- Incertidumbre en las metricas: los resultados del model-index figuran con `verified: false`, es decir, declarados por el autor y no verificados por terceros. La precision se midio en PyTorch mientras que la latencia se midio en motor TensorRT bf16, por lo que las cifras no son directamente comparables entre si.
- La latencia reportada excluye NMS; el tiempo real de un pipeline completo sera mayor.
- El modelo no incluye tareas de segmentacion, clasificacion de imagen completa ni generacion de texto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo11x
- Dataset Brackish: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia arquitectonica (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Paper original del dataset Brackish (Pedersen et al., CVPR Workshops 2019), citado en la model card sin URL directa en la informacion proporcionada.
