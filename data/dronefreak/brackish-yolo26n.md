# dronefreak/brackish-yolo26n

## Resumen

Brackish YOLO26n es un detector de objetos YOLO26n afinado por el usuario dronefreak sobre el conjunto de datos Brackish Underwater, un corpus de vídeo submarino con visibilidad variable grabado a 9 metros de profundidad en un puente de Limfjords (Dinamarca). El modelo resuelve la detección automática de fauna marina de agua salobre —cangrejo, pez, medusa, gamba, pez pequeño y estrella de mar— en imágenes de 1920x1080 capturadas con una única cámara fija.

Se trata de una red convolucional de detección en tiempo real con 2.525.132 parámetros de pesos (2,6 M según la model card) y 6,1 GFLOPs a 640 px, derivada del modelo base Ultralytics/YOLO26 y entrenada con el recetario DetectionBench. Su relevancia actual radica en que ofrece, con solo 2,6 M de parámetros, una latencia de 0,53 ms por imagen (1884 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, lo que permite monitorización submarina en tiempo real en hardware de consumo.

El modelo se distribuye en formato safetensors/PyTorch vía la librería Ultralytics y bajo licencia AGPL-3.0, lo que lo hace adecuado para investigación y despliegues abiertos, pero condiciona su uso comercial cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector convolucional de una etapa, cabeza NMS-free), base Ultralytics/YOLO26 |
| Parametros totales | 2.525.132 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 640 px en evaluación) |
| Tipos de cuantizacion | no disponible en la información proporcionada (el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de visión sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`), cargable con Ultralytics |

## Arquitectura y entrenamiento

El modelo es un YOLO26n de la familia Ultralytics YOLO26, una arquitectura de detección de objetos de una etapa con cabeza NMS-free (evaluada con `nms=False` en Ultralytics `val`). Cuenta con 2,6 M de parámetros y 6,1 GFLOPs a 640 px. La entrada de evaluación es de 640 px sobre imágenes del conjunto Brackish pre-redimensionadas a 1920x1080 por una exportación de terceros a Roboflow.

El afinado se realizó con el recetario DetectionBench: 500 épocas, paciencia de 100, batch 32, resolución 640 px, optimizador automático, learning rate 0,001 y semilla 0. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento más allá de las proporciones por clase indicadas en las notas del autor, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un detector visual). El conjunto Brackish proviene de una única cámara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca), con un 15 % aproximado de imágenes sin objetos anotados (fotogramas solo de fondo, por diseño).

## Capacidades

- Detección de objetos en imágenes submarinas de agua salobre en seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Inferencia en tiempo real: 0,53 ms por imagen (1884 FPS) en TensorRT bf16, batch 1, red únicamente (sin NMS), sobre RTX 4070 SUPER.
- Cabeza NMS-free que simplifica el postprocesado en pipelines de producción.
- Integración directa con la librería Ultralytics (`YOLO(...).predict(...)`) y descarga desde Hugging Face Hub mediante `hf_hub_download`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente de visión por computador.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Monitorización de fauna marina en acuicultura: el modelo detecta peces, gambas y cangrejos en vídeo submarino con 0,53 ms de latencia, lo que permite contar y clasificar individuos en tiempo real sobre cámaras fijas de estanques o jaulas.
- Vigilancia ambiental en estuarios y aguas salobres: con 98,95 % de mAP@50 en el conjunto de prueba, sirve para inventariar presencia de medusas, estrellas de mar y peces pequeños en campañas de seguimiento ecológico.
- Detección de medusas para alerta temprana: la clase `jellyfish` alcanza 97,68 % de mAP@50, suficiente para sistemas de aviso en tomas de agua o zonas de baño.
- Automatización de conteo en estudios de biología marina: el modelo puede procesar lotes de fotogramas extraídos de vídeo y generar conteos por clase para análisis poblacionales.
- Prototipado en hardware de consumo: con 2,6 M de parámetros y 6,1 GFLOPs a 640 px, se puede desplegar en una RTX 4070 SUPER o GPUs similares para demos y validación de pipelines de visión submarina.
- Integración en pipelines de investigación reproducibles: al estar entrenado con DetectionBench y publicar métricas por clase, facilita la comparación con otros detectores del zoo Brackish (YOLOv8, YOLO11, YOLO26 en varios tamaños).
- Detección de especies minoritarias con supervisión humana: aunque `shrimp` (1,46 % de cajas) y `jellyfish` (1,82 %) son clases raras, el modelo obtiene 76,94 % y 74,44 % de mAP@50-95 respectivamente, útil como preetiquetador en flujos de anotación asistida.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de Brackish Underwater, a 640 px, con Ultralytics `val` (cabeza NMS-free, `nms=False`). Precisión y recall se miden en la confianza de mejor F1. La precisión se midió en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 | 98,95 % |
| mAP@50-95 | 83,66 % |
| Precision | 98,17 % |
| Recall | 97,23 % |
| Parametros | 2,6 M |
| FLOPs | 6,1 B @ 640 px |
| Latencia | 0,53 ms (1884 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo Brackish (mismos datos y receta; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS, 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n (este modelo) | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

Resultados por clase de YOLO26n:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,49 | 91,15 |
| fish | 99,32 | 87,29 |
| jellyfish | 97,68 | 74,44 |
| shrimp | 99,4 | 76,94 |
| small_fish | 98,3 | 73,03 |
| starfish | 99,49 | 99,12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 2,6 M de parámetros el footprint es muy reducido y cabe en GPUs de consumo, aunque no se publica cifra de VRAM.
- GPU recomendadas: el autor valida latencia en una RTX 4070 SUPER con TensorRT bf16 (0,53 ms, batch 1). No se reportan mediciones en A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, dado el tamaño de 2,6 M de parámetros y los 6,1 GFLOPs a 640 px; la RTX 4070 SUPER es la referencia medida.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a TensorRT (bf16, usada por el autor) y, presumiblemente, formatos soportados por Ultralytics como ONNX; no se detallan opciones de llama.cpp, Ollama, vLLM ni TGI, que no aplican a un detector visual de este tipo.
- Latencia y throughput: 0,53 ms por imagen y 1884 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, midiendo solo la red (sin NMS).

## Comparativa con modelos similares

Modelos del mismo zoo Brackish (misma receta, mismo split de test, 640 px):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---|
| YOLO26n (este) | 2,6 M | 98,95 | 83,66 | 0,53 | AGPL-3.0 |
| YOLO11n | no disponible | 98,87 | 83,27 | 0,47 | no disponible |
| YOLOv8n | no disponible | 98,41 | 83,01 | 0,44 | no disponible |
| YOLO26s | no disponible | 99,1 | 85,77 | 0,86 | no disponible |
| YOLOv8s | no disponible | 99,3 | 85,65 | 0,79 | no disponible |

Frente a los modelos "n" del zoo, YOLO26n ofrece el mejor mAP@50 (98,95) y mAP@50-95 (83,66), con una latencia ligeramente superior a YOLO11n (0,53 vs 0,47 ms) y YOLOv8n (0,53 vs 0,44 ms). Frente a los modelos "s" y "m", sacrifica entre 0,15 y 0,35 puntos de mAP@50 a cambio de una latencia notablemente menor (0,53 ms frente a 0,79-1,93 ms). No se dispone de datos de modelos comparables fuera de este zoo.

## Limitaciones y advertencias

- Sesgo de dominio: todo el material proviene de una única cámara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca); la generalización a otras cámaras, localizaciones o tipos de agua (salobre frente a marina o dulce) no está probada.
- Desequilibrio severo de clases: `crab` (34,6 %) y `small_fish` (30,4 %) suman cerca de dos tercios de las cajas anotadas en entrenamiento, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son raras; la precisión en clases minoritarias se mide sobre muy pocos ejemplos.
- Aproximadamente el 15 % de las imágenes no contienen objetos anotados (fotogramas solo de fondo, por diseño del dataset), lo que puede afectar a la calibración de la confianza en escenas vacías.
- Procedencia en dos saltos: el dataset se convirtió a formato YOLO mediante una exportación de terceros a Roboflow y las imágenes se redimensionaron previamente a 1920x1080, sin provenir directamente de la publicación original de vídeo anotado.
- Licencia AGPL-3.0: obliga a liberar el código derivado si se distribuye o se ofrece como servicio en red; para uso comercial cerrado requiere una licencia alternativa de Ultralytics. El dataset Brackish es CC BY-SA 4.0 (atribución y share-alike).
- Métricas no verificadas: el model-index marca las métricas como `verified: false`; además, la precisión se midió en PyTorch y no sobre el motor bf16 usado para la latencia.
- Riesgo de falsos positivos y negativos en condiciones de visibilidad adversa no representadas en el conjunto de entrenamiento; no se reportan métricas de calibración ni de robustez fuera de distribución.
- Las métricas de latencia excluyen NMS; en despliegues con postprocesado adicional la latencia efectiva será mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26n
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Paper del dataset Brackish (Pedersen et al., CVPR Workshops 2019): no disponible como enlace directo en la información proporcionada
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
