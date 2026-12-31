# berkimren/hrplanes-satellite-aircraft-yolo26s-640-v1

## Resumen

`hrplanes-satellite-aircraft-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26 en su variante "s" (small), entrenado para detectar una unica clase, `airplane`, en imagenes de satelite de alta resolucion. Lo publica el usuario de Hugging Face `berkimren` como linea base reproducible, partiendo de pesos preentrenados en COCO y entrenando a 640 px durante hasta 100 epocas en una sola GPU en la plataforma EVREN.

El modelo resuelve un problema acotado de teledeteccion: localizar aeronaves en imagenes de aeropuertos civiles, militares y de uso conjunto. Sobre el conjunto de validacion del dataset HRPlanesv2 reformateado para YOLO declara un mAP@50 del 99,326 % y un mAP@50-95 del 85,031 %, con precision del 98,4 % y recall del 99,0 %.

Su relevancia prac­tica es la de un punto de partida listo para fine-tuning o para prototipos de analisis de imagenes aereas, mas que un modelo de proposito general: es un detector de una sola clase, sin capacidades de lenguaje, vision-lenguaje ni generacion. La licencia AGPL-3.0 derivada de Ultralytics es la restriccion principal para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26, variante "s" (small), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos `.pt` en precision de entrenamiento; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 para los pesos; datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, cargable con la libreria `ultralytics`) |

## Arquitectura y entrenamiento

Arquitectura YOLO26 de Ultralytics en configuracion "s", un detector de objetos de una sola etapa con caja de prediccion por punto y clasificacion de una unica clase (`airplane`). El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a una resolucion de entrada de 640 px durante un maximo de 100 epocas en una sola GPU, sobre la plataforma EVREN. No se detallan hiperparametros, funcion de perdida, aumento de datos ni tecnica de asignacion de etiquetas.

Los datos provienen del dataset `berkimren/hrplanes-satellite-aircraft-yolo`, derivado de HRPlanesv2 (DOI 10.5281/zenodo.7331974, CC BY 4.0): 2.114 imagenes de Google Earth de aeropuertos civiles, militares y de uso conjunto, con 14.281 cajas. Las imagenes se redujeron de 4.800 a 1.920 px de ancho y la aeronave mediana mide 115 px de longitud; se eliminaron 6 duplicados exactos. El particionado es nuevo y agrupa imagenes del mismo codigo de aeropuerto y similares entre si (1.501 / 302 / 311), por lo que los resultados no son directamente comparables con los del articulo original. Todas las imagenes contienen al menos una aeronave. No se documenta RLHF, DPO ni entrenamiento por refuerzo, algo esperable en un detector.

## Capacidades

- Deteccion de objetos de una sola clase: aeronaves (`airplane`) en imagenes de satelite de alta resolucion.
- Localizacion con cajas delimitadoras a resolucion de inferencia de 640 px; el autor indica que la aeronave mediana ocupa unos 115 px en las imagenes de entrenamiento.
- Inferencia de una etapa, adecuada para procesado por lotes de mosaicos de imagen aerea.
- Integracion directa con la API de Ultralytics: carga con `YOLO(...)`, `model.predict("image.jpg", imgsz=640)`, visualizacion con `results[0].show()`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, dialogo multilingue ni modalidades de audio o video.
- No es un modelo fundacional de vision-lenguaje: no admite prompts en lenguaje natural ni preguntas abiertas sobre la imagen.

## Casos de uso

- Inventario de flota en imagenes de aeropuertos: aplicar el modelo sobre ortomosaicos o capturas de satelite de recintos aeroportuarios para contar y localizar aeronaves, con la ventaja de que el entrenamiento se hizo precisamente sobre imagenes de aeropuertos civiles, militares y de uso conjunto.
- Monitorizacion de actividad en plataformas de estacionamiento: procesar series temporales de la misma zona para estimar ocupacion de apron y detectar cambios en el numero de aparatos entre pasadas.
- Linea base para fine-tuning sectorial: reentrenar con un dataset propio de otra region, sensor o resolucion partiendo de estos pesos, ya que el autor documenta explicitamente el pipeline de entrenamiento (COCO-pretrained, 640 px, hasta 100 epocas, 1 GPU).
- Filtrado previo en pipelines de teledeteccion: usar el detector como etapa de criba para descartar teselas sin aeronaves antes de aplicar modelos mas costosos de segmentacion o clasificacion de tipo de aeronave.
- Analisis de imagenes de satelite de acceso publico a 1.920 px de ancho: el modelo se entreno con imagenes reducidas a esa anchura y con objetos de unos 115 px, un regimen que coincide con capturas de Google Earth y visores similares.
- Prototipado academico y de investigacion en teledeteccion: el modelo, su dataset (CC BY 4.0) y su DOI de origen estan documentados, lo que facilita la reproducibilidad en trabajos de deteccion de aeronaves.
- Automatizacion de inspeccion de instalaciones: en entornos con acuerdo de licencia AGPL-3.0 o licencia enterprise de Ultralytics, integrar el detector en un flujo de revision periodica de recintos con actividad aerea.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), sobre el dataset "Aircraft detection in high-resolution satellite imagery: HRPlanesv2 (1 class)" de `berkimren/hrplanes-satellite-aircraft-yolo`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,99326 |
| box mAP@50-95 | 0,85031 |

Metricas de validacion adicionales incluidas en la model card del autor:

| Metrica | Caja | Precision | Recall |
|---|---|---|---|
| Global | mAP@50 99,3 % | 98,4 % | 99,0 % |
| Global | mAP@50-95 85,0 % | no disponible | no disponible |
| Clase `airplane` | AP@50 99,3 % | 98,6 % | 98,8 % |

Advertencia del propio autor: el particulado de validacion agrupa imagenes del mismo aeropuerto y similares entre si (1.501 / 302 / 311), por lo que estos resultados no son directamente comparables con los del articulo de HRPlanesv2. No se han publicado en la informacion disponible resultados comparativos con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Un detector YOLO de la clase "s" a 640 px es, en la practica, muy ligero, pero el autor no publica cifras de memoria.
- Datos de entrenamiento aportados: hasta 100 epocas en una sola GPU en la plataforma EVREN; no se especifica el modelo de GPU.
- GPU recomendadas: no disponibles. El autor no indica GPU concretas ni para inferencia ni para reentrenamiento.
- Encaje en GPU de consumo: no confirmado por la documentacion; no se declara ningun requisito minimo.
- Opciones de despliegue documentadas: la libreria `ultralytics` en Python, cargando `best.pt` con `hf_hub_download` y `YOLO(...)`, y llamando a `model.predict("image.jpg", imgsz=640)`. No se documentan exportaciones a ONNX, TensorRT, TFLite ni despliegue con vLLM, llama.cpp, Ollama o TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables ni comparaciones con otros detectores de aeronaves en imagenes de satelite.

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hrplanes-satellite-aircraft-yolo26s-640-v1 | no disponible | no disponible (imagen 640 px) | 0,99326 (no verificado) | 0,85031 (no verificado) | AGPL-3.0 (pesos) / CC BY 4.0 (datos) | Hugging Face, libreria ultralytics |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola clase: el modelo solo detecta `airplane`, no distingue tipo, modelo, operador, matricula ni si la aeronave esta en vuelo o en tierra.
- Dominio de entrenamiento restringido: imagenes de Google Earth de aeropuertos civiles, militares y de uso conjunto, reducidas a 1.920 px de ancho, con aeronaves de entorno 115 px. El rendimiento en sensores distintos (SAR, resolucion submétrica, angulos oblicuos, nubes o sombras intensas) no esta medido.
- Contexto obligado: todas las imagenes del dataset contienen al menos una aeronave, por lo que el modelo no ha sido evaluado explicitamente en escenarios sin objetivos (riesgo de falsos positivos en teselas vacias no cuantificado).
- Metricas no verificadas: los valores de mAP, precision y recall estan declarados por el autor con `verified: false`.
- Comparabilidad: el particulado agrupa imagenes del mismo aeropuerto y similares entre si, de modo que los resultados no equivalen a los del articulo original de HRPlanesv2 ni a una evaluacion con particiones aleatorias.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics. Es la principal barrera para integrarlo en productos propietarios.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a la autora del dataset: Unsal, D. (2022), HRPlanesv2, Zenodo, DOI 10.5281/zenodo.7331974.
- El repositorio ocupa 0,0 GB segun Hugging Face y no se detallan parametros, cuantizaciones ni requisitos de VRAM, lo que dificulta planificar el despliegue sin una medicion propia.
- Riesgo de alucinacion en el sentido de falsos positivos, pequenos objetos por debajo del tamanio mediano de entrenamiento y detecciones duplicadas, no cuantificado en la informacion disponible.
- Sin capacidades linguisticas: no debe usarse para tareas que impliquen lenguaje, dialogo o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/hrplanes-satellite-aircraft-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/hrplanes-satellite-aircraft-yolo
- Dataset original HRPlanesv2 (DOI): https://doi.org/10.5281/zenodo.7331974
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/yuksek-cozunurluklu-uydu-goruntulerinde-ucak-yolo26s
