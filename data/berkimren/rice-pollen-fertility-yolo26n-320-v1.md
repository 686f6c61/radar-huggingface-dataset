# berkimren/rice-pollen-fertility-yolo26n-320-v1

## Resumen
`rice-pollen-fertility-yolo26n-320-v1` es un modelo de deteccion de objetos publicado por el usuario de Hugging Face `berkimren`, basado en YOLO26N (Ultralytics) y entrenado para localizar y clasificar polen de arroz en imagenes de microscopia de campo brillante. Forma parte del conjunto GeoPollen-YOLO, orientado a tareas de fitomejoramiento y analisis de fertilidad del polen con cuatro clases: fertile, round_sterile, stain_sterile y typical_sterile.

Se trata de un baseline de la familia YOLO26N, resuelto a 320 px de entrada, inicializado desde pesos preentrenados en COCO y entrenado durante un maximo de 1 epoca sobre un conjunto de 100 imagenes (80 de entrenamiento y 20 de validacion) y 17.804 cajas anotadas. El modelo no esta pensado para produccion: su propia model card advierte de que no aprendio un detector utilizable.

La relevancia es sobre todo metodologica: documenta de forma transparente un experimento fallido (run de 1 epoca) con un modelo compacto de la familia YOLO26 y sirve como punto de partida reproducible para reintentar el entrenamiento con mas epocas y el dataset completo. Al tratarse de un repo minimo (0.0 GB, 0 descargas y 0 likes en el momento de la consulta), su valor practico actual es casi nulo fuera de la reproducibilidad experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (familia YOLO26 de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, deteccion de objetos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (salida de deteccion; nombres de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, libreria Ultralytics) |

## Arquitectura y entrenamiento
Arquitectura de detector de objetos de una sola etapa de la familia YOLO26, en variante N (nano). La model card indica que parte de pesos preentrenados en COCO, que se entrena a 320 px de resolucion y con un maximo de 1 epoca en una sola GPU. No se detallan hiperparametros, augmentations ni tamano de lote en la informacion disponible.

El dataset de entrenamiento es `berkimren/rice-pollen-fertility-yolo` (CC BY 4.0, DOI 10.5281/zenodo.21766564, GeoPollen-YOLO v1.0): 100 imagenes (81 de 1280x960 y 19 de 5480x3648), 17.804 cajas y 4 clases (fertile, typical_sterile, stain_sterile, round_sterile), con el split fijo fold0 de 80 train / 20 val. El entrenamiento se ejecuto en la plataforma EVREN. No se menciona uso de RLHF/DPO ni aprendizaje por refuerzo, algo esperable en un detector supervisado. El resultado es un modelo que no converge: zero en todas las metricas.

## Capacidades
- Deteccion de objetos en imagenes de microscopia de campo brillante (polen de arroz), en principio con cuatro clases: fertile, round_sterile, stain_sterile y typical_sterile.
- Entrada de imagen a 320 px con pipeline estandar de Ultralytics (`YOLO(...).predict(..., imgsz=320)`).
- Integracion directa con la libreria `ultralytics` y descarga via `huggingface_hub`.
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales como thinking, vision adicional o audio.
- **Advertencia critica:** segun la propia model card, el modelo no aprendio un detector utilizable y no debe usarse para inferencia real.

## Casos de uso
- Reproducibilidad de experimentos: el modelo sirve como referencia exacta del setup (YOLO26N, 320 px, 1 epoca, 80/20) para comparar cuando se repita el entrenamiento con mas epocas sobre el mismo dataset.
- Benchmark interno de fitomejoramiento: como linea base minima (0 de mAP) contra la que medir mejoras en futuras versiones del detector de fertilidad de polen.
- Documentacion metodologica: publicacion transparente de un run fallido, util en articulos sobre practicas de reporte de resultados negativos en vision por computador.
- Prototipado de pipelines con Ultralytics: validar la fabrica de carga de pesos desde Hugging Face (`hf_hub_download`) y el flujo `predict` en entornos de desarrollo, aunque no las predicciones en si.
- Pruebas de integracion de infraestructura: verificar despliegues de Ultralytics/YOLO en CPU o GPU con un checkpoint pequeno y formato `.pt` antes de integrar checkpoints reales.
- Docencia y formacion: ejemplo de como se presenta un modelo de deteccion con `model-index`, metricas por clase y advertencias de uso en una model card, aunque el modelo no produzca detecciones utiles.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` y en la tabla de validacion de la model card (dataset: rice pollen fertility detection in brightfield microscopy, GeoPollen-YOLO, 4 clases). No estan verificados.

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.0 |
| box mAP@50-95 | 0.0 |
| Precision | 0.0% |
| Recall | 0.0% |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| fertile | - | 0.0% | 0.0% |
| round_sterile | - | 0.0% | 0.0% |
| stain_sterile | - | 0.0% | 0.0% |
| typical_sterile | - | 0.0% | 0.0% |

## Requisitos de hardware
- Por tamano (variante nano, 320 px), la inferencia cabe en practicamente cualquier GPU consumer reciente (por ejemplo, una RTX 3060/4090) e incluso en CPU; sin embargo, no se aportan cifras de VRAM concretas en la informacion disponible.
- GPU recomendadas: no aplica, al no existir un caso de produccion valido; para reentrenar se espera suficiente con una GPU unica, dado que el autor lo hizo en 1 GPU.
- Despliegue: soportado via `ultralytics` (formato `.pt`), y potencialmente exportable a formatos admitidos por Ultralytics (ONNX, TensorRT, etc.), aunque no se incluyen conversiones publicadas. `vLLM`, `llama.cpp` y `Ollama` no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos del dataset | Licencia | Rendimiento reportado |
|---|---|---|---|---|
| rice-pollen-fertility-yolo26n-320-v1 | YOLO26N, 1 epoca | GeoPollen-YOLO, 80/20, 17.804 cajas | AGPL-3.0 | mAP@50 = 0.0, mAP@50-95 = 0.0 |
| Otros modelos GeoPollen-YOLO del mismo autor | no disponible | mismo dataset | no disponible | no disponible |
| Otros detectores polen/agricultura | no disponible | no disponible | no disponible | no disponible |

No hay otros modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias
- El propio autor declara que el modelo no aprendio un detector utilizable (todas las metricas a 0.0) y advierte explicitamente: no usarlo para predicciones.
- Entrenado durante solo 1 epoca con 80 imagenes de train: insuficiente para converger y con alto riesgo de sobreajuste o colapso.
- No se dispone de datos sobre sesgos, alucinacion ni cobertura linguistica; al ser un detector de vision, el riesgo se centra en falsos positivos/negativos, aunque en este checkpoint todo saque 0.
- La licencia de pesos es **AGPL-3.0** por derivar de Ultralytics YOLO; el uso comercial requiere una licencia enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0 y exige citar a los autores segun la model card (`Viking (2026), GeoPollen-YOLO, Zenodo, DOI 10.5281/zenodo.21766564`).
- No se han publicado pesos acreditados mas alla de `best.pt`, ni exportaciones, ni recomendaciones de cuantizacion o despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/rice-pollen-fertility-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/rice-pollen-fertility-yolo
- DOI Zenodo del dataset: https://doi.org/10.5281/zenodo.21766564
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/pirinc-poleni-fertilite-tespiti-mikroskopi-geopollen-yolo-4-sinif-cc-by-40-yolo26n
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
