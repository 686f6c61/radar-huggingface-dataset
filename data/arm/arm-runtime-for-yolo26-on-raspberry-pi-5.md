# Arm/Arm-Runtime-for-YOLO26-on-Raspberry-Pi-5

## Resumen

Arm Runtime for YOLO26 on Raspberry Pi 5 es un runtime de inferencia de grafo fijo publicado por Arm para ejecutar el detector de objetos YOLO26n sobre la CPU del Raspberry Pi 5 con Raspberry Pi OS Trixie (64 bits). No es un modelo de lenguaje ni un modelo entrenado desde cero: es un paquete de despliegue que incluye un conversor de checkpoints PyTorch de YOLO26n a un formato propio, el runtime en C/C++ con API Python y paquetes Debian, y ejemplos de deteccion sobre video grabado y camara en directo.

El proyecto se apoya en XNNPACK y pthreadpool con parches propios, planificacion de memoria especifica del modelo, operadores personalizados y fusion de operadores para maximizar el rendimiento en el CPU del Raspberry Pi 5. Soporta el checkpoint preentrenado YOLO26n y variantes afinadas compatibles a resoluciones cuadradas de 320, 480, 640, 800, 960 y 1280 pixeles.

Su relevancia practica esta en la comparativa publicada: a 640x640 y batch 1 sobre el conjunto `coco-128-by-sa`, el runtime de Arm reporta 36,60 ms/imagen frente a 67,20 ms de NCNN, 90,90 ms de MNN, 102,00 ms de OpenVINO, 126,90 ms de ONNX Runtime y 136,90 ms de ExecuTorch, con una precision (mAP50-95) de 0,4863, en la misma banda que el resto de runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de objetos YOLO26n ejecutada como grafo fijo con XNNPACK; no disponible el detalle de capas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (el runtime no documenta esquemas de cuantizacion en la informacion proporcionada) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio del runtime generado por el conversor a partir de checkpoints PyTorch `.pt` de YOLO26n; no disponible la extension concreta |
| Resoluciones soportadas | 320, 480, 640, 800, 960 y 1280 pixeles (cuadradas) |
| Modelo base | yolo26n |
| Plataforma objetivo | Raspberry Pi 5 con Raspberry Pi OS Trixie de 64 bits |
| Pipeline | object-detection |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El componente desplegado es un runtime de inferencia de grafo fijo, no una arquitectura nueva. El grafo corresponde a YOLO26n (variante nano de la familia YOLO26) y se obtiene mediante un conversor (`src/converter/`) que transforma checkpoints PyTorch compatibles en el formato del runtime. Sobre ese grafo, el runtime aplica planificacion de memoria especifica del modelo, operadores personalizados y fusion de operadores, y se apoya en XNNPACK y pthreadpool con parches incluidos en `src/runtime/patches/`.

No se proporcionan datos de entrenamiento del modelo base: no hay informacion sobre numero de tokens, composicion del dataset, ni sobre tecnicas de ajuste como RLHF o DPO, que tampoco aplican a un detector de objetos. Tampoco se documenta en la informacion disponible si el modelo base emplea tecnicas como atencion lineal o decodificacion especulativa. Lo que si se documenta es el esquema de evaluacion: inferencia a 640x640, batch 1, sobre la revision publicada del conjunto `coco-128-by-sa` (128 imagenes, 1.025 instancias), con tiempos que excluyen preprocesado y postprocesado.

## Capacidades

