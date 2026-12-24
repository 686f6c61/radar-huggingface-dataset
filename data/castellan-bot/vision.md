# castellan-bot/vision

## Resumen

Castellan-bot/vision es un repositorio de modelos ONNX de detección de objetos publicados por el proyecto Castellan, un bot de Clash of Clans que juega a partir de la captura de pantalla. El repositorio agrupa tres detectores: `home.onnx` y `builder.onnx`, derivados de RF-DETR Small de Roboflow y reentrenados para localizar edificios en la aldea principal y en la Base del Constructor, y `units.onnx`, una red propia de menor tamano (3 MB) que procesa tres fotogramas consecutivos para detectar unidades en batalla junto con su bando.

El modelo resuelve el problema de percepcion visual de un agente que debe interpretar la interfaz del juego en tiempo real sin acceso a la API ni a la memoria del proceso. Su relevancia practica radica en que los tres detectores caben en el repositorio (0,1 GB) y estan exportados a ONNX para ejecutarse en CPU, lo que permite desplegar el pipeline de vision en equipos sin GPU dedicada.

La ficha se centra en el pipeline como conjunto; los pesos derivados de RF-DETR Small parten de un transformer de deteccion con arquitectura DETR, mientras que `units.onnx` es una red convolucional o hibrida propia del autor cuyo detalle arquitectonico no se publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (transformer de deteccion tipo DETR) para `home.onnx` y `builder.onnx`; red propia de tres fotogramas para `units.onnx` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | no disponible; exportado a ONNX (tamano 30 MB por detector de edificios y 3 MB para `units.onnx`) |
| Idiomas soportados | no disponible; la model card indica que los modelos solo conocen el juego tal como era en diciembre de 2026, en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Modelo base | roboflow/rf-detr-small |
| Pipeline | object-detection |
| Tamano del repositorio | 0,1 GB |
| Ubicacion de clases | Los nombres de clase estan embebidos en los ficheros ONNX |

## Arquitectura y entrenamiento

Los detectores `home.onnx` y `builder.onnx` se obtienen reentrenando RF-DETR Small a partir de los pesos publicados por Roboflow. RF-DETR es una familia de detectores basados en transformer con decoder tipo DETR, orientada a deteccion de objetos en tiempo real y con entrenamiento por transferencia desde checkpoints previos. `units.onnx` es una red disenada por el autor que toma tres imagenes consecutivas como entrada, lo que introduce informacion temporal para distinguir unidades y su bando en secuencias de batalla.

El entrenamiento se realizo con imagenes generadas de aldeas y batallas y se evaluo sobre imagenes reales. El autor documenta el procedimiento en una guia de entrenamiento dentro del repositorio Castellan. Las imagenes de entrenamiento no se publican porque los graficos pertenecen a Supercell. No se especifican el numero de imagenes, el numero de clases, la resolucion de entrada ni si se aplicaron tecnicas de aumento adicionales.

## Capacidades

- Deteccion de objetos en imagenes de pantalla del juego: edificios en la aldea principal (`home.onnx`), edificios en la Base del Constructor (`builder.onnx`) y unidades en batalla con identificacion del bando (`units.onnx`).
- Inferencia en CPU sin GPU dedicada, segun la model card.
- Deteccion con informacion temporal acotada a tres fotogramas en el caso de `units.onnx`.
- Correspondencia con un unico dominio visual: la apariencia del juego en diciembre de 2026.
- No se anuncian capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, audio ni multimodalidad general.
- Idiomas: no disponibles; la model card solo menciona el ingles como idioma en que se presenta el juego.

## Casos de uso

