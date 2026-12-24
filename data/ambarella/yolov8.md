# Ambarella/YOLOV8

## Resumen

Ambarella/YOLOV8 es un repositorio de Hugging Face publicado por Ambarella que contiene una variante del detector de objetos YOLOv8 de Ultralytics, en concreto el modelo YOLOv8-Small (YOLOv8s), adaptado y compilado para los SoC de vision de Ambarella (N1-655, X7, CV7, CV72 y CV75). No es un modelo de lenguaje, sino un modelo de vision por computador orientado a deteccion de objetos en tiempo real sobre hardware de borde.

El repositorio redistribuye pesos preentrenados en COCO2017 (resolucion 3x640x640) en formato binario optimizado para el SDK Cooper de Ambarella (Cooper SDK 3.0.0 y Cooper Foundry 3.0), con dos variantes de compresion por dispositivo: "Amba_optimized" y "Activation_fp16". El objetivo es facilitar el despliegue de deteccion de objetos de baja latencia en aplicaciones de automocion, vigilancia, robotica, inspeccion industrial y analitica de video en el borde.

Su relevancia radica en que permite a desarrolladores que trabajan con silicio Ambarella disponer de un YOLOv8s ya validado y optimizado para sus NPU, evitando el proceso de conversion y cuantizacion manual. El tamano del repositorio es de aproximadamente 0,1 GB y la libreria declarada es PyTorch, aunque los artefactos principales son binarios propietarios para el runtime de Ambarella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de objetos de una etapa basado en CNN, variante YOLOv8-Small / YOLOv8s) |
| Parametros totales | No disponible (YOLOv8s de Ultralytics se situa habitualmente en torno a 11 millones, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Dos variantes por dispositivo: "Amba_optimized" y "Activation_fp16" |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | Binarios propietarios para runtime de Ambarella (.bin); pesos originales de referencia en PyTorch (.pt) enlazados externamente |

## Arquitectura y entrenamiento

YOLOv8 es un detector de objetos de una etapa desarrollado por Ultralytics que unifica deteccion, clasificacion, segmentacion de instancias, estimacion de pose y deteccion de objetos orientados bajo una misma familia de modelos. La variante incluida en este repositorio es YOLOv8s (Small), una configuracion ligera disenada para inferencia de baja latencia y bajo consumo de memoria. La entrada del modelo es de 3x640x640 (tres canales, 640x640 pixeles).

Los pesos de referencia proceden del checkpoint oficial `yolov8s.pt` de Ultralytics (release v8.2.0) entrenado sobre el dataset COCO2017. Ambarella no documenta en la model card un reentrenamiento propio ni datos adicionales de entrenamiento: se trata de una adaptacion y compilacion del modelo original para sus SoC. La implementacion de referencia es un fork de Ultralytics mantenido por Ambarella (github.com/Ambarella-Inc/ultralytics). No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste fino adicionales.

## Capacidades

- Deteccion de objetos en imagenes y video (tarea principal configurada en este repositorio, con 80 clases de COCO).
- La familia YOLOv8 de Ultralytics soporta ademas clasificacion de imagenes, segmentacion de instancias, estimacion de pose y deteccion de objetos orientados, aunque este repositorio solo distribuye la variante de deteccion.
- Inferencia en tiempo real optimizada para hardware de borde de Ambarella.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan modos especiales como thinking mode, vision multimodal o audio.

## Casos de uso

- Percepcion automotriz: deteccion de vehiculos, peatones y senales de trafico en camaras de coche o sistemas ADAS, aprovechando la baja latencia de YOLOv8s sobre los SoC N1-655 y CV7 de Ambarella.
- Vigilancia y analitica de video: deteccion continua de personas y objetos en camaras IP, con inferencia en el propio dispositivo para reducir el ancho de banda enviado a la nube.
- Robotica: deteccion de obstaculos y objetos en robots moviles o brazos roboticos que requieren respuesta en tiempo real con presupuesto de computo limitado.
- Inspeccion industrial: identificacion de defectos o piezas en lineas de produccion mediante camaras conectadas a SoC Ambarella CV72 o CV75.
- Videovigilancia en el borde: analitica de video en tiempo real en dispositivos con recursos restringidos, usando las variantes "Amba_optimized" para maximizar el rendimiento de la NPU.
- Prototipado con Cooper SDK: desarrollo y validacion de pipelines de vision sobre Cooper SDK 3.0.0 y Cooper Foundry 3.0 antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mAP, latencia ni throughput para las variantes compiladas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo de vision de ~0,1 GB en el repositorio, el consumo de memoria es bajo, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible. El modelo esta orientado a SoC de Ambarella (N1-655, X7, CV7, CV72, CV75), no a GPU de proposito general.
- Cabe en GPU consumer: no disponible; los binarios distribuidos son especificos para el runtime de Ambarella y no se garantiza su ejecucion en GPU estandar.
- Opciones de despliegue: runtime de Ambarella a traves de Cooper SDK 3.0.0 y Cooper Foundry 3.0; los pesos originales de Ultralytics (yolov8s.pt) pueden desplegarse con Ultralytics, ONNX Runtime, TensorRT o similares, aunque no se documenta en este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambarella/YOLOV8 (YOLOv8s) | No disponible (variante Small) | No aplica | No disponible | No disponible | Hugging Face (Ambarella) |
| Ultralytics YOLOv8s original | ~11 M (dato no confirmado en la informacion) | No aplica | No disponible | No disponible en la informacion | github.com/ultralytics/assets |
| Otras variantes YOLOv8 (n, m, l, x) | No disponible | No aplica | No disponible | No disponible | Ultralytics |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada; la comparativa se limita a la disponibilidad y al origen de los pesos.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; es imprescindible verificar los terminos de Ultralytics (YOLOv8 tiene licencia AGPL-3.0 y licencia comercial) antes de cualquier uso comercial.
- Los binarios distribuidos estan compilados para SoC concretos de Ambarella; no son portables a otras plataformas sin reconversion.
- El modelo esta entrenado sobre COCO2017 (80 clases); su rendimiento fuera de esas clases no esta garantizado.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque no es un modelo de lenguaje.
- No se proporcionan metricas de precision ni de latencia; no es posible evaluar su rendimiento real sin pruebas propias.
- El repositorio tiene un numero muy bajo de descargas (12) y ninguna valoracion (0 likes), lo que sugiere un uso limitado y poca validacion por parte de la comunidad.
- Depende de versiones concretas del SDK (Cooper SDK 3.0.0, Cooper Foundry 3.0); versiones distintas pueden requerir reconversion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ambarella/YOLOV8
- Documentacion oficial de YOLOv8 (Ultralytics): https://docs.ultralytics.com/models/yolov8/
- Fork de Ultralytics por Ambarella: https://github.com/Ambarella-Inc/ultralytics
- Pesos originales YOLOv8s (COCO2017): https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8s.pt
- Dataset COCO: https://cocodataset.org/#home
- Web de Ambarella: https://www.ambarella.com/
- Wikipedia de Ambarella: https://en.wikipedia.org/wiki/Ambarella_Inc.
- Relaciones con inversores de Ambarella: https://investor.ambarella.com/
- Productos de consumo de Ambarella: https://www.ambarella.com/products/consumer/
- Yahoo Finance (AMBA): https://finance.yahoo.com/quote/AMBA/
