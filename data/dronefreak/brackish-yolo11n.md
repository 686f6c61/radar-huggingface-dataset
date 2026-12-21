# dronefreak/brackish-yolo11n

## Resumen

`dronefreak/brackish-yolo11n` es un detector de objetos YOLO11n ajustado (fine-tuning) sobre el conjunto de datos Brackish Underwater, un corpus de vídeo submarino con visibilidad variable grabado en el puente de Limfjords (Dinamarca). Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, que agrupa una familia de modelos YOLO (v8, 11 y 26) entrenados con la misma receta sobre el mismo dataset para permitir comparaciones homogéneas.

El modelo parte de `Ultralytics/YOLO11` en su variante nano (2,6 M de parámetros, 6,6 GFLOPs a 640 px) y se especializa en la detección de seis clases de fauna marina y estuarina: cangrejo, pez, medusa, gamba, pez pequeño y estrella de mar. Es relevante porque ofrece un punto de partida ligero y desplegable en dispositivos de borde para monitorización ecológica subacuática, con métricas declaradas muy altas en el split de test del propio dataset (mAP@50 de 98,87 %).

Al ser un modelo de visión por computador, no tiene capacidades de lenguaje ni de contexto textual; su "contexto" es la resolución de entrada (640 px en entrenamiento y evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante nano, CNN de detección en una etapa, Ultralytics) |
| Parametros totales | 2.606.386 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen a 640 px en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `best.pt`; no se documentan recetas de cuantización) |
| Idiomas soportados | no aplica (detección de objetos; sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Carga computacional | 6,6 GFLOPs a 640 px |
| Dataset de entrenamiento | `dronefreak/Brackish` (Brackish Underwater) |
| Modelo base | `Ultralytics/YOLO11` |

## Arquitectura y entrenamiento

La arquitectura es YOLO11 en su variante nano, una red convolucional de detección en una sola etapa con cabeza de predicción anclada y asignación de etiquetas tipo Task-Aligned. No se trata de un transformer ni de un modelo híbrido; es una CNN optimizada para inferencia de baja latencia. El modelo base es `Ultralytics/YOLO11`, y sobre él se aplicó un ajuste fino supervisado con el pipeline DetectionBench.

Los hiperparámetros documentados son: 500 épocas, paciencia de 100, batch 32, resolución de 640 px, optimizador automático con learning rate 0,001 y semilla 0. El dataset contiene seis clases con fuerte desequilibrio: `crab` (34,6 %) y `small_fish` (30,4 %) concentran cerca de dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases minoritarias. Aproximadamente el 15 % de las imágenes no contienen objetos anotados (fotogramas solo de fondo, parte del diseño de visibilidad variable del dataset). No se documenta uso de RLHF, DPO ni técnicas de destilación; el ajuste es puramente supervisado.

## Capacidades

- Detección de objetos en imágenes submarinas y de agua salobre para seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Localización con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia sobre imágenes individuales y sobre flujos de vídeo (a través de la API de Ultralytics).
- Funciona con entradas de 640 px, adecuado para pipelines de tiempo real en hardware modesto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente de visión.
- No dispone de modo "thinking", visión generativa, audio ni generación de texto.

## Casos de uso

- Monitorización ecológica subacuática: el modelo puede desplegarse en cámaras fijas sumergidas para contar y clasificar fauna (peces, cangrejos, medusas) de forma continua, aprovechando su bajo coste computacional (6,6 GFLOPs) para ejecutarse en dispositivos de borde.
- Censos de biodiversidad en estuarios: al estar entrenado específicamente en agua salobre, es adecuado para estudios de población en zonas de transición donde los modelos genéricos de detección marina fallan.
- Automatización de vídeo científico: procesamiento por lotes de grabaciones de 1920x1080 para extraer detecciones y series temporales de avistamientos, con precisión declarada del 98,76 % y recall del 96,69 % en el split de test.
- Sistemas de alerta temprana en acuicultura: detección de presencia de depredadores o especies no deseadas en jaulas y tanques mediante inferencia en tiempo real sobre vídeo.
- Investigación reproducible en visión por computador: el modelo forma parte de un zoo comparativo (YOLOv8, YOLO11, YOLO26) con la misma receta, lo que facilita estudios de ablación y benchmarking de arquitecturas de detección en dominios submarinos.
- Prototipado de drones o vehículos submarinos autónomos: su tamaño de 2,6 M de parámetros permite integrarlo en plataformas con recursos limitados para tareas de inspección y seguimiento de fauna.
- Anotación asistida: uso del modelo para pre-etiquetar nuevos fotogramas antes de la revisión humana, acelerando la creación de datasets en proyectos de biología marina.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de Brackish Underwater a 640 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precisión y recall se reportan en la confianza de mejor F1.

| Metrica | Valor |
|---|---:|
| mAP@50 | 98,87 % |
| mAP@50-95 | 83,27 % |
| Precision | 98,76 % |
| Recall | 96,69 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 91,03 |
| fish | 99,4 | 87,55 |
| jellyfish | 97,02 | 72,19 |
| shrimp | 99,48 | 77,1 |
| small_fish | 98,31 | 72,61 |
| starfish | 99,5 | 99,17 |

Comparación dentro del zoo del autor (misma receta, mismo test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 |
| YOLO11n (este modelo) | 98,87 | 83,27 | 98,76 | 96,69 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,6 M de parámetros y 6,6 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer (estimación orientativa por debajo de 1 GB en FP32, sin dato oficial).
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 3060, RTX 4090, A100, H100) o incluso CPU; también es viable en dispositivos de borde (Jetson, Raspberry Pi con aceleración) por su reducido coste computacional.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: librería `ultralytics` (PyTorch), exportación a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; no se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a modelos de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| YOLO11n (este modelo) | 2,6 M | 640 px | 98,87 | 83,27 | AGPL-3.0 | Hugging Face |
| YOLOv8n | no disponible | 640 px | 98,41 | 83,01 | AGPL-3.0 (Ultralytics) | Hugging Face (zoo del autor) |
| YOLO26n | no disponible | 640 px | 98,95 | 83,66 | AGPL-3.0 (Ultralytics) | Hugging Face (zoo del autor) |
| YOLO11x | no disponible | 640 px | 98,89 | 86,3 | AGPL-3.0 | Hugging Face (zoo del autor) |

La comparativa se limita al zoo del propio autor, todos entrenados con la misma receta sobre Brackish Underwater. No se dispone de datos de modelos comparables de otros autores en el mismo dataset.

## Limitaciones y advertencias

- Sesgos y desequilibrio de clases: `crab` y `small_fish` dominan el dataset; las métricas de `shrimp` y `jellyfish` se calculan sobre muy pocos ejemplos, por lo que su fiabilidad es menor.
- Generalización no probada: todo el material procede de una única cámara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca). El rendimiento en otras cámaras, localizaciones o tipos de agua (marina o dulce) no está evaluado.
- Procedencia del dataset en dos saltos: la conversión a formato YOLO se hizo mediante una exportación de terceros (Roboflow), no desde la publicación original de vídeo anotado; las imágenes están pre-redimensionadas a 1920x1080.
- Riesgo de falsos positivos y negativos en escenas con visibilidad muy baja o con objetos pequeños, especialmente en clases minoritarias.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de uso en red; para uso comercial propietario conviene revisar las condiciones o contactar con el autor. El dataset Brackish es CC BY-SA 4.0 (atribución y compartir igual).
- Métricas no verificadas: los valores del model-index están marcados como `verified: false` y proceden del propio autor.
- No apto para tareas fuera de la detección de las seis clases entrenadas; no dispone de capacidades de segmentación, clasificación ni generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo11n
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia de YOLO11: https://arxiv.org/abs/2410.17725
- Paper del dataset Brackish (Pedersen et al., CVPR Workshops 2019): no disponible como URL en la información proporcionada
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
