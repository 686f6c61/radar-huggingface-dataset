# berkimren/nephrops-burrow-detection-yolo26s-640-v1

## Resumen

`nephrops-burrow-detection-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, en su variante small, entrenado para localizar madrigueras de cigalas (Nephrops norvegicus) y otras clases asociadas en fondos marinos a partir de imagenes de television submarina. Lo publica el usuario de Hugging Face `berkimren` como linea base reproducible de un flujo de trabajo de vision por computador aplicado a pesquerias.

El modelo se entrena desde pesos preentrenados en COCO a una resolucion de 640 px durante un maximo de 100 epocas en una sola GPU, sobre el conjunto de datos `berkimren/nephrops-burrow-detection-yolo`, de 468 fotogramas procedentes de campanas de TV submarina en Irlanda y 1.754 cajas anotadas repartidas en cinco clases: `crab_burrow`, `prawn_burrow`, `small_prawn_burrow`, `gatekept_burrow` y `closed_burrow`.

Su relevancia es metodologica mas que de rendimiento: el propio autor advierte de que las metricas son bajas (mAP@50 de 33,1 % y mAP@50-95 de 13,6 %) y de que debe tratarse como una linea base, no como un detector terminado. Resulta util como punto de partida, como referencia de comparacion y como ejemplo de pipeline de anotacion y entrenamiento en un dominio dificil (imagenes subacuaticas con ruido de moteado, cambios de exposicion y etiquetado incompleto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, familia de detectores de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos `best.pt` de Ultralytics; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de deteccion de objetos, sin componente de lenguaje) |
| Licencia | AGPL-3.0 para los pesos; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (checkpoint de Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia Ultralytics YOLO26, en tamano small (YOLO26S). El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a 640 px durante hasta 100 epocas en una unica GPU, sobre la plataforma EVREN. No se documentan en la informacion disponible detalles sobre la composicion exacta del backbone, las funciones de perdida, el esquema de aumentos ni el uso de tecnicas como decodificacion especulativa o atencion lineal, por lo que no se pueden confirmar innovaciones tecnicas concretas mas alla de las propias de la version YOLO26.

El conjunto de datos de entrenamiento procede de encuestas de TV submarina en Irlanda y contiene 468 fotogramas con 1.754 cajas: `prawn_burrow` (872), `small_prawn_burrow` (548), `closed_burrow` (173), `crab_burrow` (82) y `gatekept_burrow` (79). El autor aplica un filtrado de duplicados: la fuente original multiplicaba cada fotograma de entrenamiento en tres versiones, de las que se conservo una por fotograma y se eliminaron 702 copias. El split se rehizo manteniendo juntos los fotogramas del mismo minuto, con particiones de 346 / 66 / 56 imagenes. Se advierte de que los fotogramas originales presentan ligeros cambios de exposicion y ruido de moteado, que las versiones sin procesar no estan en el archivo y que no todas las madrigueras estan etiquetadas.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas con cinco clases: `crab_burrow`, `prawn_burrow`, `small_prawn_burrow`, `gatekept_burrow` y `closed_burrow`.
- Inferencia sobre imagenes individuales a 640 px mediante la API de Ultralytics (`model.predict`).
- Salida de cajas delimitadoras con puntuaciones de confianza y clases, apta para postprocesado, conteo y analisis de densidad de madrigueras.
- Integracion con el ecosistema Ultralytics y carga via `huggingface_hub` + `ultralytics.YOLO`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan capacidades de segmentacion, estimacion de pose, vision-lenguaje ni audio.

## Casos de uso

- Monitorizacion de poblaciones de cigala en campanas de TV submarina: el modelo puede ejecutarse sobre fotogramas extraidos de video para contar y localizar madrigueras de forma automatica, reduciendo el visionado manual, siempre que se acepte su precision limitada.
- Linea base para comparar mejoras: sirve como referencia mAP@50 y mAP@50-95 frente a la que medir nuevas arquitecturas o estrategias de entrenamiento en el mismo conjunto de datos.
- Etiquetado asistido (pre-anotacion): el modelo puede generar propuestas de caja que un anotador revisa y corrige, acelerando la creacion de nuevas anotaciones sobre fondos marinos.
- Analisis de series temporales de fotogramas: al mantener el split agrupado por minuto, el modelo encaja en pipelines que procesan secuencias completas de una misma estacion de muestreo.
- Reproduccion de investigacion en pesquerias: con DOI de datos y semilla reproducible en EVREN, permite repetir el entrenamiento en estudios academicos sobre habitat de Nephrops.
- Prototipos de inspeccion remota: integrable en scripts que evalúan grandes volumenes de imagenes archivadas para priorizar estaciones o fotogramas a revisar.
- Evaluacion por clase en tareas de control de calidad de anotaciones: la tabla de AP por clase del autor permite detectar clases mal anotadas o infrarrepresentadas antes de reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validacion de `berkimren/nephrops-burrow-detection-yolo`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,33098 (33,1 %) |
| box mAP@50-95 | 0,13563 (13,6 %) |
| Precision | 28,7 % |
| Recall | 35,8 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| `crab_burrow` | 87,0 % | 88,4 % | 76,7 % |
| `prawn_burrow` | 48,4 % | 51,4 % | 54,8 % |
| `small_prawn_burrow` | 7,8 % | 10,5 % | 18,2 % |
| `gatekept_burrow` | 5,3 % | 0,0 % | 0,0 % |
| `closed_burrow` | 4,5 % | 8,6 % | 25,0 % |

No se han publicado resultados de benchmarks de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un detector YOLO de tamano small a 640 px el consumo tipico es reducido, pero el dato no figura en la informacion proporcionada.
- GPU recomendadas: el autor indica que el entrenamiento se hizo en 1 GPU durante hasta 100 epocas, sin especificar modelo; no consta hardware recomendado de produccion.
- Encaje en GPU de consumo: no confirmado por documentacion; el tamano small de la familia YOLO sugiere que es viable en tarjetas de consumo, pero no consta verificacion en la model card.
- Opciones de despliegue: Ultralytics (`ultralytics.YOLO` sobre el archivo `best.pt`); otras opciones de exportacion o servidores de inferencia no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros detectores ni resultados de modelos alternativos sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Rendimiento bajo de forma explicita: el autor indica que las puntuaciones son bajas y que debe considerarse una linea base, no un detector finalizado.
- Clases practicamente no resueltas: `gatekept_burrow` (AP@50 5,3 %, precision y recall 0,0 %) y `closed_burrow` (AP@50 4,5 %) no son utilizables en produccion; `small_prawn_burrow` con 7,8 % tambien es insuficiente.
- Clases desbalanceadas: `small_prawn_burrow` y `closed_burrow` tienen pocas cajas (548 y 173) frente a `prawn_burrow` (872); `crab_burrow` con solo 82 cajas alcanza 87 % de AP@50, mientras `gatekept_burrow` con 79 queda en 5,3 %.
- Anotaciones incompletas: el autor reconoce que no todas las madrigueras estan etiquetadas, lo que subestima las metricas y limita el aprendizaje de clases raras.
- Calidad de imagen: cambios de exposicion y ruido de moteado en las fuentes, y ausencia de versiones sin procesar en el archivo, lo que complica evaluar el efecto de preprocesados.
- Sesgo de dominio: datos limitados a campanas de TV submarina en Irlanda; no hay evidencia de generalizacion a otras zonas, profundidades, camaras o especies.
- Riesgo de falsos positivos y negativos por la precision (28,7 %) y el recall (35,8 %) globales; cualquier uso de conteo debe validarse manualmente.
- Licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del conjunto.
- No se documentan cuantizaciones ni formatos exportados, por lo que el despliegue en entornos restringidos exigiria trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/nephrops-burrow-detection-yolo26s-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/nephrops-burrow-detection-yolo
- DOI del conjunto de datos: https://doi.org/10.5281/zenodo.13987958
- Ficha de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/deniz-tabaninda-norvec-istakozu-yuvasi-tespit-yolo26s
