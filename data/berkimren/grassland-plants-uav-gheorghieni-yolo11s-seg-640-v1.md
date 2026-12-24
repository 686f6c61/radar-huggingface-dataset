# berkimren/grassland-plants-uav-gheorghieni-yolo11s-seg-640-v1

## Resumen

`grassland-plants-uav-gheorghieni-yolo11s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario berkimren para identificar generos de plantas de pastizal en imagenes aereas capturadas con dron. El modelo cubre 8 clases (Pimpinella_sp., Equisetum_sp., Sonchus_sp., Matricaria_sp., Cirsium_sp., Erigeron_sp., Mentha_sp. y Centaurea_sp.) y se distribuye en formato nativo de Ultralytics (`best.pt`) a una resolucion de entrada de 640 px.

Se trata de un baseline experimental: fue entrenado hasta 100 epochs en una unica GPU partiendo de pesos preentrenados en COCO, sobre un conjunto de 88 fotografias de dron de alta resolucion con 6.548 poligonos procedentes de Gheorghieni (Transylvania, Rumania). El autor advierte explicitamente en la model card de que las metricas son bajas y que el modelo no debe considerarse un detector terminado.

Su relevancia es metodologica mas que de rendimiento: documenta un flujo reproducible de segmentacion de vegetacion en imagenes UAV con YOLO11 y publica tanto los pesos como el dataset (CC BY 4.0) con DOI de Zenodo, lo que facilita reproducir y mejorar el baseline en tareas de ecologia y agricultura de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S-SEG (instance segmentation, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`; precision FP32/FP16 no declarada) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos, producidos con Ultralytics YOLO); datos CC BY 4.0 |
| Formato de pesos | Ultralytics `.pt` (`best.pt`) |

## Arquitectura y entrenamiento

YOLO11S-SEG es un modelo de segmentacion de instancias perteneciente a la familia YOLO11 de Ultralytics: un backbone y una neck convolucionales con cabezas de prediccion de cajas y mascaras, de etapa unica (*single-stage*), que predicen cajas delimitadoras y mascaras por instancia en un unico pase sobre la imagen. La variante "S" (small) es la version de tamano reducido de la familia, pensada para ser desplegable en hardware limitado.

El entrenamiento partio de pesos preentrenados en COCO y se ejecuto en la plataforma EVREN, con un maximo de 100 epochs sobre una sola GPU y resolucion de 640 px. Los datos son 88 fotografias de dron de alta resolucion con 6.548 poligonos anotados en 8 clases de genero floral. El dataset original no incluye particion oficial, por lo que se construyo una division por bloques contiguos segun el instante de captura: 70 imagenes para entrenamiento y 18 para validacion. El sitio de Angofa se publica de forma separada porque su lista de clases es distinta. No se documenta en la model card el numero de tokens/instancias efectivas de entrenamiento, el uso de tecnicas de aumento de datos, ni la presencia de etapas de ajuste fino adicionales.

## Capacidades

- Segmentacion de instancias en imagenes aereas de baja altitud (UAV/dron) con salida de cajas y mascaras.
- Deteccion y delimitacion de 8 generos de plantas de pastizal: Pimpinella, Equisetum, Sonchus, Matricaria, Cirsium, Erigeron, Mentha y Centaurea.
- Prediccion de clase por instancia y visualizacion de resultados via `results[0].show()`.
- Integracion con la libreria Ultralytics (YOLO) y descarga de pesos via `huggingface_hub`.
- Capacidad de entrenamiento adicional y fine-tuning sobre el dataset publicado (formato YOLO-seg).
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues.
- No dispone de soporte de video/varios frames ni de otras modalidades (audio, texto).

## Casos de uso

- **Monitoreo de biodiversidad de pastizales**: el modelo puede segmentar generos florales en imagenes de dron para estimar composicion y riqueza en parcelas de ecologia, y sirve como punto de partida para refinar anotaciones con un detector mas robusto.
- **Agricultura de precision con dron**: deteccion de especies indicadoras (p. ej. Cirsium o Sonchus, adventicias) en parcelas para dirigir tratamientos localizados, usando las mascaras para generar mapas de prescripcion.
- **Inventario de vegetacion en gestion de pastos**: conteo y cobertura relativa de generos para planificar carga ganadera o cortes, aprovechando la salida de mascaras por instancia.
- **Investigacion en vision por computador aplicada a ecologia**: uso como baseline reproducible con dataset y DOI publicados, para comparar mejoras de arquitectura, aumento de datos o resolucion sin partir de cero.
- **Generacion de anotaciones asistidas**: como preetiquetador de baja calidad en un flujo de anotacion semiautomatica, donde un humano valida y corrige las mascaras propuestas.
- **Estudios multitemporales de parcelas concretas**: al estar entrenado sobre las condiciones de Gheorghieni, puede usarse en vuelos repetidos del mismo sitio para comparar la evolucion de la cubierta a lo largo del tiempo.
- **Prototipado rapido en borde o en portatil**: al ser un modelo YOLO11 small con pesos `.pt`, puede probarse con `imgsz=640` y cuantizarse a ONNX o TensorRT para despliegue en equipos con GPU modesta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validacion del dataset `berkimren/grassland-plants-uav-gheorghieni-yoloseg` (8 clases).

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 11,37 % | 10,0 % |
| mAP@50-95 | 6,212 % | 4,2 % |
| Precision | 17,1 % | 14,8 % |
| Recall | 16,0 % | 13,6 % |

