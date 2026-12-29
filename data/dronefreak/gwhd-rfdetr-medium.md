# dronefreak/gwhd-rfdetr-medium

## Resumen

`dronefreak/gwhd-rfdetr-medium` es un modelo de detección de objetos basado en RF-DETR Medium (Roboflow), ajustado finamente sobre el Global Wheat Head Dataset (GWHD) para localizar espigas de trigo en imágenes de campo. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una familia de detectores entrenados con la misma receta y evaluados sobre el mismo split para permitir comparaciones homogéneas.

El problema que resuelve es la detección densa de un único tipo de objeto en condiciones agronómicas reales: unas 45 espigas por imagen de media (hasta 129 en un caso) y aproximadamente el 54 % de las cajas ocupan menos del 0,5 % del área de la imagen, con solapamiento y oclusión frecuentes entre espigas adyacentes. El modelo tiene 33,7 M de parámetros y se infiere a 576 px, con una latencia de red de 2,22 ms (451 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, sin necesidad de NMS.

Su relevancia actual es doble: por un lado, ofrece una alternativa basada en DETR (sin post-procesado NMS) a las familias YOLO para agricultura de precisión; por otro, publica desgloses de precisión por país que exponen la brecha de dominio entre entornos de entrenamiento y condiciones no representadas. El repositorio ocupa 0,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (detector DETR, sin NMS), librería `rfdetr` |
| Parametros totales | 33,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la información; el autor reporta motor TensorRT en bf16 |
| Idiomas soportados | no disponibles (tarea de visión; sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tag del repo) y `checkpoint_best_total.pth` (PyTorch, indicado en el quick start) |
| Tarea | object-detection (1 clase: `wheat_head`) |
| Resolucion de evaluacion | 576 px |
| Dataset de ajuste | dronefreak/GWHD (Global Wheat Head Dataset) |
| Modelo base | Roboflow/rf-detr-medium |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 83 / 2 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Roboflow/rf-detr-medium, un detector de la familia DETR: produce asignaciones directas entre consultas y objetos, por lo que no requiere supresión de no máximos posterior. Con 33,7 M de parámetros y una resolución de entrada de 576 px, el autor reporta 2,22 ms de latencia de red en TensorRT bf16 con batch 1 y sin NMS (el valor de FLOPs figura como no disponible). La evaluación de precisión se realizó en PyTorch, no sobre el motor bf16.

El ajuste se hizo con la receta de DetectionBench sobre GWHD: 500 épocas con parada temprana en la época 110, paciencia 100, batch 5, resolución 576 px, optimizador AdamW con lr 0,0001 y semilla 42. El conjunto es de clase única (`wheat_head`) y anotación muy densa; alrededor del 1,4 % de las imágenes de entrenamiento no contienen ninguna espiga y se conservan con verdad vacía, siguiendo la convención de la publicación oficial. El autor no documenta uso de RLHF, DPO ni otras fases de alineación, por tratarse de un modelo de visión. No se especifican técnicas de aumento de datos ni número de tokens o imágenes totales vistas.

## Capacidades

- Detección de objetos en imágenes RGB de campo, con una única clase: `wheat_head`.
- Detección densa y con solapamiento: el autor indica una media de ~45 espigas por imagen y hasta 129 en una sola imagen.
- Localización de cajas pequeñas: ~54 % de las anotaciones cubren menos del 0,5 % del área de la imagen.
- Inferencia sin NMS, lo que simplifica el post-procesado del pipeline.
- API Python de alto nivel: `model.predict("image.jpg", threshold=0.25)` mediante la librería `rfdetr`.
- Exportación a TensorRT bf16 (el autor publica latencias de ese motor).
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes, audio ni conversación: no es un modelo de lenguaje.
- No hay funcionalidades multilingües ni de "thinking mode" documentadas.

## Casos de uso

- **Conteo de espigas para monitorización de cultivo**: el modelo devuelve las cajas de cada espiga en una imagen de campo, lo que permite estimar densidad de espigas por parcela; es adecuado porque está entrenado específicamente sobre anotaciones densas de ~45 objetos por imagen.
- **Fenotipado masivo en ensayos agronómicos**: procesar lotes de fotografías de campo a 576 px y añadir un plano de conteo por microparcela; los 451 FPS de red en TensorRT bf16 permiten procesar grandes volúmenes con una sola GPU de gama media.
- **Detección desde dron o plataforma de campo**: la ventana de 576 px y la ausencia de NMS reducen el coste por tesela, lo que encaja en pipelines de imágenes aéreas de alta resolución troceadas en mosaicos.
- **Comparativa de familias de detectores en producción agrícola**: el autor publica un zoo con YOLOv8, YOLO11 y YOLO26 bajo la misma receta y split; sirve para decidir entre una arquitectura DETR sin NMS y una YOLO con NMS en función del presupuesto de latencia y del rendimiento por país.
- **Estimación de cosecha orientativa**: agregar recuentos de espigas por parcela y multiplicarlos por pesos medios por espiga para obtener una estimación preliminar; el desglose por país permite acotar el error esperado según la región.
- **Generación de datos etiquetados para modelos de segmentación**: usar las cajas predichas como propuestas iniciales y refinar la segmentación con un modelo posterior, aprovechando el recall del 65,66 % a IoU 0,5.
- **Filtrado de imágenes vacías en bases de datos de campo**: descartar automáticamente imágenes sin espigas antes de pasar por un modelo más pesado, ya que el conjunto contempla imágenes con verdad vacía.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test split de GWHD a 576 px (métricas de Supervisión; precisión y recall al valor de confianza que maximiza F1 con IoU 0,5). Todos los valores están marcados como no verificados en el model-index.

| Metrica | Valor |
|---|---|
| mAP@50 | 67,1 |
| mAP@50-95 | 27,11 |
| Precision | 78,6 |
| Recall | 65,66 |

Rendimiento por país (mismo modelo y mismo split, según `domain_metadata.json`):

| Pais | mAP@50 | mAP@50-95 | Imagenes de test |
|---|---|---|---|
| Australia | 57,87 | 22,49 | 281 |
| China | 88,71 | 43,81 | 200 |
| Japon | 71,1 | 38,82 | 60 |
| Mexico | 68,54 | 27,99 | 205 |
| Sudan | 74,03 | 34,04 | 30 |
| EE. UU. | 64,97 | 23,76 | 605 |

Comparativa del zoo del autor sobre el mismo split (latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px; NMS de YOLO no incluido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 | 4,32 |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 | 1,73 |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 | 0,86 |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 | 1,94 |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 | 0,80 |
| RF-DETR Medium (este modelo) | 67,1 | 27,11 | 78,6 | 65,66 | 2,22 |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,3 | 0,44 |
| RF-DETR Small | 64,51 | 26,12 | 77,6 | 63,61 | 1,63 |
| RF-DETR Nano | 53,82 | 19,65 | 72,52 | 53,64 | 1,21 |

## Requisitos de hardware

- **VRAM**: no disponible de forma explícita. Con 33,7 M de parámetros y entrada de 576 px, el peso del modelo en bf16 ocuparía del orden de decenas de megas, pero el pico real depende de los activaciones y no se publica.
- **GPU de referencia**: el autor mide con una RTX 4070 SUPER en TensorRT bf16 (2,22 ms y 451 FPS con batch 1, solo red, sin NMS).
- **GPU consumer**: cabe en tarjetas consumer por el tamaño del modelo (33,7 M de parámetros) y la latencia reportada en RTX 4070 SUPER; no se han publicado medidas de VRAM para su gama exacta.
- **GPU de centro de datos**: no se publican datos para A100, H100 ni equivalentes.
- **Despliegue**: la librería oficial es `rfdetr` (PyTorch) con carga de pesos mediante `hf_hub_download`; el autor demuestra exportación a TensorRT en bf16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- **Latencia y throughput**: 2,22 ms por imagen y 451 FPS (RTX 4070 SUPER, TensorRT bf16, batch 1, red únicamente). No hay datos de latencia de extremo a extremo con preprocesado ni de precision sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR Medium (este modelo) | 33,7 M | 576 px de entrada | 67,1 | 2,22 | Apache 2.0 | HF, repo 0,3 GB |
| RF-DETR Small | no disponible | 512 px de entrada | 64,51 | 1,63 | no disponible | misma serie del autor |
| RF-DETR Nano | no disponible | 384 px de entrada | 53,82 | 1,21 | no disponible | misma serie del autor |
| YOLOv8m | no disponible | 640 px de entrada | 69,55 | 1,94 (+NMS) | no disponible | zoo del autor |
| YOLO11x | no disponible | 640 px de entrada | 74,25 | 4,32 (+NMS) | no disponible | zoo del autor |

Frente a YOLOv8m, el modelo es 2,45 puntos de mAP@50 inferior y algo más lento en red, pero su recall es superior (65,66 frente a 63,74) y evita el NMS. La familia RF-DETR Small y Nano son alternativas más rápidas y menos precisas de la misma receta. No hay datos de parámetros ni licencias de las alternativas YOLO en la información disponible.

## Limitaciones y advertencias

- Modelo de clase única: solo detecta `wheat_head`; cualquier otro objeto o especie vegetal queda fuera de su ámbito.
- Brecha de dominio documentada: el mAP@50 oscila entre 57,87 (Australia) y 88,71 (China) sobre el mismo split; el rendimiento en variedades o condiciones de campo no representadas está sin probar.
- Precisión medida en PyTorch, no sobre el motor TensorRT bf16; los 451 FPS y el mAP no se han validado conjuntamente.
- Métricas declaradas como no verificadas en el model-index y por el propio autor; no se ha publicado una medición independiente.
- Posible sesgo por composición del dataset: el test de EE. UU. (605 imágenes) domina el reparto frente a Sudán (30 imágenes), lo que hace que las medias globales estén sesgadas hacia las condiciones estadounidenses.
- Riesgo de falsos positivos en imágenes sin espigas: el 1,4 % del entrenamiento tiene verdad vacía y el modelo puede seguir generando detecciones en escenas sin trigo.
- El recall del 65,66 % implica que aproximadamente un tercio de las espigas no se detectan a IoU 0,5, lo que subestima recuentos si se usa sin corrección.
- Licencia del modelo Apache 2.0; el dataset GWHD se distribuye bajo CC BY 4.0, con atribución obligatoria y uso comercial permitido.
- Faltan datos de VRAM real, FLOPs y comportamiento de exportación a otros backends que no sean TensorRT.
- No es un modelo de lenguaje: no admite texto, tool calling ni agentes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dronefreak/gwhd-rfdetr-medium
- Dataset GWHD: https://huggingface.co/datasets/dronefreak/GWHD
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper de GWHD 2021 (Plant Phenomics): doi 10.34133/2021/9846158
- Referencia arXiv 2511.09554 (citada en los tags del repositorio)
- Referencia arXiv 2304.07193 (citada en los tags del repositorio)
- Imagen de demostración en el repo: `gwhd_rfdetr-medium_showcase.jpg`
- Metadatos por país para evaluación: `domain_metadata.json`
