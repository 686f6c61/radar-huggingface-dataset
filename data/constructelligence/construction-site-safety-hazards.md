# constructelligence/construction-site-safety-hazards

## Resumen

`construction-site-safety-hazards` es un detector de objetos basado en YOLOv8s de Ultralytics, afinado desde pesos COCO por constructelligence, orientado a seguridad laboral en obras de construccion. En una sola pasada identifica trabajadores, equipos de proteccion individual (cascos, chalecos de alta visibilidad, guantes, gafas, calzado de seguridad) y maquinaria pesada (excavadoras, cargadoras de ruedas, camiones volquete), y ademas senala casos de ausencia de casco y de chaleco.

El modelo tiene 14 clases, entrada RGB de 640x640 y un peso de aproximadamente 44,8 MB en formato ONNX, lo que permite inferencia completamente en dispositivo, incluido el navegador mediante ONNX Runtime Web. El repositorio ocupa 0,1 GB e incluye pesos en ONNX y PyTorch, un script de prediccion y ficheros de configuracion y metricas.

Es relevante porque cubre una tarea de vision por computador muy demandada en el sector de la construccion con una licencia abierta AGPL-3.0, y porque el autor publica una comparativa propia frente a otros diez detectores de seguridad disponibles en Hugging Face, en la que este modelo ocupa la primera posicion. La version liberada es una variante "lite" de evaluacion; los modelos de produccion de la empresa son una capa separada y mas grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics), afinado desde pesos COCO |
| Parametros totales | No disponible (variante YOLOv8s; el tamano del fichero ONNX es de aproximadamente 44,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 1x3x640x640) |
| Tipos de cuantizacion | No disponible de forma explicita; se distribuye en float32 y ONNX, lo que permite cuantizacion posterior a int8 con herramientas estandar de ONNX Runtime |
| Idiomas soportados | Ingles (etiquetas de clases y documentacion) |
| Licencia | AGPL-3.0 para los pesos; CC BY 4.0 para los datos de entrenamiento |
| Formato de pesos | ONNX (`buildvision-hazards-v0.3.onnx`) y PyTorch (`buildvision-hazards-v0.3.pt`) |

Detalles adicionales de entrada y salida:

| Parametro | Valor |
|---|---|
| Entrada | RGB 1x3x640x640, float32 en rango [0, 1], letterbox con relleno gris (114) |
| Salida | 1x18xanchors: cx, cy, w, h en pixeles de entrada y una puntuacion por clase (aplicar NMS) |
| Clases (14) | person, hardhat, no-hardhat, safety vest, no-safety vest, no-mask, gloves, safety shoes, excavator, wheel loader, dump truck, goggles, no-goggles, no-gloves |
| Version | v0.3 |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es una red de deteccion de un solo paso de la familia YOLOv8, en concreto la variante small (YOLOv8s) de Ultralytics, inicializada desde pesos preentrenados en COCO y afinada para el dominio de seguridad en obra. La salida sigue el formato estandar de YOLOv8: cajas en formato centro-ancho-alto mas puntuaciones por clase, requiriendo NMS posterior. No emplea mecanismos de atencion de contexto largo, decodificacion especulativa ni arquitecturas hibridas; es un detector convolucional puro optimizado para inferencia de baja latencia.

El entrenamiento se realizo sobre datos derivados de dos conjuntos publicos de Roboflow: `roboflow-universe-projects/construction-site-safety` y `roboflow-100/construction-safety-gsnvb`. La evaluacion se hizo sobre 573 imagenes reservadas provenientes de los splits de test de cuatro conjuntos publicos de seguridad en construccion, tras eliminar casi-duplicados de las imagenes de entrenamiento y validacion. La model card no detalla el numero total de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o de balanceo de clases.

La innovacion principal no es arquitectonica sino de producto: el empaquetado en ONNX para ejecucion en navegador y en dispositivos edge, junto con la inclusion de clases negativas ("no-hardhat", "no-safety vest", "no-goggles", "no-gloves", "no-mask") que permiten marcar ausencias de EPI directamente en la salida del detector en lugar de requerir logica post-hoc.

