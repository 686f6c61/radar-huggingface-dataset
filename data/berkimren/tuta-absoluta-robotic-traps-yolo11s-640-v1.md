# berkimren/tuta-absoluta-robotic-traps-yolo11s-640-v1

## Resumen

`tuta-absoluta-robotic-traps-yolo11s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, desarrollado por el usuario berkimren, especializado en la deteccion de la polilla del tomate (*Tuta absoluta*) en imagenes capturadas por trampas roboticas. Resuelve un problema concreto de agricultura de precision: contar e identificar automaticamente insectos acumulados en placas de trampa pegajosas para monitorizar plagas sin inspeccion manual.

Es un modelo de una sola clase entrenado a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas de entrenamiento sobre un dataset muy pequeno (109 imagenes con 6.786 cajas anotadas). Su relevancia es acotada pero practica: sirve como linea base reproducible para pipelines de vision en agricultura y demuestra el flujo completo (dataset publico en Zenodo, pesos abiertos y metadatos de evaluacion) para un caso de uso sectorial.

El modelo se publico el 25 de diciembre de 2026 en Hugging Face, con cero descargas y cero likes en el momento de la consulta, y su repo ocupa 0.0 GB en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (familia Ultralytics YOLO11, red convolucional de deteccion en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); resolucion de entrada 640 px |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de Ultralytics; no se documentan variantes GGUF/ONNX/INT8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch de Ultralytics) |

## Arquitectura y entrenamiento

YOLO11S es un detector de una etapa de la familia YOLO11 de Ultralytics, con backbone y neck convolucionales y cabeza de deteccion de cajas. El modelo parte de pesos preentrenados en COCO y se reentrena a 640 px durante hasta 100 epocas en una sola GPU sobre la clase unica *Tuta absoluta*. La salida es una deteccion de cajas (cada insecto como una instancia) mas su puntuacion de confianza, lo que permite derivar un conteo por imagen.

El dataset de entrenamiento es `berkimren/tuta-absoluta-robotic-traps-yolo` (CC BY 4.0, DOI 10.5281/zenodo.13134110), procedente del trabajo de Kapetas, Christakakis y Pechlivani (2024) sobre trampas roboticas PestNu. Contiene 109 imagenes y 6.786 cajas, con split original de 87 imagenes de entrenamiento y 22 de validacion. Un caveat importante declarado por el autor: se toma una imagen por dia y los insectos se acumulan en la placa, de modo que dias consecutivos son casi duplicados que aparecen en ambos splits, por lo que las metricas de validacion son optimistas. No se documenta uso de RLHF, DPO ni tecnicas de aumento concretas.

## Capacidades

- Deteccion de objetos en una sola clase: *Tuta absoluta* en imagenes de trampas pegajosas roboticas.
- Conteo de instancias a partir de las cajas detectadas (el campo de conteo se menciona en los tags del modelo).
- Inferencia por imagen a 640 px con la API de Ultralytics (`model.predict(image, imgsz=640)`).
- Despliegue estandar en el ecosistema Ultralytics (PyTorch, exportacion a formatos soportados por la libreria).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general ni capacidades multilingues.
- No soporta tool calling, function calling ni comportamiento de agente.

## Casos de uso

- Monitorizacion automatica de trampas en invernadero: el modelo procesa las fotos diarias de la placa pegajosa y devuelve cajas por insecto; agregando los conteos por fecha se obtiene la curva de presion de *Tuta absoluta* sin recuento manual.
- Sistemas de alerta temprana en explotaciones de tomate: umbrales sobre el conteo diario disparan avisos para adelantar tratamientos o revisiones, con la ventaja de que la inferencia a 640 px es rapida en GPU de consumo.
- Robotica agricola embarcada: al ser YOLO11S (variante pequena de la familia), el modelo es candidato para ejecucion en dispositivos con GPU embebida o edge junto a la camara de la trampa.
- Investigacion agronomica y series temporales: procesar lotes historicos de imagenes de trampas para cuantificar dinamica poblacional, siempre que se controle el sesgo de duplicados entre dias.
- Linea base reproducible para nuevos datasets de plagas: el flujo completo (COCO-pretrained, 640 px, 100 epocas, un solo entrenamiento) sirve como referencia para comparar otros detectores o tamanos de YOLO11.
- Validacion de calidad de imagen en trampas: los scores de confianza pueden filtrar imagenes mal enfocadas u obstruidas antes de alimentar sistemas de conteo.
- Integracion en servicios de inspeccion agricola: un backend que recibe imagenes de clientes y devuelve un conteo estimado con cajas visualizables (`results[0].show()`).

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por un tercero; `verified: false` en el model-index). Evaluacion sobre el split de validacion del dataset PestNu de 1 clase:

| Metrica (caja) | Valor |
|---|---|
| mAP@50 | 0,93244 (93,2 %) |
| mAP@50-95 | 0,54537 (54,5 %) |
| Precision | 88,9 % |
| Recall | 90,0 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Tuta absoluta | 93,2 % | 88,9 % | 89,9 % |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de la familia YOLO11S a 640 px, la inferencia en FP16 suele requerir del orden de 1-2 GB de VRAM, aunque el dato no esta confirmado en la ficha.
- GPU recomendadas: no disponibles. El autor indica que el entrenamiento se realizo en una sola GPU en la plataforma EVREN, sin especificar modelo.
- GPU de consumo: no confirmado; por tamano de la variante S es plausible en RTX 3060/4060 o superiores, pero no hay dato publicado.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) con `best.pt` descargado via `hf_hub_download`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables (otros detectores de *Tuta absoluta* ni otras variantes de YOLO11 entrenadas sobre el mismo dataset).

## Limitaciones y advertencias

- Dataset muy pequeno: 109 imagenes y 6.786 cajas, con solo 22 imagenes en validacion; la generalizacion a otras camaras, iluminaciones o trampas es incierta.
- Fuga entre splits: los dias consecutivos son casi duplicados y aparecen en entrenamiento y validacion, por lo que mAP@50 de 93,2 % y mAP@50-95 de 54,5 % son optimistas segun el propio autor.
- mAP@50-95 de 54,5 % indica localizacion de cajas notablemente peor que la clasificacion; el conteo puede ser mas fiable que la delimitacion precisa de cada insecto.
- Riesgo de falsos positivos y falsos negativos con insectos solapados o acumulados en la placa, no cuantificado en la ficha.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a Kapetas, Christakakis y Pechlivani (2024) y el DOI 10.5281/zenodo.13134110.
- No se documentan sesgos especificos, idiomas ni capacidades fuera de la deteccion de una unica clase.
- En produccion conviene recalibrar umbrales de confianza sobre datos propios y validar el conteo frente a recuento manual antes de usarlo para decisiones de tratamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/tuta-absoluta-robotic-traps-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/tuta-absoluta-robotic-traps-yolo
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.13134110
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/domates-guvesi-tespiti-robotik-tuzak-pestnu-yolo11s
