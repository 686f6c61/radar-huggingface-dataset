# berkimren/sard-search-and-rescue-yolo26s-640-v1

## Resumen

`berkimren/sard-search-and-rescue-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S (variante small) entrenado por el usuario berkimren para deteccion de personas y clasificacion de su postura en imagenes aereas captadas por UAV en escenarios de busqueda y rescate (SARD). Resuelve la tarea de localizar y clasificar a personas en seis categorias de postura: standing, lying, walking, sitting, running y undefined, lo que permite priorizar a victimas tumbadas o con postura incierta.

El modelo se entrena desde pesos preentrenados en COCO a una resolucion de 640 px, durante un maximo de 100 epocas y en una unica GPU, y se publica como checkpoint `best.pt` utilizable con la libreria Ultralytics. Su relevancia radica en que aplica una arquitectura YOLO de generacion reciente (YOLO26) a un caso operativo concreto (drones de rescate) sobre un dataset publico especifico, con metricas declaradas por el autor: mAP@50 de 0,49665 y mAP@50-95 de 0,27607.

El modelo se publica bajo licencia AGPL-3.0 por derivar de Ultralytics YOLO, y los datos de entrenamiento (SARD) estan bajo CC BY 4.0. Los pesos ocupan practicamente 0 GB en el repositorio (cabecera de deteccion ligera, sin pesos LLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red de deteccion de objetos tipo detector de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint `best.pt` en punto flotante; no se documentan variantes int8/FP16 exportadas) |
| Idiomas soportados | no aplica (visión por computador, sin salida de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa con cabecera de cajas delimitadoras. El entrenamiento parte de pesos preentrenados en COCO y se ajusta sobre el dataset SARD (Person and posture detection for search and rescue in UAV images) a 640 px durante hasta 100 epocas en una sola GPU, ejecutado en la plataforma EVREN.

El dataset SARD contiene 1.981 fotogramas de 1920x1080 px con 6.532 cajas etiquetadas: standing (1.896), lying (1.591), walking (1.303), undefined (1.039), sitting (624) y running (79). Las victimas son interpretadas por actores; la clase undefined agrupa personas con postura poco clara. No se incluyen las copias sinteticas con niebla, nieve y desenfoque del dataset original. El particionado se rehizo manteniendo juntos bloques de 25 fotogramas consecutivos y fotogramas casi identicos (1.393 / 308 / 280), aunque las mismas localizaciones pueden aparecer en distintos splits. No se documenta el uso de tecnicas de RLHF, DPO ni refuerzo (no aplica a un detector).

## Capacidades

- Deteccion de cajas delimitadoras de personas en imagenes aereas de UAV a 640 px.
- Clasificacion de la postura de cada persona detectada en 6 clases (standing, lying, walking, sitting, running, undefined).
- Localizacion de victimas potenciales en escenas de busqueda y rescate, con enfasis en postura `lying` (mejor rendimiento por clase: 68,8 % AP@50).
- Inferencia con Ultralytics: `model.predict("image.jpg", imgsz=640)` y utilidades de visualizacion (`results[0].show()`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes multi-paso: es exclusivamente un modelo de vision de deteccion.
- No dispone de modo thinking, vision estructurada adicional ni audio.
- No hay capacidades multilingues por ser un detector visual.

## Casos de uso

- Misiones de busqueda y rescate con drones: el detector localiza personas y clasifica la postura, permitiendo a operadores priorizar objetivos con postura `lying` (AP@50 68,8 %) que son indicio fuerte de victima inmobilizada.
- Analisis de imagenes archivadas de vuelo UAV: procesamiento por lotes de fotogramas 1920x1080 para generar informes de detecciones y posturas, aprovechando la inferencia a 640 px.
- Integracion en pipelines de vision de UAV en tiempo real: al ser un modelo YOLO ligero (variante S) cabe en GPUs de consumo y plataformas de borde, adecuado para procesamiento a bordo o en estacion de tierra.
- Triaje visual asistido: la combinacion de clase y caja delimitadora permite generar alertas ordenadas por probabilidad y postura, para que un coordinador de rescate revise primero las detecciones de mayor interes.
- Investigacion sobre deteccion aerea: se usa como baseline YOLO26S con la misma particion de SARD para comparar nuevas arquitecturas, aumentos de datos o tecnicas de fusión multi-camara.
- Localizacion de personas en discriminaciones posturales (running, walking, standing) para estudios de comportamiento colectivo en escenas aereas, con la cautela de que `running` tiene el peor AP@50 (22,5 %).
- Integracion en herramientas de anotacion asistida: pre-etiquetado de imagenes UAV con cajas y clases de postura para acelerar la creacion de nuevos datasets SARD.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metric | Box |
|---|---|
| mAP@50 | 49,7 % (0,49665) |
| mAP@50-95 | 27,6 % (0,27607) |
| Precision | 51,1 % |
| Recall | 54,9 % |

Desglose por clase (validacion):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| lying | 68,8 % | 72,2 % | 65,8 % |
| walking | 59,8 % | 48,1 % | 75,9 % |
| undefined | 50,1 % | 48,9 % | 52,2 % |
| sitting | 45,1 % | 51,3 % | 40,5 % |
| standing | 41,7 % | 45,8 % | 47,7 % |
| running | 22,5 % | 35,6 % | 44,4 % |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Al ser un YOLO26S con resolucion de entrada 640 px y checkpoint `.pt`, la huella esperada es pequena (orden de pocos GB), pero no hay cifra publicada.
- GPUs recomendadas por modelo: no disponible en la documentacion. Por el tipo de tarea (YOLO variante small, 640 px), una RTX 3060/4060 o superior es suficiente para inferencia; no se indica una GPU concreta en la model card.
- Cabe en GPU de consumo: previsiblemente si (por ser variante S y 640 px), pero el autor no publica mediciones.
- Opciones de despliegue: Ultralytics (libreria Python, `YOLO.predict`), exportacion a los formatos soportados por Ultralytics (ONNX, TensorRT, etc., no documentada para este checkpoint); no se confirma compatibilidad con vLLM, llama.cpp u Ollama (no son motores aplicables a deteccion de objetos).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Entrenamiento: realizado en 1 GPU y en la plataforma EVREN; no se especifica el modelo de GPU.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento (mAP@50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| berkimren/sard-search-and-rescue-yolo26s-640-v1 | Deteccion de personas/postura en UAV (6 clases) | no disponible | no aplica | 49,7 % (SARD, declarado) | AGPL-3.0 | Hugging Face |
| YOLO26S (Ultralytics, preentrenado en COCO) | Deteccion general 80 clases | no disponible en la informacion proporcionada | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Paquete Ultralytics |
| Otros detectores SARD | Deteccion de personas en UAV | no disponible | no aplica | no disponible | variable | no disponible |

No se han encontrado en la informacion proporcionada resultados comparativos publicados frente a modelos alternativos sobre el mismo dataset.

## Limitaciones y advertencias

- Riesgo de alucinacion/falsos positivos: precision global de 51,1 % y recall de 54,9 %; en escenas de rescate esto implica detecciones no fiables para decisiones criticas sin revision humana.
- Clase `running` con AP@50 de 22,5 % (la mas debil) y solo 79 cajas de entrenamiento; puede no ser fiable.
- Clase `undefined` (1.039 cajas) agrupa personas con postura ambigua, lo que limita la separacion clara entre posturas.
- Sesgos de datos: las victimas son actores, con apariencia, ropa, geografia y condiciones de iluminacion no representativas de todos los escenarios reales de rescate.
- El dataset excluye las copias sinteticas con niebla, nieve y desenfoque, por lo que el modelo no esta entrenado para degradacion atmosferica.
- La particion mantiene juntos fotogramas consecutivos (bloques de 25) y casi identicos, y las mismas localizaciones pueden aparecer en distintos splits; esto puede inflar las metricas de validacion respecto a un despliegue en escenarios nunca vistos.
- Entrenamiento limitado a 100 epocas en 1 GPU y sin documentacion de hiperparametros; el rendimiento no debe considerarse saturado.
- Licencia AGPL-3.0: el uso comercial exige licencia Enterprise de Ultralytics. Cualquier integracion comercial de los pesos debe revisarse legalmente.
- Los datos de entrenamiento son CC BY 4.0; al usar el modelo debe citarse a Ivasic-Kos, M., & Sambolek, S. (2026), SARD, Zenodo, DOI 10.5281/zenodo.24034563.
- No se documentan cuantizaciones ni formatos alternativos: si se requiere despliegue en borde (ONNX/TensorRT/int8) habria que exportar y validar por cuenta propia.
- No hay informacion de idiomas porque la salida es grafica (cajas y etiquetas), no texto.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/berkimren/sard-search-and-rescue-yolo26s-640-v1
- Dataset SARD: https://huggingface.co/datasets/berkimren/sard-search-and-rescue-yolo
- DOI dataset: https://doi.org/10.5281/zenodo.24034563
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/iha-ile-arama-kurtarmada-kisi-ve-durus-tespit-yolo26s