## Capacidades

- Deteccion de personas trabajadoras en imagenes y fotogramas de video de obra.
- Deteccion de equipos de proteccion individual presentes: casco de seguridad (hardhat), chaleco de alta visibilidad (safety vest), guantes, gafas de proteccion y calzado de seguridad.
- Deteccion de ausencia de EPI: sin casco (no-hardhat), sin chaleco (no-safety vest), sin gafas (no-goggles), sin guantes (no-gloves) y sin mascarilla (no-mask).
- Deteccion de maquinaria pesada: excavadoras, cargadoras de ruedas y camiones volquete.
- Inferencia en una sola pasada con latencia baja, apta para procesamiento de video en tiempo real o casi real.
- Ejecucion en navegador mediante ONNX Runtime Web, sin envio de imagenes a servidor.
- Despliegue en dispositivos edge (edge AI) por el tamano reducido del modelo.
- Capacidades multilingues: no aplica; las clases y la documentacion estan en ingles.
- No dispone de tool calling, razonamiento multi-paso ni modo de pensamiento, al ser un modelo de vision puro.

## Casos de uso

- Deteccion de casco y chaleco en tiempo real: el modelo devuelve cajas para cascos y chalecos colocados con mAP@50 de 0,899 y 0,860 respectivamente, lo que permite integrarlo en camaras de obra para monitorizar cumplimiento de EPI de forma continua.
- Cribado de ausencia de EPI para revision humana: las cajas de "no-hardhat" (0,379 mAP@50) y "no-safety vest" (0,522 mAP@50) permiten generar alertas o listas de imagenes a revisar por un tecnico, sin sustituir la inspeccion.
- Seguimiento de maquinaria y personal: la deteccion de personas (0,888 a 0,968 mAP@50) y de excavadoras, cargadoras y camiones volquete permite contar y localizar recursos en obra, por ejemplo para analisis de productividad o control de acceso.
- Clasificacion y ordenacion de fotos de obra: al combinar las detecciones anteriores se pueden filtrar grandes volumenes de fotografias para localizar rapidamente aquellas con presencia de personas, maquinaria o EPI, por ejemplo en auditar reportes fotograficos semanales.
- Analisis forense tras incidentes: procesar grabaciones ya almacenadas para localizar fotogramas donde trabajadores concretos aparezcan sin proteccion, apoyando la investigacion interna de un accidente.
- Despliegue en navegador para inspecciones in situ: el espacio de Hugging Face asociado ejecuta el modelo ONNX en el cliente sin que la imagen salga del equipo, apto para inspecciones donde no se permite subir imagenes a la nube.
- Monitorizacion en edge en vehiculos y casetas de obra: por su tamano (aproximadamente 44,8 MB) puede ejecutarse en dispositivos de borde junto a camaras fijas para generar alertas locales sin depender de conectividad.
- Auditoria de cumplimiento de subcontratas: procesar lotes de imagenes de distintos tajos y generar informes cuantitativos de uso de EPI por zona o por turno, siempre como apoyo y no como registro de cumplimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el conjunto de test de seguridad en construccion (573 imagenes de 4 fuentes, con casi-duplicados eliminados):

| Metrica | Valor |
|---|---|
| mAP@50 | 0,6337 |
| mAP@50-95 | 0,3729 |

Metricas por clase declaradas en la model card (mAP@50):

| Clase | mAP@50 |
|---|---|
| hardhat | 0,899 |
| safety vest | 0,860 |
| person y maquinaria pesada (person, excavator, wheel loader, dump truck) | 0,888 a 0,968 |
| no-safety vest | 0,522 |
| no-hardhat | 0,379 |

