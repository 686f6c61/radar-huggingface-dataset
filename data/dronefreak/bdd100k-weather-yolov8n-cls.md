# dronefreak/bdd100k-weather-yolov8n-cls

## Resumen

`dronefreak/bdd100k-weather-yolov8n-cls` es un clasificador de imagen derivado de YOLOv8n (la variante "nano" de la familia YOLOv8 de Ultralytics), ajustado por el usuario dronefreak para una tarea auxiliar de conduccion autonoma: clasificar el estado meteorologico de una escena de trafico en siete categorias (clear, partly cloudy, overcast, rainy, snowy, foggy, unknown). El modelo se entrena y evalua dentro de BDD100K-Toolkit, un repositorio que prepara el dataset BDD100K, entrena modelos y los evalua con las mismas metricas y particiones.

Se trata de un clasificador de imagen muy pequeno: 1.454.071 parametros en formato safetensors, pensado para ejecutarse en tiempo real sobre fotogramas de camara. No es un modelo de lenguaje ni un detector de objetos; su funcion es etiquetar la condicion meteorologica de una imagen de calle, una senal util para seleccionar politicas de percepcion (por ejemplo, activar modulos especificos con lluvia o nieve) o para filtrar y balancear datasets de conduccion.

Es relevante por su tamano reducido (apto para dispositivos embebidos y GPUs de consumo) y por publicar un conjunto de resultados comparativos contra una veintena de backbones (TinyViT, EfficientViT, RepViT, ConvNeXt, MobileNetV4, etc.) sobre la misma particion de test de 10.000 imagenes. La licencia AGPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n en modo clasificacion (CNN tipo YOLO, backbone y cabeza de clasificacion de Ultralytics) |
| Parametros totales | 1.454.071 (1,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; el repo contiene `best.pt` en PyTorch) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors (repo) |
| Tarea | Clasificacion de imagen (7 clases meteorologicas) |
| Framework | Ultralytics YOLO |
| Dataset de entrenamiento | `dronefreak/BDD100K-Weather-Classification` (derivado de BDD100K, campo `attributes.weather`) |
| Split de evaluacion | test, 10.000 imagenes |

## Arquitectura y entrenamiento

El modelo parte de YOLOv8n, la variante mas pequena de YOLOv8, reconfigurada por Ultralytics para la tarea de clasificacion de imagen (cabeza de clasificacion en lugar de deteccion). Con 1,4 M de parametros, es una CNN compacta disenada para inferencia de baja latencia. El ajuste fino se realiza sobre el dataset `dronefreak/BDD100K-Weather-Classification`, que deriva las etiquetas del campo `attributes.weather` de BDD100K y sigue la convencion del dataset de Kaggle del mismo nombre; la tarea es no oficial respecto a BDD100K.

El autor no documenta en la model card el numero de tokens (imagenes) de entrenamiento, la resolucion de entrada, el numero de epocas, el optimizador ni si hubo aumentacion de datos especifica. La evaluacion se hace sobre la particion test de 10.000 imagenes con las mismas metricas que el resto de modelos del Model Zoo del toolkit (top-1, top-5, macro F1, balanced accuracy, macro precision y macro recall). No se menciona RLHF, DPO ni tecnicas de decodificacion, por tratarse de un clasificador.

## Capacidades

- Clasificacion de imagen en 7 clases meteorologicas: clear, partly cloudy, overcast, rainy, snowy, foggy, unknown.
- Salida de probabilidades por clase (top-1, top-5 y confianza) mediante la API de Ultralytics (`model(...)[0].probs`).
- Inferencia sobre imagenes individuales o lotes, integrable en pipelines de vision.
- Ejecutable en CPU y GPU a traves de PyTorch/Ultralytics; tamano de pesos muy reducido.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision-lenguaje; es puramente vision.
- Clase `foggy` no soportada en la practica: 0 % de acierto en test (solo 13 imagenes).

## Casos de uso

- Preprocesado de datasets de conduccion: etiquetar automaticamente el clima de fotogramas de BDD100K o de grabaciones propias para balancear subconjuntos de entrenamiento y evaluacion por condicion meteorologica.
- Enrutado de politicas de percepcion en vehiculo: clasificar cada fotograma y activar modulos especificos (por ejemplo, umbrales mas conservadores en lluvia o nieve) antes de pasar la imagen al detector principal.
- Control de calidad en pipelines de anotacion: detectar imagenes con clima minoritario (rainy, snowy) para revision manual o para muestreo estratificado.
- Monitorizacion de flotas y camaras de trafico: etiquetar en tiempo real secuencias de video urbano con un modelo de 1,4 M de parametros que cabe en dispositivos embebidos.
- Filtrado previo en sistemas ADAS de bajo coste: descartar o marcar fotogramas con condiciones adversas antes de procesos mas caros, reduciendo computo.
- Baseline y ablation en investigacion: punto de partida reproducible (misma particion y metricas) para comparar backbones de clasificacion meteorologica dentro de BDD100K-Toolkit.
- Demo educativa de fine-tuning de YOLOv8 en clasificacion: ejemplo completo de descarga de pesos, inferencia y evaluacion con la API de Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split test (10.000 imagenes), no verificados de forma independiente:

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 81,22 % |
| Top-5 accuracy | 99,75 % |
| Macro F1 | 63,07 % |
| Balanced accuracy | 61,42 % |
| Macro precision | 65,52 % |
| Macro recall | 61,42 % |

