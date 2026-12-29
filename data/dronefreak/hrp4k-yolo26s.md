# dronefreak/hrp4k-yolo26s

## Resumen

hrp4k-yolo26s es un modelo de deteccion de objetos derivado de Ultralytics YOLO26 (variante "s", small), ajustado por el usuario dronefreak sobre el conjunto de datos HRP4K para detectar baches en imagenes de carretera en alta resolucion. Resuelve un problema concreto de inspeccion de infraestructura: la localizacion de danos en el firme (potholes) en fotografias de 3840x2160 tomadas en perspectiva desde carretera, donde los objetos son muy pequenos respecto al encuadre.

El modelo tiene 9.986.622 parametros (aproximadamente 10,0 M) y se distribuye en formato PyTorch (.pt) compatible con la libreria Ultralytics y con pesos en safetensors en el repositorio. Es relevante porque forma parte de un zoo comparativo (DetectionBench) con una receta y evaluacion comunes frente a RF-DETR y la familia YOLOv8, lo que permite comparar rendimiento real en un caso de deteccion de objetos pequenos y clases unicas.

El ajuste se realizo durante 150 epocas (detenido en la 86) a 1536 px, con AdamW y learning rate 0.001. La licencia es AGPL-3.0, lo que condiciona su uso en productos comerciales cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | 9.986.622 (10,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 1536 px en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia con TensorRT bf16; no se listan cuantizaciones soportadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) para Ultralytics; repositorio etiquetado con safetensors |

## Arquitectura y entrenamiento

Se trata de un detector de una etapa de la familia YOLO26 de Ultralytics (articulo arXiv:2606.03748), en su variante small. El modelo base es Ultralytics/YOLO26 y se ha ajustado por transferencia (finetune) sobre el dataset HRP4K con la herramienta DetectionBench. No se dispone en la informacion proporcionada de detalles internos de la arquitectura (modulos, atencion, contornos de la red) mas alla de su naturaleza como detector YOLO.

El entrenamiento se realizo durante 150 epocas con parada temprana en la 86 (paciencia 30), batch automatico, resolucion de 1536 px, optimizador AdamW con learning rate 0.001 y semilla 0. La evaluacion se hace con `val` de Ultralytics (conf 0.001, IoU 0.7). El conjunto de entrenamiento efectivo es de 2.286 imagenes con 2.790 cajas, ya que la particion oficial de train referencia 4.203 imagenes pero solo se distribuyeron 2.286; validacion y test estan completos con 900 imagenes cada uno. La clase es unica ("pothole") y aproximadamente un tercio de las imagenes de cada particion no contiene ningun bache.

## Capacidades

- Deteccion de objetos en imagenes: localizacion de baches (clase unica "pothole") en fotografias de carretera en alta resolucion (3840x2160).
- Deteccion de objetos pequenos: entrenado y evaluado a 1536 px para preservar objetos que en el fotograma nativo miden unos 61 px de ancho mediano.
- Inferencia en tiempo real: 4,55 ms por imagen (220 FPS) segun el autor en TensorRT bf16, batch 1, RTX 4070 SUPER (red sin NMS).
- Integracion con el ecosistema Ultralytics (`YOLO(...).predict(...)`) y carga directa desde Hugging Face mediante `hf_hub_download`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision multimodal ni audio: es exclusivamente un detector de imagenes.

## Casos de uso

- Inspeccion automatizada de carreteras: procesar lotes de fotografias de 4K tomadas en perspectiva para marcar la posicion de baches, aprovechando que el modelo fue afinado a 1536 px para objetos pequenos.
- Filtrado previo en pipelines de mantenimiento: usar el modelo como etapa rapida (220 FPS en RTX 4070 SUPER) para descartar imagenes sin dano y priorizar las que requieren revision humana.
- Integracion en vehiculos o drones de inspeccion: el bajo coste computacional (10 M de parametros) permite desplegarlo en equipos con GPU de gama media o embebidos para deteccion en linea.
- Estudio comparativo de detectores: al compartir receta y evaluacion en DetectionBench, sirve como referencia frente a RF-DETR y YOLOv8 en experimentos de deteccion de objetos pequenos.
- Generacion de inventarios de dano: agregar las detecciones sobre secuencias de imagenes para estimar la densidad de baches por tramo y planificar reparaciones.
- Prototipado academico: base de partida para investigar deteccion de danos en firme con una licencia abierta y pesos publicos descargables.

## Benchmarks y rendimiento

Resultados declarados por el autor (split de test de HRP4K a 1536 px, `val` de Ultralytics con conf 0.001 e IoU 0.7; precision y recall al mejor F1). No estan verificados por el Hub.