- Deteccion de objetos sobre imagenes y video con el checkpoint preentrenado YOLO26n y con variantes afinadas compatibles.
- Ejecucion a seis resoluciones cuadradas (320, 480, 640, 800, 960 y 1280), lo que permite intercambiar precision por latencia.
- Inferencia sobre video pregrabado mediante el ejemplo `example-video`.
- Inferencia sobre camara en directo con Raspberry Pi Camera mediante el ejemplo `example-camera` y Picamera2.
- Integracion con el harness de benchmark de Ultralytics (`make ultralytics-benchmark`).
- API Python instalable (`make install-python`) con paquete `arm_yolo26n` y modelo en `dist/yolo26n-640`.
- API C/C++ mediante el paquete `libarm-yolo26n-dev` y `pkg-config --cflags --libs arm-yolo26n`.
- Distribucion como paquetes Debian: `libarm-yolo26n1`, `python3-arm-yolo26n` y `arm-yolo26n-model`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, modo thinking ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en directo con Raspberry Pi Camera: el ejemplo `example-camera` usa Picamera2 para capturar fotogramas y pasarlos al runtime; con 36,60 ms/imagen a 640x640 el margen es suficiente para aplicaciones de vigilancia o conteo en tiempo casi real sobre un unico dispositivo.
- Analisis de video pregrabado en el borde: `make example-video` procesa un video con el checkpoint preentrenado; util para auditoria de grabaciones, conteo de peatones o vehiculos en instalaciones sin conectividad.
- Automatizacion industrial y control de calidad: un checkpoint afinado con imagenes propias se convierte con `make example-video CHECKPOINT=/path/to/weights/best.pt MODEL=dist/models/my-model` y se ejecuta en el propio Pi 5, evitando enviar imagenes a la nube.
- Robotica movil y vehiculos autonomos de baja velocidad: la API C/C++ (`libarm-yolo26n-dev`) permite enlazar el runtime en un bucle de control con `pkg-config`, reduciendo la sobrecarga de un interprete Python.
- Evaluacion comparativa de runtimes en el borde: el proyecto integra el harness de Ultralytics, de modo que un equipo puede reproducir la tabla de latencias y mAP frente a NCNN, MNN, OpenVINO, ONNX Runtime y ExecuTorch en su propio hardware.
- Seleccion de resolucion segun presupuesto de latencia: al soportar de 320 a 1280 pixeles, un mismo pipeline puede bajar a 320 en escenarios de alta frecuencia de fotogramas o subir a 1280 cuando prime la precision en objetos pequenos.
- Despliegue empaquetado en flotas de Raspberry Pi: los tres paquetes Debian se instalan con `apt` y permiten distribuir el runtime y el modelo de forma reproducible en dispositivos con Raspberry Pi OS Trixie de 64 bits.

## Benchmarks y rendimiento

Resultados publicados por el autor para YOLO26n en Raspberry Pi 5, 640x640, batch 1, sobre `coco-128-by-sa` (128 imagenes, 1.025 instancias). El tiempo de inferencia excluye preprocesado y postprocesado.

| Runtime | Inferencia (ms/imagen) | mAP50-95 |
|---|---:|---:|
| Arm Runtime (este proyecto) | 36,60 | 0,4863 |
| NCNN | 67,20 | 0,4902 |
| MNN | 90,90 | 0,4753 |
| OpenVINO | 102,00 | 0,4812 |
| ONNX Runtime | 126,90 | 0,4812 |
| ExecuTorch | 136,90 | 0,4880 |

El runtime de Arm es el mas rapido de la comparativa (aproximadamente 1,8 veces mas rapido que NCNN y 3,5 veces que ONNX Runtime) con una precision en la misma banda que el resto (diferencia maxima de 0,0119 mAP50-95 frente a NCNN). No se han publicado en la informacion disponible resultados de benchmarks de otros modelos (MMLU, HumanEval, GSM8K u otros), al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Hardware objetivo: Raspberry Pi 5 con Raspberry Pi OS Trixie de 64 bits; el proyecto es especifico de esa plataforma y su CPU.
- VRAM: no aplica, la inferencia se ejecuta en CPU; no se documenta uso de GPU ni aceleradores externos.
- GPU recomendadas: no disponible; el runtime no esta planteado para GPU.
- Cabe en hardware consumer: si, en Raspberry Pi 5, que es el objetivo declarado.
- Dependencias del sistema: `ca-certificates`, `curl`, `git`, `libgl1`, `libglib2.0-0t64`, `make`, `patch`, `python3`, `python3-venv`, `tar`, `gzip`.
- Opciones de despliegue: compilacion desde fuente (`src/runtime/README.md#building`), API Python en entorno virtual (`.venv-runtime`), paquetes Debian (`libarm-yolo26n1`, `python3-arm-yolo26n`, `arm-yolo26n-model`, `libarm-yolo26n-dev`) y ejemplos con `make example-video`, `make example-camera` y `make ultralytics-benchmark`.
- Latencia y throughput: 36,60 ms/imagen a 640x640 y batch 1 en Raspberry Pi 5, lo que equivale a unos 27 fotogramas por segundo en inferencia pura; el throughput real sera menor al sumar preprocesado y postprocesado.
- Almacenamiento: el repositorio de Hugging Face ocupa 0,0 GB; el modelo convertido y el runtime se descargan o compilan aparte.