- Bot de juego automatizado sobre captura de pantalla: los detectores traducen la imagen a una lista de objetos con clase y caja, y el planificador del bot decide la siguiente accion tipo toque o desplazamiento. `home.onnx` y `builder.onnx` cubren la gestion de la aldea y `units.onnx` el reparto de amenazas en batalla.
- Analisis automatizado de bases: detectar la posicion de cada edificio permite comparar diseños de aldeas o generar estadisticas de distribucion defensiva a partir de capturas.
- Control de calidad de un pipeline de bot: contar unidades y edificios detectados por fotograma sirve para detectar perdidas de reconocimiento tras actualizaciones de la interfaz.
- Prototipado de agentes visuales: como ejemplo de pipeline ONNX ligero para agentes que interpretan interfaces desde pixeles, sin necesitar GPU.
- Seguimiento temporal de partidas: `units.onnx` sobre tres fotogramas puede alimentar un registro de unidades visibles y su bando a lo largo de una batalla.
- Evaluacion comparativa de detectores: RF-DETR Small reentrenado frente a los pesos originales de Roboflow sirve como caso de estudio de ajuste fino de un detector DETR a un dominio muy concreto.
- Despliegue en equipos modestos: al ser ONNX y de entre 3 y 30 MB por modelo, se puede ejecutar con `onnxruntime` en CPU en cualquier maquina que corra el bot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los modelos se probaron sobre imagenes reales tras entrenarse con imagenes generadas, pero no aporta metricas (mAP, precision, recall, latencia).

## Requisitos de hardware

- Inferencia en CPU, segun la model card ("They run on a normal processor"); no se indican cifras de latencia ni de throughput.
- VRAM estimada en GPU: no disponible; por tamano de los ficheros (30 MB por detector de edificios y 3 MB para `units.onnx`) el uso de memoria deberia medirse en cientos de MB contando el entorno de ejecucion, pero no se ofrece el dato.
- GPU recomendadas: no disponibles; al ser modelos ONNX ejecutables en CPU, no requieren una GPU concreta.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se publica ninguna medicion.
- Opciones de despliegue: `onnxruntime` (CPU o GPU) y cualquier runtime compatible con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo / pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castellan-bot/vision | Detector de objetos ONNX (RF-DETR Small + red propia) | 0,1 GB (30 MB + 30 MB + 3 MB) | no aplica | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| roboflow/rf-detr-small | Detector DETR base del que derivan `home.onnx` y `builder.onnx` | no disponible en la informacion proporcionada | no aplica | no disponible en la informacion proporcionada | Hugging Face (modelo base citado) |
| Otros detectores de objetos generales (YOLO, DETR) | Deteccion de objetos | no disponible en la informacion proporcionada | no aplica | no disponible | no disponible |

La comparacion con modelos generales no puede cuantificarse porque no se han aportado resultados de benchmarks ni parametros de los modelos alternativos. La diferencia principal frente al modelo base es el dominio: castellan-bot/vision esta especializado en capturas de Clash of Clans en su estado de diciembre de 2026.

## Limitaciones y advertencias

- Dominio muy restringido: los tres detectores solo reconocen el juego tal como era en diciembre de 2026 y en ingles; cualquier cambio de arte, interfaz o idioma puede degradar o invalidar la deteccion.
- Sesgo de datos sinteticos: el entrenamiento usa imagenes generadas y la validacion se hizo sobre imagenes reales sin metricas publicadas, por lo que la brecha entre dominio sintetico y real no esta cuantificada.
- Riesgo de alucinacion de detecciones: como todo detector de objetos, puede producir falsos positivos en capturas fuera de distribucion (por ejemplo, pantallas de carga o menus) no presentes en el entrenamiento.
- Datos de entrenamiento no publicados: las imagenes pertenecen a Supercell y no se liberan, lo que impide reproducir el entrenamiento.
- Licencia: los pesos se publican bajo Apache-2.0, pero los graficos del juego sobre los que operan estan sujetos a los derechos de Supercell. El proyecto es fan-made, no afiliado ni patrocinado por Supercell.
- Uso en produccion: el repositorio tiene 0 descargas y 0 likes y se creo el 23 de diciembre de 2026, por lo que no existe evidencia publica de uso ni de mantenimiento.
- No se documentan parametros, resolucion de entrada, numero de clases ni requisitos de version de `onnxruntime`, lo que complica la integracion reproducible.
- Uso del bot: automatizar el juego puede contravenir los terminos de servicio del desarrollador; el modelo es solo el componente de percepcion del bot.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/castellan-bot/vision
- Repositorio Castellan: https://github.com/ZerNico/castellan
- Guia de entrenamiento del autor: https://github.com/ZerNico/castellan/blob/main/docs/training.md
- Proyecto RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Modelo base: https://huggingface.co/roboflow/rf-detr-small
