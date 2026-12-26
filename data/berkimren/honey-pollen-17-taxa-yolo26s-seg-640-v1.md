# berkimren/honey-pollen-17-taxa-yolo26s-seg-640-v1

## Resumen

El modelo honey-pollen-17-taxa-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario de Hugging Face berkimren. Su proposito es detectar y segmentar granos de polen procedentes de muestras de miel, distinguiendo entre 17 taxones de plantas meliferas de Grecia. Resuelve un problema de analisis palinologico automatizado: identificar el origen botanico de una miel a partir de imagenes de microscopio.

El modelo se entrenó como baseline desde pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas en una unica GPU. El conjunto de datos asociado contiene 1.488 imagenes de microscopio con 2.218 poligonos anotados, divididas en 1.403 imagenes de entrenamiento y 85 de validacion. Su relevancia actual reside en que ejemplifica el uso de detectores de instancias de ultima generacion (familia YOLO26) aplicados a un dominio cientifico muy especifico, con licencia AGPL-3.0 y requisitos de computo modestos.

El rendimiento declarado por el autor es modesto pero util como punto de partida: mAP@50 de caja del 53,1 % y mAP@50-95 del 45,3 %, con una precision del 65,3 % y un recall del 52,7 %. El modelo es ligero, se distribuye en un repositorio de 0,0 GB y puede ejecutarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, archivo best.pt) |

## Arquitectura y entrenamiento

Se trata de un modelo de segmentacion de instancias de la familia Ultralytics YOLO, en su variante YOLO26S-SEG, entrenado a partir de pesos preentrenados en COCO. La tarea es de segmentacion de instancias poligonales: para cada grano de polen el modelo predice una caja delimitadora y una mascara. La resolucion de entrenamiento es de 640 px y el entrenamiento se prolongo hasta 100 epocas en una sola GPU, segun indica el propio autor en la model card.

Los datos de entrenamiento proceden del conjunto berkimren/honey-pollen-17-taxa-yoloseg (CC BY 4.0), cuya fuente original es el dataset de la Aristotle University of Thessaloniki (DOI 10.5281/zenodo.10017809). El conjunto contiene 1.488 imagenes de microscopio con 2.218 poligonos y 17 taxones; el autor completa los nombres abreviados de las clases a partir de los nombres de carpeta del origen y elimina una imagen duplicada. Se mantiene la particion original de 1.403 imagenes de entrenamiento y 85 de validacion. El autor advierte que en algunas imagenes existen granos de otros taxones y granos cortados o desenfocados sin etiquetar, lo que introduce ruido en las anotaciones. El entrenamiento se llevo a cabo en la plataforma EVREN. No se indica el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no resultan aplicables a este tipo de modelo.

## Capacidades

- Deteccion y segmentacion de instancias de granos de polen en imagenes de microscopio.
- Clasificacion en 17 taxones botanicos: Carduus, Gossypium, Helianthus annuus, Myrtus communis, Robinia pseudoacacia, Polygonum aviculare, Eucalyptus, Citrus, Paliurus spina-christi, Erica manipuliflora, Brassicaceae, Cercis siliquastrum, Lavandula angustifolia, Olea europaea, Thymus, Castanea sativa y Cistus creticus.
- Prediccion simultanea de cajas delimitadoras y mascaras de instancia.
- Inferencia sobre imagenes de resolucion 640 px.
- Integracion con la libreria Ultralytics para carga desde Hugging Face Hub y prediccion con una API de alto nivel (`YOLO` y `model.predict`).
- No dispone de soporte de tool calling, function calling, agentes, multilenguaje, modo thinking, vision generativa ni audio. Es un modelo puramente discriminativo de vision por computador.

## Casos de uso

