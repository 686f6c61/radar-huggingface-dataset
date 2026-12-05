# kenantabak/yolo26s-dental-xray-pathology-detection-tr

## Resumen

`yolo26s-dental-xray-pathology-detection-tr` es un modelo de deteccion de objetos basado en la arquitectura `yolo26s` de Ultralytics, entrenado por Kenan Tabak y publicado en la plataforma EVREN (SSYZ). Su proposito es la deteccion automatica de cuatro tipos de hallazgos en radiografias dentales (panoramicas y periapicales): caries (Cavity), empastes (Fillings), dientes impactados (Impacted Tooth) e implantes dentales (Implant). El modelo esta pensado como herramienta de pre-deteccion y triaje en flujos de imagen medica dental.

Se trata de un modelo de vision por computador puro, sin componente de lenguaje: recibe una imagen de rayos X en escala de grises y devuelve cajas delimitadoras con clase y confianza. Con 19,4 MB de pesos y una entrada de 640x640, esta disenado para inferencia ligera y despliegue en entornos con recursos limitados. Alcanza un mAP@50 del 79,80 % en su conjunto de validacion, aunque con una variacion muy marcada entre clases (del 95,52 % en implantes al 46,65 % en caries).

Su relevancia actual reside en la escasez de modelos abiertos especializados en odontologia y en su licencia CC BY 4.0, que facilita la reutilizacion con atribucion. No obstante, el rendimiento en la clase Cavity y el tamano reducido del dataset de entrenamiento (1269 imagenes) limitan su uso clinico directo sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640 px) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato nativo Ultralytics; exportacion a ONNX mencionada en tags) |
| Idiomas soportados | tr, en (etiquetas de clase y documentacion; el modelo no procesa texto) |
| Licencia | CC BY 4.0 (el framework Ultralytics subyacente es AGPL-3.0) |
| Formato de pesos | `.pt` (PyTorch/Ultralytics); exportacion ONNX referenciada en tags |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `yolo26s`, un detector de objetos de una etapa de la familia YOLO mantenida por Ultralytics, con backbone y cabeza de deteccion convolucionales. La entrada es de 640x640 pixeles. El entrenamiento se realizo durante 60 epocas con paciencia de 18, batch de 32, `cos_lr=True` y un coste declarado de 0,95 CR (0,095 horas-GPU), lo que sugiere un entrenamiento muy ligero sobre una unica GPU.

El dataset de entrenamiento, "Dis Rontgeni Anomali ve Tedavi Tespiti (4 Sinif) v1.0" (clasificado como Grade A en la plataforma EVREN), contiene 1269 imagenes y 9280 anotaciones repartidas en cuatro clases. El autor aplico un aumento de datos adaptado a radiografia en escala de grises: `hsv_h=0.0` y `hsv_s=0.0` para no introducir informacion de color inexistente, `flipud=0.0` para preservar la anatomia mandibular, `fliplr=0.5` para simetria izquierda-derecha, `erasing=0.0` para no eliminar focos de caries pequenos, `mosaic=0.65`, `close_mosaic=12`, `degrees=5.0`, `scale=0.35` y `hsv_v=0.25`. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no ser aplicables a un detector.

## Capacidades

