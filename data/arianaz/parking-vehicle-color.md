# arianaz/parking-vehicle-color

## Resumen

`arianaz/parking-vehicle-color` es un detector de objetos basado en YOLO26n, desarrollado por el usuario arianaz, especializado en clasificar el color de vehiculos en imagenes de vigilancia de aparcamientos. El modelo devuelve, para cada vehiculo detectado, un cuadro delimitador del vehiculo completo junto con una de ocho clases de color: `black car`, `white car`, `blue car`, `gray car`, `red car`, `green car`, `yellow car` y `purple car`.

Con 2,38 millones de parametros y un peso `best.pt` de 5,4 MB, es un modelo muy ligero pensado para inferencia en tiempo real sobre flujos de videovigilancia a 1920x1080. Se entrena sobre un conjunto de datos privado de 196 imagenes y 1355 anotaciones, con metricas declaradas de mAP@50 de 89,68 % y mAP@50-95 de 77,56 % sobre el conjunto de validacion.

Su relevancia actual radica en que cubre una tarea concreta de vision por computador (atributos de vehiculos en aparcamientos) con un coste computacional minimo, aunque el propio autor advierte de un desequilibrio severo de clases y de que no debe usarse en produccion sin mas datos para las clases raras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2,38 M (2.376.396 en fusion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye `best.pt` en precision de entrenamiento) |
| Idiomas soportados | zh, en (etiquetas de la model card; no aplica al modelo en si) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |
| Tarea | Deteccion de objetos (`object-detection`) |
| Entrada recomendada | 960 px (`imgsz=960`) |
| Calculo | 5,3 GFLOPs @640 / 12,3 GFLOPs @960 |
| Libreria | Ultralytics 8.4.161 |
| Tamano del repositorio | 0,0 GB (peso de 5,4 MB) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 de una etapa con backbone y cabeza de deteccion de Ultralytics, inicializado desde `yolo26n.pt`. La salida combina la regresion del cuadro delimitador del vehiculo completo con la clasificacion en una de las ocho clases de color. La cabeza de YOLO26 emplea perdida `l1_loss` en lugar de DFL, segun se indica en la model card.

El entrenamiento se realizo durante 100 epocas con tamaño de entrada 960, batch 16, `patience` 30, optimizador automatico, tasa de aprendizaje inicial 0,01, `close_mosaic` 10, semilla 0 y precision AMP, sobre una NVIDIA RTX 3090. El conjunto de datos consta de 196 imagenes de 1920x1080 (algunas de 1920x1081) con 1355 cuadros, divididas por tiempo en 154 imagenes / 1078 cuadros para entrenamiento y 42 imagenes / 277 cuadros para validacion. El reparto por clases es muy desigual: `white car` 637 cuadros, `gray car` 261, `blue car` 224, `black car` 189, `green car` 26, `red car` 8, `purple car` 8 y `yellow car` 2. El peso publicado es `best.pt`, correspondiente a la epoca 90 por fitness (mAP50-95), ya que las metricas empeoran en la epoca 100 (P 0,930 / R 0,644 / mAP50 0,778 / mAP50-95 0,706).

## Capacidades

