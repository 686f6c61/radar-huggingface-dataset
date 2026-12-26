# johyeongseob/apm-power-transmission-inspection

## Resumen

`johyeongseob/apm-power-transmission-inspection` es un detector de objetos YOLOX-L entrenado con Intel Geti y exportado a formato OpenVINO IR en FP16. Su tarea es identificar tres defectos candidatos en aisladores de disco de porcelana de lineas de transmision electrica: `broken` (clase 0), `dirty-flashed` (clase 1) y `missing-disc` (clase 2). El modelo parte de pesos YOLOX-L preentrenados en COCO (OpenMMLab MMDetection) y se ajusto sobre un conjunto de 205 imagenes de entrenamiento, 27 de validacion y 22 de test.

El problema que aborda es la inspeccion visual automatizada de infraestructura electrica, donde la revision manual de fotografias aereas de torres y aisladores es lenta y costosa. Al estar en OpenVINO IR, esta pensado para inferencia en CPU o GPU integrada Intel con el runtime de OpenVINO, lo que reduce los requisitos de hardware frente a un despliegue en GPU dedicada.

La relevancia es limitada y acotada: la propia model card lo declara "demonstration only" y no validado para decisiones operativas, de ingenieria o de seguridad. Con 22 imagenes de test, un mAP@0.5 de 68 % y un mAP@0.5:0.95 de 24 %, debe tratarse como una prueba de concepto o una base para reentrenamiento, no como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-L (detector de objetos one-stage, familia YOLOX de Megvii) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 640x640) |
| Tipos de cuantizacion | FP16 (OpenVINO IR); no se documentan otras variantes |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`model.xml` + binarios), FP16 |

Datos adicionales de la model card: entrada de 640x640 manteniendo relacion de aspecto con valor de padding 114; umbral de confianza sugerido de 0.45; el preprocesado, las etiquetas y los ajustes de NMS estan embebidos en `model.xml`. El NMS no forma parte del grafo del modelo, por lo que la aplicacion debe ejecutarlo con IoU 0.5. El tamano del repositorio es de aproximadamente 0.1 GB.

## Arquitectura y entrenamiento

YOLOX-L es un detector de objetos de una sola etapa (one-stage) de la familia YOLOX. La model card no detalla la arquitectura interna mas alla de indicar que parte de pesos YOLOX-L preentrenados en COCO procedentes de OpenMMLab MMDetection, ajustados con Intel Geti 3.3.1 (aplicacion de Windows) y convertidos posteriormente a OpenVINO IR. El grafo exportado incluye el preprocesado y las etiquetas, pero excluye el NMS.

El entrenamiento se realizo sobre un conjunto de 205 imagenes de entrenamiento, 27 de validacion y 22 de test, con entrada de 640x640, batch size 4, un maximo de 100 epocas con parada temprana en la epoca 71 (mejor epoca 41) y paciencia de 30. La tasa de aprendizaje fue 0.001 con reduccion por factor 0.1 al estancarse (paciencia 4) y weight decay 0.0001. Las aumentaciones aplicadas fueron mosaic, mixup, transformacion afin aleatoria, volteo horizontal y variacion de color. El entrenamiento se ejecuto en una GPU integrada Intel (XPU) en unos 38 minutos. No se documenta uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes aereas de lineas de transmision electrica de 500 kV.
- Clasificacion de tres clases de defecto en aisladores de disco de porcelana: `broken` (0), `dirty-flashed` (1) y `missing-disc` (2).
- Inferencia en formato OpenVINO IR con pesos FP16, orientada a CPU y GPU integrada Intel.
- Preprocesado y etiquetas embebidos en `model.xml`, lo que simplifica la integracion en pipelines de OpenVINO.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de procesamiento de audio o video; es exclusivamente un modelo de vision por imagen.
- El NMS debe implementarse en la aplicacion (IoU 0.5), ya que no esta incluido en el grafo.

## Casos de uso

