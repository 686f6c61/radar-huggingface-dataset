# berkimren/dairy-goat-pose-14kpt-yolo11s-640-v1

## Resumen

`dairy-goat-pose-14kpt-yolo11s-640-v1` es un modelo de estimacion de pose y deteccion de ganado caprino desarrollado por el usuario berkimren sobre la arquitectura YOLO11S de Ultralytics. El modelo detecta una unica clase (`goat`) y predice 14 puntos clave sobre el cuerpo del animal, pensado para su uso con camaras instaladas en el techo de naves ganaderas (vision cenital). Se entrena a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas sobre una unica GPU.

El modelo resuelve un problema especifico del sector lechero: la monitorizacion automatica y no invasiva del comportamiento, la postura y la actividad de cabras en explotaciones intensivas. Al trabajar con imagenes cenitales de camaras de techo, permite cubrir grandes corrales con pocas unidades de camara y sin necesidad de sensores vestibles en los animales.

Es relevante porque los modelos de vision para ganado vacuno y porcino estan relativamente extendidos, mientras que la estimacion de pose de caprino con keypoints detallados es menos comun. El modelo se publica como baseline reproducible con dataset abierto (CC BY 4.0) y pesos bajo AGPL-3.0, lo que facilita la experimentacion academica aunque limita el uso comercial directo sin licencia de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics), red de deteccion y estimacion de pose de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; cuantizacion no documentada) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S en su variante de estimacion de pose, que extiende la cabeza de deteccion con una rama de keypoints. Se parte de pesos preentrenados en COCO y se ajusta durante hasta 100 epocas con imagenes de 640 px en una sola GPU. La salida combina cajas delimitadoras de la clase `goat` con 14 puntos clave por animal, en formato YOLO pose.

El dataset de entrenamiento (`berkimren/dairy-goat-pose-14kpt-yolo`, CC BY 4.0, DOI 10.5281/zenodo.19416750) contiene 807 imagenes etiquetadas con una clase y 14 keypoints, divididas en 565/161/81 (70/20/10). Los fotogramas proceden de los mismos videos, por lo que pueden aparecer imagenes muy similares en distintos splits; esto puede inflar ligeramente las metricas de validacion respecto a un escenario real con camaras o naves nuevas. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de ganado caprino en imagenes cenitales (clase unica `goat`).
- Estimacion de pose con 14 keypoints por animal, en formato YOLO pose.
- Inferencia en tiempo real sobre imagenes o flujos de video a 640 px.
- Integracion directa con la libreria `ultralytics` (carga via `YOLO(...)` y `model.predict`).
- Soporte de exportacion a otros formatos compatibles con Ultralytics (ONNX, TensorRT, etc.) segun la documentacion de la libreria, aunque no se ha verificado para estos pesos concretos.
- No incluye capacidades de texto, tool calling, agentes ni multilingues: es un modelo puramente visual.
- No se documentan capacidades de seguimiento multi-objeto (tracking) ni de vision 3D; serian capas adicionales a construir sobre el modelo.

## Casos de uso

- Monitorizacion de actividad en naves lecheras: el modelo permite detectar y localizar cada cabra en imagenes cenitales y estimar su postura, lo que sirve para construir indicadores de actividad, tiempo en pie o tumbada y patrones de comportamiento por corral.
- Deteccion de cojeras o anomalias posturales: los 14 keypoints permiten medir angulos y asimetrias en la postura del animal; comparando con la distribucion normal del rebanio se pueden generar alertas tempranas para revision veterinaria.
- Conteo y localizacion automatica de animales: con una clase `goat` y cajas delimitadoras se puede contabilizar el numero de cabras presentes en cada corral a partir de imagenes de techo, util para control de inventario y densidad.
- Analisis de uso del espacio y bienestar animal: proyectando las detecciones sobre el plano del corral se pueden generar mapas de calor de ocupacion, detectar zonas de paso o aglomeraciones y evaluar el diseno de instalaciones.
- Integracion en pipelines de vision con Ultralytics: al cargarse con `YOLO(...)` y `model.predict`, se puede desplegar en servidores con GPU o en dispositivos edge (Jetson, por ejemplo) para procesar video de camaras IP en la propia explotacion.
- Base para modelos derivados: al ser un baseline YOLO11S con dataset abierto, sirve como punto de partida para fine-tuning con datos propios de otras razas, condiciones de iluminacion o instalaciones, o para ampliar a mas keypoints o clases.
- Investigacion academica en vision aplicada a ganaderia: el dataset y los pesos permiten reproducir resultados y comparar variantes (YOLO11n/s/m) bajo condiciones controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente) sobre el split de validacion del dataset `berkimren/dairy-goat-pose-14kpt-yolo`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,82608 (82,6 %) |
| box mAP@50-95 | 0,5689 (56,9 %) |
| Precision (box) | 88,8 % |
| Recall (box) | 76,2 % |

Desglose por clase (unica clase `goat`):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| goat | 82,6 % | 88,7 % | 76,2 % |

No se han publicado en la informacion disponible resultados de benchmarks de keypoints (por ejemplo OKS mAP) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un YOLO11S a 640 px en FP32/FP16 el consumo tipico ronda 1-2 GB, aunque el autor no lo documenta.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia; para entrenamiento el autor indica que se uso una unica GPU, sin especificar modelo.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU con al menos 4 GB de VRAM; no se han publicado mediciones concretas.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), exportacion a ONNX, TensorRT u OpenVINO a traves de la propia libreria; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia estructural, este modelo se situa en la misma categoria que otros baselines YOLO pose de Ultralytics (YOLO11n/s/m/l/x-pose) y que modelos de keypoints humanos como YOLOv8-pose, pero no hay datos comparativos para ganado caprino en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dairy-goat-pose-14kpt-yolo11s-640-v1 | no disponible | no aplica | mAP@50 82,6 % en dataset propio | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el dataset proviene de un numero reducido de videos y de condiciones concretas de iluminacion y camaras de techo; el rendimiento puede degradarse con otras razas, otros angulos, iluminacion nocturna o vision lateral.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos en objetos con forma o textura similar a una cabra (sacos, otros animales, sombras) y keypoints mal colocados cuando el animal esta parcialmente ocluido.
- Limitacion de dominio: el modelo esta entrenado para vision cenital desde techo; no se ha validado para camaras a nivel de suelo ni para otras especies.
- Fuga de datos potencial: los splits se generaron a partir de fotogramas de los mismos videos, por lo que las metricas de validacion pueden sobreestimar el rendimiento en escenarios nuevos.
- Restriccion de licencia: los pesos son AGPL-3.0 al haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen atribucion a los autores del dataset.
- Caveat de produccion: no se han publicado mediciones de latencia, throughput ni pruebas en dispositivos edge; conviene validar el modelo con datos propios antes de desplegarlo en una explotacion real.
- No se documenta soporte de tracking ni de estimacion de pose 3D; para analisis temporales habria que aniadir capas adicionales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/dairy-goat-pose-14kpt-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/dairy-goat-pose-14kpt-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.19416750
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/sut-kecisi-poz-tahmini-ahir-tavan-kamerasi-14-yolo11s
- Libreria Ultralytics (documentacion de YOLO11 pose): https://docs.ultralytics.com
