# berkimren/kiwi-flower-female-male-yolo11s-640-v1

## Resumen

`kiwi-flower-female-male-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S, entrenado por el usuario berkimren para localizar flores de kiwi (Actinidia) y clasificarlas en dos clases: femenina (`actinidia_female`) y masculina (`actinidia_male`). El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una unica GPU sobre la plataforma EVREN.

El problema que aborda es la polinizacion asistida en cultivos de kiwi: distinguir el sexo de la flor determina la relacion entre plantas macho y hembra, la programacion de la polinizacion y el manejo del huerto. El modelo reporta un mAP@50 de 0,985 y un mAP@50-95 de 0,818 sobre su conjunto de validacion de 111 imagenes, con precision global del 94,7 % y recall del 95,5 %.

Su relevancia es practica y acotada: es un punto de partida ligero (variante S de YOLO11, 640 px) para pipelines de vision en agricultura, no un modelo de proposito general. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta parametros, contexto ni idiomas por tratarse de un modelo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S (detector de objetos de una etapa, CNN) |
| Parametros totales | no disponible (variante S de YOLO11; el autor no declara cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolucion de entrada 640 px |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en formato Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics PyTorch) |
| Tarea | object-detection |
| Numero de clases | 2 (`actinidia_female`, `actinidia_male`) |
| Tamano del repo | 0.0 GB (segun Hugging Face) |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 en su variante pequena (S), una arquitectura convolucional de una sola etapa que produce cajas delimitadoras y etiquetas de clase directamente en una pasada. El autor indica que el entrenamiento parte de pesos preentrenados en COCO, con entrada de 640 px, hasta 100 epocas y una sola GPU, ejecutado en la plataforma EVREN. No se documenta en la informacion disponible el uso de tecnicas como aumento de datos, perdida especifica, decodificacion especulativa ni atencion lineal; YOLO11 incorpora mejoras de bloque respecto a YOLOv8, pero la model card no detalla configuracion de hiperparametros.

El conjunto de datos es `berkimren/kiwi-flower-female-male-yolo` (CC BY 4.0), derivado del dataset de Zenodo con DOI 10.5281/zenodo.13692223 (flores de Actinidia chinensis cv. 'Hayward', 2024). El split se genero de forma aleatoria con semilla 70/20/10: 389 imagenes de entrenamiento, 111 de validacion y 56 de test. El archivo original contiene 5 imagenes duplicadas en train, que se eliminaron en EVREN dejando 551 imagenes. Dos caveats relevantes del propio autor: todas las imagenes provienen de un unico huerto y un unico dia, y las flores masculinas representan solo alrededor del 11 % de las cajas anotadas, lo que introduce desbalance de clases.

## Capacidades

- Deteccion de flores de kiwi en imagenes con cajas delimitadoras y clase asociada (femenina o masculina).
- Clasificacion binaria de sexo floral integrada en la deteccion (dos clases en un unico pase).
- Inferencia a 640 px con la API de Ultralytics (`model.predict("image.jpg", imgsz=640)`).
- Ejecucion en una unica GPU durante el entrenamiento y en hardware modesto para inferencia.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.
- No hay modo de razonamiento ni etiquetas think en la documentacion.

## Casos de uso

- Conteo y clasificacion de flores en campo: a partir de fotografias capturadas con dron o camara de mano, el modelo localiza cada flor y la etiqueta como femenina o masculina, permitiendo estimar la proporcion de flores de cada sexo por parcela.
- Planificacion de polinizacion asistida: la proporcion de flores masculinas frente a femeninas determina la cantidad de polen y el calendario de polinizacion; el detector aporta el conteo base por imagen o por vuelo.
- Monitorizacion fenologica: procesar series temporales de imagenes del mismo huerto para seguir la apertura floral y el pico de floracion por sexo.
- Inventario de plantas macho: al detectar flores masculinas (clase minoritaria, ~11 % de las cajas), el modelo sirve para localizar y contar plantas macho dentro de la parcela.
- Automatizacion de cuadernos de campo: integrar el detector en una aplicacion movil o web que suba imagenes y devuelva cajas y conteos, reduciendo la anotacion manual.
- Investigacion agronomica: generar automaticamente conteos y anotaciones sobre lotes de imagenes para estudios de cuajado, comparando la densidad floral con la produccion posterior.
- Preetiquetado para nuevos datasets: usar las predicciones del modelo como punto de partida en herramientas de anotacion para acelerar el etiquetado de imagenes de otros huertos o campanas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por terceros):

| Metrica | Valor | Ambito |
|---|---|---|
| box mAP@50 | 0,98498 | Global, validacion |
| box mAP@50-95 | 0,81822 | Global, validacion |
| Precision | 94,7 % | Global, validacion |
| Recall | 95,5 % | Global, validacion |
| AP@50 `actinidia_female` | 99,0 % | Clase femenina |
| AP@50 `actinidia_male` | 98,0 % | Clase masculina |
| Precision `actinidia_female` | 95,0 % | Clase femenina |
| Recall `actinidia_female` | 98,3 % | Clase femenina |
| Precision `actinidia_male` | 94,4 % | Clase masculina |
| Recall `actinidia_male` | 92,7 % | Clase masculina |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por ser una variante S de YOLO11 a 640 px, es un modelo pequeno que en la practica cabe en GPUs de consumo, pero el autor no publica cifras.
- GPU recomendadas: el autor solo indica que el entrenamiento se realizo en 1 GPU (modelo no especificado). Para inferencia, cualquier GPU consumer reciente es suficiente segun el tamano de la variante S; no se detallan modelos concretos.
- Cabe en GPU consumer: si, por la variante S y la resolucion de 640 px; no se especifican modelos exactos.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt` con `YOLO(...)`), exportacion a formatos de Ultralytics (ONNX, TensorRT, etc. son habituales en la libreria, aunque no la documenta la model card). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiwi-flower-female-male-yolo11s-640-v1 | no disponible (variante S) | 640 px | 0,985 | AGPL-3.0 | Hugging Face, Ultralytics |
| Otros detectores YOLO11 (variantes n/m/l/x) | no disponibles en la informacion | 640 px | no disponible | AGPL-3.0 / Enterprise | repositorio Ultralytics |
| Detectores especializados en flores de kiwi | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada modelos comparables especificos para deteccion de flores de kiwi con clasificacion de sexo. La model card no publica comparaciones frente a otros detectores.

