# LawrenceBai/rfdetr-l-pcb-defect

## Resumen

BoardEye es un modelo de deteccion de objetos RF-DETR-Large afinado por LawrenceBai sobre el conjunto de datos DsPCBSD+ para detectar nueve clases de defectos superficiales en placas de circuito impreso (PCB). El modelo base es Roboflow/rf-detr-large, un detector transformer en tiempo real desarrollado por Roboflow y presentado en el articulo arXiv:2511.09554 (ICLR 2026). El repositorio contiene unicamente pesos (checkpoint EMA en `.pth` y exportacion ONNX) y alcanza un mAP@0.5:0.95 de 0.5397 y un mAP@0.5 de 0.8677 en reevaluacion independiente con `pycocotools`.

El modelo resuelve un problema de inspeccion optica industrial: la deteccion de defectos pequenos (mediana de anchura de caja de ~21 px sobre imagenes de 226x226) en placas PCB. Es relevante porque demuestra que un detector transformer de nueva generacion puede adaptarse a tareas de inspeccion industrial con un presupuesto de entrenamiento modesto (11 epocas, 748 pasos por epoca) y porque incluye un pipeline de exportacion ONNX que permite ejecutar inferencia en el navegador via onnxruntime-web sin GPU en servidor.

El modelo se entrena a 640 px y realiza inferencia a 704x704 (preset Large). La licencia es Apache-2.0 y el repositorio ocupa 0.3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Large (detector transformer en tiempo real, NAS, arXiv:2511.09554) |
| Parametros totales | no disponible (checkpoint de 128.05 MB en `.pth`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 (ONNX exportado en fp32); no se documentan otras |
| Idiomas soportados | en, zh (etiquetas y documentacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch, EMA), `.onnx` (opset 17, entrada estatica `[1,3,704,704]`) |
| Pipeline | object-detection |
| Libreria | torch |
| Tamano del repo | 0.3 GB |
| Resolucion de entrenamiento | 640 px |
| Resolucion de inferencia | 704 x 704 (preset Large) |
| Clases | 9 (HB, OP, SC, SH, BMFO, CS, MB, CFO, SP) |
| Modelo base | Roboflow/rf-detr-large |

## Arquitectura y entrenamiento

RF-DETR es un detector transformer en tiempo real cuya arquitectura fue descubierta mediante busqueda de arquitectura neuronal (NAS), segun el articulo *RF-DETR: Neural Architecture Search for Real-Time Detection Transformers* (Robinson et al., arXiv:2511.09554, aceptado en ICLR 2026). El modelo base rf-detr-large se afino sobre el conjunto DsPCBSD+ con formato COCO, a 640 px de entrada, durante 11 epocas (reanudadas desde un checkpoint v9 `checkpoint_best_ema.pth`), con 748 pasos por epoca y una tasa de aprendizaje de 5e-5. El entrenamiento se realizo en precision bf16 con Adam fusionado, aunque los pesos finales se guardan en un formato compatible con la inferencia estandar.

La cadena de entrenamiento documentada es v8 -> v9 -> v11a (tres etapas, diez epocas registradas); la ganancia de la ultima etapa sobre v9 es de +0.0008 mAP. Segun la model card, las mejoras reales provinieron del cambio a RF-DETR-L a 640 px y de corregir un bug de prefijo en el campo `file_name` del formato COCO, no de la reduccion de la tasa de aprendizaje. Se probo y rechazo el tiling con SAHI, que costo -23% de mAP. El repositorio conserva trece sondas preliminares archivadas, de las cuales once estan tabuladas en `docs/results.md`; sus cifras son registros del autor no verificados en este repositorio.

## Capacidades

- Deteccion de objetos en imagenes de PCB con 9 clases de defectos superficiales: HB (hole breakout), OP (open circuit), SC (short circuit), SH (solder hole), BMFO (burnt mark / fake open), CS (copper splash), MB (mouse bite), CFO (conducting filament) y SP (spurious copper).
- Deteccion de objetos pequenos (mediana de anchura de caja ~21 px en imagenes de 226x226).
- Inferencia en navegador mediante `model.onnx` y onnxruntime-web (WebGPU con fallback a WASM), sin enviar imagenes a un servidor.
- Exportacion ONNX con opset 17, 1,792 nodos y 41 operadores distintos, entrada estatica `[1,3,704,704]`.
- Integracion con la libreria `rfdetr==1.8.3` mediante la clase `RFDETRLarge` y el metodo `detect(imagen, threshold=...)`.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de NLP.

## Casos de uso

- Inspeccion optica automatizada (AOI) en linea de produccion: el modelo detecta las nueve clases de defectos en imagenes de PCB a 704x704, con mAP@0.5 de 0.8677, lo que permite clasificar y localizar defectos en placas antes de la fase de montaje. Es adecuado por su precision en deteccion de objetos pequenos y su velocidad de inferencia propia de un detector en tiempo real.
- Demo interactiva en navegador para clientes o tecnicos: el `model.onnx` incluido se ejecuta con onnxruntime-web (WebGPU o WASM) en el propio dispositivo del visitante, de modo que las imagenes de PCB no salen del navegador y no se requiere GPU en servidor.
- Control de calidad en laboratorio de I+D: investigadores pueden cargar `checkpoint_best_ema.pth` con `rfdetr==1.8.3` y evaluar defectos en lotes de imagenes con `pycocotools`, reproduciendo la reevaluacion documentada (mAP@0.5:0.95 = 0.5397).
- Clasificacion por clase de defecto para priorizacion de retrabajo: las AP por clase permiten distinguir defectos criticos como HB (AP 0.8321) de defectos mas dificiles como SP (AP 0.4025), lo que ayuda a definir umbrales de aceptacion por tipo de defecto.
- Prototipado de sistemas de inspeccion en entornos con recursos limitados: al ser un modelo de 128 MB en `.pth` y 121.6 MB en ONNX fp32, puede desplegarse en equipos de borde o en estaciones de trabajo sin GPU dedicada usando el fallback WASM.
- Generacion de conjuntos de datos etiquetados asistida: el modelo puede preanotar imagenes de PCB con las nueve clases para acelerar la creacion de nuevos datasets de inspeccion, revisando manualmente las detecciones por debajo de un umbral de confianza.
- Integracion en pipelines de CI/CD de vision: el repositorio incluye 27 tests (14 core + 13 inference) y CI en Python 3.12, lo que facilita validar regresiones del modelo antes de desplegarlo en produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| mAP@0.5:0.95 | 0.5397 | Reevaluacion independiente con `pycocotools` de `checkpoint_best_ema.pth`, 3 semillas (0/1/2) con `cudnn.deterministic` |
| mAP@0.5 | 0.8677 | Misma ejecucion |
| mAP@0.75 | 0.5710 | Misma ejecucion (coincide con `class_names.json`) |
| mAP@0.5:0.95 (pico de log) | 0.5411 | EMA registrado por el entrenador en la epoca 9 de `rfdetr_l_640_v11a_lrl` (`metrics.csv`); valor de log, no reevaluacion |
| AP_small | 0.4563 | Dato de `class_names.json` |
| AP_large | 0.7386 | Dato de `class_names.json` |

AP@0.5:0.95 por clase (registro de evaluacion agregado):

| Clase | AP | Clase | AP | Clase | AP |
|---|---|---|---|---|---|
| HB (hole breakout) | 0.8321 | OP (open circuit) | 0.5623 | SC (short circuit) | 0.5446 |
| SH (solder hole) | 0.5805 | BMFO (burnt mark / fake open) | 0.5006 | CS (copper splash) | 0.5167 |
| MB (mouse bite) | 0.4276 | CFO (conducting filament) | 0.4868 | SP (spurious copper) | 0.4025 |

Nota: `std = 0.0` y `CI95 = 0.0` en las tres semillas provienen del determinismo de la evaluacion (semillas fijas, cuDNN determinista), no de estabilidad del modelo. No se conservo el `eval_results.json` por imagen, por lo que 0.5397 esta verificado solo a nivel agregado. No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint `.pth` ocupa 128.05 MB y el ONNX fp32 121.6 MB, con entrada estatica `[1,3,704,704]`. En fp32 el modelo deberia caber en GPUs consumer de gama media, aunque no se documenta el pico de memoria.
- GPU recomendadas: no disponible; el modelo no especifica GPU objetivo. Al ser un detector en tiempo real de ~128 MB, es plausible su ejecucion en RTX 3060/4060 o superiores, pero es una estimacion no confirmada por el autor.
- Cabe en GPU consumer: si, segun el tamano de pesos (128 MB), aunque no se documenta VRAM pico ni latencia.
- Opciones de despliegue: `rfdetr==1.8.3` (PyTorch), ONNX Runtime (incluido onnxruntime-web con WebGPU y WASM para navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles. El modelo se describe como detector en tiempo real por su arquitectura base RF-DETR, pero no se aportan cifras de FPS o milisegundos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo base RF-DETR-Large (Roboflow) es el unico punto de referencia documentado, y la model card no incluye tablas comparativas frente a otros detectores (YOLO, DETR, etc.). Los datos de rendimiento disponibles son exclusivamente los del propio BoardEye sobre DsPCBSD+.

## Limitaciones y advertencias

- No es un sistema AOI de produccion validado: la model card indica explicitamente que se trata de investigacion en inspeccion optica industrial, no de un sistema de inspeccion optica automatizada validado para produccion.
- Rendimiento limitado por la geometria de los objetos pequenos: la mediana de anchura de caja es ~21 px en imagenes de 226x226, y AP_small (0.4563) es muy inferior a AP_large (0.7386); esta geometria, no la eleccion del detector, es lo que limita el mAP@0.5:0.95.
- Clases con AP bajo: SP (0.4025), MB (0.4276) y CFO (0.4868) tienen un rendimiento notablemente inferior a HB (0.8321); conviene revisar umbrales por clase en produccion.
- El tiling con SAHI fue probado y rechazado: costo -23% de mAP, por lo que no debe aplicarse sin reevaluar.
- Reproducibilidad incompleta: la version 1.8.3 de `rfdetr` es un registro del autor; el `training_config.json` empaquetado no contiene campo de version de paquete, y el `requirements.txt` de entrenamiento solo fija un minimo `>=1.8.0`. La reproducibilidad depende del lock de inferencia y de un registro del autor, no de un manifiesto de entrenamiento.
- No se conservo el `eval_results.json` por imagen, por lo que las metricas agregadas no pueden verificarse a nivel de imagen.
- Las cifras de las trece sondas preliminares archivadas son registros del autor no verificados (los directorios de ejecucion no estan presentes).
- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado sobre un unico dataset (DsPCBSD+) y puede no generalizar a otros tipos de PCB, iluminacion o camaras.
- Riesgo de alucinacion: no aplica en el sentido de NLP, pero si existe riesgo de falsos positivos/negativos en deteccion, especialmente en las clases con AP bajo.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y sin garantia; el modelo base Roboflow/rf-detr-large tambien es Apache-2.0 segun la informacion disponible.
- El modelo es solo de vision: no soporta texto, tool calling ni agentes; los idiomas en, zh se refieren a la documentacion y etiquetas, no a capacidades linguisticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawrenceBai/rfdetr-l-pcb-defect
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
- Resultados bilingues (Static Space): https://huggingface.co/spaces/LawrenceBai/boardeye-results
- Demo interactiva en navegador (Static Space): https://huggingface.co/spaces/LawrenceBai/boardeye-demo
- Repositorio GitHub: https://github.com/NextBai/boardeye
- Articulo RF-DETR: arXiv:2511.09554 (ICLR 2026)