- Deteccion de objetos en radiografias dentales en cuatro clases: `Implant`, `Fillings`, `Impacted Tooth` y `Cavity`.
- Localizacion mediante cajas delimitadoras con puntuacion de confianza por deteccion.
- Procesamiento de imagenes en escala de grises sin alterar el contraste radiografico.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict`).
- Exportacion a otros formatos de despliegue (ONNX referenciado en los tags del repositorio).
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues mas alla de las etiquetas de clase en turco e ingles.
- No dispone de modo thinking, vision multimodal generativa ni audio.

## Casos de uso

- Triaje previo en clinicas dentales: el modelo puede pre-marcar implantes y empastes (AP@50 del 95,52 % y 90,41 % respectivamente) sobre radiografias panoramicas para que el odontologo revise solo las regiones candidatas, reduciendo el tiempo de lectura inicial.
- Control de calidad de historiales radiologicos: procesar lotes de radiografias para detectar presencia o ausencia de implantes y empastes y verificar la coherencia con el historial del paciente.
- Investigacion en imagen medica dental: servir como linea base reproducible (pesos de 19,4 MB, entrenamiento de 0,095 horas-GPU) para comparar tecnicas de aumento de datos o arquitecturas en datasets odontologicos pequenos.
- Deteccion de dientes impactados en planificacion de cirugia: la clase `Impacted Tooth` (AP@50 del 78,28 %) puede emplearse como senal de alerta en la revision preoperatoria, siempre con confirmacion del especialista.
- Filtrado y anotacion asistida de datasets: usar las detecciones del modelo para pre-anotar nuevas radiografias y acelerar el etiquetado humano en la construccion de corpus odontologicos mayores.
- Despliegue en dispositivos de borde: con 19,4 MB de pesos y entrada 640x640, el modelo puede ejecutarse en equipos con GPU de consumo o incluso CPU mediante exportacion ONNX, lo que permite integrarlo en estaciones de trabajo de consultorio sin infraestructura de servidor.
- Educacion y demostraciones: material didactico para mostrar pipelines de deteccion de objetos en imagen medica con Ultralytics y datasets abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validacion del dataset "Dis Rontgeni Anomali ve Tedavi Tespiti (4 Sinif)". No verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 79,80 % |
| mAP@50-95 | 51,15 % |
| Precision | 70,40 % |
| Recall | 80,74 % |
| F1 | 73,02 % |
| Mejor epoca / total | 44 / 60 |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall | F1 |
|---|---|---|---|---|
| Implant | 95,52 % | 92,64 % | 93,71 % | 93,17 % |
| Fillings | 90,41 % | 91,64 % | 77,19 % | 83,80 % |
| Impacted Tooth | 78,28 % | 79,30 % | 57,89 % | 66,93 % |
| Cavity | 46,65 % | 45,55 % | 51,16 % | 48,19 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB con los pesos en `.pt` a 640x640; el modelo pesa 19,4 MB, por lo que la huella en memoria es minima.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona correctamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para lotes grandes, una RTX 4090 o superior ofrece mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Ultralytics (`model.predict`), exportacion a ONNX Runtime, TensorRT o OpenVINO segun el hardware objetivo. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de entrenamiento declarado (0,095 horas-GPU) sugiere una inferencia del orden de milisegundos por imagen en GPU moderna, pero no se aporta medicion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con otras variantes de la familia YOLO de Ultralytics (YOLO11s, YOLO26s sin fine-tuning odontologico) y con detectores genericos como Faster R-CNN o DETR, pero no se aportan metricas de esos modelos sobre este dataset, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto/entrada | mAP@50 (este dataset) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-dental-xray-pathology-detection-tr | no disponible | 640x640 px | 79,80 % | CC BY 4.0 (framework AGPL-3.0) | Hugging Face |
| YOLO26s base (sin fine-tuning) | no disponible | 640x640 px | no disponible | AGPL-3.0 | Ultralytics |
| YOLO11s base (sin fine-tuning) | no disponible | 640x640 px | no disponible | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Rendimiento bajo en la clase `Cavity` (AP@50 del 46,65 %, F1 del 48,19 %): no es fiable para deteccion de caries sin revision humana.
- Dataset de entrenamiento pequeno (1269 imagenes, 9280 anotaciones): riesgo elevado de sobreajuste y de baja generalizacion a otras poblaciones, equipos de rayos X o protocolos de adquisicion.
- Metricas no verificadas de forma independiente (`verified: false`): los resultados proceden unicamente del autor.
- Riesgo de falsos negativos y falsos positivos en clases minoritarias o con morfologia atipica; el recall de `Impacted Tooth` es del 57,89 %.
- Modelo limitado a cuatro clases; no detecta otras patologias (periodontitis, quistes, fracturas, reabsorcion radicular).
- Sin capacidades de texto, razonamiento ni agentes: no puede integrarse en pipelines que requieran explicacion o dialogo.
- Restricciones de licencia: los pesos son CC BY 4.0 (requiere atribucion), pero el framework Ultralytics es AGPL-3.0, lo que puede imponer obligaciones de codigo abierto en productos derivados que lo incorporen; revisar antes de uso comercial cerrado.
- No apto para diagnostico clinico autonomo: debe usarse como herramienta de apoyo y con validacion por profesionales sanitarios y comites de etica correspondientes.
- Idiomas limitados a turco e ingles en etiquetas y documentacion; no hay soporte para otras lenguas en la interfaz del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-dental-xray-pathology-detection-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/dis-rontgeni-curuk-dolgu-gomulu-dis-ve-implant-tespiti
- Dataset de entrenamiento en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/dis-rontgeni-anomali-ve-tedavi-tespiti-4-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador turcos en Hugging Face: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
- Framework Ultralytics: https://github.com/ultralytics/ultralytics
