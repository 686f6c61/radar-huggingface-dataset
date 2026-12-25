# dronefreak/hrp4k-yolo26s

## Resumen

hrp4k-yolo26s es un modelo de deteccion de objetos de una sola clase (baches, "pothole") obtenido mediante fine-tuning de Ultralytics YOLO26s sobre el conjunto de datos HRP4K, un dataset de imagenes de carretera en perspectiva de muy alta resolucion (3840x2160, 4K). Lo publica el usuario dronefreak en Hugging Face y esta orientado a la inspeccion de infraestructura viaria y la deteccion de dano en calzada.

El modelo resuelve el problema de localizar objetos pequenos en fotogramas 4K: el bache mediano mide unos 61 px de ancho sobre la imagen nativa (aproximadamente el 0,05 % del area), y el 5 % mas pequeno queda por debajo de los 16 px. Con 9.986.622 parametros y 131,3 GFLOPs a 1536 px, es un detector compacto pensado para inferencia en tiempo real (4,55 ms por imagen, unas 220 FPS con TensorRT bf16 en una RTX 4070 SUPER).

Su relevancia actual radica en que forma parte de un zoo de modelos comparados bajo una misma receta y evaluacion (DetectionBench) sobre HRP4K, lo que permite contrastar familias de detectores (YOLO26, YOLOv8, RF-DETR) en una tarea de deteccion de objetos pequenos en alta resolucion. La licencia AGPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics YOLO26, detector end-to-end; sin NMS segun la model card) |
| Parametros totales | 9.986.622 (aproximadamente 10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen, evaluado a 1536 px) |
| Tipos de cuantizacion | No disponible (la model card reporta motor TensorRT bf16 para latencia; no detalla otras cuantizaciones) |
| Idiomas soportados | No aplica (deteccion de objetos); no disponibles en metadatos |
| Licencia | agpl-3.0 |
| Formato de pesos | best.pt (PyTorch/Ultralytics) y safetensors (tag del Hub); libreria ultralytics |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ultralytics YOLO26s (referencia arXiv:2606.03748, "Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"), un detector de objetos de vision por computador de ultima generacion que, segun la model card, no requiere NMS ("no NMS needed"). Se parte del checkpoint base Ultralytics/YOLO26 y se ajusta sobre HRP4K con la receta de DetectionBench.

El entrenamiento se realizo durante 150 epocas (detenido en la 86), con paciencia 30, batch automatico, resolucion de entrada de 1536 px, optimizador AdamW con lr 0,001 y semilla 0. El conjunto de entrenamiento efectivo fue de 2.286 imagenes y 2.790 cajas, porque el archivo oficial `train.json` referencia 4.203 imagenes pero solo se distribuyeron 2.286; los splits de validacion y test estan completos con 900 imagenes cada uno. La tarea es de clase unica (`pothole`), con una media de unas 1,2 cajas por imagen y aproximadamente un tercio de imagenes sin bache en cada split. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector visual.

## Capacidades

- Deteccion de objetos en imagenes de carretera en perspectiva, con una unica clase: bache (`pothole`).
- Deteccion de objetos pequenos en fotogramas de alta resolucion (4K nativo, evaluado a 1536 px).
- Inferencia end-to-end sin necesidad de NMS, segun la model card.
- Salida compatible con la API de Ultralytics (`model.predict`), con umbral de confianza configurable (por ejemplo `conf=0.25`).
- Uso como componente en pipelines de inspeccion visual y analisis de imagenes de carretera.
- Soporte multilingue: no aplica (modelo visual).
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Capacidades de agente o razonamiento multi-paso: no aplica.

## Casos de uso

- Inspeccion automatica de carreteras con camaras de vehiculo: procesar fotogramas 4K para localizar baches en calzada; el modelo esta entrenado a 1536 px y con cajas de perspectiva vial, lo que encaja con camaras montadas en vehiculos.
- Mantenimiento predictivo de infraestructura: priorizar tramos con mayor densidad de baches a partir de las detecciones, integrando el modelo en un pipeline de analisis por lotes.
- Inventario y cartografiado de dano viario: georreferenciar detecciones sobre secuencias de video para generar mapas de incidencias.
- Monitorizacion continua con camaras fijas o sistemas embarcados: su baja latencia (4,55 ms, 220 FPS en RTX 4070 SUPER con TensorRT bf16) permite procesar video en tiempo real en un solo flujo.
- Base para modelos de segmentacion o clasificacion de severidad: usar las cajas detectadas como regiones candidatas para etapas posteriores de analisis.
- Investigacion comparativa de detectores: el modelo forma parte del zoo de HRP4K evaluado con DetectionBench, util para reproducir y comparar familias (YOLO26, YOLOv8, RF-DETR) bajo una misma receta.
- Prototipado rapido con Ultralytics: descarga de `best.pt` desde el Hub e inferencia directa con `YOLO(...)`, useful para validar la viabilidad de un caso de uso antes de reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre el split de test de HRP4K a 1536 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1:

