# berkimren/earthquake-building-damage-uav-yolo26s-seg-640-v1

## Resumen

`earthquake-building-damage-uav-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario de Hugging Face berkimren para detectar y segmentar danos en edificios a partir de imagenes de UAV (drones) tomadas tras un terremoto. El modelo clasifica cada region en cuatro grados: `undamaged`, `destroyed`, `damaged` y `minor_damage`.

El entrenamiento parte de pesos preentrenados en COCO y se realiza a una resolucion de 640 px durante hasta 100 epocas en una sola GPU. El modelo esta pensado como baseline para respuesta ante desastres: identifica rapidamente edificios afectados en imagenes aereas de baja altitud para priorizar inspecciones sobre el terreno.

El conjunto de datos emplea tiles de baja altitud de tres aldeas rurales afectadas por el terremoto de Al Haouz (Marruecos, 2023, Mw 6.8). Es relevante por cubrir una tarea de nicho con datos publicados y por establecer un punto de partida reproducible para segmentacion de danos estructurales con YOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `best.pt`, PyTorch/Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `best.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo es una variante de segmentacion de instancias de la familia YOLO26 (`YOLO26S-SEG`), con backbone y cabezal de segmentacion de Ultralytics. Se entrena a 640 px sobre pesos preentrenados en COCO, durante hasta 100 epocas en una sola GPU en la plataforma EVREN.

Los datos provienen del dataset `berkimren/earthquake-building-damage-uav-yoloseg` (CC BY 4.0; DOI 10.5281/zenodo.23323617). Contiene 963 tiles de baja altitud de tres aldeas, con 2.917 poligonos: `destroyed` (1.068), `damaged` (819), `minor_damage` (510) y `undamaged` (520). Las mascaras se convirtieron a poligonos con IoU mediana de 0,998 y se descartaron 38 partes menores de 40 px. Los edificios adyacentes del mismo grado se agrupan en una sola region, por lo que los poligonos no equivalen a conteos de edificios. El split mantiene juntas todas las tiles de una misma captura (675/144/144) y las tres aldeas aparecen en cada particion.

## Capacidades

- Segmentacion de instancias de edificios con mascaras por region.
- Clasificacion en cuatro clases de dano: `undamaged`, `destroyed`, `damaged`, `minor_damage`.
- Procesamiento de imagenes de UAV a baja altitud a 640 px.
- Inferencia con Ultralytics (`YOLO.predict(..., imgsz=640)`), con salida de cajas y mascaras.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues al ser un modelo de vision.
- No dispone de modo thinking, vision general ni audio; la tarea se limita a segmentacion de instancias.

## Casos de uso

- Evaluacion rapida de danos tras un terremoto: procesar ortofotos y tiles de drone para obtener mascaras de edificios danados y priorizar zonas de inspeccion.
- Planificacion de respuesta: generar mapas de dano por grado a partir de tiles georreferenciados que alimenten decision-making de proteccion civil.
- Triaje de imagenes aereas: filtrar tiles con mayor proporcion de `destroyed` o `damaged` para revision humana posterior.
- Baseline de investigacion: servir de referencia reproducible (mAP@50 de cajas 40,6 %) para comparar mejoras en segmentacion de danos.
- Control de calidad de conjuntos de datos: aplicar el modelo como detector preliminar para localizar regiones y revisar anotaciones.
- Integracion en pipelines de imagen: uso mediante la libreria Ultralytics en scripts de inferencia por lotes sobre directorios de tiles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de validacion del dataset de dano sismico en imagenes UAV (Al Haouz, Marruecos, 4 clases):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 40,6 % | 40,9 % |
| mAP@50-95 | 26,8 % | 25,2 % |
| Precision | 43,0 % | 44,1 % |
| Recall | 45,9 % | 44,8 % |

Resultados por clase (cajas):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| undamaged | 58,8 % | 50,4 % | 59,0 % |
| destroyed | 37,0 % | 46,9 % | 42,4 % |
| damaged | 35,2 % | 35,6 % | 50,7 % |
| minor_damage | 28,7 % | 30,7 % | 37,0 % |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo YOLO-S seg de tamano pequeno, la inferencia a 640 px es viable en GPU consumer, aunque no se proporciona cifra.
- GPU recomendadas: entrenado en una sola GPU en la plataforma EVREN; inferencia viable en GPU con soporte CUDA (no se especifica modelo concreto).
- Cabe en GPU consumer: presumiblemente si (modelo de escala S), aunque el autor no lo confirma.
- Opciones de despliegue: Ultralytics (`YOLO.predict`), exportacion a formatos soportados por Ultralytics (no se listan en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables en la misma tarea y escala.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| earthquake-building-damage-uav-yolo26s-seg-640-v1 | no disponible | no aplica | mAP@50 cajas 40,6 % | AGPL-3.0 | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: mAP@50 en torno al 40 %; la clase `minor_damage` obtiene el AP mas bajo (28,7 %), lo que limita la discriminacion fina de danos leves.
- Los poligonos agrupan edificios adyacentes del mismo grado, por lo que las mascaras no representan conteos individuales de edificios.
- Entrenado solo en imagenes de baja altitud de tres aldeas rurales de Al Haouz; el rendimiento fuera de ese dominio (otras altitudes, resoluciones, zonas urbanas, otras condiciones) no esta garantizado.
- Riesgo de falsos positivos y falsos negativos dado el recall/precision en torno al 45 %; se recomienda validacion humana en contexto operativo.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics.
- El dataset tiene licencia CC BY 4.0; se debe citar a sus autores al usar el modelo.
- Los resultados de validacion estan marcados como no verificados por el autor del benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/earthquake-building-damage-uav-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/earthquake-building-damage-uav-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23323617
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-deprem-sonrasi-bina-hasari-yolo26s-seg
