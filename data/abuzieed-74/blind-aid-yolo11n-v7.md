# Abuzieed-74/blind-aid-yolo11n-v7

## Resumen

blind-aid-yolo11n-v7 es un modelo de deteccion de objetos basado en la arquitectura YOLO11n (la variante nano de Ultralytics) y ajustado para asistencia a personas con discapacidad visual. Lo publica el usuario Abuzieed-74 en Hugging Face y detecta ocho clases orientadas a la navegacion urbana: persona, coche, motocicleta, camion, poste, escaleras ascendentes, escaleras descendentes y bordillo.

El modelo se entrena a resolucion 640 en una GPU Colab T4 durante 120 epocas con batch 32 y semilla 0, y se evalua sobre un conjunto de test congelado de 21 imagenes de El Cairo (7 diurnas y 14 nocturnas). Su relevancia practica reside en que incluye exportaciones NCNN en fp16 para CPU y Raspberry Pi, lo que lo hace desplegable en dispositivos de bajo consumo. El repositorio no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (exportaciones NCNN); pesos PyTorch en `best.pt` |
| Idiomas soportados | no disponible (el tag `arabic` sugiere contexto de entrenamiento en El Cairo) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) y NCNN (`v7_640_ncnn_model/`, `v7_480_ncnn_model/`, `v7_320_ncnn_model/`) |

## Arquitectura y entrenamiento

YOLO11n es un detector de objetos de una etapa de la familia YOLO de Ultralytics, con backbone y cabeza de deteccion disenados para inferencia en tiempo real. El modelo se entrena con la libreria `ultralytics` a 640 pixeles, 120 epocas, batch 32 y semilla 0 sobre Colab T4. No se especifican el numero de imagenes de entrenamiento, la composicion del dataset ni si hubo tecnicas de aumento o regularizacion adicionales.

El repositorio incluye artefactos de entrenamiento (`results.csv`, `args.yaml`, graficas) y un fichero de evaluacion (`eval_test_v7.json`) sobre un conjunto de test congelado de 21 imagenes de El Cairo, con 7 diurnas y 14 nocturnas. Se generan exportaciones NCNN en fp16 a tres resoluciones (640, 480 y 320) para ejecucion en CPU y Raspberry Pi.

## Capacidades

- Deteccion de objetos en imagen con ocho clases: `person`, `car`, `motorcycle`, `truck`, `pole`, `stairs_up`, `stairs_down` y `curb`.
- Inferencia a tres resoluciones configurables (640, 480 y 320) con umbrales de confianza e IoU ajustables.
- Ejecucion en CPU mediante exportaciones NCNN fp16, orientada a dispositivos embebidos como Raspberry Pi.
- Integracion directa con la API de Ultralytics (`model.predict(...)`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Asistencia a personas con discapacidad visual en entornos urbanos: el modelo detecta personas, vehiculos, postes, bordillos y escaleras en la via, y puede alimentar un modulo de aviso por voz en una aplicacion movil o wearable.
- Navegacion en movilidad reducida: la deteccion de `stairs_up`, `stairs_down` y `curb` permite alertar de obstaculos y cambios de nivel en aceras y accesos.
- Despliegue en Raspberry Pi o dispositivo embebido: las exportaciones NCNN fp16 a 320 o 480 pixeles permiten ejecutar la inferencia en CPU sin GPU dedicada.
- Vision nocturna en ciudad: el conjunto de evaluacion incluye 14 imagenes nocturnas, lo que orienta el modelo a escenarios de baja iluminacion en entornos urbanos como El Cairo.
- Prototipado rapido de sistemas de alerta: la API de Ultralytics facilita integrar el detector en un pipeline de captura de camara y notificacion en pocas lineas de codigo.
- Analisis offline de imagenes para auditoria de accesibilidad: procesar lotes de fotografias de calles para identificar barreras (postes, bordillos, escaleras) en estudios de accesibilidad urbana.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test congelado (21 imagenes de El Cairo, 7 diurnas y 14 nocturnas):

| Resolucion | mAP50 | mAP50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| 640 | 0.479 | 0.405 | 0.789 | 0.445 |
| 480 | 0.463 | 0.358 | 0.772 | 0.412 |
| 320 | 0.453 | 0.327 | 0.640 | 0.363 |

Desglose por clase a 640 pixeles:

| Clase | mAP50 | Precision | Recall |
|---|---:|---:|---:|
| person | 0.932 | 0.879 | 0.871 |
| car | 0.894 | 0.904 | 0.783 |
| motorcycle | 1.000 | 0.743 | 1.000 |
| truck | 0.000 | 1.000 | 0.000 |
| pole | 0.032 | 0.210 | 0.015 |
| curb | 0.015 | 1.000 | 0.000 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser YOLO11n (variante nano) y existir exportaciones NCNN para CPU, el consumo es bajo y cabe en GPUs consumer.
- GPU recomendadas: el entrenamiento se realizo en una Colab T4; para inferencia basta una GPU consumer (RTX 3060 o superior) o incluso CPU.
- Cabe en consumer GPU: si, y tambien en dispositivos como Raspberry Pi mediante las exportaciones NCNN fp16.
- Opciones de despliegue: Ultralytics (`model.predict`), NCNN (exportaciones incluidas a 640, 480 y 320), y cualquier runtime compatible con PyTorch o NCNN.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia de categoria, el modelo pertenece a la familia YOLO11n de Ultralytics, pero no se han publicado metricas de comparacion frente a otras variantes o detectores alternativos.

## Limitaciones y advertencias

- Rendimiento muy desigual por clase: `truck`, `pole` y `curb` presentan mAP50 practicamente nulo (0.000, 0.032 y 0.015 a 640), lo que limita su uso fiable para esos obstaculos.
- El recall global es bajo (0.445 a 640), lo que implica falsos negativos frecuentes, critico en una aplicacion de asistencia a personas ciegas.
- El conjunto de evaluacion es muy pequeno (21 imagenes) y geograficamente limitado a El Cairo, por lo que la generalizacion a otras ciudades o condiciones no esta demostrada.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido.
- No se especifican los idiomas ni la composicion del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por terceros.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion.
- Para produccion en asistencia a personas con discapacidad visual se recomienda validacion adicional con datos propios y umbrales de confianza conservadores.

## Enlaces

- Hugging Face: https://huggingface.co/Abuzieed-74/blind-aid-yolo11n-v7
- Repositorio de Ultralytics (libreria utilizada): https://github.com/ultralytics/ultralytics
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
