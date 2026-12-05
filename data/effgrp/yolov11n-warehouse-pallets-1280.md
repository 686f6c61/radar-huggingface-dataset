# EFFGRP/yolov11n-warehouse-pallets-1280

## Resumen

yolov11n-warehouse-pallets-1280 es un modelo de deteccion de objetos derivado de YOLO11n (la variante nano de Ultralytics), afinado para localizar palets en imagenes de camaras de almacen. Lo desarrolla el usuario EFFGRP y resuelve un problema muy concreto de vision industrial: detectar cada nivel de palet (la base y la carga apilada sobre ella) en fotogramas de camara en posicion vertical, de modo que una pila de dos palets produce dos cajas. El modelo parte de pesos COCO preentrenados y se reentrena sobre un dataset privado de un unico almacen.

Tecnicamente es una red convolucional de deteccion de una sola etapa con 2,6 millones de parametros, entrada fija de 1280x1280 y una sola clase de salida (`pallet`). Se distribuye en formato PyTorch (`.pt`) y ONNX, con un peso de 5,5 MB y 11,1 MB respectivamente. Su relevancia es practica: demuestra el flujo tipico de especializacion de un detector ligero para un dominio industrial con requisitos de encuadre muy especificos.

Conviene senalar desde el principio que el propio autor marca este modelo como **superado** por `EFFGRP/yolo11s-warehouse-pallets-v3-960`, que detecta pilas completas y todos los palets de una fila. Ademas, las metricas declaradas proceden de una particion de validacion aleatoria reutilizada para seleccionar el checkpoint, por lo que son optimistas y no estan verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector convolucional de una etapa, familia Ultralytics) |
| Parametros totales | 2,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX en precision original) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch) y `.onnx` (ONNX, entrada fija 1x3x1280x1280) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11n, la variante mas pequena de la familia YOLO11 de Ultralytics: un detector de una etapa con backbone y cabeza convolucionales, optimizado para inferencia de baja latencia. El modelo se inicializa con pesos preentrenados en COCO y se afina sobre un dataset propio de imagenes de almacen etiquetadas con una unica clase, `pallet`. La resolucion de entrenamiento e inferencia es de 1280 pixeles, superior a la habitual en variantes nano, lo que ayuda a resolver objetos pequenos o parcialmente ocluidos en escenas amplias de almacen.

El dataset de entrenamiento es privado y procede de un unico almacen; no se especifica el numero de imagenes ni la composicion exacta. La particion de validacion es aleatoria sobre las imagenes etiquetadas y se reutilizo para seleccionar el checkpoint, lo que introduce fuga de informacion entre seleccion y evaluacion (fotogramas tomados con segundos de diferencia pueden caer en ambos lados de la particion). No se documenta el uso de tecnicas de aumento de datos, destilacion, RLHF ni post-entrenamiento adicional. La innovacion tecnica destacable es la definicion de la tarea: una caja por nivel de palet, en lugar de una caja por pila, y la restriccion a palets en primer plano completamente dentro del encuadre.

## Capacidades