| Metrica | Valor |
|---|---:|
| mAP@50 | 48,65 % |
| mAP@50-95 | 27,16 % |
| Precision | 60,04 % |
| Recall | 46,91 % |

Tabla comparativa del zoo HRP4K publicada en la model card (split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s (este modelo) | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n | 48,58 | 26,24 | 58,00 | 46,58 | 1,68 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,30 | 3,72 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Notas de medicion: la latencia se midio con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red (sin NMS); los YOLO a 1536 px y los RF-DETR Nano/Small/Medium a 768/896/1024 px. La precision y el recall siguen la convencion de best-F1 de cada framework, por lo que no son directamente comparables entre familias. La accuracy se midio en PyTorch, no en el motor bf16. FLOPs: 131,3 GFLOPs a 1536 px. Ademas, en el conjunto de test hay 900 imagenes con 921 cajas, por lo que diferencias de aproximadamente 1 punto de mAP entre modelos estan dentro del ruido.

## Requisitos de hardware

- Modelo de apenas 10 M de parametros: la inferencia es muy ligera y cabe en cualquier GPU consumer reciente.
- VRAM estimada: no disponible en la informacion proporcionada; por tamano de pesos (del orden de decenas de MB en fp32) es previsible que quepa ampliamente en GPUs de 8 GB, incluso con resoluciones de entrada altas.
- GPU recomendadas: RTX 4070 SUPER citada como referencia (4,55 ms con TensorRT bf16); cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) o datacenter (A100, H100) es sobredimensionada para el modelo.
- Despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (configuracion medida), y en principio otros formatos que soporte Ultralytics; el empleo de llama.cpp, Ollama o vLLM no aplica a un detector visual.
- Latencia y throughput: 4,55 ms por imagen y unas 220 FPS a batch 1 en RTX 4070 SUPER con TensorRT bf16, solo red y sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLO26s (este) | 10,0 M | 48,65 | 27,16 | 4,55 | AGPL-3.0 | Hugging Face |
| YOLO26m | No disponible | 51,62 | 29,83 | 9,92 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLOv8s | No disponible | 47,59 | 26,71 | 3,72 | AGPL-3.0 (Ultralytics) | Ultralytics |
| RF-DETR Small | No disponible | 56,04 | 31,54 | 4,76 | No disponible | No disponible |

RF-DETR Small obtiene el mejor mAP (56,04) con latencia similar (4,76 ms), pero se evaluo a 896 px frente a los 1536 px de YOLO26s, por lo que la comparacion no es homogenea en resolucion. YOLO26m supera a YOLO26s en mAP (51,62 frente a 48,65) a costa de mas que duplicar la latencia (9,92 frente a 4,55 ms). Los YOLOv8 quedan por debajo en mAP con latencias comparables o peores. La licencia de RF-DETR no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Clase unica y objetivos poco densos: solo detecta `pothole`, con unas 1,2 cajas por imagen y un tercio de imagenes sin bache; los falsos positivos sobre calzada limpia penalizan directamente la precision.
- Objetos muy pequenos: en imagenes 4K el bache mediano mide unos 61 px de ancho y el 5 % mas pequeno menos de 16 px; a resoluciones de entrada bajas (por ejemplo 640 px) los baches se reducen a unos pocos pixeles y el rendimiento cae.
- Cajas de perspectiva vial: la caja mediana es unas 2,9 veces mas ancha que alta; la generalizacion a otras posiciones de camara (aerea, montada en vehiculo) no esta probada.
- Split de test pequeno (900 imagenes, 921 cajas): diferencias de aproximadamente 1 punto de mAP entre modelos estan dentro del ruido.
- Conjunto de entrenamiento incompleto: el `train.json` oficial referencia 4.203 imagenes pero solo se liberaron 2.286, lo que puede limitar la cobertura frente al dataset completo.
- Sesgos: no se documentan analisis de sesgo; el dataset es de un dominio concreto (carreteras en perspectiva) y el modelo probablemente no generalice a otros paises, condiciones de iluminacion o tipos de superficie no representados.
- Riesgo de alucinacion: como detector, el riesgo se traduce en falsos positivos y negativos; no hay evaluacion de calibracion publicada.
- Licencia AGPL-3.0: obliga a liberar el codigo de los programas que hagan uso del modelo si se ofrecen en red; revisar antes de uso comercial propietario.
- Precaucion de medicion: la latencia reportada es solo de red (sin NMS ni pre/postprocesado) en TensorRT bf16; la accuracy se midio en PyTorch, no en el motor bf16.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolo26s
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper del dataset HRP4K: https://doi.org/10.1038/s41597-026-07317-w (Chen et al., Scientific Data, vol. 13, p. 961, 2026)
- Paper de YOLO26: https://arxiv.org/abs/2606.03748 (Jocher et al., arXiv:2606.03748, 2026)
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
