# mobilint/NanoDet_EfficientNet_Lite0_320

## Resumen

NanoDet_EfficientNet_Lite0_320 es un modelo de deteccion de objetos en imagenes publicado por Mobilint, que empaqueta la conocida arquitectura NanoDet (desarrollada originalmente por RangiLyu) con un backbone EfficientNet-Lite0 y una resolucion de entrada de 320x320. El modelo se distribuye en formato MXQv7, un formato propietario de Mobilint orientado a su ecosistema de aceleracion (etiqueta `aries-rb`), y esta acompanado de un archivo ONNX y de los pesos compilados para distintos modos de ejecucion del core (`single`, `multi`, `global4`, `global8`).

El modelo resuelve el problema de deteccion de objetos en tiempo real en entornos con recursos limitados, combinando un detector anchor-free y ligero con un backbone disenado para eficiencia computacional. Su relevancia radica en que ofrece un artefacto ya compilado y verificado para el stack de Mobilint, con metricas de evaluacion reproducibles (mAP@[.5:.95] de 0,24339 sobre COCO val2017) y una licencia permisiva Apache-2.0, lo que facilita su integracion en pipelines de vision por computador en produccion.

El repositorio ocupa aproximadamente 0,0 GB y no presenta descargas ni likes en el momento de la consulta, lo que sugiere un artefacto de publicacion reciente o de uso interno dentro del ecosistema Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanoDet con backbone EfficientNet-Lite0 (detector anchor-free) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 320x320) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de core `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (propietario de Mobilint) y ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NanoDet, un detector de objetos anchor-free de una sola etapa disenado para inferencia eficiente. El backbone es EfficientNet-Lite0, una variante optimizada de EfficientNet que elimina operaciones costosas (como squeeze-and-excitation) y usa funciones de activacion ReLU6 en lugar de Swish, lo que reduce el coste computacional y facilita el despliegue en hardware de borde. La cabeza de deteccion de NanoDet predice directamente cajas y clases sin anchors, lo que simplifica el postprocesado.

La resolucion de entrada es de 320x320 pixeles, inferior a la habitual de 416 o 640 en detectores de esta familia, lo que reduce el coste de inferencia a cambio de una menor precision en objetos pequenos. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de vision). El modelo se publica como artefacto compilado y verificado por el pipeline de release de Mobilint (release check 1.5.1, run `20261205T091459Z-5bfd9306`, toolchain `2ce0bc8a4676`), con un porcentaje de retencion de la metrica mAP50_95 del 99,53 % respecto al modelo de referencia.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes y clases) sobre el dataset COCO.
- Inferencia en resolucion fija de 320x320 pixeles.
- Ejecucion en los modos de core `single`, `multi`, `global4` y `global8` del stack Aries-RB de Mobilint.
- Distribucion en formato MXQv7 compilado y en ONNX para integracion en pipelines de vision.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues (es un modelo exclusivamente de vision).
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.

## Casos de uso

- Deteccion de objetos en dispositivos de borde: el modelo, con backbone EfficientNet-Lite0 y entrada de 320x320, esta pensado para ejecutarse en hardware con recursos limitados (el core Aries-RB de Mobilint) donde un detector de mayor resolucion no cabria en presupuesto de latencia o memoria.
- Vigilancia y analitica de video en tiempo real: al ser un detector de una etapa y anchor-free, permite procesar fotogramas a alta frecuencia en pipelines de conteo de personas o vehiculos, siempre que los objetos no sean demasiado pequenos.
- Automatizacion industrial y control de calidad: deteccion de piezas o defectos en lineas de produccion donde la imagen se captura a distancia corta y la resolucion de 320x320 es suficiente.
- Sistemas de robotica movil: deteccion de obstaculos o marcadores en robots con computo embebido, aprovechando los modos de ejecucion `single`/`multi` del core para adaptar el rendimiento al hardware disponible.
- Preprocesado en pipelines de vision: uso como etapa rapida de propuesta de regiones antes de un modelo mas pesado de clasificacion o segmentacion.
- Prototipado y evaluacion de despliegue: el artefacto MXQv7 ya compilado y verificado permite validar el flujo completo de Mobilint (compilacion, release check y evaluacion sobre COCO val2017) antes de integrar modelos propios.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo | Dataset |
|---|---|---|---|
| mAP50_95 | 0,24339 | coco/coco-bbox-map@1 | COCO val2017 (5000 muestras) |
| Retencion mAP50_95 | 99,53 % | respecto al modelo de referencia | COCO val2017 |

Los datos provienen del release check 1.5.1 (run `20261205T091459Z-5bfd9306`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de otros benchmarks (mAP50, latencia, throughput) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del artefacto MXQv7 es de 5.705.810 bytes (aproximadamente 5,4 MiB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta orientado al core Aries-RB de Mobilint; no se documentan requisitos para GPU convencionales (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime de Mobilint (libreria `mobilint`, modos `single`, `multi`, `global4`, `global8`) y ONNX para runtimes genericos compatibles con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa no esta disponible. Como referencia cualitativa, NanoDet con EfficientNet-Lite0 es una de las variantes mas ligeras de la familia NanoDet, pensada para despliegue en borde, pero no se aportan metricas de alternativas como YOLO, SSD o MobileNet-SSD para comparar.

## Limitaciones y advertencias

- Es un modelo exclusivamente de vision: no procesa texto ni tiene capacidades linguisticas.
- La resolucion de entrada fija de 320x320 limita la deteccion de objetos pequenos en comparacion con detectores de 416 o 640 pixeles.
- El mAP50_95 de 0,24339 sobre COCO es moderado y refleja el compromiso precision/eficiencia de esta variante ligera.
- El formato principal (MXQv7) es propietario de Mobilint y requiere su toolchain y runtime; fuera de ese ecosistema habria que recurrir al artefacto ONNX, cuyas caracteristicas de ejecucion no se detallan.
- No se documentan sesgos, riesgos de alucinacion (no aplica a deteccion) ni limitaciones por idioma.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de NanoDet (RangiLyu) y EfficientNet-Lite0; conviene verificar las licencias de los componentes upstream antes de un despliegue comercial.
- El repositorio no presenta descargas ni likes, y la fecha de creacion es posterior a la fecha actual en el momento de la consulta; se recomienda validar la vigencia y el soporte del artefacto antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_EfficientNet_Lite0_320
- Repositorio upstream de NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_EfficientNet_Lite0_320