## Comparativa con modelos similares

La comparativa natural no es con otros modelos de lenguaje, sino con otros runtimes capaces de ejecutar YOLO26n en Raspberry Pi 5. Los datos proceden de la tabla publicada por el autor en las mismas condiciones (640x640, batch 1, `coco-128-by-sa`).

| Runtime | Inferencia (ms/imagen) | mAP50-95 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Arm Runtime | 36,60 | 0,4863 | Apache 2.0 | Repositorio Arm en Hugging Face y GitHub `arm/Optimized-Runtimes` |
| NCNN | 67,20 | 0,4902 | No disponible en la informacion | No disponible en la informacion |
| MNN | 90,90 | 0,4753 | No disponible en la informacion | No disponible en la informacion |
| OpenVINO | 102,00 | 0,4812 | No disponible en la informacion | No disponible en la informacion |
| ONNX Runtime | 126,90 | 0,4812 | No disponible en la informacion | No disponible en la informacion |
| ExecuTorch | 136,90 | 0,4880 | No disponible en la informacion | No disponible en la informacion |

En parametros y contexto no procede comparacion, ya que todos ejecutan el mismo modelo base YOLO26n. La diferencia esta en la latencia y en el empaquetado: el runtime de Arm es el unico de la tabla que se distribuye como paquetes Debian para Raspberry Pi OS Trixie con API Python y C/C++ documentadas en este repositorio.

## Limitaciones y advertencias

- Ambito muy restringido: solo ejecuta YOLO26n (preentrenado o afinado compatible) en Raspberry Pi 5 con Raspberry Pi OS Trixie de 64 bits; no es un runtime generico para otras arquitecturas ni para otros modelos.
- Grafo fijo: el runtime esta especializado en el grafo de YOLO26n, por lo que no admite modelos arbitrarios sin pasar por el conversor y sin que sean compatibles.
- Resoluciones limitadas: solo se soportan entradas cuadradas de 320, 480, 640, 800, 960 y 1280 pixeles.
- Los tiempos publicados excluyen preprocesado y postprocesado, de modo que la latencia extremo a extremo en produccion sera mayor que los 36,60 ms/imagen reportados.
- La evaluacion se hizo con batch 1 sobre 128 imagenes y 1.025 instancias; no hay datos publicados de otros lotes, otras resoluciones ni otros conjuntos en la informacion disponible.
- No se documentan sesgos del modelo base YOLO26n ni riesgos de alucinacion en la informacion proporcionada; al ser un detector, los errores tipicos serian falsos positivos y falsos negativos en la deteccion, no invencion de contenido.
- La licencia del runtime es Apache 2.0, pero no se detalla en la informacion disponible la licencia del checkpoint YOLO26n ni de Ultralytics, que debe verificarse antes de un uso comercial.
- El proyecto no documenta cuantizacion ni modos de precision reducida, por lo que no hay datos sobre posibles ganancias adicionales de rendimiento por esa via.
- Dependencia de una version concreta del sistema operativo (Trixie) y de la arquitectura de 64 bits; los paquetes Debian no son universales.

## Enlaces

- Hugging Face: https://huggingface.co/Arm/Arm-Runtime-for-YOLO26-on-Raspberry-Pi-5
- Repositorio GitHub: https://github.com/arm/Optimized-Runtimes
- Directorio del proyecto: `Optimized-Runtimes/yolo26-raspberry-pi-5`
- Releases y paquetes Debian: https://github.com/arm/Optimized-Runtimes/releases
- Dataset de evaluacion `coco-128-by-sa`: https://huggingface.co/datasets/Arm/coco-128-by-sa/tree/97d6ea181e9dd0784db880b705e426ad23d424e1
- Documentacion de benchmarks de Ultralytics en Raspberry Pi: https://docs.ultralytics.com/guides/raspberry-pi/#raspberry-pi-5-yolo26-benchmarks
- Linea base de rendimiento: `benchmarks/reporting/baseline.md`
- Guia de la API Python: `src/runtime/api/python/arm_yolo26n/README.md`
- Guia del conversor: `src/converter/README.md`
- Guia de compilacion Debian: `debian/README.md`
- Ejemplo de video: `examples/video/README.md`
- Ejemplo de camara: `examples/picamera2/README.md`
- Benchmark Ultralytics: `benchmarks/ultralytics/README.md`
