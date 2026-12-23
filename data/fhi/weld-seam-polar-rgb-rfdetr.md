# fhi/weld-seam-polar-rgb-rfdetr

## Resumen

`fhi/weld-seam-polar-rgb-rfdetr` es un repositorio de 17 checkpoints de segmentacion de instancias basados en RF-DETR-Seg-S, publicados por Fraunhofer Italia (usuario `fhi`) como material reproducible del articulo *Polarimetric versus RGB imaging for weld seam segmentation*. El modelo segmenta una unica clase, `Weld`, sobre imagenes de cordones de soldadura, y forma parte de un estudio comparativo entre imagen polarimetrica e imagen RGB convencional. No es un modelo de lenguaje: es un detector-segmentador de vision por computador orientado a inspeccion industrial.

La relevancia practica reside en su caracter reproducible y acotado: los 17 checkpoints cubren distintos experimentos (incluido el brazo de control RGB, segun la ruta de ejemplo `rgb_controlled/rfdetr/fold0/checkpoint_best_total.pth`), cada carpeta incluye `training_config.json` y `metrics.csv`, y el repositorio raiz contiene `runs.csv` con el experimento, umbral operativo y metricas de test de cada checkpoint. El dataset asociado (`fhi/weld-seam-polar-rgb`) y el codigo (`fraunhofer-italia/weld-seam-polar-rgb`) se publican junto al modelo, lo que permite replicar el pipeline completo de entrenamiento y evaluacion.

