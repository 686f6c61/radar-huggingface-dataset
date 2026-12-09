# FishingROV/scallop_yolo26x_lr_1280_aug

## Resumen

FishingROV/scallop_yolo26x_lr_1280_aug es un detector de objetos basado en la arquitectura YOLO26x, desarrollado por el proyecto independiente FishingROV para la identificacion de vieiras (Pecten maximus) en imagenes de video submarino. El modelo resuelve la tarea de localizar vieiras en fotogramas de sondeo de 1080p, divididos en paneles izquierdo/derecho y reescalados a 1280 px, y esta pensado como "teacher" de alta capacidad dentro de una arquitectura de dos niveles detector → clasificador.

El modelo se entrena sobre el conjunto de datos publico del estudio de vieiras de UHI Shetland y la Universidad de St Andrews (Harlow et al., 2023, 2025), derivado de sondeos de video de NatureScot y Marine Scotland. Su relevancia es acotada: el propio autor lo describe como una salida de investigacion provisional, no validada como instrumento de evaluacion de poblaciones, y advierte que las metricas anteriores se retiraron por problemas metodologicos en los conjuntos de evaluacion.

En el momento de su publicacion (junio de 2026) fue el mejor detector YOLO de paneles izquierdo/derecho del proyecto, aunque el autor indica que ya ha sido superado por modelos mas recientes aun no publicados. El repositorio ocupa 0,5 GB y acumula 125 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` y TorchScript; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos y codigo); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch con pickle), TorchScript; el autor recomienda cargar solo desde el repositorio oficial |
| Tamano de entrada | 1280 px (paneles izquierdo/derecho) |
| Clases | 1 (vieira) |
| Paneles de entrenamiento | 17.241 (aumentados) |
| Paneles de validacion | 1.376 |
| Dataset fuente | `DS-LR1280-v1-aug` |
| Epoca canonica | 50 (mejor fitness) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26x de Ultralytics, un detector de una sola etapa de la familia YOLO. Se entrena sobre paneles de 1280 px obtenidos al dividir fotogramas de sondeo de 1080p en mitades izquierda y derecha, con etiquetas convertidas a formato YOLO. El conjunto de entrenamiento consta de 17.241 paneles aumentados y 1.376 paneles de validacion, procedentes del dataset `DS-LR1280-v1-aug`.

El autor no documenta el numero de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector de vision). La innovacion principal es el patron de dos niveles: este detector genera regiones de interes que se recortan y se pasan a un clasificador SwinV2 en el servidor GPU (RTX 3090), mientras que el nivel "Aura" en dispositivo usa un detector scout mas ligero con clasificador MobileNetV2. El pipeline completo, segun el autor, aun no ha sido validado.

## Capacidades

- Deteccion de objetos de una sola clase (vieira) en imagenes submarinas de sondeo.
- Localizacion de vieiras en paneles de 1280 px procedentes de fotogramas de 1080p.
- Generacion de regiones de interes para alimentar un clasificador posterior (SwinV2 en el nivel servidor).
- Uso como teacher de pseudo-etiquetado y auto-anotacion para arrancar datos de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un detector de vision, no un modelo de lenguaje).
- No dispone de capacidades multilingues ni de modo de razonamiento.
- No dispone de vision generativa ni de audio; su unica modalidad de entrada es imagen.

## Casos de uso

- Deteccion de vieiras en sondeos de video submarino: el modelo localiza vieiras en fotogramas de 1080p divididos en paneles de 1280 px, adecuado para procesar grandes volumentes de metraje de arrastre o ROV en modo offline.
- Generacion de regiones de interes para clasificacion: en el pipeline del autor, el detector recorta las detecciones y las pasa a un clasificador SwinV2 en una RTX 3090, lo que permite separar la tarea de localizacion de la de clasificacion fina.
- Pseudo-etiquetado y auto-anotacion: sirve como teacher para generar etiquetas preliminares sobre nuevos fotogramas y arrancar el entrenamiento de modelos mas ligeros o de nuevas estaciones.
- Investigacion en biologia marina: util para estudios academicos que necesiten un detector de referencia sobre la distribucion publica de St Andrews, con la advertencia de que no es un instrumento de evaluacion de poblaciones.
- Prototipado de sistemas de monitorizacion pesquera: permite construir demos de conteo automatico de vieiras en imagenes de sondeo antes de invertir en un pipeline validado.
- Anotacion asistida para equipos de anotacion humana: el modelo propone cajas que una persona revisa, reduciendo el coste de etiquetado en proyectos de vision submarina.
- Benchmark interno de detectores: util como linea base de alta capacidad contra la que comparar detectores scout o modelos mas ligeros en el mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor retiro expresamente las cifras anteriores de la model card porque se midieron sobre conjuntos con pocos fotogramas de fondo vacio o sobre recortes que no reflejan fotogramas completos de sondeo. La unica cifra vigente que cita el autor es un F1 de deteccion de aproximadamente el 50 % en imagenes de test reservadas, incluyendo fondo marino vacio, publicada en fishingrov.com. No se dispone de resultados de MMLU, HumanEval, GSM8K ni de benchmarks de deteccion estandar (COCO, etc.) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor situa este modelo en el nivel servidor con una RTX 3090 (24 GB), lo que sugiere que requiere una GPU de gama alta para el pipeline completo.
- GPU recomendadas: RTX 3090 (nivel servidor documentado por el autor); previsiblemente tambien A100, H100 o RTX 4090 para inferencia a 1280 px, aunque no se documenta.
- Cabe en GPU de consumo: si, en GPUs de gama alta con suficiente VRAM (RTX 3090 o superior); no se documenta su comportamiento en GPUs de gama media o baja.
- Opciones de despliegue: Ultralytics (libreria nativa), exportacion a TorchScript; el autor no documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FishingROV/scallop_yolo26x_lr_1280_aug | YOLO26x | no disponible | no aplica | F1 ~50 % en test reservado (segun autor) | AGPL-3.0 | Hugging Face (125 descargas) |
| Detector scout de FishingROV (nivel Aura) | YOLO (mas ligero) | no disponible | no aplica | no disponible | no disponible | No publicado |
| Modelos YOLO26 de Ultralytics (generales) | YOLO26 | no disponible | no aplica | Benchmarks COCO publicos por Ultralytics | AGPL-3.0 | Disponible via Ultralytics |
| NetHarn (Harlow et al., 2025) | Red neuronal del estudio original | no disponible | no aplica | no disponible en esta ficha | CC BY 4.0 (datos) | Publicacion cientifica |

La comparativa es limitada: no se dispone de datos de rendimiento de los modelos alternativos en el mismo dominio de vieiras, y el autor no publica comparaciones directas con otros detectores.

## Limitaciones y advertencias

- Modelo provisional de investigacion: el autor lo describe como salida no validada y no como instrumento de evaluacion de poblaciones o stocks.
- Metricas retiradas: las cifras anteriores se retiraron por problemas metodologicos; la unica referencia vigente es un F1 de ~50 % en test reservado, que debe tratarse con cautela.
- Sesgo de dominio: entrenado solo sobre la distribucion publica del sondeo de St Andrews; el rendimiento en otros aparejos, iluminaciones o sustratos no esta verificado.
- Casos dificiles: las vieiras parcialmente enterradas y las instancias de vieira rey siguen siendo los casos mas dificiles.
- Riesgo de falsos positivos y negativos: cualquier salida debe tratarse como propuesta para revision humana.
- Licencia AGPL-3.0: el uso en productos de codigo cerrado o propietarios requiere una licencia Enterprise de Ultralytics; los datos de entrenamiento exigen atribucion CC BY 4.0.
- Seguridad de carga: los archivos `.pt` y TorchScript usan pickle y pueden ejecutar codigo al cargarse; el autor recomienda cargarlos solo desde el repositorio oficial.
- Sin soporte de lenguaje: no procesa texto, no soporta tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Sin cuantizaciones documentadas: no se ofrecen variantes GGUF, ONNX ni safetensors en este repositorio (el autor indica que las versiones nuevas si seran safetensors y ONNX).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/scallop_yolo26x_lr_1280_aug
- Sitio del proyecto: https://fishingrov.com
- Dataset original (Harlow et al., 2023, Zenodo): https://doi.org/10.5281/zenodo.10156830
- Articulo (Harlow et al., 2025, PLOS ONE): https://doi.org/10.1371/journal.pone.0327824
- Estudio de sondeos (Pasco et al., 2021): https://doi.org/10.7489/12365-1
- Licencia de Ultralytics: https://www.ultralytics.com/license