- Deteccion de objetos de una sola clase (`pallet`) en imagenes de camara en posicion vertical.
- Emision de una caja por nivel de palet: una pila de dos palets produce dos cajas.
- Deteccion limitada a palets en primer plano que estan completamente dentro del encuadre; ignora palets lejanos o cortados por el borde.
- Entrada de imagen fija de 1280x1280 (la version ONNX tiene entrada fija 1x3x1280x1280).
- Salida ONNX en crudo sin NMS; el post-procesado de supresion de no maximos debe aplicarse externamente.
- No soporta fotogramas invertidos (camaras boca abajo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector de vision.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion de imagenes.

## Casos de uso

- **Monitorizacion de ocupacion de almacen**: procesar fotogramas periodicos de camaras fijas para contar niveles de palet presentes en una zona y estimar la ocupacion, usando `imgsz=1280` y `conf=0.25` como en la model card.
- **Control de inventario asistido por vision**: integrar el detector en un pipeline que cruce las detecciones con el sistema de gestion de almacen (WMS) para detectar discrepancias entre palets fisicos y registrados.
- **Verificacion de carga en muelles**: comprobar automaticamente que un palet esta correctamente posicionado y completo antes de la carga en camion, limitando la deteccion a palets en primer plano y completamente visibles.
- **Deteccion de apilamientos anomalos**: al emitir una caja por nivel, permite inferir la altura de una pila y alertar de configuraciones que superen la altura maxima permitida.
- **Prototipado rapido en edge**: el peso de 5,5 MB (PyTorch) y 11,1 MB (ONNX) permite desplegarlo en dispositivos con recursos limitados y validar la viabilidad de un caso de uso antes de invertir en un modelo mayor.
- **Generacion de dataset y etiquetado asistido**: usar el modelo como preetiquetador para acelerar el etiquetado manual de nuevas imagenes del almacen, revisando y corrigiendo las cajas producidas.
- **Integracion en pipelines de vision existentes**: al exportarse a ONNX con entrada fija, puede insertarse en un runtime de inferencia ya desplegado (ONNX Runtime, TensorRT) sin dependencia del ecosistema Ultralytics en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la particion de validacion aleatoria del dataset privado "Warehouse pallets v1". No estan verificados de forma independiente y la particion se uso tambien para seleccionar el checkpoint.

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0,6618 |
| mAP@0.5:0.95 | 0,5645 |
| Precision | 0,6539 |
| Recall | 0,5944 |

No se han publicado resultados sobre conjuntos de validacion independientes, retenidos por dia ni sobre otros almacenes. No hay comparacion con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita. Con 2,6 M de parametros y entrada 1280x1280, el peso del modelo es minimo (5,5 MB en PyTorch); el consumo dominante es el de las activaciones de la entrada a 1280, que en FP32 ronda unas pocas decenas de MB por imagen, por lo que cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM; se espera funcionamiento correcto en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para despliegue en edge, tambien en Jetson y dispositivos con acelerador NPU.
- **Cabe en GPU consumer**: si, con amplio margen, incluida la mayoria de portatiles con GPU dedicada.
- **Opciones de despliegue**: Ultralytics (PyTorch), ONNX Runtime con el fichero ONNX, TensorRT, y exportaciones adicionales soportadas por Ultralytics (OpenVINO, CoreML) aunque no se distribuyen en el repo.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. La variante nano de YOLO11 esta disenada para inferencia en tiempo real, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | mAP@0.5 | Licencia | Estado |
|---|---|---|---|---|---|
| yolov11n-warehouse-pallets-1280 | 2,6 M | 1280 | 0,6618 | AGPL-3.0 | Superado por el autor |
| EFFGRP/yolo11s-warehouse-pallets-v3-960 | no disponible | 960 | no disponible | no disponible | Version recomendada por el autor |
| YOLO11n base (Ultralytics, COCO) | 2,6 M | variable | no disponible | AGPL-3.0 | Modelo generalista, sin clase `pallet` especifica |

La comparacion con detectores genericos de palets de otros autores no esta disponible en la informacion proporcionada. El propio autor indica que la version recomendada es `yolo11s-warehouse-pallets-v3-960`, que detecta pilas completas y todos los palets de una fila.

## Limitaciones y advertencias

- **Modelo superado**: el autor lo marca explicitamente como reemplazado por `EFFGRP/yolo11s-warehouse-pallets-v3-960`. No deberia elegirse para nuevos despliegues.
- **Metricas optimistas**: la particion de validacion es aleatoria y se reutilizo para seleccionar el checkpoint; fotogramas tomados con segundos de diferencia pueden aparecer en entrenamiento y validacion. Las cifras no estan verificadas de forma independiente.
- **Un solo almacen**: todos los datos proceden de un unico almacen, por lo que la generalizacion a otras instalaciones, iluminaciones, camaras o disposiciones de palets no esta demostrada.
- **Restricciones de encuadre**: solo detecta palets en primer plano y completamente dentro del encuadre; ignora palets lejanos o cortados. No soporta fotogramas invertidos.
- **Una sola clase**: no distingue tipos de palet, estados, contenido ni otras clases de objetos del almacen.
- **Riesgo de falsos negativos**: el recall declarado (0,5944) es moderado, por lo que en produccion se esperan palets no detectados; conviene calibrar el umbral de confianza segun el caso de uso.
- **Licencia AGPL-3.0**: es la licencia de los pesos y el codigo de Ultralytics YOLO11. El uso comercial en un servicio en red puede obligar a liberar el codigo fuente del servicio; revisar con atencion antes de desplegar en produccion. La model card indica que hasta 2026-12 figuraba como Apache-2.0 por error.
- **Post-procesado obligatorio en ONNX**: el fichero ONNX emite salida en crudo sin NMS; es necesario aplicar la supresion de no maximos externamente.
- **Sin datos de sesgo**: no se documentan sesgos conocidos, pero al entrenarse sobre un unico almacen puede heredar sesgos de su distribucion visual (iluminacion, angulos, tipos de palet).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EFFGRP/yolov11n-warehouse-pallets-1280
- Modelo recomendado por el autor: https://huggingface.co/EFFGRP/yolo11s-warehouse-pallets-v3-960
- Repositorio de Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