- Deteccion de vehiculos en imagenes de vigilancia de aparcamientos con cuadro delimitador del vehiculo completo.
- Clasificacion de color en ocho clases: negro, blanco, azul, gris/silver, rojo, verde, amarillo y morado.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict`) y la CLI (`yolo predict`).
- Recomendacion de inferencia a 960 px para preservar vehiculos pequenos y lejanos; a 640 px se pierde precision.
- No dispone de soporte de tool calling, agentes, razonamiento multimodal, audio ni generacion de texto: es exclusivamente un modelo de vision.
- No se documenta capacidad de segmentacion, pose, seguimiento multiobjeto ni clasificacion de atributos adicionales (tipo u orientacion); para eso existen modelos complementarios del mismo autor.

## Casos de uso

- Control de acceso en aparcamientos: el modelo permite registrar el color del vehiculo en cada entrada o salida y cruzarlo con la matricula leida por un OCR independiente para auditar accesos.
- Analisis de ocupacion por color: agregando las detecciones por fotograma se pueden generar estadisticas de distribucion de colores en un aparcamiento a lo largo del dia, util para estudios de demanda o marketing.
- Busqueda de vehiculos: en una consulta tipo "vehiculo rojo aparcado en la planta 2", el modelo filtra los fotogramas candidatos antes de una verificacion humana, reduciendo el tiempo de revision.
- Integracion en pipelines de videovigilancia: al ser un modelo de 2,38 M de parametros y 5,4 MB, puede ejecutarse en el borde (edge) sobre camaras IP o mini-PC con GPU integrada, procesando flujos a 1080p con `imgsz=960`.
- Etiquetado asistido: las detecciones del modelo pueden servir como preanotaciones para acelerar el etiquetado de nuevos conjuntos de datos de colores de vehiculos en otros aparcamientos.
- Deteccion combinada de atributos: combinando este modelo con `arianaz/parking-vehicle-orientation` y `arianaz/parking-vehicle-type` y asociando cajas por IoU >= 0,5 se obtiene un registro de color, orientacion y tipo de cada vehiculo.
- Prototipos de investigacion en vision por computador: por su tamano reducido y su licencia AGPL-3.0 es adecuado para experimentos academicos sobre clasificacion de atributos finos en escenas de trafico.

## Benchmarks y rendimiento

Metricas declaradas sobre el conjunto de validacion (42 imagenes / 277 cuadros), revalidadas con `best.pt`:

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 277 | 0,730 | 0,884 | 0,896 | 0,776 |
| black car | 27 | 0,599 | 0,889 | 0,855 | 0,800 |
| white car | 138 | 0,837 | 0,967 | 0,971 | 0,917 |
| blue car | 61 | 0,847 | 0,910 | 0,914 | 0,865 |
| gray car | 45 | 0,826 | 0,739 | 0,828 | 0,798 |
| red car | 1 | 0,692 | 1,000 | 0,995 | 0,497 |
| green car | 5 | 0,578 | 0,800 | 0,815 | 0,778 |
| yellow car | 0 | no disponible | no disponible | no disponible | no disponible |
| purple car | 0 | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible. Las cifras de `red car`, `green car`, `yellow car` y `purple car` no son fiables por el escaso numero de instancias en validacion (1, 5, 0 y 0 respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16/FP32 a `imgsz=960`, dado que el modelo tiene 2,38 M de parametros y 12,3 GFLOPs por imagen.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entreno con una RTX 3090, pero la inferencia cabe en GTX 1650, RTX 3050, RTX 4060 o superiores. En entornos de servidor, T4, L4, A10, A100 o H100 estan sobradamente dimensionadas.
- Cabe en GPU consumer y en GPU integradas con al menos 1-2 GB de VRAM dedicada; tambien es viable en CPU para procesamiento por lotes no critico en latencia.
- Opciones de despliegue: Ultralytics (`yolo predict` o API Python), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante `model.export()`, y despliegue en el borde con DeepStream o Triton. No se mencionan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 12,3 GFLOPs a 960 px se espera tiempo real (decenas de FPS) en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros detectores en la informacion proporcionada. Como referencia estructural, el modelo se apoya en YOLO26n de Ultralytics (2,38 M de parametros, licencia AGPL-3.0) y existen dos modelos hermanos del mismo autor con la misma base y licencia:

| Modelo | Tarea | Clases | Parametros | Licencia |
|---|---|---|---|---|
| `arianaz/parking-vehicle-color` | Color de vehiculo | 8 | 2,38 M | AGPL-3.0 |
| `arianaz/parking-vehicle-orientation` | Orientacion (front/rear) | no disponible | no disponible | AGPL-3.0 |
| `arianaz/parking-vehicle-type` | Tipo (car/truck/van) | 3 | no disponible | AGPL-3.0 |

No se conocen pesos ni metricas de esos dos modelos en la informacion disponible, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `yellow car` (2 cuadros en entrenamiento, 0 en validacion), `purple car` (8 y 0), `red car` (8 y 1) y `green car` (26 y 5). Las clases amarilla y morada no se pueden evaluar y su deteccion es poco fiable.
- Confusion de colores: `gray car` se confunde con negro y blanco (recall 0,739); `black car` tiene precision baja (0,599) con falsos positivos de fondo y de otros colores.
- Escenario unico: los datos provienen de un solo aparcamiento; no se ha validado la generalizacion a otras ubicaciones, angulos de camara, condiciones de iluminacion o resoluciones.
- Volumen de datos reducido: solo 196 imagenes; las metricas fluctuan notablemente entre epocas (la epoca 100 es peor que la 90). Debe usarse `best.pt`, no `last.pt`.
- Contexto de inferencia: bajar la resolucion a 640 px degrada la deteccion de vehiculos lejanos; se recomienda `imgsz=960` y `conf=0.25`.
- Licencia AGPL-3.0: cualquier uso en producto comercial cerrado obliga a cumplir las obligaciones de apertura de codigo o a adquirir una licencia empresarial de Ultralytics.
- Uso previsto: solo investigacion y asistencia; el autor desaconseja explicitamente el uso en produccion y en escenarios criticos para la seguridad.
- Privacidad: el repositorio no incluye imagenes reales ni anotaciones; el conjunto de datos original contiene informacion identificable (vehiculos, matriculas) y no es publico.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de detecciones espurias en clases raras y de falsos positivos de color.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaz/parking-vehicle-color
- Modelo de orientacion: https://huggingface.co/arianaz/parking-vehicle-orientation
- Modelo de tipo de vehiculo: https://huggingface.co/arianaz/parking-vehicle-type
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