El modelo se distribuye bajo licencia Apache 2.0, la misma que RF-DETR, y se carga mediante la libreria `rfdetr` (version 1.8.3 en el articulo) a una resolucion de 1120 px, muy superior a los 384 px por defecto de la libreria, un detalle critico para reproducir los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg-S (detector transformer con cabecera de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de inferencia 1120 px, shape de ejemplo 1128x1128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints `.pth` (PyTorch) por carpeta de experimento; tamano total del repo 2.5 GB |
| Clases detectadas | 1 (`Weld`) |
| Libreria | `rfdetr` (ejemplo con `RFDETRSegSmall`, version citada 1.8.3) |
| Pipeline | `image-segmentation` (instance-segmentation) |
| Umbral operativo | por checkpoint, listado en `runs.csv` (ejemplo: 0.45) |

## Arquitectura y entrenamiento

RF-DETR es una familia de detectores basados en transformer (DETR con mejoras de entrenamiento y backbone tipo DINOv2 en las variantes recientes de la libreria) que anade una cabecera de mascaras para segmentacion de instancias. La variante empleada aqui es `RF-DETR-Seg-S`, la talla pequena de la familia de segmentacion. La resolucion de entrenamiento e inferencia es de 1120 px, lo que explica el tamano del repositorio (2.5 GB para 17 checkpoints) y es coherente con la necesidad de resolver cordones de soldadura estrechos y de bajo contraste.

El entrenamiento se realizo sobre el dataset `fhi/weld-seam-polar-rgb`, con una unica clase `Weld`, y los 17 checkpoints corresponden a distintos experimentos del estudio comparativo polarimetrico frente a RGB, organizados por folds (el ejemplo apunta a `fold0`). No se dispone en la informacion proporcionada del numero de imagenes del dataset, del numero de tokens o pasos de entrenamiento, ni de si se aplico aumento de datos o fine-tuning desde pesos preentrenados de RF-DETR; esos datos estan en el articulo y en los `training_config.json` de cada checkpoint, pero no en la model card. Cada experimento registra su umbral operativo y sus metricas de test en `runs.csv`, y por carpeta en `metrics.csv`.

## Capacidades

- Segmentacion de instancias de cordones de soldadura (clase unica `Weld`) sobre imagenes industriales.
- Procesamiento de imagen RGB y de imagen polarimetrica, segun el brazo experimental del checkpoint seleccionado.
- Salida con detecciones y mascaras, con umbral de confianza configurable (`threshold=0.45` en el ejemplo).
- Inferencia a resolucion configurable; el ejemplo fija `resolution=1120` y `shape=(1128, 1128)`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Inspeccion automatica de cordones de soldadura en linea de produccion: el modelo segmenta la region del cordon en cada pieza capturada y permite medir longitud, anchura y continuidad para descartar piezas fuera de tolerancia. La resolucion de 1120 px es adecuada para cordones estrechos.
- Control de calidad post-soldadura en celula robotizada: integrado en el pipeline de captura, el checkpoint con el umbral operativo de `runs.csv` genera mascaras que se comparan con la geometria nominal CAD de la union.
- Seleccion de modalidad de imagen en un proyecto de vision industrial: los 17 checkpoints permiten evaluar empiricamente si la imagen polarimetrica aporta ventaja frente a RGB en la misma tarea, usando `runs.csv` y `metrics.csv` como evidencia cuantitativa.
- Reproduccion de resultados de investigacion: el dataset, el codigo y los checkpoints publicados permiten replicar el articulo y servir de linea base para nuevos metodos de segmentacion de soldadura.
- Generacion de datos etiquetados asistida: las mascaras predichas sobre imagenes no etiquetadas pueden revisarse manualmente para ampliar el conjunto de entrenamiento.
- Deteccion de defectos geometricos derivados: a partir de la mascara segmentada se calculan metricas de forma (area, espesor, discontinuidades) que alimentan un sistema de alertas.
- Prototipado en entornos con GPU de gama media: al ser la variante `S` de RF-DETR-Seg, es viable para pruebas con una sola GPU consumer, aunque la resolucion de 1120 px incrementa el coste frente a los 384 px por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas de test por experimento estan en `runs.csv` (repositorio) y en el `metrics.csv` de cada carpeta de checkpoint, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un detector-segmentador de talla pequena a 1120 px y shape de 1128x1128, es razonable esperar un consumo de varios GB, pero no se ha publicado una cifra.
- GPU recomendadas: no disponible. Por la talla `S` del modelo, una GPU consumer de gama alta (RTX 4090, RTX 3090) deberia ser suficiente para inferencia a 1120 px; para entrenamiento se recomienda una GPU de datacenter (A100, H100) por el coste de la resolucion y del numero de folds.
- Cabe en GPU consumer: previsiblemente si en inferencia con las variantes `S`, aunque no hay medicion publicada.
- Opciones de despliegue: libreria `rfdetr` (ejemplo oficial con `RFDETRSegSmall`), exportacion a ONNX u otros formatos no documentada en la informacion disponible. No hay soporte de llama.cpp, Ollama, vLLM ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fhi/weld-seam-polar-rgb-rfdetr` (RF-DETR-Seg-S) | Segmentacion de instancias, clase `Weld` | no disponible | 1120 px | Apache 2.0 | Hugging Face (repo 2.5 GB, 17 checkpoints) |
| RF-DETR-Seg-S generico (libreria `rfdetr`) | Segmentacion de instancias COCO | no disponible | 384 px por defecto | Apache 2.0 | Libreria `rfdetr` |
| Detectores de soldadura basados en YOLO/Mask R-CNN | Deteccion/segmentacion industrial | no disponible | variable | variable (AGPL o MIT segun variante) | Multiples repositorios |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a aspectos de licencia, tarea y disponibilidad.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: una sola clase (`Weld`) y un unico tipo de escena (cordones de soldadura). No generaliza a otras tareas de vision.
- La resolucion de inferencia debe fijarse explicitamente a 1120 px; la libreria `rfdetr` usa 384 px por defecto, lo que degradaria gravemente los resultados si no se configura.
- El umbral operativo varia por checkpoint y esta documentado en `runs.csv`; usar un umbral generico puede alterar precision y recall.
- No hay informacion publicada sobre sesgos, dominios de camara, iluminacion o materiales de la pieza; el rendimiento fuera de la distribucion del dataset `fhi/weld-seam-polar-rgb` no esta caracterizado.
- Riesgo de falsos positivos y negativos en cordones de bajo contraste o con reflejos especulares; no se han publicado tasas de error por condicion.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo se distribuye sin garantias y sin soporte del autor.
- El repositorio pesa 2.5 GB por los 17 checkpoints; para produccion conviene descargar solo el checkpoint y la configuracion necesarios.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fhi/weld-seam-polar-rgb-rfdetr
- Dataset: https://huggingface.co/datasets/fhi/weld-seam-polar-rgb
- Codigo: https://github.com/fraunhofer-italia/weld-seam-polar-rgb
- Libreria RF-DETR: no disponible en la informacion proporcionada
- Articulo *Polarimetric versus RGB imaging for weld seam segmentation*: no disponible enlace directo en la informacion proporcionada