## Limitaciones y advertencias

- Sobreajuste al escenario de captura: todas las imagenes provienen de un unico huerto y un unico dia, por lo que el rendimiento fuera de esas condiciones (iluminacion, fondo, variedad, camara) es desconocido y probablemente inferior.
- Desbalance de clases: las flores masculinas representan aproximadamente el 11 % de las cajas; aunque el AP@50 de la clase masculina es 98,0 %, su recall (92,7 %) es el mas bajo de las dos clases.
- Datos duplicados: el archivo original contiene 5 imagenes duplicadas en train que se eliminaron en EVREN (551 imagenes finales), lo que puede afectar a la reproducibilidad del split 70/20/10.
- Conjunto de validacion pequeno: 111 imagenes, de una sola campana y un solo huerto; las metricas no son extrapolables sin validacion adicional.
- Riesgo de falsos positivos y negativos en condiciones de campo adversas no evaluadas: no se reportan pruebas de robustez.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Al ser un modelo de vision, no tiene capacidades linguisticas, de razonamiento ni de contexto textual; no debe presentarse como un modelo de proposito general.
- El repositorio no tiene descargas ni likes registrados y las metricas son autoinformadas (`verified: false`).
- No se documentan parametros totales, cuantizaciones disponibles ni requisitos de hardware concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/kiwi-flower-female-male-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/kiwi-flower-female-male-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.13692223
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/kivi-cicegi-cinsiyet-tespiti-disi-ve-erkek-yolo11s
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
