# dronefreak/bdd100k-weather-yolo11n-cls

## Resumen

El modelo `dronefreak/bdd100k-weather-yolo11n-cls` es un clasificador de imágenes obtenido por ajuste fino (fine-tuning) de YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, sobre el conjunto de datos BDD100K Weather Classification. Su tarea es asignar a una imagen de escena de conducción una de siete categorías meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown. Lo desarrolla el usuario dronefreak como parte del proyecto BDD100K-Toolkit, una herramienta para preparar, entrenar y evaluar modelos sobre BDD100K con métricas y particiones consistentes.

Con 1.550.231 parámetros, es un modelo extremadamente compacto pensado para inferencia en tiempo real en entornos con recursos limitados, como vehículos autónomos o sistemas de asistencia a la conducción. La tarea de clasificación meteorológica es no oficial y se deriva del campo `attributes.weather` de BDD100K, siguiendo el conjunto de datos de Kaggle del mismo nombre. Su relevancia práctica radica en que permite condicionar pipelines de percepción (detección, segmentación, planificación) según las condiciones atmosféricas, con un coste computacional mínimo.

El checkpoint declara una precisión top-1 del 81,32 % y un F1 macro del 62,91 % sobre la partición de test de 10.000 imágenes, con un rendimiento muy desigual entre clases: excelente en clear y aceptable en rainy, snowy y unknown, pero nulo en foggy por falta de ejemplos. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLO11n, variante nano de Ultralytics) adaptada a clasificación de imágenes |
| Parametros totales | 1.550.231 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (el repo solo publica `best.pt` en PyTorch; no se documentan pesos GGUF, ONNX ni INT8) |
| Idiomas soportados | no aplica (clasificación visual; las etiquetas están en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics; safetensors declarado en los tags del repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11n, una red convolucional con bloques C3k2 y atención espacial (SPPF y C2PSA en la familia YOLO11), reutilizada aquí como cabecera de clasificación en lugar de detección. El modelo parte de los pesos preentrenados de `Ultralytics/YOLO11` y se ajusta sobre el conjunto BDD100K Weather Classification, derivado de las anotaciones por imagen de BDD100K. No se documentan en la información disponible el número de épocas, la resolución de entrada, el tamaño de lote ni si se aplicaron técnicas de aumento de datos específicas.

El conjunto de entrenamiento presenta un fuerte desbalanceo: en test, clear concentra 5.346 imágenes frente a 13 de foggy, lo que explica el colapso de esa clase. El autor reporta métricas macro (F1, precisión, recall) precisamente para reflejar ese desbalanceo, y publica una matriz de confusión normalizada. No se menciona el uso de RLHF, DPO ni técnicas de destilación; se trata de un fine-tuning supervisado convencional sobre una tarea de clasificación multiclase.

## Capacidades

- Clasificación de imágenes de escenas de conducción en siete clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Inferencia rápida y de bajo coste gracias a sus 1,5 millones de parámetros, apta para ejecución en CPU y GPU de gama baja.
- Integración directa con la librería Ultralytics: carga mediante `YOLO(...)` y acceso a probabilidades con `probs.top1` y `probs.top1conf`.
- Salida de distribución de probabilidad sobre las siete clases, útil para umbrales de confianza y lógica de abstención.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador visual puro.
- Capacidades multilingües: no aplica; las etiquetas de clase están en inglés.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- **Conducción autónoma y ADAS**: clasificar en tiempo real la condición meteorológica de la escena para que el sistema de percepción ajuste umbrales de detección, active limpiaparabrisas o module la velocidad. El modelo cabe en una ECU o en una GPU embebida por su tamaño mínimo.
- **Enrutado condicional de pipelines de percepción**: usar la etiqueta meteorológica como señal para seleccionar el modelo de detección o segmentación adecuado (por ejemplo, un detector entrenado específicamente para lluvia o nieve) en un sistema multi-modelo.
- **Etiquetado automático de datasets**: preclasificar grandes volúmenes de imágenes de conducción por clima antes de una revisión humana, reduciendo el coste de anotación en proyectos de visión artificial.
- **Monitorización de flotas y telemetría visual**: procesar imágenes de cámaras de vehículos para generar estadísticas de exposición a condiciones adversas y planificar mantenimiento o formación de conductores.
- **Sistemas de alerta meteorológica en carretera**: desplegado en cámaras de tráfico o unidades de borde, detectar transiciones a lluvia o nieve y emitir avisos a infraestructuras o conductores.
- **Preprocesado en robótica móvil y drones**: condicionar la planificación de rutas o la política de navegación de un robot autónomo según el clima detectado en la imagen.
- **Prototipado e investigación**: servir como línea base ligera y reproducible (con el toolkit asociado) para comparar arquitecturas de clasificación en BDD100K sin necesidad de infraestructura pesada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la partición de test de 10.000 imágenes del dataset BDD100K Weather Classification:

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 81,32 % |
| Top-5 accuracy | 99,81 % |
| F1 macro | 62,91 % |
| Precisión macro | 65,68 % |
| Recall macro | 61,19 % |
| Balanced accuracy | 61,19 % |

Rendimiento por clase en test:

| Clase | Precisión | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| clear | 89,06 % | 92,70 % | 90,84 % | 5.346 |
| foggy | 0,00 % | 0,00 % | 0,00 % | 13 |
| overcast | 64,65 % | 69,81 % | 67,13 % | 1.239 |
| partly cloudy | 67,63 % | 60,30 % | 63,75 % | 738 |
| rainy | 89,59 % | 61,79 % | 73,14 % | 738 |
| snowy | 78,44 % | 65,28 % | 71,26 % | 769 |
| unknown | 70,39 % | 78,48 % | 74,21 % | 1.157 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo ocupa unos pocos megabytes en memoria, por lo que cualquier GPU con 1-2 GB libres es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problema. En GPU, cualquier modelo desde una GTX 1050 hasta una H100 lo ejecuta con latencia despreciable.
- Cabe holgadamente en GPU de consumo: RTX 3050, RTX 4060, RTX 4090, e incluso en dispositivos embebidos tipo Jetson Nano o Raspberry Pi con aceleración.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; no se han publicado pesos GGUF ni versiones para llama.cpp u Ollama (no aplica).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

El autor publica un model zoo con modelos evaluados sobre la misma partición de test. Comparativa con los más cercanos en tamaño y rendimiento:

| Modelo | Top-1 | F1 macro | Balanced acc | Precisión macro | Licencia |
|---|---|---|---|---|---|
| YOLO11n (este modelo) | 81,32 % | 62,91 % | 61,19 % | 65,68 % | AGPL-3.0 |
| TinyViT-21M | 83,90 % | 68,65 % | 67,15 % | 74,81 % | no disponible |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % | no disponible |
| RepViT-M1.5 | 83,19 % | 67,78 % | 65,71 % | 81,56 % | no disponible |
| ConvNeXt-Atto | 83,00 % | 67,44 % | 65,25 % | 81,38 % | no disponible |
| EfficientViT-B0 | 82,79 % | 65,10 % | 63,62 % | 67,11 % | no disponible |
| ResNet-18 | 82,19 % | 64,30 % | 62,97 % | 66,08 % | no disponible |
| YOLO26n | 82,04 % | 64,09 % | 62,46 % | 66,57 % | no disponible |

El modelo se sitúa por debajo de las alternativas en top-1 y F1 macro, aunque su ventaja es el tamaño (1,5 M de parámetros) y la integración nativa con el ecosistema Ultralytics. Las licencias del resto de modelos del zoo no se detallan en la información disponible.

## Limitaciones y advertencias

- **Clase foggy no soportada**: el modelo no acierta ninguna de las 13 imágenes de test de niebla; debe tratarse como clase no soportada en producción.
- **Desbalanceo severo**: clear domina el dataset y el modelo es mucho más fiable en esa clase; las clases minoritarias (partly cloudy, overcast) tienen F1 en torno al 63-67 %.
- **Riesgo de alucinación de clase**: al ser un clasificador, siempre asigna una de las siete etiquetas aunque la imagen no sea una escena de conducción o la confianza sea baja; conviene aplicar umbrales y lógica de rechazo.
- **Sesgos del dataset**: BDD100K está sesgado geográficamente (principalmente Estados Unidos) y hacia condiciones diurnas y de buena visibilidad; el rendimiento puede degradarse en otros países o condiciones extremas.
- **Licencia AGPL-3.0**: el uso comercial requiere cumplir las obligaciones de la AGPL, incluida la publicación del código fuente de las modificaciones y de los servicios en red que lo utilicen; revisar con asesoría legal antes de integrarlo en productos propietarios.
- **Datos de benchmark no verificados**: las métricas son declaradas por el autor (`verified: false`) y no han sido contrastadas de forma independiente.
- **Formato único**: solo se publica `best.pt`; la falta de pesos exportados (ONNX, TensorRT, TFLite) obliga a realizar la conversión antes del despliegue en producción.
- **Idioma y contexto**: no aplica soporte multilingüe ni de texto; cualquier uso fuera de clasificación visual de escenas de conducción queda fuera de su ámbito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-yolo11n-cls
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K Weather Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
