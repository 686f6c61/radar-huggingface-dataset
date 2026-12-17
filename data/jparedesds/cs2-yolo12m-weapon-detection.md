# jparedesDS/cs2-yolo12m-weapon-detection

## Resumen

`cs2-yolo12m-weapon-detection` es un detector de objetos basado en YOLOv12m, la variante media de la familia YOLOv12 de Ultralytics, afinado por el desarrollador jparedesDS para localizar y clasificar armas dentro de capturas de pantalla del videojuego Counter-Strike 2. El modelo distingue 19 clases de armas (rifles, subfusiles, pistolas, escopetas y francotiradores) y resuelve un problema acotado pero muy util para pipelines de analisis de partidas, generacion de estadisticas automaticas o herramientas de terceros sobre el juego.

Se trata de un modelo de vision por computador de proposito especifico, no de un modelo de lenguaje: no procesa texto ni tiene contexto conversacional. Su relevancia practica esta en que ofrece un checkpoint listo para usar con la API de Ultralytics, con un rendimiento medido en su propio conjunto de validacion de 0,993 de mAP@50 y 0,871 de mAP@50-95, y con una latencia de inferencia de unos 9,3 ms por imagen en la GPU empleada por el autor.

El repositorio ocupa 0,0 GB segun Hugging Face, lo que indica que los pesos pueden no estar subidos o que el tamano reportado no es fiable; el autor documenta la carga desde una ruta local `weights\cs2-yolo12-weapon-detection.pt`. La licencia no esta declarada en la ficha de Hugging Face, lo que constituye una advertencia importante para cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv12m (detector de objetos de una etapa, Ultralytics), 169 capas fusionadas |
| Parametros totales | 20.119.561 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (solo se documenta el checkpoint `.pt` en precision nativa) |
| Idiomas soportados | no aplica (deteccion visual); las etiquetas de clase estan en ingles |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |
| Carga computacional | 67,2 GFLOPs |
| Numero de clases | 19 |
| Entrada | imagen RGB (resolucion de entrenamiento no indicada) |
| Pipeline | object-detection |

Clases soportadas: AK47, M4A1-S, M4A1, GALIL, FAMAS, TEC-9, FIVE-SEVEN, GLOCK-18, USP-S, EAGLE, BERETTAS, P2000, MAC10, MP5, MP9, P90, P250, SSG08 y AWP.

## Arquitectura y entrenamiento

YOLOv12 es una familia de detectores de una etapa de Ultralytics que introduce mecanismos de atencion en el backbone y el cuello frente al diseno puramente convolucional de generaciones anteriores. La variante `m` (media) reportada en la model card consta de 169 capas fusionadas, 20,1 millones de parametros y 67,2 GFLOPs, lo que la situa en el rango medio de la familia: mas capacidad que las variantes `n`/`s`, menos que `l`/`x`.

No se documentan en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el numero de epocas, el regimen de aumentos ni si se partio de pesos preentrenados de YOLOv12m en COCO y se aplico fine-tuning. Tampoco se indica si hubo tecnicas de regularizacion o destilacion especificas. La unica evidencia cuantitativa de entrenamiento son las graficas `results.png` y las muestras de lotes de entrenamiento y validacion incluidas en la model card, que muestran imagenes del juego con cajas etiquetadas por clase de arma.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica 19 tipos de arma en capturas de Counter-Strike 2.
- Salida en formato Ultralytics: cajas delimitadoras con clase, confianza y coordenadas, consumibles directamente con `model.predict(...)`.
- Procesamiento por lotes y por imagen individual mediante la API de Ultralytics, con opciones de guardado de resultados anotados (`save=True`).
- Seleccion de dispositivo (`device=0` para GPU, o CPU si se omite), lo que permite ejecucion en entornos sin acelerador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision.
- No tiene capacidades multilingues ni de audio.

## Casos de uso

