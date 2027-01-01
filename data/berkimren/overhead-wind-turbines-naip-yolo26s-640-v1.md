# berkimren/overhead-wind-turbines-naip-yolo26s-640-v1

## Resumen

`overhead-wind-turbines-naip-yolo26s-640-v1` es un detector de objetos de una unica clase (`wind_turbine`) entrenado por el usuario berkimren sobre la arquitectura Ultralytics YOLO26S. Se ha ajustado a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas de entrenamiento sobre una unica GPU. El dataset utilizado son 2.003 imagenes aereas de 608x608 px (1 m/pixel) del programa estadounidense NAIP, con 1.850 cajas etiquetadas y 1.015 imagenes sin turbina, repartidas en tres regiones.

El modelo resuelve la localizacion de turbinas eolicas vistas desde arriba en fotografia aerea, un problema practico para la cartografia de obstaculos en vuelo de baja altitud. Es relevante porque ofrece una linea base ligera (variante S de YOLO26) con un rendimiento declarado de mAP@50 del 93,56 % y mAP@50-95 del 58,02 %, lista para integrarse en pipelines de teledeteccion basados en la libreria Ultralytics.

No se han publicado datos sobre idiomas, parametros totales ni cuantizaciones; toda la informacion disponible corresponde a la model card del autor y a los resultados que este declara en el `model-index`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, variante small) para deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, libreria Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector de una sola etapa de la familia YOLO26 en su variante S, entrenado con la libreria Ultralytics. El entrenamiento parte de pesos preentrenados en COCO, usa imagenes de 640 px como resolucion de entrada y se ejecuta durante hasta 100 epocas en una unica GPU. La model card no detalla funciones de perdida, aumentos de datos, hiperparametros ni si se empleo decodificacion especulativa u otras optimizaciones de inferencia.

El conjunto de datos son 2.003 imagenes aereas de 608x608 px a 1 m/pixel del National Agriculture Imagery Program (NAIP), con 1.850 cajas de la clase `wind_turbine` y 1.015 imagenes sin turbina, procedentes de tres regiones. El reparto empleado es de 1.345 / 241 / 417 imagenes para entrenamiento, validacion y test, respectivamente; el autor indica que se anadio un split de validacion, que las imagenes sin turbina se distribuyeron entre los splits y que todas las imagenes de un mismo registro de turbina permanecen en un unico split. Las cajas no cubren la sombra de la turbina. No se incluyen imagenes sinteticas del conjunto original. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes aereas o de satelite, limitada a una unica clase: `wind_turbine`.
- Localizacion mediante cajas delimitadoras (bounding boxes) con predicciones a 640 px de resolucion.
- Manejo de escenas sin turbinas: el dataset incluye 1.015 imagenes negativas, por lo que el modelo ha sido expuesto a fondos sin objetivo.
- Entrada de imagen en formato estandar de Ultralytics (`model.predict(..., imgsz=640)`).
- No dispone de soporte de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se declaran capacidades de segmentacion, vision-lenguaje, audio ni modo de razonamiento.

## Casos de uso

- Cartografia de obstaculos para vuelo de baja altitud: el modelo detecta turbinas eolicas en ortofotos NAIP o similares para generar mapas de obstaculos que alimenten bases de datos aeronauticas; la clase unica y el mAP@50 del 93,56 % lo hacen adecuado para un cribado inicial.
- Planificacion de rutas de drones: procesar imagenes aereas previas al vuelo para identificar turbinas en la trayectoria y ajustar corredores de navegacion.
- Auditoria de parques eolicos existentes: inventariar turbinas visibles en imagenes aereas para contrastar con registros administrativos o catastrales.
- Apoyo a la revision de solicitudes de instalacion: detectar turbinas en imagenes aereas de una zona para comprobar si ya existen infraestructuras no declaradas.
- Procesamiento por lotes de teselas de ortofotografia: con 608x608 px a 1 m/pixel, el modelo encaja con teselas NAIP y puede ejecutarse en pipelines de teledeteccion sobre miles de recortes.
- Filtrado previo en estudios de impacto ambiental: descartar rapidamente teselas sin turbinas (el modelo se entreno con imagenes negativas) antes de una revision humana.
- Prototipado en investigacion de deteccion de infraestructura: linea base reproducible para comparar con otros detectores o con variantes mayores de YOLO26.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,93556 |
| box mAP@50-95 | 0,5802 |

Resultados adicionales de validacion recogidos en la model card:

| Metrica | Caja |
|---|---|
| mAP@50 | 93,6 % |
| mAP@50-95 | 58,0 % |
| Precision | 91,3 % |
| Recall | 93,5 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wind_turbine | 93,6 % | 91,3 % | 93,5 % |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por la variante S de YOLO26 y la entrada de 640 px, es previsible que quepa en GPU de consumo, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una unica GPU sin especificar modelo.
- Cabe en GPU de consumo: no confirmado; el autor no indica el hardware empleado.
- Opciones de despliegue: la model card solo documenta inferencia con la libreria Ultralytics (`YOLO(...)` y `model.predict`), cargando `best.pt` desde Hugging Face con `hf_hub_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector YOLO.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, la propia familia YOLO26 de Ultralytics incluye variantes de distinto tamano (n, s, m, l, x), pero no se dispone de resultados de esas variantes sobre este dataset para establecer una comparacion numerica.

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| overhead-wind-turbines-naip-yolo26s-640-v1 | no disponible (variante S de YOLO26) | imagen 640 px | mAP@50 0,93556; mAP@50-95 0,5802 | AGPL-3.0 | Hugging Face |
| Otras variantes de YOLO26 sobre este dataset | no disponible | no disponible | no disponible | AGPL-3.0 | no disponible |
| Otros detectores de turbinas eolicas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con imagenes aereas NAIP de Estados Unidos a 1 m/pixel y 608x608 px; su generalizacion a otras resoluciones, sensores (satelite, drones), paises o condiciones de iluminacion no esta documentada.
- Clase unica: no detecta otros obstaculos de vuelo ni infraestructura distinta de la turbina.
- Las cajas no cubren la sombra de la turbina, lo que puede afectar a la precision de la caja en imagenes con sombras alargadas.
- Riesgo de falsos positivos y negativos en escenas con estructuras similares (torres, postes, molinos) no evaluado; el autor no publica analisis de errores.
- Datos de validacion limitados a 241 imagenes y un unico dataset; no hay validacion cruzada ni evaluacion en dominios externos.
- Los resultados del `model-index` estan marcados como no verificados; proceden del propio autor.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que cualquier uso debe citar a los autores del dataset original (Kornfein, Long, Willard, Tang, Jain, Ren, Malof y Bradbury, 2022, Zenodo, DOI 10.5281/zenodo.7385227).
- No se especifican parametros, cuantizaciones ni requisitos de hardware, lo que dificulta planificar un despliegue en produccion sin una prueba previa.
- El repositorio ocupa 0,0 GB segun la ficha de Hugging Face, dato coherente con un unico archivo de pesos `best.pt`, pero sin verificacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/overhead-wind-turbines-naip-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/overhead-wind-turbines-naip-yolo
- Dataset original (Zenodo, DOI): https://doi.org/10.5281/zenodo.7385227
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/hava-fotograflarinda-ruzgar-turbini-tespiti-yolo26s
