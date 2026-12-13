# Kihyun11/MoonNet-DOTA-OBB

## Resumen

MoonNet-DOTA-OBB es un modelo de deteccion de objetos orientados (oriented bounding boxes, OBB) especializado en imagenes aereas y objetos de pequeno tamano. Lo desarrolla Kihyun11 (Kihyun Kim, con Michalis Lazarou y Tania Stathaki) y se presenta como el modelo final del articulo "Enhanced Detection of Tiny Objects in Aerial Images", publicado en IEEE ICIP 2026 y disponible en arXiv:2509.17078.

Tecnicamente es una variante de YOLOv8n-obb a la que se le han incorporado bloques de atencion en el backbone: tres modulos squeeze-and-excitation (SE) seguidos de dos modulos CBAM (la denominada "design 3" en el articulo). El modelo se entrena desde cero sobre una version modificada de DOTA-v2.0 con entrada de 928 x 928 pixeles, 150 epocas y el pipeline de aumentacion por defecto de Ultralytics.

Su relevancia radica en la deteccion de objetos muy pequenos en imagenes de teledeteccion (vehiculos, barcos, aviones, tanques de almacenamiento), un escenario donde los detectores genericos rinden peor. Con solo 3,18 millones de parametros, es un modelo muy ligero pensado para despliegue en entornos con recursos limitados. Requiere una copia modificada de Ultralytics que se distribuye con el repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n-obb con atencion SE y CBAM en el backbone (SE, SE, SE, CBAM, CBAM) |
| Parametros totales | 3.177.373 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 928 x 928 pixeles) |
| Tipos de cuantizacion | no disponible (checkpoint original en fp16; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (con config.json) y best.pt (checkpoint Ultralytics en fp16) |

## Arquitectura y entrenamiento

La arquitectura parte de YOLOv8n-obb, un detector de una etapa con cabeza orientada que predice cajas rotadas. Sobre el backbone original se insertan cinco modulos de atencion: tres SE y dos CBAM, distribuidos segun la "design 3" del articulo. El objetivo es reforzar la respuesta del modelo ante objetos de pocos pixeles, tipicos de la imagery aerea, recalibrando canales y regiones espaciales.

El entrenamiento se realizo desde cero sobre una version modificada de DOTA-v2.0 que conserva cinco clases (large_vehicle, plane, ship, small_vehicle, storage_tank). Se uso entrada de 928 x 928, aumentacion por defecto de Ultralytics y 150 epocas; el mejor epoch fue el 145. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset ni fases de RLHF/DPO, que no tienen sentido en un detector de vision. El checkpoint final se publica tanto en safetensors como en el formato nativo best.pt.

## Capacidades

- Deteccion de objetos orientados (OBB) en imagenes aereas y de satelite.
- Deteccion de objetos de pequeno tamano (vehiculos pequenos, barcos, etc.).
- Clasificacion y localizacion de cinco clases: large_vehicle, plane, ship, small_vehicle y storage_tank.
- Prediccion de cajas rotadas con angulo, adecuada para objetos alineados de forma arbitraria.
- Inferencia sobre imagenes individuales mediante `model.predict("image.png", imgsz=928)`.
- Carga mediante `MoonNet.from_pretrained` o mediante `YOLO("best.pt")` desde la raiz del repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Monitorizacion de trafico aereo y maritimo: el modelo detecta aviones y barcos con cajas orientadas en imagenes de satelite, lo que permite contar y localizar unidades en puertos y aeropuertos con una sola pasada a 928 x 928.
- Analisis de imagenes de satelite para logistica: la deteccion de large_vehicle y small_vehicle en aparcamientos y terminales permite estimar ocupacion y flujos de vehiculos en imagenes de alta resolucion.
- Vigilancia de infraestructuras energeticas: la clase storage_tank permite inventariar tanques de almacenamiento en refinerias y plantas, con cajas rotadas que se ajustan mejor a depositos circulares vistos en perspectiva.
- Teledeteccion para agricultura y medio ambiente: el modelo puede adaptarse (reentrenando la cabeza) a la deteccion de elementos pequenos en imagenes aereas de drones, aprovechando su bajo coste computacional.
- Despliegue en dispositivos de borde: con 3,18 millones de parametros, es viable ejecutarlo en GPUs de consumo o en hardware embebido para procesar imagery aerea en tiempo casi real.
- Investigacion en deteccion de objetos pequenos: sirve como baseline reproducible (pesos, args.yaml y results.csv publicados) para comparar tecnicas de atencion en backbones YOLO.
- Automatizacion de inventarios geoespaciales: integrado en pipelines de procesamiento por lotes de imagenes DOTA o similares para generar capas vectoriales de objetos detectados.

## Benchmarks y rendimiento

Resultados sobre la particion de validacion de DOTA-v2.0 modificada (318 imagenes), cajas orientadas, 928 x 928, en el mejor epoch (145) durante entrenamiento, segun la Tabla 5 del articulo:

| Metrica | Valor |
|---|---|
| AP50 (%) | 66,7 |
| AP50:95 (%) | 48,6 |
| Recall (%) | 56,6 |
| Precision (%) | 84,9 |

Nota de evaluacion del autor: la validacion independiente de esta release con `tools/eval.py` en CPU dio 63,3 AP50 y 45,8 AP50:95 (precision y recall dentro de 0,7 puntos). El baseline YOLOv8 presenta el mismo desfase (66,4 / 48,5 en entrenamiento frente a 63,5 / 46,0 en standalone), por lo que la diferencia se atribuye al entorno de evaluacion y no al checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,18 millones de parametros y entrada de 928 x 928, el modelo cabe holgadamente en GPUs de consumo (menos de 2 GB en fp16, estimacion orientativa).
- GPU recomendadas: cualquier GPU moderna; para entrenamiento o lotes grandes, A100, H100 o RTX 4090; para inferencia, RTX 3060 o superior es suficiente.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: Ultralytics modificado (obligatorio, no usar `pip install ultralytics`), con `MoonNet.from_pretrained` o `YOLO("best.pt")`. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| MoonNet-DOTA-OBB | 3,18 M | 928 x 928 | OBB aereo | AGPL-3.0 | AP50 66,7 / AP50:95 48,6 (entrenamiento) |
| YOLOv8n-obb (baseline) | ~3,1 M (aprox.) | configurable | OBB aereo | AGPL-3.0 | Referencia del articulo: 66,4 / 48,5 en entrenamiento; 63,5 / 46,0 standalone |
| Otros detectores OBB (p. ej. variantes de YOLO11-obb) | no disponible | no disponible | OBB | AGPL-3.0 | No se aportan datos comparativos en la informacion disponible |

La comparativa se limita al baseline YOLOv8n-obb incluido en el propio articulo; no se dispone de resultados de otros detectores OBB en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre una version modificada de DOTA-v2.0 con cinco clases; su generalizacion a otras clases o dominios no esta validada.
- Requiere la copia modificada de Ultralytics del repositorio; no funciona con la instalacion estandar de `pip install ultralytics`.
- El checkpoint se distribuye en fp16; no se publican variantes cuantizadas ni exportaciones a otros formatos.
- Riesgo de falsos negativos en objetos extremadamente pequenos: el recall reportado es del 56,6 %, relativamente bajo.
- No procesa lenguaje ni soporta tool calling ni agentes; es un detector visual puro.
- Licencia AGPL-3.0: cualquier uso en red o distribucion debe cumplir las obligaciones de copyleft, lo que puede condicionar el uso comercial cerrado.
- Las imagenes DOTA no se redistribuyen y estan sujetas a los terminos de uso de DOTA.
- No se documentan sesgos especificos ni datos de robustez frente a condiciones de iluminacion, clima o sensores distintos.
- Diferencia entre metricas de entrenamiento y validacion standalone (hasta 3,4 puntos de AP50) que conviene tener en cuenta al comparar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Kihyun11/MoonNet-DOTA-OBB
- Codigo: https://github.com/Kihyun11/MoonNet
- arXiv: https://arxiv.org/abs/2509.17078
- DOI IEEE ICIP 2026: https://doi.org/10.1109/ICIP61757.2026.11630358
