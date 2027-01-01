# berkimren/thermal-car-segmentation-yolo26s-seg-640-v1

## Resumen

`thermal-car-segmentation-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para detectar y segmentar coches en imagenes termicas (infrarrojas). El modelo parte de pesos preentrenados en COCO y se ajusta durante hasta 100 epocas a 640 px sobre un unico conjunto de datos de una sola clase ("car"), orientado a escenarios de seguridad fronteriza y defensa.

El problema que resuelve es la extraccion de la silueta de vehiculos en imagenes termicas, donde la apariencia visual convencional no es fiable y la segmentacion por contorno aporta informacion que la deteccion por caja delimitadora no captura. Es relevante porque los modelos de segmentacion especializados en espectro infrarrojo son escasos y porque este publica metricas de validacion detalladas (caja y mascara) junto con el conjunto de datos de entrenamiento.

Se distribuye como un unico archivo de pesos `best.pt` en formato Ultralytics/PyTorch, con licencia AGPL-3.0 derivada del uso de Ultralytics YOLO. El repositorio ocupa 0.0 GB segun la informacion disponible y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (segmentacion de instancias, familia YOLO26, variante S) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `best.pt` (checkpoint Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red de segmentacion de instancias de la familia YOLO26 en su variante S-SEG, implementada con la libreria Ultralytics. Se entrena a partir de pesos preentrenados en COCO y se ajusta fino durante hasta 100 epocas en una unica GPU, con imagenes de 640 x 640 px. La salida incluye simultaneamente cajas delimitadoras y mascaras de instancia para la clase "car".

Los datos de entrenamiento provienen del conjunto `berkimren/thermal-car-segmentation-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.17295901), generado en el proyecto europeo ODYSSEUS de seguridad fronteriza. Contiene 1.297 imagenes termicas de 640 x 640 px capturadas con una camara de carretera, con 1.121 poligonos anotados y 185 imagenes sin coche etiquetado. Las 3.758 imagenes originales del repositorio fuente eran copias aumentadas (rotacion y cambios de brillo) de 1.342 fotogramas; se conservo una copia por fotograma. Ciento treinta poligonos son rectangulos simples en la fuente. La division mantiene bloques de fotogramas consecutivos juntos, con particiones de 908 / 196 / 193 imagenes. Las imagenes proceden de cuatro videos y muestran en gran medida el mismo coche; algunos vehiculos cortados en el borde de la imagen no estan etiquetados. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de vehiculos (clase unica "car") en imagenes termicas e infrarrojas.
- Deteccion de cajas delimitadoras ademas de la mascara, con metricas separadas para caja y mascara.
- Inferencia sobre imagenes de 640 x 640 px mediante `model.predict(..., imgsz=640)`.
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos de la libreria).
- Sin capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso ni multilingues: es un modelo exclusivamente de vision.
- No se declara soporte de video explicito en la model card, aunque al derivar de fotogramas de video el modelo es aplicable por fotograma.

## Casos de uso

- Vigilancia fronteriza y perimetral: segmentar vehiculos en imagenes termicas nocturnas o con baja visibilidad para contar y localizar coches en zonas de control, aprovechando que el modelo esta entrenado sobre datos de un proyecto de seguridad fronteriza (ODYSSEUS).
- Deteccion nocturna en carretera: integrar el modelo en camaras de trafico con vision infrarroja para extraer la silueta del vehiculo y estimar su posicion y tamano aparente cuando la luz visible no es suficiente.
- Analisis de ocupacion de carriles y aforo: procesar fotogramas de una camara fija de carretera para contar vehiculos por fotograma gracias a la alta precision declarada (96,7 %) y recall (98,4 %).
- Sistemas de defensa y reconocimiento: usar las mascaras de instancia como entrada para etapas posteriores de clasificacion de vehiculos o estimacion de trayectorias en pipelines de analisis termico.
- Control de accesos en recintos: detectar la presencia de un coche en una zona delimitada a partir de la mascara segmentada, con independencia de las condiciones de iluminacion.
- Prototipado rapido con Ultralytics: servir como baseline ajustado a un dominio termico concreto para comparar contra otros modelos YOLO o para reentrenar con datos propios, dado que la model card documenta el proceso completo (COCO-pretrained, 100 epocas, 640 px).
- Investigacion en segmentacion infrarroja: utilizar el modelo y el conjunto de datos asociado (CC BY 4.0) como referencia reproducible en estudios de segmentacion termica de vehiculos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 99,0 % (0,9903) | 99,0 % |
| mAP@50-95 | 94,1 % (0,94115) | 89,4 % |
| Precision | 96,7 % | 96,7 % |
| Recall | 98,4 % | 98,4 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| car | 99,0 % | 96,7 % | 98,3 % |

Conjunto de evaluacion: "Car segmentation in thermal imagery (1 class)" (`berkimren/thermal-car-segmentation-yoloseg`). No se han publicado en la informacion disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por la variante S de YOLO26 a 640 px, es esperable que quepa en GPU de consumo, pero no hay cifras declaradas.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una unica GPU en la plataforma EVREN, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt` con `YOLO(...)`); exportacion a otros formatos soportados por Ultralytics no detallada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni metricas propias de alternativas ni resultados de benchmarks cruzados).

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thermal-car-segmentation-yolo26s-seg-640-v1 | no disponible | 640 px | box mAP@50 99,0 %; mask mAP@50-95 89,4 % (autor) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de dominio: el conjunto de entrenamiento procede de cuatro videos con un mismo coche en gran medida; la generalizacion a otros vehiculos, camaras, angulos y condiciones termicas no esta validada.
- Etiquetado incompleto: algunos coches cortados en el borde de la imagen no estan etiquetados, lo que puede penalizar la deteccion de vehiculos parcialmente visibles.
- Anotaciones imperfectas: 130 poligonos son rectangulos simples en la fuente, lo que introduce ruido en las mascaras de referencia.
- Clase unica: solo detecta "car"; no cubre camiones, motos, peatones ni otros objetos.
- Riesgo de alucinacion/falsos positivos: no se reportan analisis de falsos positivos fuera del conjunto de validacion; el rendimiento en imagenes termicas fuera de distribucion es desconocido.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Datos de entrenamiento CC BY 4.0: es obligatorio citar a los autores del conjunto de datos (Stavros, T., & John, Z., 2025, DOI 10.5281/zenodo.17295901).
- Metricas no verificadas: los resultados del model-index figuran con `verified: false`.
- Repositorio sin descargas ni likes y de creacion muy reciente: no hay evidencia de uso en produccion ni validacion independiente.
- No se especifican requisitos de hardware, latencia ni formatos de exportacion alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/thermal-car-segmentation-yolo26s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/thermal-car-segmentation-yoloseg
- DOI del conjunto de datos: https://doi.org/10.5281/zenodo.17295901
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/termal-kamerada-arac-bolutleme-yolo26s-seg
