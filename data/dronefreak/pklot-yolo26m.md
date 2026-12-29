# dronefreak/pklot-yolo26m

## Resumen
pklot-yolo26m es un modelo de deteccion de objetos derivado de Ultralytics YOLO26 (variante media, 21,9 M de parametros) y ajustado por el usuario dronefreak sobre el conjunto de datos PKLot, que recoge imagenes de aparcamientos con plazas etiquetadas como libres u ocupadas. El modelo resuelve una tarea muy concreta: detectar cada plaza marcada en la imagen y clasificarla como «vacant» u «occupied», en lugar de realizar deteccion generica de vehiculos en forma de caja.

Su relevancia es practica: con 21,9 M de parametros y una latencia declarada de 3,71 ms por imagen a 960 px (unos 270 FPS en TensorRT bf16 sobre una RTX 4070 SUPER), sirve como base reproducible para sistemas de ocupacion de aparcamientos en vigilancia fija o infraestructura de ciudad inteligente. El ajuste se ha realizado con el pipeline DetectionBench, publico y comun a una comparativa de varios detectores sobre el mismo split, lo que facilita la evaluacion comparativa.

La ficha se centra en lo que el autor documenta: protocolo de entrenamiento, metricas sobre el split de test de PKLot, limitaciones de memorizacion por camara fija y detalles de licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26 (variante media, detector denso de una etapa; no se detalla la arquitectura interna en la model card) |
| Parametros totales | 21.832.164 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, deteccion por imagen) |
| Tipos de cuantizacion | FP32/BF16 en PyTorch; el autor reporta latencia con engine TensorRT bf16. No se listan cuantizaciones oficiales (INT8, GGUF, etc.) |
| Idiomas soportados | no disponible (modelo de vision; sin etiquetas de idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors como formato del repo en el Hub; el autor publica ademas `best.pt` (PyTorch/Ultralytics) para usar con `YOLO()` |
| Tarea | object-detection (clases `vacant`, `occupied`) |
| Resolucion de inferencia reportada | 960 px |
| FLOPs | 169,7 GFLOPs @ 960 px (segun el autor) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de ajuste | dronefreak/PKLot |

## Arquitectura y entrenamiento
El modelo es un ajuste fino (finetune) de Ultralytics YOLO26m, un detector de objetos de la familia YOLO26 orientado a deteccion en tiempo real. La model card no describe detalles de la arquitectura interna (bloques, atencion, head) ni del proceso de entrenamiento de la familia base; cita el paper arXiv:2606.03748 («Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models») como referencia de la arquitectura.

El ajuste se realizo con la receta de DetectionBench sobre el conjunto PKLot: 60 epocas, paciencia de early stopping de 15, batch automatico, imagenes a 960 px, optimizador AdamW con learning rate 0,001 y semilla 0. El objetivo del ajuste es detectar y clasificar cada plaza de aparcamiento marcada, no detectar coches genericos. Las particiones se agrupan por (aparcamiento, dia de captura), de modo que validacion y test miden generalizacion a dias no vistos sobre camaras ya vistas. No se documenta en la model card si la familia YOLO26 tiene tecnicas como decodificacion especulativa, atencion lineal o similares; la informacion disponible no las recoge.

## Capacidades
- Deteccion de cajas delimitadoras sobre imagenes de aparcamientos, con clasificacion en dos clases: `vacant` y `occupied`.
- Manejo de escenas muy densas: el autor reporta una media de unas 56 cajas por imagen (mediana 40, hasta 100; el aparcamiento PUCPR supera las 100 plazas marcadas).
- Deteccion a entrada de 960 px, con latencia medida sobre engine TensorRT bf16.
- Integracion con la libreria `ultralytics` mediante `YOLO("best.pt")` y la API `predict()`.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, vision generativa, tool calling, agentes, audio ni multilingue: es exclusivamente un detector de objetos.
- No se documentan modos de pensamiento ni etiquetas think (no aplica).

## Casos de uso
- Monitorizacion de ocupacion de plazas en aparcamientos con camara fija: el modelo clasifica cada plaza `vacant`/`occupied` y permite calcular la tasa de ocupacion en tiempo real. Es adecuado porque la tarea coincide exactamente con la de PKLot y la latencia de 3,71 ms por imagen (270 FPS) permite alimentar un panel de ocupacion con refresco por varios flujos.
- Control de aforo en aparcamientos disuasorios o de aeropuerto: contar plazas libres para informar de disponibilidad en senalizacion dinamica. El umbral de confianza (conf 0,25 por defecto en el ejemplo del autor) se ajusta segun la politica de sensibilidad.
- Analitica historica de ocupacion urbana: procesar secuencias de vigilancia para construir series temporales de ocupacion por franja horaria, usando el modelo detras de un pipeline off-line con las mismas cajas por plaza que el entrenamiento (escenarios de camara fija como en PKLot).
- Integracion en infraestructura de ciudad inteligente / smart parking: el modelo puede incrustarse en un pipeline de datos que alimenta una aplicacion de aparcamiento, siempre que se use sobre camaras con geometria similar a las del entrenamiento.
- Verificacion de disponibilidad en entornos controlados (concesionarios, campus, parkings privados): aplicable solo cuando la disposicion de plazas y las camaras son estables, porque el modelo aprende las geometrias concretas de PKLot (PUCPR, UFPR04, UFPR05).
- Punto de partida para ajuste adicional: por estar finetuneado sobre un detector YOLO26 generalista, sirve como inicializacion para datasets propios de ocupacion de aparcamientos con DetectionBench u otro pipeline Ultralytics, evitando entrenar desde cero.
- Comparativa de detectores: util como una de las entradas del zoo PKLot para evaluar familias (YOLOv8, YOLO11, YOLO26, RF-DETR) bajo una receta comun de DetectionBench.
- No es adecuado para deteccion generica de vehiculos en cualquier escena: el autor advierte explicitamente que no es «free-form car detection».

## Benchmarks y rendimiento
Metricas declaradas por el autor sobre el split de test de PKLot (evaluacion PyTorch con Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1; entrada 960 px):

| Metrica | Valor |
|---|---:|
| mAP@50 | 99,41 |
| mAP@50-95 | 94,92 |
| Precision | 99,60 |
| Recall | 99,64 |

Desglose por clase (split de test):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 99,48 | 96,51 |
| occupied | 99,34 | 93,34 |

Comparativa del zoo PKLot (misma receta DetectionBench; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS; YOLO a 960 px y RF-DETR a 512 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,60 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| **YOLO26m (este modelo)** | **99,41** | **94,92** | **99,60** | **99,64** | **3,71** |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,40 | 99,55 | 97,67 | 3,86 |

Notas del autor: la precision se midio en PyTorch, no sobre el engine bf16; en mAP@50 los modelos saturan (diferencias de centesimas), por lo que el autor recomienda usar mAP@50-95 para discriminar.

## Requisitos de hardware
- VRAM estimada para inferencia: no cuantificado por el autor. Con 21,9 M de parametros y entrada a 960 px, el peso del modelo es pequeno (decenas de MB); la mayor parte del consumo vendra de los mapas de activacion a 960 px y del tamaño de batch. No se reporta una cifra concreta de VRAM.
- GPU recomendadas: el autor mide latencia sobre una RTX 4070 SUPER con TensorRT bf16. No se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si. El autor reporta 3,71 ms por imagen (270 FPS) en una RTX 4070 SUPER, lo que demuestra que el modelo se ejecuta en GPUs consumer modernas. No se documentan mediciones en GPUs de gama baja ni en CPU.
- Opciones de despliegue: Ultralytics (via `YOLO("best.pt").predict(...)`), y exportacion a TensorRT bf16 es la ruta medida por el autor. No se documentan pesos GGUF ni integracion con vLLM, TGI, llama.cpp u Ollama (son herramientas de modelos de lenguaje y no encajan con este detector). El ejemplo de la model card usa `huggingface_hub.hf_hub_download` para descargar `best.pt`.
- Latencia y throughput: 3,71 ms por imagen (270 FPS) a 960 px, TensorRT bf16, batch 1, red neuronal sola (sin NMS), RTX 4070 SUPER. No se reportan metricas de throughput multi-stream ni de latencia en CPU.

## Comparativa con modelos similares
Comparativa dentro del zoo PKLot del autor, todos con la misma receta DetectionBench y el mismo split de test de PKLot:

| Modelo | Parametros | Resolucion | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---:|---|---:|---:|---:|---|
| **pklot-yolo26m (YOLO26m)** | 21,9 M | 960 px | 99,41 | 94,92 | 3,71 | AGPL-3.0 |
| YOLO26n | no disponible | 960 px | 99,42 | 94,60 | 0,91 | no disponible en la info |
| YOLO26s | no disponible | 960 px | 99,31 | 94,32 | 1,73 | no disponible en la info |
| YOLOv8m | no disponible | 960 px | 98,41 | 95,40 | 3,86 | no disponible en la info |
| YOLOv8s | no disponible | 960 px | 99,33 | 95,33 | 1,62 | no disponible en la info |
| YOLOv8n | no disponible | 960 px | 99,42 | 94,85 | 0,77 | no disponible en la info |
| YOLO11n | no disponible | 960 px | 99,42 | 94,99 | 0,84 | no disponible en la info |
| RF-DETR Nano | no disponible | 512 px | 98,93 | 91,63 | 1,58 | no disponible en la info |

Observaciones basadas en los datos del autor: pklot-yolo26m rinde en mAP@50 al nivel de los modelos pequenos (diferencias de centesimas) y en mAP@50-95 queda por debajo de YOLOv8s, YOLO11n y YOLOv8m, pero por encima de YOLO26n, YOLO26s y RF-DETR Nano. Su coste (3,71 ms, 169,7 GFLOPs a 960 px) es mayor que el de los modelos «n» y «s» del propio zoo. No se dispone de comparativas contra otros modelos fuera de esta receta.

## Limitaciones y advertencias
- No es deteccion generica de coches: el modelo trata cada plaza marcada como una caja a clasificar (`vacant`/`occupied`). Las metricas reflejan esa tarea mas sencilla y dependiente de la localizacion, no la deteccion general de vehiculos ni los numeros de la literatura de clasificacion de PKLot.
- Memorizacion por camara fija: las 12.417 imagenes provienen de solo tres camaras estacionarias (PUCPR, UFPR04, UFPR05) y cada plaza ocupa practicamente la misma posicion en pixeles en todos los fotogramas. El detector puede memorizar las disposiciones por camara. Las particiones se agrupan por (aparcamiento, dia de captura), de modo que validacion y test miden generalizacion a dias nuevos sobre camaras vistas, no a aparcamientos o emplazamientos nuevos. Por ello el mAP@50 satura muy rapido y el autor recomienda mirar mAP@50-95.
- Escenas muy densas: 56 cajas por imagen de media (mediana 40, hasta 100; PUCPR supera las 100 plazas marcadas). Aproximadamente un tercio de las imagenes alcanza ese techo de 100 cajas, lo que puede afectar al recuento en aparcamientos mas grandes que los de entrenamiento.
- Cajas mas holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen poligono de contorno en la version publicada, solo rectangulo rotado, lo que produce cajas alineadas mas holgadas (IoU medio ~0,85 contra las derivadas de contorno). Esto introduce ruido en el entrenamiento y evaluacion.
- Condiciones climaticas raras: predominan dias soleados y nublados; los fotogramas de lluvia son escasos, por lo que el rendimiento bajo lluvia se mide sobre pocos ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte. Para uso comercial o distribucion como servicio es necesario revisar las implicaciones de AGPL-3.0 (obligacion de ofrecer el codigo fuente completo a los usuarios del servicio). No es una licencia permisiva tipo MIT o Apache-2.0.
- Riesgo de alucinacion en sentido estricto no aplica (modelo de vision), pero si existe riesgo de falsos positivos/negativos y de deteccion erronea de cajas en disposiciones de plaza no vistas.
- Idiomas: no aplica; no hay etiquetas de idioma en el modelo.
- No hay modelos similares ajenos a la receta DetectionBench con metricas comparables en la informacion disponible; la comparativa se limita al zoo del autor.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/dronefreak/pklot-yolo26m
- Dataset PKLot en el Hub: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLO26: https://arxiv.org/abs/2606.03748
- Paper original de PKLot (de Almeida et al., 2015): DOI 10.1016/j.eswa.2015.02.009
