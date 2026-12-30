# berkimren/nephrops-burrow-detection-yolo11s-640-v1

## Resumen

`nephrops-burrow-detection-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S, entrenado por el usuario `berkimren` para localizar madrigueras de cigala (*Nephrops norvegicus*) en el fondo marino a partir de imagenes de television submarina de encuestas irlandesas. El modelo cubre cinco clases relacionadas con las madrigueras: `crab_burrow`, `prawn_burrow`, `gatekept_burrow`, `small_prawn_burrow` y `closed_burrow`.

Se trata de un baseline entrenado a 640 px durante un maximo de 100 epocas sobre un dataset de 468 fotogramas y 1.754 cajas etiquetadas, con una unica GPU. El autor lo presenta explicitamente como punto de partida, no como detector acabado: los resultados son bajos (mAP@50 de 28,52 % y mAP@50-95 de 10,65 %), con un fuerte sesgo hacia las clases mas representadas.

Es relevante ahora porque los modelos YOLO11 de Ultralytics permiten prototipar rapidamente pipelines de vision aplicada a monitorizacion pesquera y ecologia marina, y este checkpoint sirve como referencia reproducible sobre un dataset abierto (CC BY 4.0) con DOI, util para comparar futuras iteraciones (mas datos, mayor resolucion, arquitecturas mayores) en tareas de deteccion subacua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, detector tipo CNN de una etapa) |
| Parametros totales | no disponible en la informacion proporcionada (variante S de YOLO11) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplicable (deteccion de imagenes) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

YOLO11S es un detector de objetos de una sola etapa de la familia YOLO11 de Ultralytics, cargado desde pesos preentrenados en COCO y ajustado a 640 px durante hasta 100 epocas en una sola GPU. El dataset de entrenamiento proviene de un conjunto de 468 fotogramas de encuestas de television submarina en aguas de Irlanda, con 1.754 cajas en cinco clases; el autor elimino 702 filas duplicadas (el origen multiplicaba cada fotograma en tres versiones) y definio un nuevo particionado que mantiene juntos los fotogramas de un mismo minuto (346 / 66 / 56).

El entrenamiento se realizo en la plataforma EVREN. Los fotogramas de origen tienen pequenos cambios de exposicion y ruido de moteado (speckle), y no todas las madrigueras estan etiquetadas, lo que introduce ruido en las anotaciones. No se documentan tecnicas adicionales como aumento especifico, decodificacion especulativa ni instruction tuning; el procedimiento sigue el flujo estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes de fondo marino a resolucion de 640 px.
- Localizacion de cajas delimitadoras para cinco clases de madriguera: `crab_burrow`, `prawn_burrow`, `gatekept_burrow`, `small_prawn_burrow` y `closed_burrow`.
- Inferencia via Python con la libreria Ultralytics (`YOLO.predict`), incluyendo visualizacion con `results[0].show()`.
- No soporta tool calling, agentes, generacion de texto, codigo, vision generativa ni audio; es exclusivamente un modelo de deteccion.
- No hay capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Baseline para investigacion en deteccion de madrigueras de *Nephrops*: sirve como referencia cuantitativa al comparar arquitecturas YOLO (n/s/m/l) o resoluciones mayores sobre el mismo dataset.
- Preetiquetado asistido de nuevas grabaciones submarinas: puede generar cajas iniciales para revision humana, con la advertencia de que el recall (26,5 %) obliga a una revision exhaustiva.
- Prototipado de pipelines de analisis de encuestas de television submarina: permite integrar rapidamente Ultralytics sobre el dataset abierto (DOI 10.5281/zenodo.13987958) para validar el flujo end-to-end.
- Docencia y demostracion de vision por computador aplicada a ciencias marinas: el modelo es ligero y se ejecuta en Python con unas pocas lineas.
- Estudio de clases minoritarias y desequilibrio: el desglose por clase revela el colapso de las clases con menos cajas (`small_prawn_burrow` AP@50 4,4 %; `closed_burrow` 3,0 %), util para disenar experimentos de oversampling o reweighting.
- Punto de partida para fine-tuning posterior: sus pesos pueden reutilizarse como inicializacion en datasets ampliados o corregidos de encuestas submarinas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset `berkimren/nephrops-burrow-detection-yolo`:

| Metrica | Caja |
|---|---|
| mAP@50 | 28,52 % |
| mAP@50-95 | 10,65 % |
| Precision | 33,0 % |
| Recall | 26,5 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| crab_burrow | 70,2 % | 46,7 % | 70,0 % |
| prawn_burrow | 41,5 % | 33,0 % | 71,3 % |
| gatekept_burrow | 10,6 % | 5,3 % | 40,0 % |
| small_prawn_burrow | 4,4 % | 6,0 % | 24,7 % |
| closed_burrow | 3,0 % | 2,2 % | 31,2 % |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de la variante S de YOLO11 y la resolucion de 640 px, la inferencia deberia caber en GPUs consumer de gama media, pero no se aporta medicion concreta.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una unica GPU (modelo no especificado).
- Cabe en GPU consumer: no hay dato explicito, aunque el tamano del checkpoint es reducido (repo de 0,0 GB).
- Opciones de despliegue: la model card solo documenta inferencia via `huggingface_hub` + Ultralytics (`best.pt`). No se mencionan exportaciones a ONNX, TensorRT, GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables especificos para deteccion de madrigueras de *Nephrops*. Como referencia general de la familia:

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nephrops-burrow-detection-yolo11s-640-v1 | no disponible (YOLO11S) | no aplica; 640 px | mAP@50 28,52 %; mAP@50-95 10,65 % (declarado) | AGPL-3.0 | Hugging Face (berkimren) |
| YOLO11S preentrenado en COCO (Ultralytics) | no disponible en esta ficha | 640 px | no disponible en esta ficha | AGPL-3.0 | Ultralytics / GitHub |
| Otros detectores YOLO11 ajustados a tareas subacuaticas | no disponible | no disponible | no disponible | AGPL-3.0 | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo global: mAP@50 de 28,52 % y mAP@50-95 de 10,65 %; el autor advierte explicitamente de que no es un detector acabado.
- Colapso en clases minoritarias: `closed_burrow` (3,0 % AP@50) y `small_prawn_burrow` (4,4 %) son practicamente inutilizables; `gatekept_burrow` tambien queda muy bajo (10,6 %).
- Etiquetado incompleto: no todas las madrigueras del dataset estan anotadas, lo que genera falsos negativos en entrenamiento y evaluacion.
- Dominio estrecho: entrenado sobre 468 fotogramas de encuestas irlandesas con cambios de exposicion y ruido de moteado; no hay datos sobre generalizacion a otras camaras, profundidades, regiones o condiciones de visibilidad.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics.
- Datos bajo CC BY 4.0: es obligatorio citar al autor del dataset (Melvin, E., 2024, DOI 10.5281/zenodo.13987958).
- Sin validacion independiente: las metricas del model-index figuran como `verified: false`.
- No adecuado para uso operativo en evaluacion de stocks pesqueros sin una nueva iteracion de entrenamiento y validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/nephrops-burrow-detection-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/nephrops-burrow-detection-yolo
- Dataset original (Zenodo, DOI): https://doi.org/10.5281/zenodo.13987958
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/deniz-tabaninda-norvec-istakozu-yuvasi-tespit-yolo11s
