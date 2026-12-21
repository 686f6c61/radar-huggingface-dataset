# etaishi/Wildfire-Detection

## Resumen

Wildfire-Detection es un paquete de dos checkpoints de deteccion de objetos basados en torchvision, entrenados para detectar humo en imagenes de incendios forestales en fase temprana. Lo publica el usuario etaishi en Hugging Face y corresponde a los pesos que utiliza su aplicacion Streamlit de codigo abierto Wildfire Smoke Detection. No es un modelo de lenguaje, sino un par de detectores convolucionales con backbone ResNet-50 FPN y dos clases (fondo y humo).

El repositorio incluye dos arquitecturas: Faster R-CNN (checkpoint `model_baseline.pt`) y RetinaNet (checkpoint `model_retinanet.pt`). Ambos se entrenaron sobre el dataset wildfire-smoke distribuido por Roboflow, con una unica clase `smoke`, y se liberan bajo licencia MIT. El interes practico esta en la deteccion temprana de humo como senal de alerta de incendio, un caso de uso de vision por computador con requisitos de latencia y recall altos.

El modelo es relevante para desarrolladores que quieran integrar un detector de humo preentrenado en pipelines de vigilancia de camaras, drones o imagenes satelitales sin entrenar desde cero. El tamano del repositorio es de 0,3 GB y las imagenes se redimensionan a 640 px en el lado mayor antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN y RetinaNet con backbone ResNet-50 FPN (torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen redimensionada a 640 px en el lado mayor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`) |

## Arquitectura y entrenamiento

Ambos checkpoints son detectores de dos etapas o una etapa segun el caso, construidos con torchvision. El checkpoint `model_baseline.pt` es un Faster R-CNN con backbone `resnet_fpn_backbone` de ResNet-50, `trainable_layers=5` y `returned_layers=[1, 2, 3, 4]`, con `num_classes=2`. El checkpoint `model_retinanet.pt` es un `retinanet_resnet50_fpn` con `num_classes=2` y una cabeza de clasificacion `RetinaNetClassificationHead` que usa `BatchNorm2d` como capa de normalizacion.

El entrenamiento se realizo sobre el dataset wildfire-smoke de Roboflow, publicado por AI For Mankind y HPWREN bajo licencia CC BY-NC-SA 4.0. El dataset contiene una unica clase `smoke`. No se especifican en la informacion disponible el numero de imagenes, el numero de epocas, la funcion de perdida, el optimizador ni si hubo aumento de datos o tecnicas de ajuste fino adicionales. Tampoco se documenta el esquema de division train/val/test empleado para obtener las metricas reportadas.

## Capacidades

- Deteccion de objetos de la clase `smoke` en imagenes de incendios forestales en fase temprana.
- Salida de cajas delimitadoras con puntuacion de confianza por deteccion, en el formato estandar de torchvision.
- Dos arquitecturas alternativas con distinto compromiso entre precision y velocidad: Faster R-CNN prioriza precision y RetinaNet prioriza latencia.
- Inferencia sobre imagenes redimensionadas a 640 px en el lado mayor.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento, vision multimodal, audio ni otras capacidades especiales.

## Casos de uso

- Vigilancia de camaras fijas en zonas forestales: el detector procesa fotogramas redimensionados a 640 px y emite cajas de humo con su confianza, lo que permite disparar alertas tempranas antes de que el fuego sea visible. RetinaNet es la opcion adecuada si el flujo de camaras exige mayor tasa de fotogramas.
- Monitorizacion con drones: el checkpoint RetinaNet, entre un 25 % y un 35 % mas rapido que Faster R-CNN en las imagenes de muestra del proyecto, encaja en cargas de vuelo donde el computo a bordo es limitado.
- Analisis de imagenes satelitales o aereas de gran extension: el detector puede aplicarse por teselas para localizar penachos de humo y priorizar la revision humana de las zonas candidatas.
- Revision asistida de archivos historicos: Faster R-CNN, con mAP@0.50 de 0,9788, sirve para etiquetar automaticamente imagenes de archivo y construir un conjunto de datos etiquetado para reentrenamiento.
- Integracion en aplicaciones de escritorio o web: el repositorio incluye la aplicacion Streamlit `GUI.py`, que detecta la arquitectura a partir de las claves del `state_dict` y carga ambos checkpoints sin configuracion adicional.
- Prototipado de sistemas de alerta temprana: al ser checkpoints de torchvision con licencia MIT, se pueden incorporar en pipelines de PyTorch existentes y sustituir por versiones reentrenadas con datos propios.
- Filtro de primera etapa en sistemas de videovigilancia: las detecciones de humo pueden actuar como disparador de un analisis posterior mas costoso solo en los fotogramas con candidatos.

## Benchmarks y rendimiento

| Modelo | Arquitectura | Backbone | mAP@0.50 | mAP@0.50:0.95 | mAR |
|---|---|---|---:|---:|---:|
| `model_baseline.pt` | Faster R-CNN | ResNet-50 FPN | 0,9788 | 0,5696 | 0,9730 |
| `model_retinanet.pt` | RetinaNet | ResNet-50 FPN | 0,9590 | 0,5283 | 0,9730 |

Segun la model card, RetinaNet es entre un 25 % y un 35 % mas rapido que Faster R-CNN en las imagenes de muestra del proyecto, a cambio de perder aproximadamente 4 puntos de mAP@0.50:0.95 y 2 puntos de mAP@0.50. No se han publicado resultados de benchmarks adicionales ni comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con backbone ResNet-50 FPN y entrada de 640 px, el consumo tipico de estos detectores en PyTorch ronda los 1-2 GB en FP32, pero no es un dato confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles. El proyecto no especifica GPU de referencia; cualquier GPU con soporte CUDA y suficiente memoria para una ResNet-50 FPN deberia ser suficiente.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas consumer con al menos 4 GB de VRAM, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: PyTorch nativo (carga directa de `state_dict` con torchvision), aplicacion Streamlit incluida en el repositorio GitHub. No se documentan exportaciones a ONNX, TensorRT, TorchScript ni integraciones con servidores de inferencia.
- Latencia y throughput estimados: no disponibles en valores absolutos; solo la comparacion relativa de que RetinaNet es un 25-35 % mas rapido que Faster R-CNN en las imagenes de muestra.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | mAP@0.50 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Wildfire-Detection (Faster R-CNN) | Faster R-CNN ResNet-50 FPN | 2 (fondo, humo) | 0,9788 | MIT | Hugging Face |
| Wildfire-Detection (RetinaNet) | RetinaNet ResNet-50 FPN | 2 (fondo, humo) | 0,9590 | MIT | Hugging Face |

No se dispone de informacion sobre otros detectores de humo o incendios comparables en la informacion proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- El dataset de entrenamiento (wildfire-smoke de Roboflow, AI For Mankind y HPWREN) se distribuye bajo CC BY-NC-SA 4.0, una licencia no comercial. Aunque los checkpoints se publican con licencia MIT, el uso comercial del modelo entrenado con esos datos puede estar sujeto a restricciones derivadas de la licencia del dataset; conviene revisarlo antes de un despliegue comercial.
- El modelo solo detecta la clase `smoke`; no detecta llamas, personas ni otros objetos.
- No hay informacion sobre sesgos del dataset, condiciones de iluminacion, angulos de camara, resolucion de origen ni diversidad geografica de las imagenes de entrenamiento, lo que limita la evaluacion de su robustez fuera de la distribucion de entrenamiento.
- Riesgo de falsos positivos y negativos no cuantificado: no se reportan curvas precision-recall ni umbrales de confianza recomendados.
- Las metricas reportadas no especifican el conjunto de evaluacion ni el protocolo, por lo que no son directamente comparables con otros trabajos.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- No se proporcionan pesos en formatos alternativos (ONNX, GGUF, TensorRT), lo que obliga a usar PyTorch para la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etaishi/Wildfire-Detection
- Repositorio GitHub: https://github.com/Etaishi/Wildfire-Smoke-Detection
- Dataset wildfire-smoke en Roboflow: https://universe.roboflow.com/brad-dwyer/wildfire-smoke
