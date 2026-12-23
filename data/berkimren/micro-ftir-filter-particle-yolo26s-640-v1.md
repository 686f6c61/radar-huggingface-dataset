# berkimren/micro-ftir-filter-particle-yolo26s-640-v1

## Resumen

`micro-ftir-filter-particle-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para localizar particulas (microplasticos) sobre imagenes de filtros captadas con microscopia micro-FTIR. El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una unica GPU, resolviendo una tarea de deteccion de una sola clase (`particle`) sobre un dominio cientifico muy especifico.

La relevancia practica del modelo radica en que automatiza el conteo y la localizacion de particulas en filtros, un paso habitual en flujos de analisis de microplasticos que, de otro modo, requiere revision manual. El modelo reporta un mAP@50 del 58,4 % y un mAP@50-95 del 29,6 % sobre el conjunto de validacion del dataset asociado, con una precision del 71,3 % y un recall del 54,1 %, lo que lo situa como una linea base razonable pero mejorable para este dominio.

Se distribuye como un unico archivo de pesos `best.pt` en formato Ultralytics/PyTorch, con licencia AGPL-3.0, y esta pensado para integrarse en pipelines de vision por computador mediante la libreria `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch / Ultralytics (`best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, una red de deteccion de objetos de una etapa (single-stage) de la familia YOLO. Se inicializa desde pesos preentrenados en COCO y se ajusta para la deteccion de una unica clase (`particle`) sobre imagenes de filtros micro-FTIR a una resolucion de entrada de 640 px, durante un maximo de 100 epocas en una sola GPU. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal, etc.) ni detalles sobre funciones de perdida o estrategias de aumento de datos.

El entrenamiento se realizo sobre el dataset `berkimren/micro-ftir-filter-particle-yolo` (CC BY 4.0, DOI 10.5281/zenodo.10839527), compuesto por 1.368 recortes (tiles) de aproximadamente 256x256 px con 32.943 cajas anotadas, de los cuales 23 tiles estan vacios. El dataset original no tenia particion, por lo que se aplico un split aleatorio 80/10/10 (1.095 / 137 / 136, semilla 42) y se eliminaron 863 cajas de tamano cero. Las anotaciones se ofrecen como cajas porque 12.001 de los poligonos originales son rectangulos simples. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos de una sola clase (`particle`) en imagenes de filtros micro-FTIR.
- Localizacion mediante cajas delimitadoras (bounding boxes) a resolucion de entrada de 640 px.
- Inferencia sobre imagenes individuales o lotes mediante la API de `ultralytics` (`model.predict`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingue.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Conteo automatizado de particulas en filtros: el modelo localiza cada particula con una caja y permite contar el numero total por imagen, sustituyendo la revision manual en campanas de monitorizacion de microplasticos.
- Analisis de microplasticos en laboratorio: integrado en un pipeline de microscopia micro-FTIR, el modelo prelocaliza particulas para que el espectrometro las analice, reduciendo el tiempo de barrido.
- Control de calidad en muestras ambientales: permite comparar imagenes de filtros antes y despues de un tratamiento y detectar cambios en la densidad de particulas.
- Procesamiento por lotes de campanas de muestreo: al ejecutarse con `ultralytics`, puede procesar cientos de imagenes en un servidor con GPU y generar recuentos agregados.
- Herramienta de anotacion asistida: las detecciones del modelo pueden precargarse en un etiquetador para acelerar la creacion de nuevos conjuntos de datos en dominios similares.
- Investigacion en ciencia ambiental: linea base reproducible (pesos, dataset y split documentados) para comparar mejoras en deteccion de particulas sobre filtros.
- Integracion en cuadros de mando de monitorizacion: exportar las detecciones a formato estructurado (JSON/CSV) para alimentar paneles de seguimiento de contaminacion por microplasticos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,58407 (58,4 %) |
| box mAP@50-95 | 0,29638 (29,6 %) |
| Precision | 71,3 % |
| Recall | 54,1 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| particle | 58,5 % | 71,5 % | 54,0 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante small de YOLO a 640 px, es previsible que quepa en GPUs de consumo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en una unica GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion, aunque por el tamano de la variante (small) es plausible en tarjetas tipo RTX 3060 o superiores.
- Opciones de despliegue: libreria `ultralytics` (PyTorch); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencias de la misma familia podrian considerarse otras variantes de YOLO (por ejemplo, YOLO26N, YOLO26M o versiones anteriores de YOLO) entrenadas sobre el mismo dataset, pero no se aportan datos que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micro-ftir-filter-particle-yolo26s-640-v1 | no disponible | no aplica (vision) | mAP@50 58,4 % | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO sobre el mismo dataset | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | no disponible |

## Limitaciones y advertencias

- El recall es del 54,1 %, lo que implica que aproximadamente la mitad de las particulas presentes pueden no detectarse; no es adecuado para aplicaciones que exijan exhaustividad sin revision humana.
- El modelo esta entrenado para una unica clase (`particle`) y para imagenes de filtros micro-FTIR; no generaliza a otros dominios ni a otras clases sin reentrenamiento.
- El dataset de entrenamiento es pequeno (1.368 tiles, 1.095 de entrenamiento) y el split es aleatorio, no estratificado por muestra; existe riesgo de sobreajuste y de que las metricas no reflejen el rendimiento en nuevos lotes de filtros.
- Las metricas declaradas no estan verificadas (`verified: false` en el model-index).
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics; el uso en productos o servicios cerrados puede verse afectado por las obligaciones de la AGPL.
- Los datos de entrenamiento son CC BY 4.0 y requieren citar a los autores del dataset (Schowing, T., 2024, Zenodo, DOI 10.5281/zenodo.10839527).
- No se documentan sesgos especificos, pero el rendimiento puede variar segun el microscopio, la iluminacion y el tipo de filtro empleados.
- No se documentan cuantizaciones ni exportaciones a formatos de despliegue en produccion, lo que limita su uso en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/micro-ftir-filter-particle-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/micro-ftir-filter-particle-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.10839527
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/mikro-ftir-filtre-goruntulerinde-parcacik-tes-yolo26s
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
