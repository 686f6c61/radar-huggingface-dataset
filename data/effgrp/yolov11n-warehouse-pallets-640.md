# EFFGRP/yolov11n-warehouse-pallets-640

## Resumen

yolov11n-warehouse-pallets-640 es un modelo de deteccion de objetos especializado en la localizacion de palets dentro de imagenes de camaras de almacen. Lo desarrolla el usuario EFFGRP como un fine-tuning del modelo YOLO11n de Ultralytics, partiendo de los pesos preentrenados en COCO. El modelo resuelve un problema muy concreto de vision industrial: identificar cada nivel de palet (la base y la carga apilada sobre ella) en fotogramas de camara, de modo que una pila de dos palets se representa con dos cajas independientes.

Se trata de un modelo de la familia YOLO11 en su variante nano, con 2,6 millones de parametros y una resolucion de entrada fija de 640x640 pixeles. Su tamano reducido lo hace adecuado para inferencia en tiempo real sobre hardware modesto, incluido el borde. La model card advierte de que esta version ha quedado reemplazada por un modelo posterior del mismo autor (yolo11s-warehouse-pallets-v3-960), que detecta pilas completas y todos los palets de una fila.

La relevancia de esta ficha es doble: por un lado documenta un caso de uso de deteccion de objetos en logistica; por otro, ilustra las precauciones necesarias al evaluar modelos de vision fine-tuneados, ya que las metricas publicadas proceden de una particion de validacion aleatoria que tambien se uso para seleccionar el checkpoint, y todos los datos provienen de un unico almacen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 2,6 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x640x640) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch en FP32 y ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n, la variante mas pequena de la familia YOLO11 de Ultralytics. Se trata de un detector de una etapa con backbone convolucional y cabecera de prediccion densa, que produce cajas delimitadoras y puntuaciones de clase en una sola pasada. La entrada es una imagen RGB de 640x640 pixeles y la salida es un unico clase, `pallet`, con sus coordenadas de caja y confianza.

El entrenamiento consiste en un fine-tuning desde los pesos COCO de YOLO11, sobre un dataset privado denominado "Warehouse pallets v1" compuesto por fotogramas de una unica camara de almacen. No se documenta el numero de imagenes, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. El autor indica que el checkpoint se selecciono usando la misma particion de validacion aleatoria que luego se reporta, lo que introduce optimismo en las metricas. El modelo dibuja una caja por nivel de palet y solo detecta palets en primer plano completamente dentro del encuadre; no soporta fotogramas invertidos.

## Capacidades

- Deteccion de palets en imagenes de camara de almacen, con una unica clase de salida (`pallet`).
- Representacion de cada nivel de palet como una caja independiente: una pila de dos palets produce dos detecciones.
- Deteccion limitada a palets en primer plano y completamente visibles en el encuadre; no detecta palets lejanos o parcialmente cortados.
- Entrada de imagen fija de 640x640 pixeles, con umbral de confianza recomendado de 0,25.
- Exportacion a ONNX con entrada fija 1x3x640x640 y salida cruda sin NMS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No soporta fotogramas invertidos ni, segun la model card, escenas distintas a las del almacen de entrenamiento.

## Casos de uso

