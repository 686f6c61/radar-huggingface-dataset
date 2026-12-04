# LawrenceBai/rfdetr-l-pcb-defect

## Resumen

RF-DETR-L para deteccion de defectos en placas de circuito impreso (PCB) es un ajuste fino del detector RF-DETR-Large de Roboflow, publicado por LawrenceBai bajo licencia Apache-2.0. El modelo parte de la arquitectura RF-DETR (Real-Time Detection Transformer) descrita en arXiv:2511.09554 y aceptada en ICLR 2026, y se ha especializado sobre el conjunto de datos DsPCBSD+ para identificar nueve tipos de defectos superficiales en PCB, una tarea de inspeccion optica industrial con objetos de muy pequeno tamano.

El modelo resuelve el problema concreto de la deteccion de defectos en fabricacion electronica, donde los fallos tipicos (rotura de taladro, circuito abierto, cortocircuito, salpicadura de cobre, mordedura de raton, etc.) ocupan pocos pixeles en la imagen. Se entreno a 640 px y se infiere en el preset Large de 704 x 704, con un mAP@0.5:0.95 de 0.5397 verificado de forma independiente con pycocotools. El repositorio incluye pesos en PyTorch, un export ONNX en fp32 y la configuracion de entrenamiento.

Es relevante ahora porque demuestra que un detector transformer en tiempo real puede ajustarse a dominios industriales de objetos pequenos con un coste computacional contenido, y porque publica un flujo completo de inferencia en navegador mediante onnxruntime-web, lo que permite desplegar la deteccion sin GPU de servidor. La model card es explicitamente cauta: se trata de investigacion en inspeccion optica, no de un sistema AOI validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detection transformer en tiempo real, busqueda de arquitectura neuronal) |
| Parametros totales | no disponible (pesos de 128.05 MB en fp32) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; se distribuye fp32 en PyTorch y ONNX |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | .pth (PyTorch) y .onnx (opset 17, entrada estatica [1,3,704,704]) |

## Arquitectura y entrenamiento

El modelo es un RF-DETR-Large, un detector transformer en tiempo real cuya arquitectura se obtuvo mediante busqueda de arquitectura neuronal, segun el paper de Robinson et al. (arXiv:2511.09554, ICLR 2026). Se ajusto sobre el conjunto DsPCBSD+, que contiene nueve clases de defectos superficiales de PCB: HB (hole breakout), SH (solder hole), OP (open circuit), BMFO (burnt mark / fake open), MB (mouse bite), CFO (conducting filament), SC (short circuit), CS (copper splash) y SP (spurious copper). El entrenamiento se realizo a 640 px con 11 epocas en modo reanudado, learning rate 5e-5 y 748 pasos por epoca, partiendo de un checkpoint v9 (best EMA) dentro de una cadena de tres etapas v8, v9 y v11a.

La receta esta documentada en el `training_config.json` empaquetado, aunque la model card advierte que la version 1.8.3 del paquete es un registro del autor y no un campo del manifiesto de entrenamiento; la reproducibilidad se apoya en el lock de inferencia (`rfdetr==1.8.3`) y en registros del autor. La mejora de la etapa final sobre v9 fue de solo +0.0008 mAP; los saltos reales provinieron del cambio a RF-DETR-L a 640 px y de corregir un bug de prefijo `file_name` en el layout COCO. Se probo y descarto el slicing SAHI, que costo un -23% de mAP. No se menciona RLHF ni DPO, al tratarse de un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes de PCB con nueve clases de defectos superficiales.
- Deteccion de objetos pequenos: el modelo reporta AP_small = 0.4563 frente a AP_large = 0.7386.
- Inferencia en navegador mediante onnxruntime-web (WebGPU primero, WASM como respaldo) con el `model.onnx` incluido.
- Export ONNX con entrada estatica de 704 x 704, opset 17, 1.792 nodos.
- Uso local con la libreria `rfdetr==1.8.3` mediante la clase `RFDETRLarge` y el metodo `detect`.
- Soporte de umbral de confianza configurable en inferencia (por ejemplo, `threshold=0.3`).
- No se documentan capacidades de tool calling, agentes, texto generativo, vision general, audio ni modo de razonamiento.

## Casos de uso

