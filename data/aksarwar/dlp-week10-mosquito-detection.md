# aksarwar/dlp-week10-mosquito-detection

## Resumen

El modelo `aksarwar/dlp-week10-mosquito-detection` es un sistema de vision por computador en dos etapas orientado a la deteccion y clasificacion de especies de mosquito. Lo desarrolla el usuario `aksarwar` en el contexto de la competicion Kaggle de la asignatura Deep Learning Practice (semana 10) del programa BS en Data Science del IIT Madras. No se trata de un modelo de lenguaje, sino de un pipeline compuesto por un detector YOLO11m y un clasificador EfficientNet-B3.

El sistema resuelve un problema de deteccion de objetos seguida de clasificacion taxonomica: primero localiza los mosquitos en la imagen y despues asigna cada uno a una de seis clases (aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus). Es relevante en el ambito de la vigilancia entomologica y la salud publica, donde la identificacion automatica de especies vectoras permite escalar el monitoreo de poblaciones de mosquito.

El repositorio es de caracter academico y muy reciente (creado el 12 de diciembre de 2026), con cero descargas y cero likes. El tamano del repositorio es de aproximadamente 0,1 GB y no se declara licencia ni idiomas soportados. La model card reporta resultados de validacion local, no puntuaciones oficiales de Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: detector YOLO11m + clasificador EfficientNet-B3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` y `classifier_weights.pth`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt` para YOLO11m, `classifier_weights.pth` para EfficientNet-B3, `final_config.json` de inferencia) |

## Arquitectura y entrenamiento

El sistema combina dos redes. La primera es un detector YOLO11m entrenado durante 50 epocas, encargado de localizar las cajas delimitadoras de los mosquitos. La segunda es un clasificador EfficientNet-B3 entrenado durante 15 epocas, que recibe cada recorte detectado y lo asigna a una de las seis especies. La inferencia incorpora test-time augmentation de 8 vistas, fusion geometrica de probabilidades y un ajuste de priori para clases minoritarias, lo que indica que el dataset presenta desbalanceo de clases y que se aplicaron tecnicas para mitigarlo.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, la resolucion de entrada ni si se aplicaron tecnicas de aumento de datos mas alla del TTA en inferencia. Tampoco se documenta el uso de RLHF/DPO, algo que no aplica a un modelo de vision. La innovacion tecnica destacable es la fusion geometrica de probabilidades combinada con el ajuste de priori de clase minoritaria, que busca mejorar la balanced accuracy frente a la precision bruta.

## Capacidades

- Deteccion de objetos: localizacion de mosquitos en imagenes mediante YOLO11m con cajas delimitadoras.
- Clasificacion de especies: asignacion de cada mosquito detectado a una de seis clases (aegypti, albopictus, anopheles, culex, culiseta, japonicus/koreicus).
- Test-time augmentation: inferencia con 8 vistas para estabilizar las predicciones.
- Fusion geometrica de probabilidades para combinar las predicciones del detector y del clasificador.
- Ajuste de priori para clases minoritarias, orientado a mejorar el rendimiento en clases poco representadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Vigilancia entomologica automatizada: procesar imagenes de trampas de mosquito para identificar especies presentes en una zona y priorizar intervenciones de salud publica alli donde aparezcan vectores como aegypti o anopheles.
- Monitorizacion de campañas de control vectorial: analizar lotes de imagenes capturadas en campo para medir la composicion de especies antes y despues de una intervencion.
- Investigacion academica en ecologia de vectores: clasificar muestras de trampas para estudios de distribucion y abundancia relativa de las seis especies contempladas.
- Docencia y prototipado en vision por computador: servir como ejemplo reproducible de pipeline deteccion + clasificacion con TTA y ajuste de clases desbalanceadas.
- Sistemas de alerta temprana: integrar el modelo en un flujo que dispare avisos cuando la proporcion de especies vectoras supere un umbral en una localidad.
- Clasificacion asistida en laboratorio: preetiquetar imagenes de especimenes para que un entomologo las revise, reduciendo el tiempo de anotacion manual.

## Benchmarks y rendimiento

Resultados de validacion local reportados en la model card (no son puntuaciones oficiales de Kaggle):

| Metrica | Valor |
|---|---:|
| mAP50 | 0,636157 |
| mAP50-95 | 0,437297 |
| Accuracy de clasificacion | 0,930667 |
| Balanced accuracy | 0,741399 |
| Macro F1 | 0,724257 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de YOLO11m y EfficientNet-B3, el pipeline es ligero y cabe holgadamente en GPUs de consumo, aunque no se aportan cifras concretas.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA suficiente para ejecutar Ultralytics YOLO y PyTorch deberia servir.
- Cabe en GPU de consumo: previsiblemente si (el repositorio ocupa 0,1 GB), aunque no se documenta el modelo GPU concreto.
- Opciones de despliegue: inferencia con PyTorch y Ultralytics (por los formatos `best.pt` y `classifier_weights.pth`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de la misma categoria, cabria comparar con otros detectores YOLO (YOLOv8, YOLO11 en variantes n/s/l/x) y clasificadores de la familia EfficientNet, pero no se aportan datos de rendimiento de esas alternativas en este contexto, por lo que la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Modelo de caracter academico: desarrollado para una competicion de curso, sin validacion externa ni publicacion revisada por pares.
- Resultados de validacion local: las metricas reportadas no son puntuaciones oficiales de Kaggle y podrian no generalizar a otros datasets.
- Balanced accuracy de 0,741 frente a accuracy de 0,931: indica un rendimiento notablemente inferior en clases minoritarias pese al ajuste de priori.
- mAP50-95 de 0,437: la localizacion precisa de cajas es moderada, lo que puede afectar a la calidad de los recortes para clasificacion.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribucion; conviene contactar con el autor antes de cualquier uso en produccion.
- Sin informacion sobre sesgos, composicion del dataset ni dominio de las imagenes de entrenamiento; el rendimiento fuera de ese dominio es incierto.
- Riesgo de falsos positivos y confusion entre especies morfologicamente similares (por ejemplo, dentro del grupo japonicus/koreicus).
- Cero descargas y cero likes: sin evidencia de uso comunitario ni de mantenimiento del repositorio.
- No aplica a tareas de texto, codigo, matematicas ni agentes; es exclusivamente un modelo de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aksarwar/dlp-week10-mosquito-detection
- Repositorio de Ultralytics YOLO11 (framework del detector): https://github.com/ultralytics/ultralytics
- EfficientNet (paper de referencia del clasificador): https://arxiv.org/abs/1905.11946
- No se han encontrado en la busqueda web papers, blogs, repos ni demos especificos de este modelo.
