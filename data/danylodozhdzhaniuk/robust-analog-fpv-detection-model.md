# DanyloDozhdzhaniuk/robust-analog-fpv-detection-model

## Resumen

El modelo robust-analog-fpv-detection-model es un detector de objetos basado en YOLO26m, desarrollado por DanyloDozhdzhaniuk, especializado en la detección de personas y coches en grabaciones de vídeo analógico FPV (first-person view) de drones, tipicamente capturadas mediante receptores DVR. El problema que aborda es la degradacion severa de la imagen en este tipo de senal: ruido analogico, sangrado de color, artefactos de entrelazado y errores de sincronizacion, que hacen fracasar a los detectores genericos entrenados con imagenes limpias.

La propuesta del autor consiste en un fine-tuning de YOLO26m reducido a dos clases (person y car) sobre un dataset sinteticamente degradado, generado aplicando filtros de distorsion personalizados en tres niveles de severidad sobre teselas de 640x640 extraidas de metraje FPV de alta calidad. El resultado es un modelo que mantiene las etiquetas del detector original pero gana robustez frente a las condiciones reales de emision analogica.

Es relevante porque demuestra una mejora sustancial frente al modelo base en el mismo dominio: el mAP50 pasa de 0,45 a 0,81 y el recall de 0,40 a 0,77 sobre un conjunto de evaluacion de 440 imagenes degradadas. El modelo se distribuye con licencia AGPL-3.0 heredada de Ultralytics y requiere la libreria ultralytics 8.4.67 para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (Ultralytics), detector de objetos de una etapa, fine-tuned |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 640x640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, compatible con Ultralytics) |

## Arquitectura y entrenamiento

El modelo parte de YOLO26m, un detector de objetos de la familia YOLO de Ultralytics. El autor creo una variante del modelo con solo dos clases (person y car) para conservar el conocimiento preentrenado sobre esas categorias, y posteriormente la reentreno sobre un dataset propio. La entrada es de 640x640 pixeles y el entrenamiento se realizo con imagen 640, 150 epocas maximas, paciencia de 50, batch de 4, learning rate inicial de 0.01 con factor final de 0.01, cierre de mosaic a las 15 epocas y AMP activado.

El dataset se construyo extrayendo fotogramas a intervalos fijos de metraje FPV diverso y dividiendolos en teselas solapadas de 640x640. Las etiquetas se generaron ejecutando inferencias de YOLO26m sobre las teselas limpias y guardando los resultados en ficheros .txt. A continuacion se aplicaron filtros de distorsion personalizados en cuatro niveles: clean (sin filtros), tier1 (reduccion ligera de calidad y sangrado de color ligero), tier2 (reduccion media, sangrado medio y artefactos de entrelazado) y tier3 (reduccion severa, sangrado severo, estatica analogica y error de sincronizacion). El conjunto de entrenamiento contiene 3080 imagenes y el de validacion 880.

## Capacidades

- Deteccion de personas y coches en imagenes y video, con pipeline de object-detection de Ultralytics.
- Robustez frente a degradaciones tipicas de video analogico FPV: perdida de calidad, sangrado de color, entrelazado, estatica y errores de sincronizacion.
- Inferencia sobre imagenes individuales o fuentes de video mediante `model.predict(source=...)`.
- Umbral de confianza recomendado de 0,35, punto en el que el autor situa el pico de F1.
- Entrenado especificamente para teselas de 640x640, lo que encaja con flujos de procesamiento por mosaico de fotogramas de alta resolucion.
- No soporta tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision por computador.

## Casos de uso

- Analisis forense de grabaciones DVR de drones FPV: el modelo permite localizar personas y vehiculos en metraje degradado que un detector generico descartaria, gracias a su entrenamiento con distorsiones analogicas realistas.
- Busqueda y rescate con drones analogicos: en escenarios donde la telemetria de video llega con ruido e interferencias, el detector mantiene un recall alto (0,77) para localizar personas en el terreno.
- Monitorizacion de trafico o presencia de vehiculos en zonas sin infraestructura digital: util para procesar grabaciones de vigilancia aerea con enlaces de video de baja calidad.
- Post-procesado de vuelos FPV deportivos o de competicion: deteccion automatica de pilotos y vehiculos en tomas analogicas para analitica o generacion de clips.
- Automatizacion de anotacion de datasets FPV: el modelo puede preetiquetar fotogramas degradados y reducir el esfuerzo manual en la construccion de nuevos conjuntos de datos.
- Sistemas embebidos de vision en el borde: al ser un YOLO26m de dos clases, es ligero y desplegable en hardware modesto para procesar video en tiempo casi real.
- Investigacion en robustez de detectores: sirve como referencia para estudiar el impacto de filtros de degradacion sintetica en el rendimiento de modelos de deteccion.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el modelo fine-tuned con el YOLO26m original restringido a las clases person y car, evaluados ambos sobre 440 imagenes generadas con el mismo esquema de niveles de distorsion.

| Metrica | Modelo fine-tuned | YOLO26m stock (person/car) |
|---|---|---|
| mAP50 | 0,81 | 0,45 |
| mAP50-95 | 0,66 | 0,35 |
| Precision | 0,83 | 0,67 |
| Recall | 0,77 | 0,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un YOLO26m de dos clases, la huella es moderada y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, es razonable esperar buen rendimiento en RTX 3060/4060 o superiores, aunque el autor no lo especifica.
- Cabe en GPU de consumo: si, por la naturaleza del modelo (YOLO26m), aunque no se aportan cifras concretas.
- Opciones de despliegue: Ultralytics (libreria Python `ultralytics==8.4.67`) con `hf_hub_download` para obtener `best.pt`. Otras opciones como TensorRT, ONNX o vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP50 (dominio FPV degradado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robust-analog-fpv-detection-model | no disponible (YOLO26m) | 640x640 px | 0,81 | AGPL-3.0 | Hugging Face |
| YOLO26m stock (person/car) | no disponible | 640x640 px | 0,45 | AGPL-3.0 | Ultralytics |
| Otros detectores genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el autor es frente al YOLO26m original, sobre el que se observa una mejora de +0,36 en mAP50 y +0,37 en recall en el conjunto de evaluacion degradado.

## Limitaciones y advertencias

- El modelo solo detecta dos clases (person y car); no cubre otras categorias de objetos.
- Esta especializado en el dominio de video analogico FPV; su comportamiento en imagenes limpias o de otros dominios no se documenta y podria no ser optimo.
- El conjunto de evaluacion (440 imagenes) y el de entrenamiento (3080 imagenes) son relativamente pequenos, lo que limita la generalizacion a otras camaras, regiones o condiciones de iluminacion.
- Las etiquetas de entrenamiento se generaron con inferencias del propio YOLO26m, por lo que el modelo hereda los errores y sesgos de anotacion del detector base.
- Riesgo de falsos positivos en escenas con ruido analogico severo (tier3) no cuantificado de forma independiente por nivel.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la licencia, incluida la publicacion del codigo fuente de las obras derivadas que se distribuyan.
- No se proporcionan datos de latencia, throughput ni requisitos de VRAM, lo que dificulta planificar despliegues en produccion.
- El modelo se actualizo por ultima vez el 30 de noviembre de 2026 y cuenta con un unico like y 406 descargas, lo que indica una validacion comunitaria todavia limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanyloDozhdzhaniuk/robust-analog-fpv-detection-model
- Repositorio GitHub con pipeline y codigo fuente: https://github.com/DanyloDozhdzhaniuk/robust-analog-fpv-detection-model
- Libreria Ultralytics (requerida, version 8.4.67): https://github.com/ultralytics/ultralytics
