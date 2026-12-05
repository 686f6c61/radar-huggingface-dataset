# EFFGRP/yolov11n-warehouse-pallets-960

## Resumen

YOLO11n-warehouse-pallets-960 es un detector de objetos especializado en la localizacion de palets dentro de imagenes de camaras de almacen. Lo desarrolla el usuario EFFGRP como un fine-tuning del modelo YOLO11n de Ultralytics, partiendo de los pesos preentrenados en COCO. El modelo resuelve un problema acotado pero recurrente en logistica: identificar cada nivel de palet (la base y la carga apilada sobre ella) en fotogramas de camaras fijas de almacen, de modo que una pila de dos palets se representa con dos cajas independientes.

Tecnicamente es una red convolucional de deteccion de una sola etapa, con una unica clase de salida (`pallet`) y un tamano de entrada de 960 pixeles. Con 2,6 millones de parametros, es la variante mas ligera de la familia YOLO11, pensada para inferencia en tiempo real incluso en hardware modesto. El modelo se distribuye como un unico fichero PyTorch de 5,5 MB y se carga mediante la libreria `ultralytics`.

Su relevancia es practica: cubre un caso de uso industrial concreto (conteo y localizacion de palets en almacen) con un coste computacional minimo. Conviene senalar que el propio autor lo marca como **superado** por una version posterior (`EFFGRP/yolo11s-warehouse-pallets-v3-960`) que detecta pilas completas y todos los palets de una fila, por lo que este checkpoint debe considerarse una iteracion temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (CNN de deteccion de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 2,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen `imgsz=960`) |
| Tipos de cuantizacion | no disponible (se distribuye solo en PyTorch `.pt`; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no aplica (deteccion de objetos, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, fichero `whole_pallet_n_960.pt`, 5,5 MB, SHA-256 `2e1cb688f6495c8172d06dbfa70913d9112a521d37b6f066c11145c0028ab683`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de YOLO11n, la variante "nano" de la familia YOLO11 de Ultralytics. Se trata de una arquitectura CNN de deteccion de una sola etapa con cabeza de prediccion densa, entrenada originalmente sobre COCO y reajustada aqui sobre un dataset propio de imagenes de almacen. La salida es una unica clase (`pallet`) y el modelo dibuja una caja por cada nivel de palet, de forma que una pila de dos niveles genera dos detecciones. Solo detecta palets en primer plano completamente dentro del encuadre, no los lejanos ni los cortados por el borde.

Los datos de entrenamiento proceden de un unico almacen y no se detalla su volumen ni composicion en la informacion disponible. El autor advierte que la particion de validacion es aleatoria y se uso tambien para seleccionar el checkpoint, de modo que fotogramas tomados con segundos de diferencia pueden caer a ambos lados de la particion y las metricas resultantes son optimistas. No se menciona uso de RLHF, DPO ni tecnicas de alineacion (no aplicables a un detector). Se desconoce el numero exacto de imagenes, epocas e hiperparametros de entrenamiento.

## Capacidades

- Deteccion de objetos de una sola clase (`pallet`) en imagenes de camaras de almacen en orientacion vertical correcta.
- Localizacion con caja delimitadora (coordenadas `xyxy`) y puntuacion de confianza por deteccion.
- Deteccion por niveles: una caja por cada palet apilado (base y carga), no una caja por pila completa.
- Deteccion restringida a palets en primer plano y completamente dentro del encuadre; ignora los lejanos o parcialmente cortados.
- Entrada de imagen a `imgsz=960` con umbral de confianza recomendado `conf=0.25`.
- No soporta fotogramas invertidos (boca abajo).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje o audio.

## Casos de uso

- **Conteo de palets en almacen:** el modelo detecta cada nivel de palet en un fotograma de camara fija, permitiendo inventariar pilas y calcular ocupacion de forma automatica a partir de las cajas devueltas.
- **Monitorizacion de muelles de carga:** integrado en un pipeline de vision sobre camaras de muelle, permite verificar cuantos palets hay en una zona de carga antes de un envio, con inferencia en tiempo real gracias a sus 2,6 M de parametros.
- **Control de stock por vision:** combinado con un sistema de gestion de almacen (WMS), las detecciones alimentan recuentos periodicos sin necesidad de lectura de codigos de barras.
- **Deteccion de palets en movimiento en cintas o carretillas:** al ser un modelo nano, puede ejecutarse a alta frecuencia sobre fotogramas sucesivos para seguir palets que entran o salen de una zona delimitada.
- **Prototipado rapido en entornos de investigacion logistica:** su tamano reducido y su licencia AGPL permiten desplegarlo en una GPU de consumo o incluso en CPU para validar un caso de uso antes de invertir en un modelo mayor.
- **Preprocesado para pipelines de robotica:** las cajas de palet pueden servir de entrada a un sistema de manipulacion o navegacion que necesite localizar la posicion de cada palet en la escena.
- **Auditoria de seguridad:** deteccion de palets mal apilados o fuera de zona comparando las cajas detectadas con las areas permitidas del almacen.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la particion de validacion del dataset privado "Warehouse pallets v1" (particion aleatoria, no separada por dia; el autor advierte que son optimistas y no verificados):

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0,6693 |
| mAP@0.5:0.95 | 0,571 |
| Precision | 0,6529 |
| Recall | 0,6078 |

No se han publicado resultados de benchmarks sobre datasets publicos (COCO, etc.) en la informacion disponible. Todos los datos proceden de un unico almacen.

## Requisitos de hardware

- **VRAM estimada:** muy baja. Con 2,6 M de parametros y entrada de 960 px, la inferencia cabe holgadamente en menos de 1 GB de VRAM en FP32; el fichero de pesos ocupa 5,5 MB.
- **GPU recomendadas:** cualquier GPU moderna sirve; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo. Para lotes grandes o multiples camaras, una A100 o H100 ofrecen margen de sobra.
- **GPU de consumo:** si, cabe en cualquier GPU de consumo actual e incluso en CPU para inferencia a baja frecuencia.
- **Opciones de despliegue:** libreria `ultralytics` (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; tambien es posible servirlo con un wrapper propio o con frameworks de serving de vision.
- **Latencia y throughput:** no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real en GPU de consumo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clase(s) | Licencia | Notas |
|---|---|---|---|---|---|
| yolov11n-warehouse-pallets-960 (este) | 2,6 M | 960 px | `pallet` | AGPL-3.0 | Superado por la v3 del mismo autor |
| EFFGRP/yolo11s-warehouse-pallets-v3-960 | no disponible (variante YOLO11s) | 960 px | palets y pilas completas | AGPL-3.0 (presumible, no confirmado) | Version posterior recomendada por el autor |
| YOLO11n base (Ultralytics/YOLO11) | 2,6 M | configurable | 80 clases COCO | AGPL-3.0 | Modelo general, no especializado en palets |

La comparacion con detectores genericos de palets de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo superado:** el propio autor indica que este checkpoint queda reemplazado por `EFFGRP/yolo11s-warehouse-pallets-v3-960`, que detecta pilas completas y todos los palets de una fila.
- **Metricas optimistas:** la particion de validacion es aleatoria y se uso para seleccionar el checkpoint; fotogramas proximos en el tiempo pueden aparecer en entrenamiento y validacion, inflando los resultados.
- **Un solo almacen:** todos los datos provienen de un unico almacen, por lo que la generalizacion a otras instalaciones, iluminaciones o tipos de palet no esta garantizada.
- **Restricciones de deteccion:** no detecta palets lejanos ni cortados por el borde del encuadre, ni fotogramas invertidos.
- **Una sola clase:** no distingue tipos de palet, estados ni contenido de la carga.
- **Licencia AGPL-3.0:** impone obligaciones de copyleft sobre el codigo derivado; el uso comercial en productos propietarios requiere revisar el cumplimiento o negociar una licencia alternativa con Ultralytics. La model card corrige un error previo que indicaba Apache-2.0.
- **Riesgo de alucinacion:** como detector, puede generar falsos positivos en escenas con objetos visualmente similares a palets; el umbral `conf=0.25` es una recomendacion del autor y debe calibrarse por despliegue.
- **Sin datos de sesgo:** no se documentan sesgos demograficos (no aplica) ni de otro tipo, pero la ausencia de diversidad en el dataset de entrenamiento es un riesgo de rendimiento desigual en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EFFGRP/yolov11n-warehouse-pallets-960
- Version posterior recomendada: https://huggingface.co/EFFGRP/yolo11s-warehouse-pallets-v3-960
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com/