- Inspeccion aerea asistida de lineas de alta tension: el modelo procesa fotografias capturadas por dron o helicoptero y marca posibles aisladores danados, sucios o con discos ausentes para que un inspector humano revise solo las regiones candidatas, reduciendo el volumen de imagenes a examinar manualmente.
- Triaje previo en campanas de mantenimiento: con umbral de confianza 0.45, se pueden priorizar las torres con mayor numero de detecciones para programar visitas tecnicas, aunque las detecciones requieren siempre validacion humana.
- Prueba de concepto para equipos que evaluan Intel Geti: el modelo sirve como referencia reproducible de un flujo completo (preentrenamiento COCO, ajuste con Geti, exportacion a OpenVINO) aplicado a un caso industrial concreto.
- Inferencia en el borde con hardware Intel: al estar en OpenVINO IR FP16, puede ejecutarse en equipos con CPU o GPU integrada Intel sin GPU dedicada, por ejemplo en estaciones de campo o portatiles de inspeccion.
- Base para reentrenamiento con datos propios: los pesos y la configuracion documentada (aumentaciones, hiperparametros, umbral) permiten reutilizar el pipeline con imagenes de otras regiones, tensiones o tipos de aislador.
- Generacion de datos etiquetados asistida: las detecciones con confianza alta pueden servir como preetiquetado preliminar para construir un conjunto mayor, siempre con revision humana posterior.
- Integracion en pipelines de analisis de imagenes con OpenVINO: el formato y el preprocesado embebido facilitan su inclusion en aplicaciones C++ o Python que ya usan el runtime de OpenVINO junto con un paso de NMS externo.

## Benchmarks y rendimiento

| Metrica | Valor (test) | Notas |
|---|---|---|
| mAP@0.5 | 68 % | Reportado por Geti sobre 22 imagenes de test |
| mAP@0.5:0.95 | 24 % | Reportado por Geti sobre 22 imagenes de test |
| Umbral de confianza sugerido | 0.45 | A este umbral se pierden mas de la mitad de las marcas `dirty-flashed` del test |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las cifras anteriores provienen de la model card y deben interpretarse con cautela por el tamano reducido del conjunto de test.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa unos 0.1 GB y los pesos estan en FP16, por lo que la huella en memoria es pequena para un detector YOLOX-L.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una GPU integrada Intel (XPU), y el formato OpenVINO IR esta orientado a CPU y GPU integrada Intel.
- Compatibilidad con GPU de consumo: no se documenta; al ser OpenVINO IR, el despliegue natural es en hardware Intel, no en GPU NVIDIA.
- Opciones de despliegue: runtime de OpenVINO (Python o C++), dado que la libreria declarada es `openvino`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles; la model card solo indica unos 38 minutos de entrenamiento en GPU integrada Intel, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `johyeongseob/apm-power-transmission-inspection` | YOLOX-L, OpenVINO IR FP16 | 640x640 | mAP@0.5 68 %, mAP@0.5:0.95 24 % (test de 22 imagenes) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| YOLOX-L preentrenado en COCO (OpenMMLab) | YOLOX-L, deteccion generica | no disponible en esta ficha | No comparable directamente (clases COCO, no defectos de aislador) | Apache-2.0 | Repositorio MMDetection |
| YOLOv8 / YOLO11 de Ultralytics | Detectores one-stage | 640x640 tipico | No disponible en la informacion proporcionada | AGPL-3.0 o licencia comercial | Ultralytics |
| RT-DETR | Detector transformer | 640x640 tipico | No disponible en la informacion proporcionada | Apache-2.0 (segun version) | Repositorios oficiales |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- La model card indica explicitamente "demonstration only": no esta validado para decisiones operativas, de ingenieria o de seguridad, y las predicciones requieren revision humana cualificada.
- El conjunto de test tiene solo 22 imagenes, por lo que las metricas (68 % mAP@0.5 y 24 % mAP@0.5:0.95) tienen alta incertidumbre.
- En el umbral sugerido de 0.45 se pierden mas de la mitad de las marcas `dirty-flashed` del conjunto de test, lo que limita su uso para esa clase concreta.
- Todas las imagenes son fotografias aereas de lineas de 500 kV de una unica region (Sindh, Pakistan); no hay evidencia de generalizacion a otras regiones, tensiones, condiciones de iluminacion o tipos de aislador.
- El NMS no esta incluido en el grafo: si la aplicacion no lo implementa correctamente (IoU 0.5), las salidas seran incorrectas.
- No se documentan sesgos especificos ni riesgos de alucinacion en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribucion a YOLOX (Megvii), a OpenMMLab MMDetection y al conjunto de datos (Shafi Jiskani, Mendeley Data, CC BY 4.0, doi:10.17632/5pwrd7gmw2.1), cuyo autor no respalda este modelo.
- El conjunto de datos no se distribuye en el repositorio.
- El repositorio no tiene descargas ni likes, por lo que no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johyeongseob/apm-power-transmission-inspection
- YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
- OpenMMLab MMDetection: https://github.com/open-mmlab/mmdetection
- Intel Geti: https://github.com/open-edge-platform/geti
- Conjunto de datos (Mendeley Data, doi:10.17632/5pwrd7gmw2.1): https://doi.org/10.17632/5pwrd7gmw2.1
- Licencia CC BY 4.0 del conjunto de datos: https://creativecommons.org/licenses/by/4.0/
