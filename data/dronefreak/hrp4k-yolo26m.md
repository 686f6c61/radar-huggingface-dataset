# dronefreak/hrp4k-yolo26m

## Resumen

hrp4k-yolo26m es un detector de objetos YOLO26m de Ultralytics afinado por el usuario dronefreak sobre el conjunto de datos HRP4K, un corpus de imagenes de carretera en perspectiva de muy alta resolucion (3840x2160) etiquetadas para la deteccion de baches. El modelo resuelve un problema concreto de inspeccion de infraestructura: localizar objetos pequenos (mediana de unos 61 px de ancho, menos del 0,05 % del area de la imagen) dentro de fotogramas 4K, algo que los detectores genericos a resolucion estandar pierden con facilidad.

Se trata de un fine-tuning de una sola clase, con 21,83 millones de parametros, entrenado con el flujo de trabajo DetectionBench a 1536 px durante 150 epocas (detenido en la 82). Su relevancia practica esta en que documenta de forma transparente el regimen de evaluacion (mAP@50 de 51,62 %, mAP@50-95 de 29,83 %, precision de 57,33 % y recall de 49,89 % en el split de test) y permite compararlo en igualdad de condiciones con RF-DETR y con la familia YOLOv8 sobre el mismo dataset.

El activo no es un modelo de proposito general, sino un componente de vision para pipelines de mantenimiento vial: se ejecuta con Ultralytics en PyTorch o exportado a TensorRT, y en la medicion del autor alcanza 9,92 ms por imagen (101 FPS) con TensorRT bf16 en una RTX 4070 SUPER a 1536 px. La licencia AGPL-3.0 es el principal condicionante para su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), red de deteccion de un solo estadio, end-to-end, sin NMS |
| Parametros totales | 21.830.622 (21,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 1536 px) |
| Tipos de cuantizacion | no disponible (el autor reporta ejecucion en TensorRT bf16; no documenta FP16/INT8/GGUF) |
| Idiomas soportados | no disponibles (no aplica: tarea de deteccion de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors; repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un YOLO26m de Ultralytics, la variante media de la familia YOLO26 presentada en el articulo arXiv:2606.03748 ("Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"). La caracteristica diferencial de esta familia es la inferencia end-to-end sin supresion de maximos no maximos (NMS), lo que simplifica el despliegue y reduce la latencia de post-procesado; el autor lo confirma al indicar que la latencia medida es solo de red, sin NMS. El coste computacional declarado es de 434,3 GFLOPs a 1536 px.

El ajuste fino se hizo con el recetario de DetectionBench: 150 epocas con parada temprana en la 82, paciencia 30, batch automatico, resolucion de 1536 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El conjunto de entrenamiento efectivo fue de 2286 imagenes con 2790 cajas, porque el archivo `train.json` oficial referencia 4203 imagenes pero el paquete publicado solo incluye 2286; las particiones de validacion y test estan completas con 900 imagenes cada una. Los datos son de una unica clase (`pothole`) y muy dispersos: aproximadamente 1,2 cajas por imagen, y alrededor de un tercio de las imagenes de cada split no contienen ningun bache (789 de 2286 en train, 300 de 900 en validacion y 300 de 900 en test). No se documenta el uso de tecnicas adicionales como destilacion, RLHF o aumentos de datos especificos mas alla del pipeline por defecto de Ultralytics.

## Capacidades

- Deteccion de objetos con una unica clase: baches (`pothole`) en imagenes de carretera en perspectiva.
- Deteccion de objetos pequenos en imagenes de muy alta resolucion (3840x2160 nativas, entrenamiento y evaluacion a 1536 px).
- Inferencia end-to-end sin NMS propia de YOLO26, con salida directa de cajas y confianzas.
- Ejecucion en tiempo real: 101 FPS con TensorRT bf16 en RTX 4070 SUPER a 1536 px, solo red.
- Integracion directa con la libreria Ultralytics mediante `YOLO(...)` y `model.predict(...)`.
- Exportacion a formatos de despliegue soportados por Ultralytics (TensorRT verificado por el autor en bf16).
- No soporta tool calling, agentes, razonamiento multi-paso, dialectos multimodales de texto, ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Inventario automatizado de baches en inspeccion vial: procesar lotes de fotografias 4K tomadas desde vehiculo o dron y contar detecciones con su caja delimitadora; el modelo esta entrenado especificamente para objetos de mediana de 61 px en marcos de 3840x2160, que es el regimen donde los detectores genericos fallan.
- Priorizacion de reparaciones: ejecutar el modelo sobre el archivo historico de imagenes de una via para localizar tramos con mayor densidad de detecciones y ordenar las intervenciones por gravedad estimada a partir del area de las cajas.
- Pre-etiquetado para anotacion humana: usar las detecciones con confianza alta como propuesta inicial en una herramienta de etiquetado, reduciendo el coste de anotar nuevas imagenes de carretera de la misma camara y perspectiva.
- Control de calidad en obra y post-obra: verificar automaticamente si una via recien pavimentada presenta baches no reportados, comparando el recuento de detecciones antes y despues de la intervencion.
- Integracion en vehiculos o unidades moviles con GPU de consumo: los 21,9 M de parametros y los 9,92 ms por imagen a bf16 permiten montar un sistema de inspeccion a bordo sobre una RTX 4070 SUPER o similar, siempre que la captura se reescale a 1536 px.
- Analisis de series temporales de deterioro: pasar periodicamente el mismo conjunto de imagenes de una via y registrar la evolucion de las detecciones para estimar tasas de aparicion y crecimiento de baches.
- Monitorizacion en plataformas de datos geoespaciales: exportar el modelo a TensorRT y servirlo detras de una API que reciba imagenes georreferenciadas y devuelva cajas y confianzas para poblar un mapa de estado del firme.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de HRP4K a 1536 px, con `val` de Ultralytics a confianza 0,001 e IoU 0,7; precision y recall al mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 | 51,62 % |
| mAP@50-95 | 29,83 % |
| Precision | 57,33 % |
| Recall | 49,89 % |
| Clase | pothole (unica) |

Comparativa publicada por el autor en la misma receta DetectionBench y mismo test:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m (este modelo) | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n | 48,58 | 26,24 | 58,00 | 46,58 | 1,68 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,30 | 3,72 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Notas de medicion: la latencia es con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red; los YOLO se miden a 1536 px y los RF-DETR Nano/Small/Medium a 768/896/1024 px, y la latencia de los YOLOv8 no incluye NMS. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 21,83 M de parametros, el peso en FP32 ocupa unos 87 MB, en FP16 unos 44 MB y en INT8 unos 22 MB; el consumo dominante es el de las activaciones a 1536 px (434,3 GFLOPs), que no se cuantifica en la informacion disponible.
- GPU de referencia del autor: RTX 4070 SUPER, con 9,92 ms por imagen (101 FPS) a 1536 px, TensorRT bf16, batch 1, solo red.
- Cabe en GPU de consumo: si, el propio autor lo ejecuta en una RTX 4070 SUPER. Tarjetas con 8 GB o menos son plausibles por tamano de pesos, pero la resolucion de 1536 px y el batch determinan el pico real de memoria, dato no publicado.
- GPU de datacenter: no se han publicado mediciones en A100, H100 ni L40S.
- Despliegue: Ultralytics (PyTorch) y TensorRT bf16 verificado. No se documenta soporte de llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 9,92 ms / 101 FPS con la configuracion indicada; el resto de configuraciones, no disponible.
- Advertencia de rendimiento: a 640 px la mayoria de los baches se reducen a unos pocos pixeles y el rendimiento cae; la resolucion de entrada es un hiperparametro critico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (HRP4K test) | mAP@50-95 (HRP4K test) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| hrp4k-yolo26m (este) | 21,9 M | 1536 px | 51,62 | 29,83 | 9,92 | AGPL-3.0 | Hugging Face |
| RF-DETR Small | no disponible | 896 px | 56,04 | 31,54 | 4,76 | no disponible | zoo HRP4K del autor |
| RF-DETR Nano | no disponible | 768 px | 52,06 | 28,62 | 3,29 | no disponible | zoo HRP4K del autor |
| YOLO26s (HRP4K) | no disponible | 1536 px | 48,65 | 27,16 | 4,55 | AGPL-3.0 | zoo HRP4K del autor |
| YOLOv8m (HRP4K) | no disponible | 1536 px | 47,26 | 26,77 | 9,13 | AGPL-3.0 | zoo HRP4K del autor |

Lectura: dentro del zoo HRP4K, este YOLO26m supera a YOLO26s y a toda la familia YOLOv8, pero queda por detras de los tres RF-DETR en mAP, y ademas es el mas lento del grupo a pesar de ejecutarse a mayor resolucion que los RF-DETR. Con un test de 900 imagenes y 921 cajas, las diferencias de alrededor de un punto de mAP estan dentro del ruido.

## Limitaciones y advertencias

- Una unica clase (`pothole`): el modelo no detecta otros tipos de dano vial (grietas, baches superficiales, hundimientos) ni objetos de trafico.
- Dominio muy restringido: todas las imagenes son 3840x2160 con vista en perspectiva de la superficie de la carretera. La generalizacion a camaras aereas, montaje en vehiculo u otras perspectivas no se ha probado, y la mediana de las cajas es 2,9 veces mas ancha que alta, reflejando esa perspectiva.
- Sensibilidad a la resolucion: la mediana del bache es de unos 61 px en el fotograma nativo (el 5 % mas pequeno, menos de 16 px); a 640 px los objetivos se vuelven marginales y el rendimiento se degrada.
- Falsos positivos penalizados: alrededor de un tercio de las imagenes de test no tienen baches (300 de 900), por lo que cualquier deteccion sobre asfalto limpio reduce directamente la precision, que se queda en 57,33 %.
- Split de test pequeno: 900 imagenes y 921 cajas; comparaciones con diferencias de ~1 mAP deben interpretarse con cautela.
- Conjunto de entrenamiento incompleto: solo 2286 de las 4203 imagenes referenciadas por `train.json` estaban disponibles, con 2790 cajas; el modelo esta entrenado con menos datos de los previstos por el diseno del dataset.
- Licencia AGPL-3.0: uso comercial en red o redistribucion obliga a liberar el codigo derivado bajo la misma licencia; si se necesita uso propietario, hay que negociar licencia con Ultralytics (el modelo base es Ultralytics/YOLO26).
- Metricas no verificadas: los resultados de `model-index` estan marcados como `verified: false` y proceden unicamente del autor; no hay evaluacion independiente.
- Exactitud medida en PyTorch, no sobre el motor TensorRT bf16 usado para medir la latencia; el rendimiento numerico real en produccion puede diferir.
- Sesgos conocidos: no disponible (no se documenta analisis de sesgo por condiciones de iluminacion, clima o tipo de asfalto).
- Riesgo de alucinacion: en deteccion se traduce en falsos positivos sobre asfalto sin dano; con 300 imagenes de test sin baches el efecto es medible pero no se cuantifica por escenario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolo26m
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Articulo de YOLO26: arXiv:2606.03748, https://arxiv.org/abs/2606.03748
- Articulo del dataset HRP4K: Chen, Tu, Zhao y Ye, "A high-resolution perspective-view road image dataset for pothole detection", Scientific Data 13, 961 (2026), doi:10.1038/s41597-026-07317-w, https://doi.org/10.1038/s41597-026-07317-w
