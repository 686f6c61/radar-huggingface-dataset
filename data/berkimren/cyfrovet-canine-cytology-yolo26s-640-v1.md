# berkimren/cyfrovet-canine-cytology-yolo26s-640-v1

## Resumen

Cyfrovet-canine-cytology-yolo26s-640-v1 es un detector de objetos YOLO26S entrenado para localizar celulas tumorales en citologia cutanea canina. Lo desarrolla el usuario de Hugging Face berkimren y se distribuye con la libreria Ultralytics bajo pipeline de object-detection. Resuelve un problema concreto de vision por computador aplicada a veterinaria: la deteccion y clasificacion de tres tipos de neoplasias de celulas redondas (mastocitoma, histiocitoma y linfoma) en imagenes de microscopia de 640x480 px.

El modelo parte de pesos preentrenados en COCO y se afina durante hasta 100 epocas a 640 px sobre el dataset CyfroVet, formado por 1.220 imagenes y 28.067 cajas anotadas. Es relevante ahora porque publica una linea base reproducible con metricas detalladas por clase (mAP@50 de 84,6 % y mAP@50-95 de 56,1 %), lo que permite comparar futuros afinamientos en un dominio medico donde escasean los detectores abiertos y documentados.

El repositorio pesa 0,0 GB segun los metadatos de Hugging Face y no declara idiomas ni parametros. La licencia AGPL-3.0 y la naturaleza del dataset (uso exclusivamente de investigacion, no diagnostico) condicionan fuertemente su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; no se documentan variantesGGUF/ONNX) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`), cargable con Ultralytics `YOLO` |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26S de la familia Ultralytics, es decir, un detector de objetos de una sola etapa con backbone, cuello de agregacion de caracteristicas y cabeza de prediccion de cajas y clases. El autor indica que se parte de pesos preentrenados en COCO y se realiza un afinamiento ("baseline") a resolucion de 640 px durante hasta 100 epocas en una unica GPU. No se documentan innovaciones adicionales como decodificacion especulativa, atencion lineal ni modulos hibridos; la informacion disponible no detalla la composicion exacta de capas ni el numero de parametros.

El entrenamiento usa el dataset berkimren/cyfrovet-canine-cytology-yolo (CC BY 4.0, DOI 10.5281/zenodo.24649981), con 1.220 imagenes de 640x480 px y 28.067 cajas: linfoma (4.426), mastocitoma (13.992) e histiocitoma (9.649). Las anotaciones originales en Pascal VOC XML se convirtieron a formato YOLO, eliminando una caja de altura cero y cuatro imagenes duplicadas byte a byte. El reparto es de 856 / 183 / 181 imagenes en bloques contiguos por numero de imagen dentro de cada clase, sin informacion de paciente, de modo que un mismo paciente puede aparecer en varios splits. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de citologia cutanea canina a 640 px.
- Clasificacion en tres clases: mastocitoma, histiocitoma y linfoma.
- Localizacion mediante cajas delimitadoras con precision y recall publicados por clase.
- Inferencia via libreria Ultralytics con `model.predict("image.jpg", imgsz=640)` y visualizacion con `results[0].show()`.
- Carga directa de pesos desde Hugging Face con `hf_hub_download`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No se documentan modos de pensamiento, vision generativa, audio ni segmentacion.

## Casos de uso

- Triaje automatizado en laboratorio veterinario: precomputar detecciones sobre laminas digitalizadas para priorizar las muestras con mayor densidad de cajas de mastocitoma o linfoma antes de la revision del patologo.
- Control de calidad de anotaciones: ejecutar el modelo sobre el propio dataset CyfroVet para identificar imagenes donde las predicciones y las cajas originales discrepan y revisar esas etiquetas.
- Linea base para investigacion academica: servir de referencia reproducible (mAP@50 84,6 %) frente a la que medir detectores alternativos o estrategias de aumento de datos en el mismo dominio.
- Herramienta de asistencia en docencia veterinaria: visualizar cajas detectadas sobre imagenes de citologia para ilustrar la morfologia y localizacion de celulas tumorales en sesiones practicas.
- Automatizacion de conteo exploratorio: obtener recuentos aproximados de celulas por clase en cada campo microscopico para estudios epidemiologicos retrospectivos, siempre con validacion humana.
- Prototipado de pipelines de microscopia digital: integrar el `.pt` en scripts Ultralytics para probar adquisicion, preprocesado y visualizacion antes de escalar a un sistema completo.
- Deteccion de dominios fuera de distribucion: usar la confianza y el numero de cajas predichas como senal para marcar imagenes atipicas que requieran inspeccion manual.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el dataset CyfroVet, deteccion de celulas tumorales en citologia cutanea canina (3 clases):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,84618 (84,6 %) |
| box mAP@50-95 | 0,56102 (56,1 %) |
| Precision | 70,2 % |
| Recall | 83,3 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| mastocytoma | 86,3 % | 78,7 % | 76,3 % |
| histiocytoma | 85,0 % | 67,9 % | 90,0 % |
| lymphoma | 80,5 % | 69,9 % | 75,8 % |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; para un detector de tamano "S" a 640 px en FP32 se suele estar en el rango de 1-2 GB, pero no es un dato confirmado por el autor.
- GPU recomendadas: no especificadas. El entrenamiento se realizo en una unica GPU sin identificar el modelo concreto.
- Compatibilidad con GPU de consumo: previsible en tarjetas con 4-8 GB de VRAM (GTX 1660, RTX 3050/4060 y superiores) por el tamano "S", aunque no esta verificado en la model card.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `YOLO(...).predict()`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cyfrovet-canine-cytology-yolo26s-640-v1 | Deteccion citologia canina (3 clases) | no disponible | Imagen 640 px | mAP@50 84,6 %; mAP@50-95 56,1 % | AGPL-3.0 | Hugging Face, repo 0,0 GB |
| Otros detectores Ultralytics YOLO en el mismo dataset | no disponible | no disponible | 640 px | no disponible | AGPL-3.0 | no disponible |
| Detectores de citologia veterinaria de terceros | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos comparables con metricas publicadas en el mismo dataset.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor indica explicitamente "not for diagnosis". No debe emplearse como herramienta diagnostica ni como sustituto del patologo veterinario.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Caputa et al., 2021, DOI 10.5281/zenodo.24649981).
- Fuga potencial entre splits: al no existir informacion de paciente y usar bloques contiguos por numero de imagen, un mismo paciente puede aparecer en train, val y test, lo que puede inflar las metricas.
- Sesgos desconocidos: no se documenta la distribucion de razas, procedencia geografica, tinciones ni microscopios, por lo que el rendimiento fuera de ese dominio es incierto.
- Precision relativamente baja (70,2 % global; 67,9 % en histiocitoma): cabe esperar falsos positivos y requerira umbrales de confianza ajustados y revision humana.
- Contexto de aplicacion restringido a imagen fija de 640x480 px; no se documenta robustez a otras resoluciones o modalidades.
- Riesgo de alucinacion en el sentido de detecciones espurias: no cuantificado con curvas precision-recall completas ni analisis de dominios fuera de distribucion.
- El repositorio aparece con 0 descargas y 0 likes, sin validacion independiente de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cyfrovet-canine-cytology-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/cyfrovet-canine-cytology-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24649981
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/kopek-deri-tumoru-sitolojisinde-hucre-tespiti-yolo26s
- Referencia a citar: Caputa, J., Łukasik, D., Wielgosz, M., Karwatowski, M., Frączek, R., & Russek, P. (2021). CYFROVET: Canine Cutaneous Round Cell Neoplasms Cytology Dataset for Object Detection. Zenodo.
