# dronefreak/hrp4k-yolov8s

## Resumen

hrp4k-yolov8s es un modelo de deteccion de objetos basado en YOLOv8s (Ultralytics) y ajustado por el usuario dronefreak sobre el conjunto de datos HRP4K, un dataset de imagenes de carretera en perspectiva de muy alta resolucion (3840x2160) para la deteccion de baches. Resuelve un problema concreto de vision por computador: localizar objetos pequenos (un bache tipico mide unos 61 px de ancho en el fotograma nativo, aproximadamente el 0,05% del area de la imagen) dentro de imagenes 4K, algo que los detectores entrenados a resoluciones convencionales de 640 px pierden casi por completo.

El modelo tiene 11.156.019 parametros y pertenece a la familia YOLOv8s de un solo escenario ("stage") con una unica clase detectada, `pothole`. Se entrena y evalua a 1536 px mediante el pipeline DetectionBench, que unifica la receta y la evaluacion de toda una zoo de modelos (RF-DETR, YOLO26 y distintas variantes de YOLOv8) para permitir comparaciones homogeneas sobre el mismo split de test.

Es relevante ahora porque forma parte de un esfuerzo abierto por estandarizar la evaluacion de deteccion de danos en carretera en imagenes de alta resolucion, un caso de uso de mantenimiento de infraestructuras donde el coste de los falsos negativos es alto. Sus resultados son modestos (47,59 mAP@50 y 26,71 mAP@50-95) y quedan por detras de RF-DETR Small (56,04 mAP@50), pero su latencia de 3,72 ms (269 FPS) en TensorRT bf16 lo hace atractivo para despliegue en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 11.156.019 (11,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); resolucion de entrenamiento y evaluacion: 1536 px |
| Tipos de cuantizacion | no disponible (el autor reporta latencia con TensorRT bf16; no se enumeran esquemas de cuantizacion soportados) |
| Idiomas soportados | no disponible (modelo de vision; no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el Hub; el ejemplo de uso descarga `best.pt` (PyTorch) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLOv8 (fine-tuning) |
| Dataset | dronefreak/HRP4K |
| Clases | 1 (`pothole`) |
| FLOPs | 164,7 B a 1536 px |
| Descargas / likes | 167 descargas, 0 likes |

## Arquitectura y entrenamiento

YOLOv8s es un detector de objetos de una etapa con backbone, neck y cabeza de deteccion anclaje-libre (anchor-free), tal como lo implementa la libreria Ultralytics. En este caso se parte de los pesos preentrenados de Ultralytics/YOLOv8 y se realiza un ajuste fino supervisado sobre HRP4K con una sola clase. No se emplea RLHF, DPO ni tecnicas de alineacion, ya que no es un modelo generativo de lenguaje.

El entrenamiento se ejecuto con 150 epocas configuradas y parada temprana en la epoca 108 (paciencia 30), batch automatico, resolucion de 1536 px, optimizador AdamW con learning rate 0,001 y semilla 0. El conjunto de entrenamiento efectivo es de 2.286 imagenes con 2.790 cajas, porque el archivo `train.json` oficial referencia 4.203 imagenes pero el archivo publicado solo incluye 2.286; los splits de validacion y test estan completos con 900 imagenes cada uno. La evaluacion se realiza con `val` de Ultralytics a 1536 px, confianza 0,001 e IoU 0,7, y la precision y el recall se reportan en la confianza de mejor F1. El pipeline de referencia es DetectionBench, disponible en GitHub.

## Capacidades

- Deteccion de objetos de una sola clase: baches (`pothole`) en imagenes de carretera en perspectiva de muy alta resolucion (3840x2160).
- Deteccion de objetos pequenos en fotogramas 4K: el modelo se entrena y evalua a 1536 px porque a 640 px los baches se reducen a unos pocos pixeles.
- Salida de cajas delimitadoras con puntuacion de confianza mediante la API `YOLO.predict` de Ultralytics.
- Sin soporte de tool calling, function calling ni agentes: no es un modelo de lenguaje.
- Sin capacidades multilingues: no procesa texto.
- Sin modo de razonamiento ni etiquetas think.
- No se documentan capacidades de segmentacion, clasificacion ni estimacion de pose en esta ficha; el pipeline declarado es unicamente object-detection.

## Casos de uso

- Inspeccion automatica de carreteras con camara vehicular: el modelo procesa fotogramas 4K en perspectiva frontal y localiza baches a 1536 px, donde los objetos pequenos siguen siendo distinguibles. Es adecuado porque se ha ajustado especificamente sobre HRP4K, un dataset con esa misma perspectiva y resolucion.
- Procesamiento en tiempo real a bordo de vehiculos: con 3,72 ms de latencia de red (269 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, puede ejecutarse en flujos de video a alta tasa de fotogramas para generar alertas o registros georreferenciados.
- Priorizacion de mantenimiento municipal: a partir de las detecciones de baches sobre recorridos grabados, un sistema aguas abajo puede agregar incidencias por tramo y planificar reparaciones. La salida de cajas con confianza permite aplicar umbrales conservadores para reducir falsos positivos.
- Etiquetado asistido y control de calidad de datasets: el modelo puede preanotar imagenes de carretera antes de la revision humana, acelerando la creacion de nuevos conjuntos de datos de dano vial.
- Integracion en pipelines de inspeccion con drones o vehiculos como linea base: aunque el autor advierte de que la generalizacion a otras posiciones de camara (aerea o montada en vehiculo) no esta probada, sirve como punto de partida para evaluar y reentrenar.
- Monitorizacion de flotas de reparto o transporte: desplegado junto a una camara frontal, permite registrar el estado del pavimento durante rutas habituales sin hardware especializado, siempre que la GPU de inferencia soporte el modelo a 1536 px.
- Benchmarking de detectores en alta resolucion: el modelo forma parte de una zoo con receta y evaluacion compartidas (RF-DETR, YOLO26, YOLOv8), por lo que resulta util como referencia reproducible en estudios comparativos de deteccion de objetos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de HRP4K (evaluacion con `val` de Ultralytics a 1536 px, confianza 0,001, IoU 0,7; precision y recall en la confianza de mejor F1; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 47,59 |
| mAP@50-95 (%) | 26,71 |
| Precision (%) | 59,81 |
| Recall (%) | 44,3 |
| Parametros | 11,2 M |
| FLOPs | 164,7 B a 1536 px |
| Latencia | 3,72 ms (269 FPS) |

Resultados por clase (unica clase del modelo):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| pothole | 47,59 | 26,71 |

Comparativa de la zoo HRP4K (misma receta DetectionBench y mismo split de test; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS para YOLO; YOLO a 1536 px y RF-DETR Nano/Small/Medium a 768/896/1024 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,9 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n | 48,58 | 26,24 | 58,0 | 46,58 | 1,68 |
| **YOLOv8s** | **47,59** | **26,71** | **59,81** | **44,3** | **3,72** |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Nota del autor: la precision/recall siguen la convencion de mejor F1 de cada framework, por lo que conviene comparar familias por mAP. Ademas, el split de test es pequeno (900 imagenes con 921 cajas), de modo que diferencias de alrededor de un punto de mAP estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 11,2 M de parametros, los pesos en fp32 ocupan aproximadamente 45 MB y en bf16/fp16 unos 22 MB; el consumo real depende sobre todo de la resolucion de entrada (1536 px) y del tamano de batch.
- GPU recomendadas: el autor mide latencia en una RTX 4070 SUPER con TensorRT bf16 (3,72 ms solo red, 269 FPS). No se reportan mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, segun la medicion publicada con RTX 4070 SUPER; no se documentan pruebas en GPU de gama inferior.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `YOLO.predict` con `best.pt`; el autor reporta latencia con TensorRT bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput estimados: 3,72 ms por imagen (269 FPS) en TensorRT bf16, batch 1, solo red y sin NMS, sobre RTX 4070 SUPER. No se proporcionan latencias en PyTorch ni con NMS incluido.

## Comparativa con modelos similares

Comparativa dentro de la zoo HRP4K, misma receta y mismo split de test:

| Modelo | Parametros | Contexto / resolucion | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hrp4k-yolov8s | 11,2 M | 1536 px | 47,59 | 26,71 | AGPL-3.0 | Hugging Face (dronefreak/hrp4k-yolov8s) |
| RF-DETR Small (HRP4K) | no disponible | 896 px | 56,04 | 31,54 | no disponible | en la zoo HRP4K |
| RF-DETR Nano (HRP4K) | no disponible | 768 px | 52,06 | 28,62 | no disponible | en la zoo HRP4K |
| YOLO26s (HRP4K) | no disponible | 1536 px | 48,65 | 27,16 | no disponible | en la zoo HRP4K |
| YOLOv8n (HRP4K) | no disponible | 1536 px | 48,58 | 26,24 | AGPL-3.0 (Ultralytics) | en la zoo HRP4K |

En terminos de precision bruta, RF-DETR Small supera a hrp4k-yolov8s en 8,45 puntos de mAP@50 y 4,83 puntos de mAP@50-95, a costa de 4,76 ms frente a 3,72 ms. Dentro de la propia familia YOLOv8 en HRP4K, YOLOv8n obtiene un mAP@50 ligeramente superior (48,58 frente a 47,59) con menor latencia (1,68 ms), diferencia que el autor considera dentro del ruido del split de test. Las licencias y disponibilidad de las variantes RF-DETR y YOLO26 no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de entrenamiento incompleto: el `train.json` oficial referencia 4.203 imagenes, pero el archivo publicado solo incluye 2.286, con 2.790 cajas. El modelo se ha entrenado con menos datos de los previstos.
- Una sola clase y objetivos dispersos: todos los objetos son `pothole`, con unos 1,2 baches por imagen. Aproximadamente un tercio de las imagenes de cada split no contiene ningun bache (789 de 2.286 en entrenamiento, 300 de 900 en validacion y 300 de 900 en test), por lo que cualquier falso positivo en una carretera limpia penaliza directamente la precision.
- Objetos pequenos en fotogramas muy grandes: las imagenes nativas son 3840x2160 y el bache mediano mide unos 61 px de ancho (0,05% del area; el 5% mas pequeno mide menos de 16 px). Los resultados dependen fuertemente de la resolucion de entrada; a 640 px la mayoria de baches se reducen a unos pocos pixeles.
- Cajas muy anchas y en perspectiva: la caja mediana es aproximadamente 2,9 veces mas ancha que alta, reflejando la perspectiva de la superficie de la carretera. La generalizacion a otras posiciones de camara (aerea o montada en vehiculo) no se ha probado.
- Split de test pequeno: 900 imagenes con 921 cajas, de modo que diferencias de alrededor de un punto de mAP entre modelos estan dentro del ruido.
- Precisión y recall no son directamente comparables entre familias: cada framework usa su convencion de mejor F1.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede resultar incompatible con productos propietarios. Conviene revisar las condiciones antes de un despliegue comercial.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen falsos positivos y falsos negativos propios de un detector con recall del 44,3% en test.
- No se documentan sesgos demograficos ni linguisticos; no hay informacion sobre sesgos por condiciones de iluminacion, clima o tipo de pavimento.
- No se documenta soporte de cuantizacion (INT8, FP16, GGUF) ni rendimiento en hardware distinto de la RTX 4070 SUPER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8s
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset (Scientific Data, 2026): doi:10.1038/s41597-026-07317-w
