# berkimren/ship-wakes-sentinel2-yolo26s-seg-640-v1

## Resumen

`ship-wakes-sentinel2-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado para detectar y segmentar estelas de buque (ship wakes) en imagenes de satelite Sentinel-2. Lo desarrolla el usuario de Hugging Face `berkimren` y se distribuye con el pipeline `image-segmentation` y la libreria Ultralytics.

El modelo resuelve un problema concreto de vigilancia maritima: localizar la estela en forma de V que deja una embarcacion en la superficie del mar a partir de recortes multiespectrales de Sentinel-2 ya convertidos a RGB con mejora de contraste CLAHE. Es relevante para tareas de defensa, monitorizacion pesquera y deteccion de trafico maritimo no cooperativo, donde la estela permite inferir la presencia y direccion de un buque incluso cuando el casco no es visible.

Se trata de un baseline pequeno (variante S, resolucion de entrada de 640 px) entrenado hasta 100 epocas sobre una unica GPU a partir de pesos preentrenados en COCO. El repositorio declara un tamano de 0,0 GB y cero descargas en el momento de la consulta, por lo que debe considerarse un modelo experimental de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrenamiento 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 para los pesos; datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | pesos Ultralytics (`best.pt`) descargables via `huggingface_hub` |

## Arquitectura y entrenamiento

El modelo es un YOLO26S-SEG de Ultralytics: una red de deteccion y segmentacion de instancias de una sola etapa, con cabeza de mascaras, inicializada desde pesos preentrenados en COCO y ajustada ("fine-tuning") sobre el dataset de estelas. La entrada se estandariza a 640 px y el entrenamiento se ejecuto durante un maximo de 100 epocas en una sola GPU. No se proporcionan detalles sobre el numero de parametros, el coste computacional ni el esquema de datos de entrenamiento internos.

Los datos de entrenamiento provienen del dataset `berkimren/ship-wakes-sentinel2-yoloseg` (CC BY 4.0), derivado de MSSWD (*Multi-Spectral Ship Wake Dataset*, DOI 10.5281/zenodo.13870226). Contiene 625 recortes de Sentinel-2 y 1.058 poligonos de estelas. Las bandas B8, B4 y B3 se combinan como canales rojo, verde y azul, y se aplica la mejora de contraste CLAHE procedente del dataset original; los recortes grandes se reducen a un maximo de 1.280 px. El particionado agrupa recortes de una misma pasada satelital y tesela (439 / 92 / 94 para entrenamiento, validacion y prueba) y difiere del split original del dataset fuente. Las etiquetas son poligonos aproximados que rodean el area de la estela en V; no se etiquetan estructuras similares como trazas de aeronaves o crestas de mar.

## Capacidades

- Segmentacion de instancias de estelas de buque en recortes RGB de Sentinel-2, con un unico clase (`ship_wake`).
- Salida combinada de cajas delimitadoras y mascaras por instancia, con metricas de caja y de mascara reportadas por separado.
- Funciona sobre imagenes de 640 px de lado; puede ejecutarse con la API de Ultralytics (`model.predict(..., imgsz=640)`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling: es un modelo puramente visual.
- No es multimodal ni multilingue; no procesa texto ni audio.
- No se documentan modos especiales como thinking, deteccion de objetos adicionales o clasificacion multietiqueta.

## Casos de uso

- **Vigilancia maritima en Sentinel-2:** procesar teselas diarias de Sentinel-2 sobre zonas de interes para localizar estelas y priorizar la revision manual de embarcaciones no cooperativas. La salida de mascaras permite medir la orientacion y extension aproximada de la estela.
- **Deteccion de pesca ilegal o no declarada:** aplicar el modelo a recortes de aguas costeras y zonas economicas exclusivas para identificar estelas compatibles con buques que no transmiten AIS, generando alertas para inspeccion.
- **Analisis de trafico maritimo off-shore:** combinar las detecciones con series temporales de imagenes para estimar trayectorias y velocidades a partir de la geometria de la estela V.
- **Monitorizacion de zonas portuarias y canales:** desplegar inferencia por lotes sobre archivos historicos de Sentinel-2 para construir series de actividad y comparar periodos.
- **Investigacion en teledeteccion marinа:** usar el modelo como baseline para comparar tecnicas de segmentacion de estelas o para generar etiquetas preliminares sobre nuevos recortes.
- **Apoyo a operaciones de defensa:** integrar el detector en un pipeline de reconocimiento de superficie (RGB) para senalar areas candidatas a presencia de buques en escenarios de mal tiempo o baja resolucion del casco.
- **Generacion de datos etiquetados a bajo coste:** emplear las mascaras predichas como propuestas para anotacion asistida por humanos en nuevos conjuntos de Sentinel-2.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 0,68157 (68,2 %) | 58,8 % |
| mAP@50-95 | 0,41328 (41,3 %) | 22,3 % |
| Precision | 70,7 % | 73,1 % |
| Recall | 57,6 % | 48,3 % |

Por clase (`ship_wake`): AP@50 de 68,1 %, precision de 70,7 % y recall de 57,6 %. El dataset de evaluacion es "Ship wake segmentation in Sentinel-2 imagery (1 class)" (`berkimren/ship-wakes-sentinel2-yoloseg`). No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explicita; para un YOLO de variante small a 640 px se espera un consumo del orden de 1 a 2 GB en FP16, aunque el autor no publica la cifra.
- **GPU recomendadas:** no disponible en la informacion del modelo; por tamano de la variante, cabe en GPUs de consumo como RTX 3060/4060/4090 y en aceleradores de datacenter (A100, H100) si se busca throughput alto.
- **Consumer GPU:** previsiblemente si, en tarjetas con al menos 4 GB de VRAM; confirmacion no disponible.
- **Opciones de despliegue:** libreria Ultralytics (Python) via `YOLO` + `predict`; exportacion a otros formatos (ONNX, TensorRT, TensorFlow) no documentada en la model card.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No se dispone de informacion comparativa publicada para este modelo frente a alternativas especificas de segmentacion de estelas en Sentinel-2. Como referencia estructural, los modelos de la misma familia Ultralytics YOLO26 en variantes N/S/M/L difieren en tamano y resolucion, pero sus cifras no aparecen en la informacion proporcionada.

| Aspecto | Este modelo | Alternativas comparables |
|---|---|---|
| Arquitectura | YOLO26S-SEG | no disponible |
| Contexto / resolucion | 640 px | no disponible |
| Rendimiento | mAP@50 caja 68,2 % | no disponible |
| Licencia | AGPL-3.0 (pesos) | no disponible |
| Disponibilidad | Hugging Face, libreria Ultralytics | no disponible |

## Limitaciones y advertencias

- **Riesgo de falsos positivos y negativos:** el recall de mascara (48,3 %) es bajo, por lo que se esperan estelas no detectadas; la precision de caja (70,7 %) indica FPs moderados. En aplicaciones de defensa o vigilancia esto exige revision humana.
- **Etiquetado aproximado:** los poligonos del dataset "rodean aproximadamente" la estela V, no la delimitan con precision. La calidad de las mascaras esta acotada por esa definicion.
- **Confusiones con estructuras similares:** trazas de aeronaves y crestas de mar no estan etiquetadas, por lo que pueden confundirse con estelas.
- **Dominio restringido:** solo Sentinel-2 RGB con CLAHE, recortes de hasta 1.280 px y particionado por pasada satelital; no se garantiza generalizacion a otras misiones, resoluciones o condiciones.
- **Licencia AGPL-3.0:** el uso comercial de los pesos requiere una licencia empresarial de Ultralytics; integraciones en productos cerrados implican obligaciones AGPL.
- **Atribucion obligatoria de datos:** el dataset de entrenamiento es CC BY 4.0 y exige citar a Del Prete, R. (2024), MSSWD, Zenodo DOI 10.5281/zenodo.13870226.
- **Modelo experimental:** sin descargas ni validacion externa documentada; no hay benchmarks verificados independientemente del autor.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/berkimren/ship-wakes-sentinel2-yolo26s-seg-640-v1)
- [Dataset de entrenamiento y evaluacion](https://huggingface.co/datasets/berkimren/ship-wakes-sentinel2-yoloseg)
- [Dataset original MSSWD en Zenodo (DOI 10.5281/zenodo.13870226)](https://doi.org/10.5281/zenodo.13870226)
- [Entrenamiento en la plataforma EVREN](https://evren.ssyz.org.tr/models/u9f8927a84422/uydu-goruntusunde-gemi-izi-bolutleme-sentinel-yolo26s-seg)
