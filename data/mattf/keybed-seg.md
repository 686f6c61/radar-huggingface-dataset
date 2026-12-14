# mattf/keybed-seg

## Resumen

KeyNet (publicado como `mattf/keybed-seg`) es un modelo de deteccion de puntos clave (keypoint detection) especializado en localizar la geometria de un piano o teclado electronico dentro de un fotograma de camara. Lo desarrolla mattf como componente central del proyecto open source pianoCV, disponible en GitHub. Su tarea no es generar texto ni razonar: recibe una imagen RGB y devuelve mapas de calor (heatmaps) con las esquinas del teclado, los huecos entre teclas blancas y los bordes de las teclas negras, ademas de una probabilidad de presencia de teclado en la escena.

El modelo resuelve un problema concreto de vision por computador aplicada a la musica: alinear una plantilla geometrica real de teclado con lo que ve la camara, para poder dibujar cada tecla en la perspectiva propia de la imagen. Es relevante para aplicaciones de vision musical en navegador, ya que se distribuye como un unico fichero ONNX ejecutable con ONNX Runtime, incluyendo el backend web (onnxruntime-web) con aceleracion WebGPU.

Se trata de una red neuronal convolucional de segmentacion por heatmaps, no de un transformer ni de un modelo de lenguaje. El repositorio es de tamano practicamente nulo (0.0 GB reportados) y no se publican parametros totales ni longitud de contexto, ya que no aplican a esta categoria de modelo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de deteccion de keypoints mediante heatmaps (no se detalla la topologia interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | pesos en float16; entradas y salidas en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`keynet.onnx`) |

## Arquitectura y entrenamiento

La model card describe una red que produce mapas de calor con 12 canales, uno por tipo de punto clave: cuatro esquinas del keybed (back-low, back-high, front-high, front-low), huecos entre teclas blancas en el borde frontal, esquinas frontales de las teclas negras sobre el keybed (lado bajo y lado alto), las mismas esquinas en la parte superior de las teclas negras, huecos de teclas blancas en el borde trasero y esquinas traseras superiores de las teclas negras. Ademas emite una salida `presence` que estima la probabilidad de que haya un teclado en la imagen.

El modelo opera en dos modos. En modo busqueda (search) recibe el fotograma completo reescalado a 256x256; en modo seguimiento (track) recibe un recorte de 768x160 alrededor del ultimo ajuste geometrico. La entrada es `[1, 3, H, W]` en float32 RGB normalizada con media `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]` (estadisticas de ImageNet). Las salidas son `heatmaps` `[1, 12, H/2, W/2]` y `presence`.

Sobre el entrenamiento, la model card indica que se entreno mayoritariamente con renders sinteticos mas fotogramas reales revisados manualmente. No se especifican numero de imagenes, composicion exacta del dataset, ni si hubo tecnicas de aumento o regularizacion concretas. No se documenta RLHF ni DPO, algo que no aplica a este tipo de modelo.

## Capacidades

- Deteccion de las cuatro esquinas del keybed de un piano o teclado electronico en una imagen.
- Localizacion de los huecos entre teclas blancas en el borde frontal y trasero.
- Deteccion de las esquinas frontales y traseras superiores de las teclas negras.
- Estimacion de presencia de teclado en la escena mediante la salida `presence`.
- Soporte de dos regimenes de inferencia: busqueda global (256x256) y seguimiento sobre recorte (768x160).
- Ejecucion multiplataforma mediante ONNX Runtime, incluyendo navegador con onnxruntime-web y WebGPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no detecta manos, no lee notas ni identifica el instrumento.

## Casos de uso

- Vision musical en navegador: integrar `keynet.onnx` con onnxruntime-web y WebGPU para superponer la geometria del teclado sobre el video de la camara en tiempo real, sin backend de servidor.
- Aplicaciones de aprendizaje de piano: dibujar cada tecla en la perspectiva de la camara para resaltar las notas que el usuario debe pulsar, usando el ajuste geometrico posterior a los keypoints.
- Calibracion de sistemas de seguimiento de manos: obtener previamente la posicion exacta de las teclas permite mapear los dedos detectados por otro modelo a notas concretas.
- Digitalizacion de interpretaciones: en un pipeline con deteccion de manos, la geometria del teclado aporta la referencia espacial necesaria para transcribir que tecla se pulsa.
- Herramientas de vision por computador educativas: ejemplo ligero y autocontenido de deteccion de keypoints con heatmaps ejecutable en el navegador.
- Prototipado rapido en Python: al ser un ONNX estandar, se puede cargar con ONNX Runtime en scripts de investigacion sin dependencias de frameworks de deep learning pesados.
- Seguimiento en video: el modo track con recorte 768x160 reduce el coste por fotograma una vez fijado el ajuste inicial, adecuado para procesamiento continuo de webcam.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de vision y de proposito especifico, con pesos en float16, por lo que se espera un consumo bajo, pero no se publican cifras.
- GPU recomendadas: no se especifican; el tag `webgpu` sugiere ejecucion en GPUs integradas o dedicadas de consumo a traves del navegador.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el caracter ligero del modelo y su orientacion a navegador, aunque no se confirma con datos.
- Opciones de despliegue: ONNX Runtime (Python, C++, etc.) y onnxruntime-web con WebGPU en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de keypoints de teclado ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado mayoritariamente con renders sinteticos y fotogramas reales revisados a mano; los teclados poco habituales y los angulos de camara inusuales son los puntos mas debiles.
- Solo detecta teclas: no detecta manos, no lee notas ni identifica el instrumento.
- No se documentan sesgos especificos, pero al depender de renders sinteticos puede generalizar peor a condiciones de iluminacion, reflejos o tipos de teclado no representados.
- Riesgo de falsos positivos o negativos en la salida `presence` en escenas ambiguas no cuantificado.
- No se publican metricas de precision, recall ni error de reproyeccion, lo que dificulta evaluar su idoneidad en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mattf/keybed-seg
- Repositorio del proyecto pianoCV: https://github.com/matheusfillipe/pianoCV
- ONNX: https://onnx.ai
- ONNX Runtime: https://onnxruntime.ai
