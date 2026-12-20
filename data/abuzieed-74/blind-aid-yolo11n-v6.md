# Abuzieed-74/blind-aid-yolo11n-v6

## Resumen

blind-aid-yolo11n-v6 es un modelo de deteccion de objetos basado en YOLO11n (la variante nano de Ultralytics) y ajustado por el usuario Abuzieed-74 para funcionar como modulo de vision en un sistema de asistencia a personas ciegas. Detecta nueve clases operativas: person, car, motorcycle, truck, pole, stairs_up, stairs_down, curb y obstacle. El modelo se entrena desde los pesos preentrenados yolo11n.pt a una resolucion de 320 pixeles durante 60 epocas sobre CPU.

El modelo es relevante porque apunta a un caso de uso de bajo coste computacional: inferencia en Raspberry Pi mediante exportaciones NCNN en fp16, con pesos PyTorch (best.pt) como artefacto principal. El conjunto de datos es pequeno (948 imagenes de entrenamiento, 128 de validacion y 21 de test congelado con imagenes de El Cairo en condiciones diurnas y nocturnas), lo que condiciona fuertemente sus metricas.

Se trata de un baseline experimental, no de un modelo listo para produccion: el propio autor documenta debilidades conocidas (recall casi nulo en pole, curb y obstacle) que afirma corregir en una version v7 posterior. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible (variante nano de YOLO11; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Exportaciones NCNN fp16; pesos PyTorch en best.pt |
| Idiomas soportados | no disponible (el tag arabic se refiere al origen del dataset, no a capacidades linguisticas) |
| Licencia | other (licencia personalizada, no detallada en la model card) |
| Formato de pesos | PyTorch (.pt) y NCNN (carpetas v6_320_ncnn_model y v6_640_ncnn_model) |

## Arquitectura y entrenamiento

El modelo parte de yolo11n.pt, la variante nano de la familia YOLO11 de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa con backbone y cabeza de deteccion. El ajuste fino se realizo con imgsz=320, 60 epocas, batch de 16 y semilla 0, sobre CPU. El dataset consta de 948 imagenes de entrenamiento, 128 de validacion y un test congelado de 21 imagenes de El Cairo (7 diurnas y 14 nocturnas). Las clases definidas son person, car, motorcycle, truck, pole, stairs_up, stairs_down, curb y obstacle.

No se documenta en la informacion disponible el numero total de tokens o imagenes vistas, la composicion detallada del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion mas alla de los hiperparametros por defecto de Ultralytics. Tampoco se especifica si hubo entrenamiento adicional con datos sinteticos o si el conjunto de validacion se uso para seleccion de checkpoints. El autor exporta dos variantes NCNN en fp16 (a 320 y a 640 pixeles de entrada) pensadas para inferencia en CPU de Raspberry Pi.

## Capacidades

- Deteccion de objetos en imagenes para nueve clases: person, car, motorcycle, truck, pole, stairs_up, stairs_down, curb y obstacle.
- Inferencia en CPU y dispositivos de bajo consumo mediante exportaciones NCNN fp16.
- Ejecucion a dos resoluciones de entrada: 320 y 640 pixeles.
- Integracion directa con la libreria Ultralytics mediante la clase YOLO.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Asistencia a personas ciegas en movilidad urbana: el modelo detecta peatones, vehiculos y obstaculos en tiempo real desde una camara montada en el usuario, con inferencia en Raspberry Pi mediante NCNN fp16. La deteccion de person y car alcanza mAP50 de 0.944 y 0.874 respectivamente en el test congelado, lo que lo hace util para esas dos clases.
- Aviso de obstaculos cercanos en interiores y exteriores: la clase obstacle y las clases stairs_up/stairs_down estan pensadas para alertar de peligros en el camino, aunque su recall actual es practicamente nulo y requeriria la version v7.
- Prototipado de sistemas de vision embebida: sirve como baseline reproducible para comparar mejoras de dataset, resolucion de entrada o arquitectura en proyectos de bajo presupuesto.
- Investigacion academica sobre deteccion en entornos nocturnos: el test incluye 14 imagenes nocturnas de El Cairo, lo que permite evaluar el comportamiento del modelo en condiciones de baja luminosidad.
- Validacion de pipelines de exportacion NCNN: los artefactos v6_320_ncnn_model y v6_640_ncnn_model permiten probar el flujo completo de Ultralytics a NCNN en hardware sin GPU.
- Deteccion de vehiculos en escenas de trafico: las clases car, motorcycle y truck permiten construir un contador o clasificador de trafico sencillo, aunque motorcycle y truck tienen metricas muy bajas en el test actual.

## Benchmarks y rendimiento

Resultados del test congelado a 640 pixeles con best.pt sobre 21 imagenes:

| Clase | Instancias | Precision | Recall | mAP50 |
|---|---:|---:|---:|---:|
| person | 93 | 0.808 | 0.925 | 0.944 |
| car | 48 | 0.736 | 0.814 | 0.874 |
| motorcycle | 1 | 0.321 | 1.000 | 0.332 |
| truck | 1 | 0.000 | 0.000 | 0.026 |
| pole | 29 | 1.000 | 0.000 | 0.034 |
| stairs_up | 0 | — | — | — |
| stairs_down | 0 | — | — | — |
| curb | 15 | 0.000 | 0.000 | 0.017 |
| obstacle | 24 | 1.000 | 0.000 | 0.015 |

Metricas globales (9 clases, incluyendo obstacle): mAP50 0.320, mAP50-95 0.227, precision 0.552, recall 0.391.

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Los datos anteriores son los unicos publicados por el autor y corresponden a un test muy pequeno (21 imagenes), por lo que su fiabilidad estadistica es limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo YOLO11n, el consumo es bajo y cabe en cualquier GPU consumer, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas. El entrenamiento se realizo en CPU y la inferencia objetivo es en Raspberry Pi con NCNN fp16.
- Cabe en GPU consumer: si, por el tamano reducido de la variante nano, aunque no hay mediciones publicadas.
- Opciones de despliegue: Ultralytics (best.pt), NCNN (v6_320_ncnn_model y v6_640_ncnn_model). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput: el autor menciona archivos de benchmark de CPU en portatil (bench_laptop_v6_*.json) pero no se incluyen los valores numericos en la informacion disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia YOLO11n de Ultralytics, pero no se dispone de datos de rendimiento de otros modelos comparables en el material proporcionado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blind-aid-yolo11n-v6 | no disponible | no aplica | mAP50 0.320 (test de 21 imagenes) | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Recall practicamente nulo en pole, curb y obstacle: el autor atribuye el fallo a que las cajas son muy pequenas a 320 pixeles (pole de aproximadamente 10 px de ancho, menor que el stride 8).
- Clases stairs_up y stairs_down sin instancias en el test congelado, por lo que su rendimiento real no esta medido.
- Clases motorcycle y truck con muy pocas instancias (1 cada una) en el test, lo que invalida cualquier conclusion sobre su rendimiento.
- Test congelado de solo 21 imagenes: las metricas tienen alta varianza y no son representativas de un despliegue real.
- Dataset de entrenamiento pequeno (948 imagenes) y sesgado geograficamente (El Cairo), lo que puede limitar la generalizacion a otras ciudades, condiciones meteorologicas o tipos de camara.
- El autor reconoce que la clase obstacle se elimina en la version v7 porque los sensores cubren los obstaculos genericos, lo que sugiere que el diseno de clases no esta estabilizado.
- Licencia "other" sin texto detallado en la model card: no se puede confirmar si el uso comercial esta permitido; habria que consultar el archivo de licencia del repositorio.
- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- No se documentan sesgos demograficos ni de otro tipo, pero el entrenamiento con un dataset pequeno y geograficamente concentrado implica riesgo de sesgo en la deteccion de personas y vehiculos.
- Riesgo de alucinacion en deteccion: con precision baja en varias clases (curb 0.000, truck 0.000) el modelo puede generar falsos positivos o falsos negativos en escenarios criticos para un usuario ciego.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Abuzieed-74/blind-aid-yolo11n-v6
- Documentacion de Ultralytics YOLO11: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
