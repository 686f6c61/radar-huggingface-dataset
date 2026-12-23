# berkimren/sugarcane-bud-node-internode-yolo26s-640-v1

## Resumen

`berkimren/sugarcane-bud-node-internode-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado especificamente para la deteccion de tres clases morfologicas de cana de azucar: yemas axilares (EYE_BUD), nudos (NODE) y entrenudos (INTERNODE). Lo desarrolla el usuario berkimren y se distribuye a traves de Hugging Face con la libreria `ultralytics` y el pipeline `object-detection`.

El modelo parte de pesos preentrenados en COCO y se ajusta fino a 640 px durante hasta 100 epocas sobre un unico conjunto de datos de 1.502 imagenes y 7.534 cajas anotadas del cultivar COJN9509. Resuelve un problema concreto de agricultura de precision: la segmentacion automatizada de esquejes de cana para siembra mecanizada o control de calidad en viveros, donde la identificacion fiable de la yema y de los nudos determina la viabilidad del material vegetal.

Es relevante porque demuestra que un backbone YOLO de talla "small" (YOLO26S) con resolucion 640 px alcanza metricas muy altas en un dominio agricola estrecho (mAP@50 de 0,969 y mAP@50-95 de 0,757), lo que lo hace desplegable en hardware modesto, como GPUs de consumo o incluso CPU, para inspeccion en campo o en linea de procesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `best.pt`; Ultralytics soporta exportacion a ONNX, TensorRT, OpenVINO, TFLite y CoreML, aunque no se documenta en la ficha) |
| Idiomas soportados | no aplica (modelo de vision; la ficha indica "no disponibles") |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO26 en su variante "S" (small). Se inicializa desde pesos preentrenados en COCO y se ajusta fino a una resolucion de entrada de 640x640 durante un maximo de 100 epocas en una sola GPU. La arquitectura concreta de YOLO26 (bloques, cabezas, mecanismos de asignacion) no se detalla en la model card, pero corresponde al diseno estandar de Ultralytics para deteccion en tiempo real.

El conjunto de entrenamiento es `berkimren/sugarcane-bud-node-internode-yolo` (CC BY 4.0, DOI 10.5281/zenodo.22931965), con 1.502 imagenes y 7.534 cajas: 1.771 de EYE_BUD, 3.337 de INTERNODE y 2.426 de NODE. Las imagenes fueron redimensionadas a 640x640 con relleno negro por la fuente. Se mantiene la particion congelada del origen (1.053 de entrenamiento / 224 de validacion / 225 de test). El conjunto de test externo del cultivar Co86032 no se incluye. El entrenamiento se realizo en la plataforma EVREN. No se documenta el uso de tecnicas como RLHF, DPO o aumentacion de datos especifica.

## Capacidades

- Deteccion de objetos en imagenes de cana de azucar en tres clases: EYE_BUD (yema axilar), NODE (nudo) e INTERNODE (entrenudo).
- Localizacion con cajas delimitadoras y puntuacion de confianza por instancia.
- Inferencia en tiempo real a 640 px, adecuada para pipelines de vision industrial o agricola.
- Exportacion a formatos de despliegue soportados por Ultralytics (ONNX, TensorRT, OpenVINO, TFLite, CoreML), aunque no se documenta explicitamente en la ficha.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo "thinking" ni de procesamiento de audio o video nativo (el video se procesa fotograma a fotograma a traves de la API de Ultralytics).

## Casos de uso

- **Control de calidad en viveros de cana**: el modelo detecta y localiza yemas, nudos y entrenudos en imagenes de esquejes, permitiendo descartar automaticamente material sin yema viable o con nudos danados antes de la siembra. Su mAP@50 de 96,9% en las tres clases lo hace adecuado para inspeccion visual automatizada.
- **Siembra mecanizada de precision**: integrado en la vision de una plantadora, el detector identifica la orientacion y posicion de la yema para que el mecanismo de corte y colocacion actue con precision, reduciendo el consumo de material vegetal.
- **Segmentacion de esquejes para multiplicacion**: en laboratorios de propagacion, el modelo permite contar y clasificar nudos y yemas por esqueje, generando inventarios automaticos a partir de fotografias de bandeja.
- **Monitorizacion de cultivos con dron o camara fija**: al ser un YOLO "small" a 640 px, puede desplegarse en dispositivos de borde (Jetson, Raspberry Pi con acelerador) para inspeccion en campo de plantaciones, detectando la estructura nodal de las plantas.
- **Trazabilidad y fenotipado**: extraccion de caracteristicas morfologicas (densidad de nudos, distancia entre entrenudos) a partir de las detecciones, util para estudios agronomicos y seleccion de cultivares.
- **Automatizacion de lineas de procesado**: en plantas de troceado de cana, el detector puede alimentar un sistema de clasificacion que separe esquejes validos de descartes en funcion de la presencia de yema visible.
- **Anotacion asistida**: uso del modelo como preanotador para acelerar el etiquetado de nuevos conjuntos de imagenes de cana con la API de Ultralytics, reduciendo el coste de generar datasets adicionales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el conjunto de validacion del dataset `berkimren/sugarcane-bud-node-internode-yolo`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,96928 (96,9%) |
| box mAP@50-95 | 0,75747 (75,7%) |
| Precision | 94,3% |
| Recall | 98,3% |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| INTERNODE | 98,0% | 97,2% | 98,5% |
| NODE | 97,4% | 95,7% | 98,3% |
| EYE_BUD | 95,0% | 93,2% | 94,3% |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la ficha. Por el tamano de la variante YOLO26S a 640 px, es esperable un consumo en el rango de 1-2 GB en FP16 y por debajo de 1 GB en cuantizacion INT8, pero el autor no publica cifras.
- **GPU recomendadas**: no disponibles en la ficha. El entrenamiento se realizo en una sola GPU en la plataforma EVREN, sin especificar el modelo.
- **Compatibilidad con GPU de consumo**: por la talla "S" del backbone y la resolucion 640, es razonable esperar que quepa en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, aunque no se documenta.
- **Opciones de despliegue**: la API de Ultralytics (`YOLO(...).predict(...)`) es la via documentada. Al ser un modelo Ultralytics, es exportable a ONNX, TensorRT, OpenVINO, TFLite y CoreML, pero el autor no incluye instrucciones ni artefactos exportados.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia cualitativa, el modelo es comparable a otros detectores YOLO de una etapa ajustados a dominios agricolas concretos (por ejemplo, variantes YOLOv8s o YOLO11s entrenadas sobre datasets de cultivos), pero no se dispone de datos de rendimiento de esos modelos en el mismo conjunto para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sugarcane-bud-node-internode-yolo26s-640-v1 | no disponible | no aplica | mAP@50 0,969 / mAP@50-95 0,757 | AGPL-3.0 | Hugging Face |
| Alternativas YOLO agricolas | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- **Licencia AGPL-3.0 en los pesos**: el uso comercial requiere una licencia Enterprise de Ultralytics. Esto es un caveat critico para cualquier despliegue en produccion.
- **Dominio muy estrecho**: el modelo solo detecta tres clases morfologicas de cana del cultivar COJN9509. No se ha validado en el cultivar Co86032 (el conjunto de test externo no se incluye) ni en otras especies o condiciones de iluminacion.
- **Riesgo de alucinacion**: como todo detector, puede producir falsos positivos en imagenes con texturas vegetales similares o en condiciones de baja calidad; no se han publicado curvas de error ni analisis de falsos positivos.
- **Dependencia de la resolucion y del preprocesado**: las imagenes de entrenamiento se redimensionaron a 640x640 con relleno negro; imagenes con relaciones de aspecto muy distintas o resoluciones superiores pueden degradar el rendimiento si no se replica el preprocesado.
- **Sesgos conocidos**: no disponibles. El dataset procede de un unico cultivar y una unica fuente, por lo que el modelo puede estar sesgado hacia esa variedad y condiciones de captura.
- **Metricas no verificadas**: los resultados de la model card estan marcados como `verified: false`; no han sido auditados de forma independiente.
- **Sin informacion de cuantizacion ni latencia**: no se documentan requisitos de hardware, lo que dificulta planificar despliegues en produccion sin pruebas propias.
- **Formato de pesos unico**: solo se distribuye `best.pt`; no hay artefactos exportados a otros formatos listos para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sugarcane-bud-node-internode-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/sugarcane-bud-node-internode-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.22931965
- Pagina del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/seker-kamisi-gozu-bogum-ve-bogum-arasi-tespit-yolo26s
- Repositorio Ultralytics (libreria utilizada): https://github.com/ultralytics/ultralytics