Desglose por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Pimpinella_sp. | 43,5 % | 48,0 % | 54,9 % |
| Equisetum_sp. | 14,2 % | 21,9 % | 21,3 % |
| Sonchus_sp. | 13,8 % | 34,5 % | 11,1 % |
| Matricaria_sp. | 7,4 % | 10,4 % | 10,6 % |
| Cirsium_sp. | 6,2 % | 14,2 % | 8,3 % |
| Erigeron_sp. | 6,0 % | 8,4 % | 20,7 % |
| Mentha_sp. | 0,0 % | 0,0 % | 0,0 % |
| Centaurea_sp. | 0,0 % | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Para un YOLO11 small a 640 px, la inferencia suele requerir del orden de 1-2 GB en FP16, pero el dato no esta publicado.
- GPU recomendadas: no especificadas. El entrenamiento se realizo en una unica GPU (modelo no indicado) durante hasta 100 epochs sobre 70 imagenes.
- Compatibilidad con GPU consumer: por el tamano de la variante "S" y la resolucion de 640 px, cabe en GPU de escritorio y portatiles con 4-6 GB o mas; no hay medicion publicada.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...).predict(..., imgsz=640)`), `huggingface_hub` para descarga; exportacion estandar de Ultralytics a ONNX, TensorRT, OpenVINO, TFLite o CoreML no documentada en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Tamano | Dataset | mAP@50 (box) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11S-SEG (este modelo) | Segmentacion de instancias, plantas de pastizal UAV | Small (pesos COCO -> ajuste) | 88 imagenes UAV, 8 clases | 11,37 % | AGPL-3.0 | Hugging Face |
| YOLO11S-SEG COCO | Segmentacion de instancias generica | Small | COCO | no disponible en la informacion | AGPL-3.0 / Enterprise Ultralytics | Ultralytics |
| YOLO11M-SEG / L-SEG | Segmentacion de instancias generica | Medium / Large | COCO | no disponible en la informacion | AGPL-3.0 / Enterprise Ultralytics | Ultralytics |

No se han identificado en la informacion proporcionada modelos comparables especificamente entrenados para segmentacion de generos de plantas en imagenes UAV; los modelos de la tabla no son equivalentes en dominio y su rendimiento no es directamente comparable.

## Limitaciones y advertencias

- Rendimiento muy bajo segun los propios datos del autor: mAP@50 de 11,37 % en cajas y 10,0 % en mascaras; mAP@50-95 de 6,21 % y 4,2 %. Debe tratarse como baseline experimental, no como detector listo para produccion.
- Dos clases (Mentha_sp. y Centaurea_sp.) tienen AP@50, precision y recall nulos; un usuario no debe esperar deteccion de esas clases.
- El conjunto de entrenamiento es muy pequeno (70 imagenes de entrenamiento y 18 de validacion) y la division se realizo por bloques temporales, no de forma aleatoria, lo que puede sesgar la evaluacion.
- El modelo esta entrenado para un unico sitio (Gheorghieni, Transylvania) y condiciones de captura concretas; generalizacion a otras parcelas, altitudes, sensores o especies es incierta. El sitio de Angofa, segun la model card, tiene una lista de clases distinta y se publica aparte.
- Riesgo alto de falsos positivos: precision del 17,1 % (box) y 14,8 % (mask).
- Licencia: los pesos se distribuyen bajo AGPL-3.0 por haber sido producidos con Ultralytics YOLO. El uso comercial requiere, segun la model card, una licencia Ultralytics Enterprise. El dataset subyacente es CC BY 4.0 y su cita es obligatoria.
- Los resultados de benchmark declarados figuran como `verified: false` en el model-index; no han sido auditados de forma independiente.
- No se documenta el dataset con descripcion de las condiciones de captura, distribucion de clases o criterios de anotacion en la informacion disponible, lo que dificulta reproducir e interpretar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/grassland-plants-uav-gheorghieni-yolo11s-seg-640-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/grassland-plants-uav-gheorghieni-yoloseg
- DOI original del dataset (Zenodo): https://doi.org/10.5281/zenodo.25230909
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-cayir-bitki-cinsleri-bolut-yolo11s-seg-b70c3f
- Ultralytics YOLO11 (documentacion del framework): https://docs.ultralytics.com/models/yolo11/