| Metrica | Valor |
|---|---:|
| mAP@50 | 48,65 |
| mAP@50-95 | 27,16 |
| Precision | 60,04 |
| Recall | 46,91 |
| Parametros | 10,0 M |
| FLOPs | 131,3 B @ 1536 px |
| Latencia | 4,55 ms (220 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del zoo HRP4K (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| **YOLO26s (este modelo)** | **48,65** | **27,16** | **60,04** | **46,91** | **4,55** |
| YOLOv8n | 48,58 | 26,24 | 58,00 | 46,58 | 1,68 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,30 | 3,72 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Nota del autor: la latencia se midio en TensorRT bf16 con batch 1 en RTX 4070 SUPER, solo red; YOLO a 1536 px y RF-DETR a 768/896/1024 px (Nano/Small/Medium), sin NMS para YOLOv8 y YOLO26. La precision/recall siguen la convencion de mejor F1 de cada framework.

## Requisitos de hardware

- Parametros: 10,0 M, lo que supone aproximadamente 40 MB en fp32 y unos 20 MB en fp16/bf16 solo para los pesos (estimacion a partir del numero de parametros, no reportada por el autor).
- GPU recomendadas: el autor reporta latencia en RTX 4070 SUPER (TensorRT bf16, 4,55 ms, 220 FPS). Dada la naturaleza de detector pequeno (10 M), cabe en GPUs de consumo como RTX 4090, RTX 4070, RTX 3060 o similares; no se publican mediciones en A100, H100 ni en GPU integradas.
- Cabe en GPU consumer: si, por tamano de modelo, aunque la resolucion de entrada de 1536 px es la que determina el consumo de memoria de activaciones; no se dispone de cifras de VRAM concretas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (bf16 reportado por el autor); no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un detector YOLO).
- Latencia y throughput: 4,55 ms y 220 FPS por imagen (solo red, sin NMS) en RTX 4070 SUPER con TensorRT bf16; se desconoce el rendimiento en PyTorch o en otros entornos.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| hrp4k-yolo26s | 48,65 | 27,16 | 10,0 M | 1536 px | AGPL-3.0 | Hub, Ultralytics |
| YOLO26m (zoo HRP4K) | 51,62 | 29,83 | no disponible en la informacion | 1536 px | AGPL-3.0 (heredada de Ultralytics) | mismo zoo |
| RF-DETR Small (zoo HRP4K) | 56,04 | 31,54 | no disponible en la informacion | 896 px en evaluacion | no disponible | mismo zoo |
| YOLOv8n (zoo HRP4K) | 48,58 | 26,24 | no disponible en la informacion | 1536 px | no disponible | mismo zoo |

En el zoo HRP4K, RF-DETR Small obtiene el mayor mAP@50 (56,04) y mAP@50-95 (31,54) con latencia similar (4,76 ms), mientras que YOLO26s queda por delante de YOLOv8n (48,58 mAP@50) y YOLOv8s (47,59), pero por detras de YOLO26m y las variantes RF-DETR. El autor advierte que el split de test es pequeno (900 imagenes, 921 cajas), por lo que diferencias de aproximadamente 1 punto de mAP caen dentro del ruido.

## Limitaciones y advertencias

- El modelo solo detecta la clase "pothole"; no reconoce otros tipos de dano (grietas, baches profundos, etc.).
- Sesgo y dominio: entrenado y evaluado con imagenes fijas de 3840x2160 en perspectiva de carretera; la generalizacion a otras camaras (aerea, montada en vehiculo) no esta probada. Las cajas medianas son unas 2,9 veces mas anchas que altas, reflejando la perspectiva del dataset.
- Objetos pequenos: el bache mediano mide unos 61 px en el fotograma nativo (0,05% del area) y el 5% mas pequeno, menos de 16 px; si se reduce la resolucion de entrada a 640 px, los baches pasan a unos pocos pixeles y el rendimiento cae.
- Falsos positivos: aproximadamente un tercio de cada particion no tiene baches, por lo que cualquier deteccion en una carretera limpia reduce la precision.
- Datos de entrenamiento incompletos: solo 2.286 de las 4.203 imagenes del train oficial estan disponibles, lo que puede limitar la cobertura.
- Test pequeno (900 imagenes, 921 cajas): las diferencias de ~1 punto de mAP deben interpretarse con cautela.
- Riesgo de alucinacion: como detector, puede generar detecciones falsas en imagenes fuera de dominio; no se han medido curvas de confianza fuera de HRP4K.
- Licencia AGPL-3.0: impone obligaciones de distribucion de codigo fuente en productos que integren el modelo; revisar antes de su uso comercial en software cerrado.
- La precision/recall se reportan al mejor F1 y no se han verificado por el Hub; la latencia se midio en TensorRT bf16, no en PyTorch ni con NMS incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolo26s
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Articulo del dataset (HRP4K, Scientific Data): doi:10.1038/s41597-026-07317-w
- Articulo de arquitectura (YOLO26): arXiv:2606.03748
- Imagen de demostracion: hrp4k_yolo26s_showcase.jpg en el repositorio
- Matriz de confusion: confusion_matrix_normalized.png en el repositorio
