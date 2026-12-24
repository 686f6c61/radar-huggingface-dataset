# MBARI-org/i2MAP-rfdetrl-slice

## Resumen
i2MAP-rfdetrl-slice es un detector de objetos basado en RF-DETR Large, entrenado por el Monterey Bay Aquarium Research Institute (MBARI) sobre imagenes del programa i2MAP (transectos de AUV en aguas profundas). Resuelve la deteccion generica de objetos biologicos y no biologicos en imagenes subacuaticas de profundidad media, pensado como primera etapa de un pipeline de dos fases (detect -> classify).

El modelo se distribuye en formato ONNX y en checkpoints PyTorch, con una unica clase ("object") y un diseno orientado a inferencia por teselas (slicing) mediante SAHI, adecuado para imagenes de gran resolucion capturadas por vehiculos autonomos en movimiento. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0.

Su relevancia radica en que aplica un detector transformer moderno (RF-DETR) a un dominio especifico con datos privados de 73 inmersiones entre 2016 y 2023 a 100-1000 m de profundidad en la bahia de Monterey, California.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Large (detector transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | ONNX (formato exportado); pesos PyTorch (checkpoint) |
| Idiomas soportados | en (etiqueta de la model card); el modelo es de vision, no linguistico |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (rfdetrl-20161128.onnx), PyTorch (.pth), hparams.yaml, training_config.json |

## Arquitectura y entrenamiento
El modelo parte de Roboflow/rf-detr-large, un detector de objetos basado en transformer (RF-DETR) en su variante Large. Se entreno durante 30 epocas sobre imagenes del programa i2MAP con una unica clase de salida ("object"). El conjunto de entrenamiento incluia 37.262 cajas en 21.594 imagenes positivas y 5.398 imagenes negativas, procedentes de 73 inmersiones i2MAP entre 2016 y 2023, en un rango de profundidad de 100 a 1000 metros en la bahia de Monterey.

El entrenamiento se realizo con dos checkpoints publicados (checkpoint_best_ema.pth y checkpoint_best_total.pth) y una exportacion ONNX (rfdetrl-20161128.onnx). La model card no detalla la composicion exacta del dataset, la funcion de perdida ni si se aplicaron tecnicas de aumento o regularizacion especificas. Los datos de entrenamiento no se publican porque incluyen informacion no publica.

## Capacidades
- Deteccion generica de objetos subacuaticos (clase unica "object") en imagenes de profundidad media.
- Disenado para inferencia por teselas (slicing) con SAHI, util para imagenes de alta resolucion de AUV en movimiento.
- Adecuado como primera etapa de un pipeline de dos fases (detect -> classify).
- Exportacion ONNX para despliegue en entornos con runtime ONNX.
- Entrenado y validado en un dominio especifico (aguas profundas, 100-1000 m, bahia de Monterey).
- Soporte de tool calling: no aplica (modelo de vision).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica; el modelo procesa imagenes.

## Casos de uso
- Monitoreo de transectos con AUV: usar el modelo con SAHI sobre imagenes de gran resolucion para localizar objetos de interes en cada tesela y generar cajas delimitadoras que alimenten una etapa de clasificacion posterior.
- Pipeline de dos etapas (detect -> classify): el detector actua como filtro inicial para reducir el numero de recortes que se envian a un clasificador especifico de especies, disminuyendo el coste computacional.
- Analisis retrospectivo de inmersiones i2MAP (2016-2023): procesar imagenes historicas para cuantificar detecciones y comparar entre campanas.
- Investigacion bentonica en profundidad media: cuantificar presencia de objetos en rangos de 100-1000 m en la bahia de Monterey y zonas con condiciones similares.
- Procesamiento en tiempo casi real a bordo de AUV: la exportacion ONNX y el diseno por teselas permiten integrar el modelo en pipelines de inferencia ligeros, aunque la latencia depende del hardware.
- Anotacion asistida: generar pre-detecciones para revisores humanos en flujos de etiquetado de imagenes subacuaticas.
- Validacion de calidad de datos: las imagenes negativas del entrenamiento permiten usarlo como filtro para descartar fotogramas sin objetos de interes.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| val/F1 | 0.7609 |
| val/ema_mAP_50 | 0.8145 |
| val/ema_mAP_50_95 | 0.5049 |
| val/ema_mAP_75 | 0.5569 |
| val/mAP_50 | 0.8145 |
| val/mAP_50_95 | 0.5049 |
| val/mAP_75 | 0.5569 |
| val/precision | 0.7841 |
| val/recall | 0.7649 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; depende del tamano del modelo base RF-DETR Large y de la resolucion de tesela (704x704 en el ejemplo de uso).
- GPU recomendadas: no especificadas; el ejemplo de SAHI admite device="cuda:0" o "cpu".
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el modelo base RF-DETR Large sugiere que puede ejecutarse en GPUs de gama media-alta, pero no hay datos oficiales.
- Opciones de despliegue: SAHI con backend roboflow/RF-DETR Large (PyTorch) y runtime ONNX para el fichero .onnx.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base es Roboflow/rf-detr-large, pero no se dispone de metricas comparativas en este repositorio.

## Limitaciones y advertencias
- Clase unica ("object"): el modelo no distingue categorias taxonomicas ni tipos de objeto; requiere una segunda etapa de clasificacion para ese fin.
- Dominio muy especifico: entrenado con imagenes i2MAP de la bahia de Monterey (100-1000 m); el rendimiento fuera de ese dominio o rango de profundidad no esta garantizado.
- La model card no reporta sesgos; al tratarse de datos de un unico programa y region, existe riesgo de sesgo geografico y de condiciones de iluminacion/turbidez.
- Riesgo de alucinacion en deteccion: falsos positivos en imagenes con ruido, particulas en suspension o artefactos de iluminacion; se recomienda ajustar el umbral de confianza (0,3 en el ejemplo) y validar con datos propios.
- Datos de entrenamiento no publicos: no es posible reproducir el entrenamiento ni auditar la composicion del dataset.
- Licencia Apache 2.0: permite uso comercial, pero se solicita citar el modelo y el DOI.
- No hay informacion sobre latencia, throughput ni requisitos minimos de VRAM; hay que medirlos en el entorno de despliegue.
- El ejemplo de uso emplea teselas de 704x704 con 20 % de solapamiento; otros tamanos pueden degradar el rendimiento.

## Enlaces
- Hugging Face: https://huggingface.co/MBARI-org/i2MAP-rfdetrl-slice
- DOI: https://doi.org/10.57967/hf/12651
- Programa i2MAP (MBARI): https://www.mbari.org/technology/i2map/
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