- Analisis automatico de clips y capturas de partidas: el modelo permite extraer que armas aparecen en cada fotograma de un video de Counter-Strike 2 y construir estadisticas de uso de armas por ronda o por jugador, aprovechando su baja latencia (9,3 ms por imagen) para procesar secuencias completas.
- Herramientas de terceros para jugadores (overlays, analiticas post-partida): se puede integrar el detector en un pipeline que reciba capturas del juego y genere informes de inventario o de armas vistas en pantalla.
- Moderacion y clasificacion de contenido en comunidades: detectar automaticamente imagenes del juego que contienen armas para etiquetarlas o filtrarlas en foros, Discord o plataformas de comparticion, sin necesidad de modelos generalistas de vision.
- Creacion de datasets etiquetados: usar el modelo como preetiquetador sobre nuevas capturas para acelerar la anotacion manual de un dataset propio de armas de CS2, revisando y corrigiendo las detecciones.
- Investigacion en vision por computador aplicada a videojuegos: servir como linea base reproducible para comparar tecnicas de deteccion (cambios de backbone, aumentos, resolucion de entrada) en un dominio concreto y con clases bien definidas.
- Automatizacion de pruebas de QA sobre contenido visual: verificar que capturas o renders de un proyecto relacionado con CS2 contienen las armas esperadas, o detectar la presencia de armas concretas en imagenes de entrada de un sistema.
- Demostraciones educativas de despliegue de YOLO: por su tamano moderado (20,1 M de parametros) y su API sencilla, es util como ejemplo practico de fine-tuning y despliegue de un detector Ultralytics.

## Benchmarks y rendimiento

Resultados del conjunto de validacion reportados en la model card (87 imagenes, 158 instancias):

| Clase | Imagenes | Instancias | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|---|---|---|
| all | 87 | 158 | 0,963 | 1,000 | 0,993 | 0,871 |
| AK47 | 11 | 14 | 0,979 | 1,000 | 0,995 | 0,853 |
| M4A1-S | 8 | 12 | 0,987 | 1,000 | 0,995 | 0,849 |
| M4A1 | 9 | 13 | 0,978 | 1,000 | 0,995 | 0,844 |
| GALIL | 8 | 11 | 0,974 | 1,000 | 0,995 | 0,859 |
| FAMAS | 7 | 7 | 0,963 | 1,000 | 0,995 | 0,926 |
| TEC-9 | 4 | 4 | 0,985 | 1,000 | 0,995 | 0,917 |
| FIVE-SEVEN | 5 | 5 | 0,960 | 1,000 | 0,995 | 0,903 |
| GLOCK-18 | 4 | 4 | 0,932 | 1,000 | 0,995 | 0,905 |
| USP-S | 10 | 10 | 0,966 | 1,000 | 0,995 | 0,900 |
| EAGLE | 4 | 4 | 0,933 | 1,000 | 0,995 | 0,847 |
| BERETTAS | 4 | 4 | 0,929 | 1,000 | 0,995 | 0,948 |
| MAC10 | 6 | 6 | 0,953 | 1,000 | 0,995 | 0,891 |
| MP5 | 7 | 11 | 0,978 | 1,000 | 0,995 | 0,852 |
| MP9 | 7 | 11 | 0,978 | 1,000 | 0,995 | 0,888 |
| P90 | 9 | 13 | 0,978 | 1,000 | 0,995 | 0,842 |
| P250 | 6 | 6 | 0,977 | 1,000 | 0,995 | 0,861 |
| SSG08 | 8 | 11 | 0,900 | 1,000 | 0,950 | 0,785 |
| AWP | 8 | 12 | 0,990 | 1,000 | 0,995 | 0,805 |

Tiempos por imagen reportados por el autor: 0,2 ms de preprocesado, 9,3 ms de inferencia y 1,2 ms de postprocesado (2,61 iteraciones por segundo en el bucle de validacion, 3 lotes de 87 imagenes). No se especifica la GPU empleada. No hay comparacion con otros modelos publicada en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 20,1 millones de parametros en FP32 (unos 80 MB de pesos) y 67,2 GFLOPs de computo, la inferencia cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM; en CPU es viable pero con mayor latencia.
- GPU recomendadas: no hay recomendacion del autor. Por tamano, funciona en RTX 3050/3060, RTX 4060/4070/4090, A100, H100 y similares; el autor uso `device=0` en su entorno.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna; incluso en iGPU y CPU con latencia mayor.
- Opciones de despliegue: Ultralytics Python API (`from ultralytics import YOLO`), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante `model.export(...)` (no documentada en la model card pero soportada por la libreria Ultralytics). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de vision.
- Latencia y throughput estimados: 9,3 ms de inferencia por imagen en el entorno del autor; para lotes mayores el throughput escalaria segun la GPU, aunque no se publican cifras.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia estructural, el modelo se puede situar frente a otras variantes de la misma familia YOLOv12 (n, s, l, x) y frente a YOLOv8m/YOLO11m de Ultralytics, pero no hay datos de rendimiento de esas alternativas en el dominio de Counter-Strike 2 en la model card, por lo que cualquier comparacion numerica seria especulativa.