El autor indica que, en su comparativa propia (octubre de 2026, corregida en diciembre de 2026), el modelo ocupa el puesto 1 de 10 detectores de seguridad publicos de Hugging Face probados, con un mAP@50 de 0,660 en el nucleo de EPI sobre 131 imagenes fuera de sus conjuntos de entrenamiento, validacion y test, frente a 0,575 del siguiente mejor. Estos datos son comparativas internas del autor no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el modelo de aproximadamente 44,8 MB, mas el espacio de activaciones intermedios para entrada 640x640; apto para GPU consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3050, RTX 3060 y superiores; para servidores, T4, L4, A10 o A100 ofrecen margen de sobra.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU con aceleracion ONNX Runtime.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (escritorio, servidor y Web), integracion en navegador via ONNX Runtime Web; tambien es viable exportar a TensorRT, OpenVINO o CoreML usando las utilidades de Ultralytics.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la resolucion 640x640, se espera un throughput de decenas de inferencias por segundo en GPU consumer, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Entrada | Clases | Licencia | mAP@50 | Disponibilidad |
|---|---|---|---|---|---|---|
| construction-site-safety-hazards (este modelo) | YOLOv8s; aproximadamente 44,8 MB ONNX | 640x640 | 14 (EPI, persona, maquinaria) | AGPL-3.0 | 0,6337 en test de 573 imagenes; 0,660 en nucleo EPI de benchmark propio | Hugging Face, ONNX y PyTorch, demo en navegador |
| Siguiente mejor en comparativa propia del autor | No disponible | No disponible | No disponible | No disponible | 0,575 en nucleo EPI (dato del autor) | Hugging Face |
| Otros detectores de seguridad en Hugging Face | No disponible | No disponible | No disponible | Variable | No disponible de forma individual | Hugging Face |

La model card declara comparar frente a 10 detectores publicos de seguridad de Hugging Face, pero no enumera sus nombres, arquitecturas ni metricas por modelo en la informacion disponible, por lo que no se puede construir una comparativa detallada independiente.

## Limitaciones y advertencias

- No detecta peligros como caidas, bordes abiertos, andamios, arneses ni zonas de exclusion, segun la propia model card.
- Las clases de ausencia de EPI tienen rendimiento debil (0,379 mAP@50 en no-hardhat y 0,522 en no-safety vest); no deben usarse para sanciones o decisiones automaticas sin revision humana.
- El mAP@50-95 global de 0,3729 indica que la localizacion precisa de cajas es limitada, especialmente en objetos pequenos o parcialmente ocluidos.
- El modelo no esta certificado ni evaluado para seguridad: es soporte a la decision y no sustituye la inspeccion por persona competente, y no debe emplearse como registro de cumplimiento normativo.
- La licencia AGPL-3.0 impone obligaciones de apertura de codigo en caso de ofrecer el modelo como servicio en red; para uso comercial cerrado sera necesario revisar el cumplimiento o contactar con el autor. Los datos de entrenamiento estan bajo CC BY 4.0.
- El modelo es una variante "lite" de evaluacion; el autor indica que sus modelos de produccion son otra capa mas grande no incluida aqui.
- Solo se documentan etiquetas y documentacion en ingles.
- Las metricas del benchmark comparativo son autoinformadas por el autor y no se han verificado de forma independiente.
- Riesgo de alucinacion en deteccion: falsos positivos en condiciones de iluminacion adversa, oclusion o imagenes ajenas al dominio de obra son previsibles; no se publican analisis de calibracion ni matrices de confusion por clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-site-safety-hazards
- Demo en navegador (Space): https://huggingface.co/spaces/constructelligence/construction-site-safety-detector
- Sitio del autor: https://constructelligence.co/
- Herramientas open source del autor: https://constructelligence.co/open-source/
- ConstructBench (benchmark del autor): https://constructelligence.co/constructbench/
- Todos los modelos del autor en Hugging Face: https://huggingface.co/constructelligence
- Dataset: roboflow-universe-projects/construction-site-safety (Roboflow Universe)
- Dataset: roboflow-100/construction-safety-gsnvb (Roboflow 100)
- Repositorio Ultralytics YOLOv8 (base del modelo): no se proporciona enlace directo en la informacion disponible