Rendimiento por clase (test):

| Clase | Precision | Recall | F1 | Imagenes |
|---|---|---|---|---|
| clear | 89,31 % | 92,63 % | 90,94 % | 5346 |
| foggy | 0,00 % | 0,00 % | 0,00 % | 13 |
| overcast | 62,26 % | 69,49 % | 65,68 % | 1239 |
| partly cloudy | 66,03 % | 61,11 % | 63,48 % | 738 |
| rainy | 88,42 % | 65,18 % | 75,04 % | 738 |
| snowy | 81,67 % | 67,23 % | 73,75 % | 769 |
| unknown | 70,96 % | 74,33 % | 72,60 % | 1157 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precision completa; el checkpoint pesa unos pocos MB (repo de 0,0 GB) y los 1,4 M de parametros ocupan aproximadamente 5,8 MB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3050/4060, T4, L4, A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y en CPU: es viable en Raspberry Pi, Jetson Nano o similares para inferencia por fotograma.
- Despliegue: Ultralytics (`YOLO(...)`), exportacion a ONNX, TensorRT o TFLite mediante las utilidades de Ultralytics; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles; el autor no publica mediciones. Por tamano, se espera inferencia de milisegundos por imagen en GPU moderna, pero es una estimacion no verificada.

## Comparativa con modelos similares

Comparativa con alternativas del Model Zoo del propio toolkit, evaluadas en la misma particion test:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision | Licencia |
|---|---|---|---|---|---|
| TinyViT-21M | 83,90 % | 68,65 % | 67,15 % | 74,81 % | no disponible en la informacion |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % | no disponible en la informacion |
| RepViT-M1.5 | 83,19 % | 67,78 % | 65,71 % | 81,56 % | no disponible en la informacion |
| ResNet-18 | 82,19 % | 64,30 % | 62,97 % | 66,08 % | no disponible en la informacion |
| YOLO11s | 81,91 % | 63,81 % | 62,05 % | 66,35 % | AGPL-3.0 (Ultralytics) |
| YOLOv8s | 81,40 % | 66,34 % | 63,52 % | no disponible | AGPL-3.0 (Ultralytics) |
| YOLOv8n (este modelo) | 81,22 % | 63,07 % | 61,42 % | 65,52 % | AGPL-3.0 |

El modelo queda en la parte baja de la tabla en top-1 y macro F1, aunque con un coste de parametros muy inferior (1,4 M frente a los 21 M de TinyViT). La precision macro es especialmente baja comparada con EfficientViT-B3 o RepViT-M1.5 (81,75 % y 81,56 %). No se dispone de datos de estos modelos fuera de este benchmark.

## Limitaciones y advertencias

- Clase `foggy` no soportada: 0 % de acierto en test (solo 13 imagenes); no debe usarse para detectar niebla.
- Desbalanceo severo de clases: clear concentra 5346 de las 10.000 imagenes de test, lo que infla la top-1 accuracy (81,22 %) frente a la balanced accuracy (61,42 %).
- Confusion entre clases minoritarias: partly cloudy y overcast presentan F1 en torno al 63-66 %, con recalls bajos.
- Tarea no oficial: las etiquetas derivan de `attributes.weather` de BDD100K y siguen una convencion de Kaggle, no una definicion oficial del benchmark.
- Riesgo de dominio: entrenado y evaluado solo en BDD100K (escenas de conduccion); el rendimiento fuera de ese dominio no esta documentado.
- Licencia AGPL-3.0: obliga a liberar el codigo derivado si se distribuye el modelo como servicio en red; revisar implicaciones para uso comercial propietario.
- Resultados no verificados (`verified: false` en el model-index): no hay validacion independiente de las metricas.
- Sin documentacion de calibracion, resolucion de entrada ni robustez ante cambios de iluminacion, camara o geografia.
- El repositorio no incluye informacion sobre sesgos demograficos o geograficos del dataset subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-yolov8n-cls
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificacion meteorologica: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Paper de YOLOv8 (referencia en la model card): https://arxiv.org/abs/2304.00501
- Paper de BDD100K (referencia en la model card): https://arxiv.org/abs/1805.04687
