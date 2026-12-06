# dronefreak/bdd100k-yolo26n

## Resumen

YOLO26n finetuneado sobre BDD100K es un detector de objetos de la familia YOLO26 de Ultralytics, ajustado por el usuario dronefreak para la deteccion de clases propias de escenas de conduccion (peatones, vehiculos, senalizacion y semaforos). El checkpoint forma parte de DetectionBench, un marco de evaluacion reproducible que entrena y evalua distintos detectores con recetas de entrenamiento y metricas identicas sobre varios datasets del mundo real. El modelo base es Ultralytics/YOLO26 en su variante nano.

Con 2.526.692 parametros y 6,1 GFLOPs a 640 px, es un detector extremadamente ligero, pensado para inferencia en tiempo real sobre hardware modesto, incluidos dispositivos embebidos o GPU de consumo. El repositorio ocupa 0,0 GB y los pesos se distribuyen en formato safetensors y en el checkpoint `best.pt` propio del ecosistema Ultralytics. La licencia es AGPL-3.0.

Su relevancia actual radica en que permite comparar de forma controlada el rendimiento de la generacion YOLO26 frente a YOLOv8, YOLOv9, YOLOv10, YOLO11 y RF-DETR bajo la misma receta, algo poco habitual en los repositorios de modelos finetuneados. El modelo no es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que devuelve cajas delimitadoras y etiquetas de clase sobre imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de la familia YOLO26 (Ultralytics), variante nano |
| Parametros totales | 2.526.692 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones especificas; el ecosistema Ultralytics permite exportar a FP16, INT8 y ONNX, pero no se confirma en la model card) |
| Idiomas soportados | no disponible (no aplica; las clases son etiquetas, no texto libre) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch/Ultralytics) |
| Framework | Ultralytics YOLO |
| Tarea | Object detection |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Entrada de imagen | 640 px (FLOPs medidos a esa resolucion) |
| FLOPs | 6,1 B a 640 px |
| Descargas en Hugging Face | 80 |
| Fecha de creacion | 2026-09-21 |
| Ultima actualizacion | 2026-11-21 |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional de deteccion de una sola etapa, heredera de la arquitectura YOLO26 de Ultralytics en su variante nano. No se trata de un transformer ni de un modelo hibrido: la model card no detalla innovaciones de atencion ni modulos especificos, y la informacion disponible se limita a la familia base y al tamano. Con 2,6 M de parametros y 6,1 GFLOPs a 640 px, la red esta disenada para maximizar velocidad de inferencia manteniendo una precision aceptable en escenarios de conduccion.