- Control de calidad en produccion de miel: el modelo permite segmentar y contar granos de polen por taxon en imagenes de microscopio para verificar el origen botanico declarado en el etiquetado de la miel.
- Analisis palinologico automatizado en laboratorios apicolas: reduce la carga de trabajo de identificacion manual de granos en muestras de 1.488 imagenes y 17 taxones tipicos de la flora melifera griega.
- Clasificacion del origen florístico de miel monofloral: la segmentacion por instancias permite estimar proporciones de taxa (por ejemplo, Helianthus annuus o Myrtus communis, con AP@50 superior al 97 %) para certificar mieles monoflorales.
- Investigacion en ecologia de polinizadores: los cientificos pueden extraer estadisticas por taxon y por imagen a partir de las mascaras predichas, sirviendo como pre-etiquetado semi-automatico en nuevos estudios.
- Deteccion de adulteracion o fraude alimentario: la identificacion de taxones no esperados en una muestra (por ejemplo, Olea europaea o Eucalyptus) ayuda a detectar mezclas o etiquetados incorrectos.
- Monitorizacion de flora melifera regional: el modelo puede procesar lotes de imagenes para caracterizar la composicion de la flora local y comparar muestras entre cosechas o regiones.
- Pipeline de anotacion asistida: gracias a su coste computacional bajo, puede actuar como generador de mascaras iniciales que un experto revise, acelerando la creacion de nuevos conjuntos anotados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card y en el model-index (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 53,1 % | 53,1 % |
| mAP@50-95 | 45,3 % | 44,5 % |
| Precision | 65,3 % | 65,3 % |
| Recall | 52,7 % | 52,7 % |

Desglose por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Carduus | 99,5 % | 80,9 % | 100,0 % |
| Gossypium | 99,5 % | 68,1 % | 100,0 % |
| Helianthus annuus | 99,5 % | 87,7 % | 100,0 % |
| Myrtus communis | 97,8 % | 92,5 % | 85,7 % |
| Robinia pseudoacacia | 90,6 % | 41,9 % | 100,0 % |
| Polygonum aviculare | 71,3 % | 100,0 % | 63,4 % |
| Eucalyptus | 71,2 % | 42,5 % | 83,3 % |
| Citrus | 49,5 % | 35,7 % | 71,4 % |
| Paliurus spina-christi | 45,8 % | 47,9 % | 61,7 % |
| Erica manipuliflora | 42,2 % | 100,0 % | 0,0 % |
| Brassicaceae | 40,0 % | 54,4 % | 44,4 % |
| Cercis siliquastrum | 34,6 % | 26,1 % | 50,0 % |
| Lavandula angustifolia | 27,4 % | 32,6 % | 33,3 % |
| Olea europaea | 16,5 % | 0,0 % | 0,0 % |
| Thymus | 16,1 % | 100,0 % | 0,0 % |
| Castanea sativa | 0,0 % | 100,0 % | 0,0 % |
| Cistus creticus | 0,0 % | 100,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante YOLO26S-SEG de tamano pequeno, la inferencia a 640 px suele requerir del orden de 1 a 2 GB de VRAM, aunque este dato no esta confirmado en la documentacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; apta para NVIDIA A100, H100 o RTX 4090, aunque estas estan sobredimensionadas para un modelo de este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 o incluso GPUs integradas modestas.
- Opciones de despliegue: Ultralytics (carga via `YOLO` y `model.predict`), exportacion a otros formatos compatibles con Ultralytics (ONNX, TensorRT, OpenVINO, CoreML), aunque estos formatos no se verifican en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en una unica GPU durante hasta 100 epocas.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| honey-pollen-17-taxa-yolo26s-seg-640-v1 | Segmentacion de instancias | no disponible | Resolucion 640 px | mAP@50 caja 53,1 %, mAP@50-95 45,3 % | AGPL-3.0 | Hugging Face |
| YOLO26S-SEG (COCO preentrenado) | Segmentacion de instancias general | no disponible | Resolucion 640 px | no disponible en la informacion | AGPL-3.0 | Ultralytics |
| SAM (Segment Anything Model) | Segmentacion general promptable | no disponible | no disponible | no disponible | Apache 2.0 / permisiva (segun variante) | Disponible publicamente |
| Mask R-CNN | Segmentacion de instancias | no disponible | no disponible | no disponible | MIT / permisiva | Disponible publicamente |

El modelo es un ajuste fino de dominio especifico; su comparacion directa con detectores genericos no es inmediata, ya que la mayoria no cubre el dominio de polen. No hay en la informacion proporcionada modelos comparables entrenados en el mismo dataset ni con los mismos taxones.

## Limitaciones y advertencias

- Rendimiento bajo en varios taxones: Castanea sativa, Cistus creticus y Erica manipuliflora presentan AP@50 nula o muy baja; Olea europaea y Thymus tambien tienen rendimiento pobre. No es fiable para la deteccion de estos taxones sin revisión humana.
- Ruido en las anotaciones: en algunas imagenes el conjunto de datos cuenta con granos de otros taxones y granos cortados o desenfocados no etiquetados, lo que puede afectar a la calidad de las predicciones.
- Sesgo geografico y botanico: el dataset proviene de Grecia y de flora melifera local; los taxones fuera de los 17 no se reconocen.
- Riesgo de alucinacion: aunque en un modelo de segmentacion el concepto clasico de alucinacion no aplica igual que en modelos generativos, existe el riesgo de falsos positivos y de predicciones de cajas o mascaras sobre granos mal enfocados o con otra taxonomia.
- Restriccion de licencia para uso comercial: los pesos se distribuyen bajo AGPL-3.0, por lo que cualquier uso comercial requiere licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen atribucion a la Aristotle University of Thessaloniki (Tananaki, C., Kanelis, D., Liolios, V., & Grammalidis, N., 2023).
- Sin capacidades linguisticas ni multimodales: es un modelo puramente de vision, no puede generar texto, razonar ni usar herramientas.
- Comportamiento en resoluciones distintas de 640 px no documentado; puede degradarse el rendimiento si se cambia la resolucion de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/honey-pollen-17-taxa-yolo26s-seg-640-v1
- Dataset asociado: https://huggingface.co/datasets/berkimren/honey-pollen-17-taxa-yoloseg
- DOI del dataset original: https://doi.org/10.5281/zenodo.10017809
- Entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/balda-polen-tanesi-bolutleme-17-aricilik-bitk-yolo26s-seg