| Modelo | Parametros | Contexto | mAP@50 (CS2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cs2-yolo12m-weapon-detection | 20.119.561 | no aplica | 0,993 | no disponible | Hugging Face (jparedesDS) |
| YOLOv12m base (Ultralytics) | ~20 M | no aplica | no disponible | AGPL-3.0 (Ultralytics) | GitHub Ultralytics |
| YOLOv8m (Ultralytics) | ~25,9 M | no aplica | no disponible | AGPL-3.0 (Ultralytics) | GitHub Ultralytics |
| YOLO11m (Ultralytics) | ~20,1 M | no aplica | no disponible | AGPL-3.0 (Ultralytics) | GitHub Ultralytics |

## Limitaciones y advertencias

- Licencia no declarada en Hugging Face: no se puede asumir uso comercial libre. Ademas, YOLOv12 y la libreria Ultralytics se distribuyen bajo AGPL-3.0, lo que impone obligaciones de licencia si se integra en productos derivados; conviene contactar con el autor o revisar el repositorio antes de un uso comercial.
- Dominio muy restringido: el modelo solo se ha entrenado y validado con capturas de Counter-Strike 2. No se espera buen rendimiento en imagenes reales de armas, en otros videojuegos ni en condiciones de iluminacion o resolucion distintas a las del juego.
- Conjunto de validacion pequeno: 87 imagenes y 158 instancias. Las metricas altas (mAP@50 de 0,993, recall 1,000) pueden no generalizar a un uso en produccion con variedad de mapas, skins, resoluciones y configuraciones graficas.
- Clases con pocas muestras: TEC-9, GLOCK-18, EAGLE, BERETTAS y P250 tienen solo 4 instancias cada una en validacion, por lo que sus metricas son poco fiables.
- Riesgo de confusion entre armas visualmente parecidas (por ejemplo, M4A1 y M4A1-S, o las distintas pistolas), especialmente con skins personalizadas o armas parcialmente ocultas.
- Sin informacion sobre sesgos: no se documenta el equilibrio del dataset de entrenamiento ni la procedencia de las imagenes.
- Repositorio de 0,0 GB: los pesos pueden no estar disponibles directamente en Hugging Face; la model card apunta a una ruta local `weights\cs2-yolo12-weapon-detection.pt`, lo que puede obligar a buscar el checkpoint en el repositorio de GitHub del autor.
- No hay informacion sobre cuantizacion, exportacion a formatos de despliegue ni pruebas en CPU, por lo que el rendimiento fuera de GPU no esta garantizado.
- El modelo no ofrece explicabilidad ni salidas de texto; cualquier interpretacion adicional debe hacerse aguas abajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jparedesDS/cs2-yolo12m-weapon-detection
- Perfil del autor en Hugging Face: https://huggingface.co/jparedesDS/
- Write-up en el blog del autor: https://jparedesds.com/en/blog/2026/11/29/cs2-weapon-detection/
- Repositorio object-detection-models: https://github.com/jparedesDS/object-detection-models
- Pagina del proyecto CS2 Weapon Detection: https://github.com/jparedesDS/object-detection-models/tree/main/projects/cs2-weapon-detection
- Catalogo de modelos: https://github.com/jparedesDS/object-detection-models/blob/main/docs/model-zoo.md
- Guia de entrenamiento: https://github.com/jparedesDS/object-detection-models/blob/main/docs/training-guide.md
- GitHub del autor: https://github.com/jparedesDS
- Web del autor: https://jparedesds.com/
- Ko-fi: https://ko-fi.com/jparedesds
- Buy Me a Coffee: https://buymeacoffee.com/jparedesds