El entrenamiento se realizo como finetune del checkpoint Ultralytics/YOLO26 sobre el dataset BDD100K (version alojada en dronefreak/BDD100K), dentro del pipeline de DetectionBench. La model card no especifica el numero de tokens ni de imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector). Tampoco se documentan aumentos de datos, hiperparametros, epocas ni estrategia de validacion mas alla de la evaluacion sobre el split de test con `detectionbench-evaluate`. La innovacion destacable no esta en la arquitectura sino en la metodologia: receta identica y metricas homogeneas para todos los detectores comparados, lo que permite atribuir las diferencias de rendimiento al modelo y no al proceso de entrenamiento.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion: devuelve cajas delimitadoras con clase y confianza para cada instancia.
- Clases entrenadas segun la tabla por clase de la model card: person, rider, car, truck, bus, train, motor, bike y traffic light.
- Deteccion de senalizacion y semaforos en escenas viales, segun los tags del repositorio (traffic-sign-detection, traffic-light-detection).
- Inferencia en tiempo real gracias a su reducido coste computacional (6,1 GFLOPs a 640 px).
- Integracion nativa con el ecosistema Ultralytics: carga con `YOLO(weights)`, prediccion con `model.predict(source=..., conf=...)` y visualizacion con `results[0].show()`.
- Exportacion a otros formatos de despliegue a traves de Ultralytics (no confirmada en la model card para este checkpoint concreto).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision-lenguaje, audio ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Deteccion de peatones y ciclistas en sistemas de asistencia a la conduccion: el modelo identifica person, rider y bike con mAP@50 de 61,39, 41,68 y 41,07 respectivamente, suficiente para alertas de proximidad en tiempo real sobre GPU de consumo.
- Inventario de trafico en video: al procesar fotogramas a 640 px con 6,1 GFLOPs por imagen, permite contar vehiculos (car, truck, bus, motor) en secuencias y estimar densidad de trafico con latencia baja.
- Deteccion de semaforos para planificacion de trayectorias: la clase traffic light alcanza mAP@50 de 65,81, util para modulos que necesitan localizar la senalizacion luminica antes de interpretar su estado con un clasificador posterior.
- Etiquetado asistido de nuevos datasets de conduccion: el detector puede pre-anotar imagenes y reducir el coste de anotacion manual, con revision humana posterior; su licencia AGPL-3.0 condiciona la distribucion del pipeline resultante.
- Prototipado rapido en vehiculos a escala o robots moviles: con 2,6 M de parametros cabe en dispositivos embebidos y permite iterar sobre modelos de percepcion sin infraestructura GPU dedicada.
- Benchmarking interno de detectores: sirve como referencia nano dentro de DetectionBench para comparar futuras variantes (YOLO26s, YOLO26m, RF-DETR) bajo la misma receta y decidir el equilibrio precision/coste.
- Analisis de escenas nocturnas o con poca luz: BDD100K incluye condiciones variadas de iluminacion y clima, por lo que el checkpoint esta expuesto a ese dominio, aunque la model card no desglosa metricas por condicion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de BDD100K, evaluados con el pipeline `detectionbench-evaluate`. Ninguno de los valores esta verificado de forma independiente (`verified: false`).

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 52,25 |
| mAP@50-95 | 29,23 |
| Precision | 72,56 |
| Recall | 46,87 |
| F1 Score | 56,95 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 61,39 | 30,65 |
| rider | 41,68 | 20,22 |
| car | 79,54 | 49,08 |
| truck | 61,51 | 44,87 |
| bus | 60,53 | 46,58 |
| train | 0,0 | 0,0 |
| motor | 42,38 | 19,60 |
| bike | 41,07 | 19,99 |
| traffic light | 65,81 | 25,06 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un modelo de 2,6 M de parametros; en la practica, el consumo dominante es el de los buffers de activacion y el tamano de lote, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; para produccion con lotes grandes se recomiendan A100, H100 o L4, aunque el modelo esta claramente sobredimensionado para ellas y su uso tipico sera en GPUs pequenas.
- GPU de consumo: cabe sin problema en RTX 4090, RTX 4060, GTX 1660, e incluso en iGPU y dispositivos embebidos tipo Jetson Nano o Raspberry Pi con aceleracion.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las herramientas de Ultralytics (no confirmadas especificamente para este checkpoint en la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput: no disponibles de forma oficial. Con 6,1 GFLOPs a 640 px se espera un throughput alto en GPU de consumo, pero el autor no publica mediciones de latencia ni FPS.

## Comparativa con modelos similares

Comparativa dentro del mismo zoo de DetectionBench sobre BDD100K (test split), todos con receta y evaluacion identicas:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| **YOLO26n (este modelo)** | **52,25** | **29,23** | **72,56** | **46,87** |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Frente a las alternativas nano de generaciones anteriores, YOLO26n obtiene la mayor mAP@50 y precision de la terna, con un recall practicamente identico. RF-DETR Nano presenta mayor precision y recall, pero menor mAP global. Los modelos de mayor tamano (YOLO26s y YOLO26m) superan claramente a este checkpoint a costa de mas parametros y FLOPs. La licencia AGPL-3.0 es comun a la familia Ultralytics y condiciona el uso comercial.

## Limitaciones y advertencias

- La clase train obtiene 0,0 de mAP en el split de test, probablemente por escasez de ejemplos o por falta de detecciones correctas; no debe usarse para detectar trenes en produccion.
- El recall global es bajo (46,87 %): el modelo deja sin detectar mas de la mitad de las instancias reales, lo que lo hace inadecuado para aplicaciones de seguridad critica sin un umbral de confianza ajustado y validacion adicional.
- Las clases minoritarias (rider, motor, bike) rondan mAP@50-95 de 20 %, muy por debajo de car (49,08), lo que refleja un desequilibrio de clases en BDD100K.
- Riesgo de falsos positivos y de confusion entre clases visualmente similares (truck/bus, motor/bike) en escenas con oclusion o mala iluminacion.
- No hay resultados de benchmarks verificados de forma independiente: los valores proceden del propio autor y estan marcados como no verificados.
- La licencia AGPL-3.0 impone obligaciones de liberacion de codigo fuente si el modelo se ofrece como servicio en red; es incompatible con muchos productos comerciales cerrados sin una licencia alternativa de Ultralytics.
- No se documentan sesgos demograficos ni geograficos del dataset, pero BDD100K esta sesgado hacia escenas de conduccion en Estados Unidos y condiciones concretas, lo que puede degradar el rendimiento en otros paises o tipos de via.
- El modelo no procesa texto: cualquier caso de uso que requiera descripciones en lenguaje natural necesita un modelo adicional.
- No se especifican cuantizaciones validadas ni metricas de latencia; cualquier despliegue en produccion requiere medir rendimiento en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Paper referenciado en los tags (arxiv:2606.03748): https://arxiv.org/abs/2606.03748
- Demo banner (poster): https://huggingface.co/dronefreak/bdd100k-yolo26n/resolve/main/assets/demo_banner_poster.jpg
- Demo banner (video): https://huggingface.co/dronefreak/bdd100k-yolo26n/resolve/main/assets/demo_banner.mp4