- Inspeccion optica automatizada en linea de fabricacion de PCB: el modelo detecta defectos como cortocircuitos, circuitos abiertos o salpicaduras de cobre sobre imagenes de la placa, y puede integrarse en un pipeline de vision industrial para el triaje previo a la revision humana.
- Control de calidad en lotes de prototipos: dado que el modelo se infiere a 704 x 704 con pesos de 128 MB, puede ejecutarse en una estacion de trabajo con GPU consumer para revisar imagenes de prototipos antes de pasar a produccion.
- Demo interactiva sin subida de datos: el `model.onnx` permite ejecutar la inferencia en el navegador del visitante, util para demostraciones a clientes o auditores donde las imagenes no pueden salir del dispositivo.
- Investigacion en deteccion de objetos pequenos: sirve como linea base reproducible para comparar tecnicas de aumento de resolucion, tiling o funciones de perdida en dominios de objetos pequenos, con la advertencia de que el slicing SAHI fue descartado por perdida de mAP.
- Etiquetado asistido y pre-anotacion: el modelo puede generar cajas candidatas sobre nuevas imagenes de PCB para que un anotador las revise, reduciendo el coste de construir un dataset propio.
- Formacion y docencia: el repositorio incluye 27 tests (14 core y 13 de inferencia) con CI en Python 3.12, lo que lo convierte en un ejemplo practico de ajuste de un detector transformer y de export ONNX para cursos de vision por computador.
- Analisis de causas raiz en fabricacion: la clasificacion por clase de defecto (HB, OP, SC, etc.) permite agregar estadisticas de fallos por tipo y correlacionarlas con etapas del proceso.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| mAP@0.5:0.95 | 0.5397 | reevaluacion independiente con pycocotools, 3 semillas |
| mAP@0.5 | 0.8677 | misma ejecucion |
| mAP@0.75 | 0.5710 | misma ejecucion |
| mAP@0.5:0.95 (pico en log) | 0.5411 | EMA registrada por el trainer en epoca 9 |
| AP_small | 0.4563 | evidencia de cuello de botella en objetos pequenos |
| AP_large | 0.7386 | misma fuente |

| Clase | AP@0.5:0.95 | Clase | AP@0.5:0.95 | Clase | AP@0.5:0.95 |
|---|---|---|---|---|---|
| HB (hole breakout) | 0.8321 | OP (open circuit) | 0.5623 | SC (short circuit) | 0.5446 |
| SH (solder hole) | 0.5805 | BMFO (burnt mark / fake open) | 0.5006 | CS (copper splash) | 0.5167 |
| MB (mouse bite) | 0.4276 | CFO (conducting filament) | 0.4868 | SP (spurious copper) | 0.4025 |

La desviacion estandar y el intervalo de confianza del 95% son 0.0 entre las tres semillas, lo que refleja determinismo en la evaluacion (semillas fijas y cuDNN determinista), no estabilidad del modelo. El `eval_results.json` por imagen no se conservo, por lo que 0.5397 solo esta verificado a nivel agregado. No se han publicado comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos fp32 ocupan aproximadamente 128 MB, por lo que la VRAM necesaria es modesta y dominada por activaciones y resolucion de entrada.
- GPU recomendadas: no especificadas por el autor; por el tamano del modelo, una GPU consumer moderna es suficiente para inferencia a 704 x 704.
- Cabe en GPU consumer: si, dado el tamano de los pesos y la resolucion de entrada.
- Opciones de despliegue: PyTorch con `rfdetr==1.8.3`, ONNX Runtime (incluido onnxruntime-web con WebGPU o WASM para navegador). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR-L PCB defect (este modelo) | no disponible (128 MB fp32) | 704 x 704 | mAP@0.5:0.95 = 0.5397 | Apache-2.0 | Hugging Face |
| Roboflow/rf-detr-large (base) | no disponible | preset Large | no disponible en esta ficha | Apache-2.0 (segun model card) | Hugging Face |
| DsPCBSD+ con otros detectores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa con otros detectores de defectos en PCB no esta disponible.

## Limitaciones y advertencias

- Modelo de investigacion en inspeccion optica industrial; el autor indica explicitamente que no es un sistema AOI validado para produccion.
- El rendimiento esta limitado por la geometria de los objetos: la anchura mediana de caja es de unos 21 px en una imagen fuente de 226 x 226, lo que explica el bajo AP_small (0.4563) y lastra el mAP global.
- El `eval_results.json` por imagen no se conservo; la metrica principal solo esta verificada a nivel agregado.
- La version 1.8.3 del paquete es un registro del autor, no un campo del `training_config.json`; la reproducibilidad del entrenamiento no esta garantizada por un manifiesto.
- Los resultados de las trece pruebas preliminares archivadas son registros del autor y no estan verificados; los directorios de ejecucion no estan presentes.
- El slicing SAHI se probo y se descarto por una perdida de -23% de mAP; no se recomienda aplicarlo sin revalidacion.
- El modelo esta entrenado para nueve clases concretas de defectos de PCB; no se documenta su comportamiento fuera de ese dominio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, con AP bajo en clases como SP (0.4025) y MB (0.4276).
- Licencia Apache-2.0, que permite uso comercial con las condiciones habituales de atribucion y aviso.
- La demo en navegador requiere WebGPU o WASM; el rendimiento dependera del dispositivo del visitante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawrenceBai/rfdetr-l-pcb-defect
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
- Resultados bilingues (Static Space): https://huggingface.co/spaces/LawrenceBai/pcb-defect-results
- Demo interactiva en navegador: https://huggingface.co/spaces/LawrenceBai/pcb-defect-demo
- Repositorio de codigo e inferencia: https://github.com/NextBai/pcb-defect-detection
- Paper RF-DETR: arXiv:2511.09554