- Conteo de palets en lineas de carga y descarga: el modelo permite contar niveles de palet en cada fotograma de camara fija, lo que facilita la verificacion de inventario en muelles de expedicion. Su tamano de 2,6M parametros permite ejecutarlo en tiempo real sobre camaras IP sin infraestructura GPU dedicada.
- Control de apilado en almacen: al dibujar una caja por nivel, el sistema puede verificar que una pila tiene el numero de palets esperado y detectar apilados incorrectos o incompletos en la zona de picking.
- Automatizacion de inventario por vision: integrado en un pipeline que captura fotogramas periodicos, el modelo genera detecciones que se cruzan con el sistema de gestion de almacen (WMS) para detectar discrepancias entre lo registrado y lo visible.
- Seguridad en zonas de maniobra: la deteccion de palets en primer plano permite generar alertas cuando hay palets en zonas de paso de carretillas o fuera de las areas delimitadas, usando el umbral de confianza de 0,25 como disparador.
- Prototipado rapido de soluciones de vision en logistica: al ser un modelo nano con pesos PyTorch y ONNX, sirve como base para validar un caso de uso de deteccion de palets antes de invertir en un modelo mayor o en un dataset propio mas amplio.
- Despliegue en el borde (edge): con 5,5 MB de pesos PyTorch y 10,6 MB en ONNX, el modelo cabe en dispositivos con recursos limitados (Raspberry Pi con acelerador, Jetson Nano, camaras inteligentes) para inferencia local sin enviar video a la nube.
- Etiquetado asistido: las detecciones del modelo pueden pre-anotar nuevos fotogramas de almacen para acelerar la creacion de un dataset propio, revisando manualmente las cajas generadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. La particion de validacion es aleatoria y se uso tambien para seleccionar el checkpoint, por lo que las cifras son optimistas; el autor indica que fotogramas tomados con segundos de diferencia pueden caer a ambos lados de la particion.

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0,6739 |
| mAP@0.5:0.95 | 0,5708 |
| Precision | 0,6582 |
| Recall | 0,6137 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos de deteccion de palets.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para entrada 640x640; el modelo de 2,6M parametros y 5,5 MB de pesos es muy ligero.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o A100 estan sobredimensionadas para este modelo. Una GTX 1650, RTX 3050 o Jetson Orin Nano cubren el caso de uso con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos anos, y tambien en CPU para inferencia por lotes.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT (a partir del ONNX), OpenCV DNN y cualquier runtime compatible con ONNX. El autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clase(s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolov11n-warehouse-pallets-640 | 2,6M | 640x640 | pallet | AGPL-3.0 | Hugging Face |
| YOLO11n (Ultralytics, COCO) | 2,6M | 640x640 | 80 clases COCO | AGPL-3.0 | Ultralytics / Hugging Face |
| yolo11s-warehouse-pallets-v3-960 (mismo autor) | no disponible | 960x960 | pallet (pilas y filas completas) | no disponible | Hugging Face |

La comparacion con YOLO11n base es la mas directa: comparten arquitectura y numero de parametros, pero el modelo base detecta 80 clases genericas de COCO y no esta especializado en palets. El modelo posterior del mismo autor, yolo11s-warehouse-pallets-v3-960, sustituye a este segun la model card y anade deteccion de pilas completas y de todos los palets de una fila, con una resolucion de entrada mayor. No se dispone de datos de rendimiento de ese modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como reemplazado (superseded) por yolo11s-warehouse-pallets-v3-960; para nuevos desarrollos conviene evaluar ese modelo en lugar de este.
- Las metricas publicadas proceden de una particion de validacion aleatoria que tambien se uso para seleccionar el checkpoint, por lo que estan sesgadas al alza. El autor recomienda no interpretarlas como rendimiento en produccion.
- Todos los datos de entrenamiento provienen de un unico almacen; el modelo puede no generalizar a otras instalaciones, condiciones de iluminacion, tipos de camara o disposiciones de palets.
- Solo detecta palets en primer plano y completamente dentro del encuadre; no detecta palets lejanos ni parcialmente cortados, y no soporta fotogramas invertidos.
- Una unica clase de salida (`pallet`): no distingue tipos de palet, estados ni contenido de la carga.
- Riesgo de falsos positivos y falsos negativos inherente a un detector de una etapa con precision y recall en torno a 0,61-0,66 en validacion; en produccion conviene calibrar el umbral de confianza y anadir verificacion posterior.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo del servicio que integra el modelo. La model card corrige una atribucion previa erronea a Apache-2.0, por lo que conviene verificar la licencia antes de cualquier despliegue.
- No se documentan sesgos especificos, pero al entrenarse con datos de un solo almacen puede heredar sesgos de las condiciones de captura de ese entorno.
- No se documenta el numero de imagenes de entrenamiento ni la composicion del dataset, lo que dificulta estimar la robustez del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EFFGRP/yolov11n-warehouse-pallets-640
- Modelo sucesor: https://huggingface.co/EFFGRP/yolo11s-warehouse-pallets-v3-960
- Modelo base YOLO11 de Ultralytics: https://huggingface.co/Ultralytics/YOLO11
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com/
