# JackReaperXx/visioninspect-efficientad

## Resumen

VisionInspect es un modelo de deteccion de anomalias visuales no supervisada basado en EfficientAD, entrenado con la libreria Anomalib sobre la categoria "capsules" del dataset VisA (Visual Anomaly) de Amazon. Lo desarrolla el usuario JackReaperXx y se distribuye como exportacion ONNX pensada para inferencia en CPU dentro de la aplicacion VisionInspect.

El modelo aprende unicamente la apariencia de productos normales y, dada una imagen, devuelve una puntuacion de anomalia (`pred_score`) y un mapa de anomalias por pixel (`anomaly_map`). No clasifica tipos de defecto: solo senala donde y cuanto se desvia la imagen respecto al patron normal aprendido. Es relevante porque permite inspeccion industrial en entornos sin GPU, con un contrato de preprocesado y umbrales de decision calibrados incluidos en el propio repositorio.

El repositorio ocupa 0.0 GB, no registra descargas ni likes y fue creado y actualizado el 19 de diciembre de 2026. La informacion disponible es muy limitada: no hay datos de arquitectura interna, numero de parametros ni contexto, ya que no es un modelo de lenguaje sino un detector de anomalias por vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientAD (detector de anomalias visuales no supervisado, entrenado con Anomalib) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportacion ONNX float32; la entrada es float32) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (`model/<category>/model.onnx`) |

## Arquitectura y entrenamiento

EfficientAD es una arquitectura de deteccion de anomalias visuales no supervisada que combina un extractor de caracteristicas preentrenado con un student-teacher y un autoencoder ligero para localizar desviaciones respecto a la distribucion normal. En este repositorio el modelo se exporta a ONNX con una unica entrada `input` de tipo float32 con forma 1x3xHxW en rango [0,1] (RGB, redimensionado con OpenCV INTER_AREA), con la normalizacion ImageNet aplicada dentro del grafo. Las salidas son `anomaly_map` y `pred_score`.

El entrenamiento se realizo sobre la categoria "capsules" del dataset VisA: 4610 pasos en CUDA, con 461 imagenes normales de entrenamiento y 81 imagenes normales de validacion. No se usan imagenes de defectos en el entrenamiento (aprendizaje no supervisado). Los umbrales de decision se calibran exclusivamente sobre imagenes normales de validacion y se almacenan en `calibration/<category>/calibration.json`. El dataset VisA es de Amazon, publicado bajo CC BY 4.0, y no se incluyen imagenes del dataset en el repositorio.

## Capacidades

- Deteccion de anomalias visuales no supervisada sobre imagenes de la categoria entrenada (capsules).
- Generacion de una puntuacion de anomalia global (`pred_score`) por imagen.
- Generacion de un mapa de anomalias por pixel (`anomaly_map`) para localizar la region defectuosa.
- Inferencia en CPU mediante ONNX, sin necesidad de GPU.
- Contrato de preprocesado incluido (`model_config.json`) con redimensionado OpenCV INTER_AREA y normalizacion ImageNet interna.
- Umbrales de decision calibrados incluidos (`calibration.json`) y metricas de evaluacion (`evaluation.json`).
- No clasifica tipos de defecto; solo puntua y localiza anomalias.
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Inspeccion en linea de capsulas farmaceuticas o de suplementos: el modelo puntua cada imagen capturada por una camara industrial y marca como anomala aquella cuyo `pred_score` supera el umbral calibrado, permitiendo descartar piezas defectuosas sin necesidad de GPU en la linea de produccion.
- Control de calidad en entornos con recursos limitados: al ejecutarse en CPU via ONNX, puede desplegarse en un PC industrial o en un dispositivo embebido junto a la camara, sin infraestructura de aceleracion.
- Localizacion de defectos para revision humana: el `anomaly_map` permite superponer un mapa de calor sobre la imagen y dirigir la atencion del operario a la zona sospechosa, reduciendo el tiempo de inspeccion manual.
- Filtrado previo en un pipeline de vision: el modelo actua como primera etapa que descarta imagenes claramente normales y solo envia a revision o a un clasificador de defectos las que superan el umbral, ahorrando computo aguas abajo.
- Monitorizacion de deriva de camara o iluminacion: comparando la distribucion de `pred_score` sobre imagenes normales con las estadisticas de `calibration.json` se detectan cambios en las condiciones de captura que exigen recalibrar el umbral.
- Prototipado rapido de casos de inspeccion: al incluir configuracion de preprocesado, calibracion y evaluacion en el mismo repositorio, sirve como plantilla para entrenar y exportar nuevos modelos EfficientAD sobre otras categorias de VisA o datasets propios.
- Documentacion de referencia en auditorias de calidad: las metricas de evaluacion y el contrato de preprocesado permiten justificar el comportamiento del sistema ante revisiones tecnicas.

## Benchmarks y rendimiento

Metricas publicadas en la model card, medidas sobre el split de test oficial VisA 1cls con umbrales calibrados solo con imagenes normales de validacion:

| Categoria | Version | Image AUROC | Pixel AUROC | F1 @ calibrated thr. |
|---|---|---|---|---|
| capsules | `efficientad-s-capsules-202611212139` | 0.6902 | 0.9240 | 0.3577 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta exportado a ONNX para inferencia en CPU, por lo que no requiere VRAM.
- GPU recomendadas: no disponible; el diseno apunta a CPU. Cualquier GPU compatible con ONNX Runtime podria ejecutarlo, pero no hay datos de rendimiento.
- Cabe en consumer GPU: si, al ser un modelo ONNX de vision de tamano reducido (el repositorio completo ocupa 0.0 GB), aunque no se especifican requisitos minimos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion dentro de la aplicacion VisionInspect; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada para establecer una comparativa con parametros, contexto, rendimiento, licencia y disponibilidad. Como referencia generica de la familia, EfficientAD es una de las arquitecturas de deteccion de anomalias no supervisada incluidas en Anomalib, junto con otras como PatchCore o PaDiM, pero no hay metricas de esas alternativas en la informacion disponible para comparar.

## Limitaciones y advertencias

- Las puntuaciones no son probabilidades; los umbrales pueden requerir recalibracion para otras camaras o condiciones de iluminacion.
- El modelo solo es valido para la categoria de producto entrenada (capsules) y para condiciones de imagen similares a las de VisA.
- No clasifica tipos de defecto: solo devuelve una puntuacion y un mapa de anomalias.
- El rendimiento en Image AUROC es moderado (0.6902) y el F1 con umbral calibrado es bajo (0.3577), lo que limita su uso como unico criterio de decision.
- Es una herramienta de apoyo a la decision; las decisiones criticas de calidad requieren revision humana cualificada.
- El modelo se entreno con solo 461 imagenes normales, lo que puede limitar la cobertura de variaciones normales.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el dataset VisA subyacente tambien es CC BY 4.0 y debe atribuirse a Amazon y a los autores del paper SPot-the-Difference.
- No se incluyen imagenes del dataset en el repositorio, por lo que la reproducibilidad del entrenamiento depende de obtener VisA por separado.
- El repositorio no registra descargas ni likes y la documentacion es minima; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/JackReaperXx/visioninspect-efficientad
- Dataset VisA (paper SPot-the-Difference, ECCV 2022): https://github.com/amazon-research/spot-diff
- Anomalib (libreria de entrenamiento mencionada): no disponible en la informacion proporcionada
- EfficientAD (paper de referencia): no disponible en la informacion proporcionada
