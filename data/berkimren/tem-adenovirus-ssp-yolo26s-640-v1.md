# berkimren/tem-adenovirus-ssp-yolo26s-640-v1

## Resumen

`tem-adenovirus-ssp-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para localizar particulas de adenovirus en recortes de microscopia electronica de transmision (TEM). El modelo resuelve una tarea de vision por computador muy especifica del ambito de la virologia: la deteccion automatizada de particulas virales en imagenes de microscopia, con una unica clase (`adenovirus`).

Se ha entrenado a partir de pesos preentrenados en COCO, a una resolucion de entrada de 640 px y durante un maximo de 100 epocas en una sola GPU. El conjunto de datos empleado es `berkimren/tem-adenovirus-ssp-yolo`, derivado de la clase adenovirus del TEM Virus Dataset (Matuszewski & Sintorn, 2021) mediante la herramienta SSP, con 145 parches y 327 cajas anotadas.

Su relevancia es acotada pero clara: es un baseline reproducible y ligero (variante "s" de YOLO26) para una tarea de conteo y localizacion de particulas virales, con metricas declaradas por el autor (mAP@50 de 0,974 y mAP@50-95 de 0,743) y licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (formato Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO26S de Ultralytics, una arquitectura CNN de una etapa que predice cajas delimitadoras y clases en un unico pase de la red. Se partio de pesos preentrenados en COCO y se ajusto (fine-tuning) sobre el conjunto de datos de particulas de adenovirus en imagenes TEM, con resolucion de entrada de 640 px y hasta 100 epocas de entrenamiento en una unica GPU.

El conjunto de entrenamiento consta de 145 parches con 327 cajas, generados con la herramienta SSP a partir de la clase adenovirus del TEM Virus Dataset. Se mantuvo el split de origen (87 / 26 / 32) y se verifico que los parches procedentes de una misma imagen fuente no cruzaran entre splits, evitando fugas de datos. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos de una unica clase: localizacion de particulas de adenovirus en imagenes TEM.
- Prediccion de cajas delimitadoras con puntuacion de confianza por deteccion.
- Inferencia sobre imagenes a 640 px mediante la libreria Ultralytics.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades linguisticas.
- No dispone de soporte de tool calling ni de agentes.
- No dispone de vision generalista ni de modo de razonamiento; su dominio es exclusivamente la deteccion de particulas virales en microscopia electronica.

## Casos de uso

- Conteo automatizado de particulas virales: el modelo puede procesar lotes de imagenes TEM y contar adenovirus detectados con Precision 97,7% y Recall 92,8%, sustituyendo el conteo manual en estudios de virologia.
- Control de calidad en preparaciones de microscopia: integrado en un pipeline de analisis de imagenes para verificar densidad y distribucion de particulas en muestras.
- Investigacion academica en virologia: como baseline reproducible para comparar tecnicas de deteccion de particulas en imagenes TEM, gracias a su entrenamiento documentado y al dataset publico CC BY 4.0.
- Etiquetado asistido: uso del modelo para pre-anotar cajas candidatas sobre nuevas imagenes TEM, que luego un experto revisa y corrige, acelerando la creacion de conjuntos de datos.
- Analisis de series temporales de muestras: procesar imagenes capturadas en distintos momentos de un experimento para cuantificar cambios en la concentracion de particulas.
- Integracion en herramientas de analisis de imagen cientifica: al ser un modelo Ultralytics en formato `.pt`, puede cargarse con `YOLO(...)` y ejecutarse sobre imagenes individuales o lotes con `model.predict("image.jpg", imgsz=640)`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,97396 (97,4%) |
| box mAP@50-95 | 0,743 (74,3%) |
| Precision | 97,7% |
| Recall | 92,8% |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| adenovirus | 97,4% | 97,7% | 92,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo YOLO26S de 640 px, es un modelo ligero apto para GPU de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en 1 GPU en la plataforma EVREN, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: si, al tratarse de la variante "s" (small) de YOLO26 a 640 px, es esperable que quepa en GPU de gama media, aunque no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: libreria Ultralytics (carga del archivo `best.pt` con `YOLO`); no se documentan exportaciones a otros formatos (ONNX, TensorRT, etc.) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo se presenta como un baseline YOLO26S; no se dispone de metricas de alternativas en el mismo conjunto de datos para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: solo detecta la clase `adenovirus` en imagenes TEM; no es un detector generalista.
- Conjunto de datos pequeno (145 parches, 327 cajas), lo que limita la generalizacion a otras condiciones de microscopia o a otras especies virales.
- Riesgo de falsos positivos y negativos en imagenes con ruido, artefactos de tincion o particulas con morfologia atipica; el Recall declarado (92,8%) implica que aproximadamente un 7% de particulas pueden no detectarse.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que su uso requiere citar a los autores del dataset (Rukundo, 2026).
- Las metricas son declaradas por el autor y no han sido verificadas de forma independiente (`verified: false` en el model-index).
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/tem-adenovirus-ssp-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/tem-adenovirus-ssp-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23402752
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/adenovirus-tem-yolo26s
