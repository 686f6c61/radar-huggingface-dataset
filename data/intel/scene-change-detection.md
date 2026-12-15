# Intel/scene-change-detection

## Resumen

Scene Change Detection es un caso de uso de analitica de video publicado por Intel en Hugging Face bajo el identificador `Intel/scene-change-detection`. No es un modelo de aprendizaje profundo ni una red neuronal: es una implementacion clasica de vision por computador basada en OpenCV que detecta cambios bruscos o sostenidos en la escena que capta una camara, comparando el histograma de color de cada fotograma con el del fotograma anterior mediante la distancia de Bhattacharyya.

El paquete resuelve la senal de "cambio de escena" (cortes de plano, reposicionamiento de camaras PTZ, cambios amplios de campo de vision) de forma mucho mas barata y robusta que ejecutando un detector de objetos, y por eso evita deliberadamente un modelo neuronal. Su relevancia practica esta en despliegues de analitica metropolitana y edge AI sobre CPU, donde la deteccion de cortes sirve para segmentar grabaciones, validar fuentes de video o reinicializar trackers.

El repositorio incluye una muestra ejecutable en Python (`opencv_sample.py`), un script para construir un video de prueba con cortes duros (`export_and_quantize.sh`) y documentacion de umbrales y salida por terminal. No hay pesos entrenados: el tamano del repositorio es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision clasica (no neuronal): histograma HSV normalizado y distancia de Bhattacharyya sobre OpenCV |
| Parametros totales | No aplica (no hay pesos entrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (procesamiento fotograma a fotograma) |
| Tipos de cuantizacion | No aplica (no se exporta ni cuantiza modelo) |
| Idiomas soportados | No aplica como modelo de lenguaje; la documentacion esta en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay ficheros de pesos; el repositorio contiene scripts y documentacion) |

## Arquitectura y entrenamiento

La tecnica consiste en convertir cada fotograma BGR a HSV, calcular un histograma bidimensional de los canales H y S con 50 y 60 bins respectivamente (rango H de 0 a 180 y S de 0 a 256), normalizarlo con `cv2.NORM_MINMAX` al intervalo [0, 1] y compararlo con el histograma del fotograma anterior mediante `cv2.compareHist` con la metrica `HISTCMP_BHATTACHARYYA`. Cuando la distancia supera un umbral configurable (`CHANGE_THRESHOLD`, valor por defecto 0.45 en la muestra), se emite un evento de cambio de escena.

No existe entrenamiento, ajuste fino ni datos de entrenamiento: los parametros relevantes son el umbral de distancia, la resolucion del histograma y el espacio de color. La documentacion indica que la comparacion de histogramas es mas robusta y mucho mas economica que ejecutar un detector de objetos para esta senal concreta, y que para comprension semantica de la escena conviene combinarlo con el caso de uso `Intel/object-detection`. La inferencia se ejecuta en CPU con OpenCV; el destino NPU se declara no aplicable porque no es una carga neuronal.

## Capacidades

- Deteccion de cambios de escena por fotograma comparando histogramas HSV consecutivos.
- Emision de eventos con numero de fotograma y distancia de Bhattacharyya cuando se cruza el umbral.
- Registro por terminal como log de eventos ligero, canalizable a fichero u otro proceso.
- Generacion de video anotado (`output_opencv.mp4`) con etiquetas de distancia y marca de cambio.
- Soporte de video de entrada via `cv2.VideoCapture` (ficheros o flujos compatibles con OpenCV).
- No incluye tool calling, agentes, razonamiento multilingue ni capacidades de vision semantica (no clasifica objetos ni escenas).

## Casos de uso

- Alertas de reposicionamiento de camaras PTZ: el script compara el histograma de cada fotograma y emite un evento cuando una camara gira hacia una vista nueva, lo que permite avisar al operador o reajustar la configuracion.
- Segmentacion de video para indexacion: al detectar cortes duros (por ejemplo cada dos segundos en el video de prueba), se pueden dividir grabaciones largas en escenas y generar indices o miniaturas por escena.
- Validacion de contenido y de fuente: confirmar que un flujo de video ha conmutado a la fuente esperada comparando la firma de histograma antes y despues del cambio.
- Prefiltro para analitica: reinicializar trackers o pipelines de deteccion cuando se detecta un cambio de escena, evitando asociaciones erroneas entre objetos de planos distintos.
- Monitorizacion de senales en entornos metro: detectar cambios sostenidos en el campo de vision de camaras fijas (por ejemplo, obstruccion o reorientacion) con coste de CPU minimo.
- Procesamiento en edge sin acelerador: al ejecutarse solo con OpenCV en CPU, es adecuado para dispositivos con recursos limitados donde no se puede desplegar un detector neuronal.
- Logging de eventos para auditoria: la salida por terminal con fotograma y distancia sirve como registro ligero de cambios de escena en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el comportamiento esperado sobre el video de prueba: con un montaje de cuatro escenas de dos segundos, se registran cambios en torno a los fotogramas 61, 121 y siguientes, con distancias de Bhattacharyya del orden de 0.949 y 0.988.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es en CPU con OpenCV.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier CPU consumer; no hay dependencia de OpenVINO ni de DLStreamer para la muestra.
- Requisitos de software: Python 3.11 o superior y `ffmpeg` para construir el video de prueba con `export_and_quantize.sh`.
- Entorno recomendado: `python3 -m venv .venv --system-site-packages` para acceder a los paquetes de OpenVINO del sistema que proporcionan OpenCV.
- Opciones de despliegue: ejecucion directa con `python3 opencv_sample.py`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; al ser una operacion de histograma por fotograma sobre CPU, el coste por fotograma es bajo, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Aspecto | Intel/scene-change-detection | Detector de objetos neuronal (Intel/object-detection) | Modelos de segmentacion de video (no disponible) |
|---|---|---|---|
| Tipo | Vision clasica con OpenCV | Red neuronal de deteccion | No disponible |
| Parametros | No aplica | No disponible | No disponible |
| Contexto | Fotograma a fotograma | Fotograma a fotograma | No disponible |
| Senal detectada | Cambio de escena por histograma | Clases de objetos | No disponible |
| Licencia | MIT | No disponible en la informacion | No disponible |
| Hardware | CPU | CPU/NPU segun despliegue | No disponible |

La model card menciona explicitamente `Intel/object-detection` como caso de uso complementario para comprension semantica de la escena. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo neuronal: no realiza comprension semantica ni clasifica objetos o escenas.
- Sensible a cambios de iluminacion global, ya que el histograma de color se desplaza aunque la escena sea la misma.
- El umbral (`CHANGE_THRESHOLD`, 0.45 por defecto) debe calibrarse por despliegue; un valor inadecuado genera falsos positivos o cambios no detectados.
- Un plano continuo no dispara cambios por diseno; la deteccion se basa en cortes o cambios amplios de contenido.
- Solo se documenta en ingles; no hay soporte multilingue declarado.
- Licencia MIT: permite uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio y las dependencias de OpenCV.
- El repositorio tiene 0.0 GB y no incluye pesos; cualquier despliegue requiere instalar OpenCV y ffmpeg por separado.
- No hay datos publicados de latencia, throughput ni benchmarks formales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/scene-change-detection
- Caso de uso complementario (deteccion de objetos): https://huggingface.co/Intel/object-detection
- Script de preparacion del video de prueba: https://huggingface.co/Intel/scene-change-detection/resolve/main/export_and_quantize.sh
- Muestra OpenCV: https://huggingface.co/Intel/scene-change-detection/blob/main/opencv_sample.py
- Licencia: https://huggingface.co/Intel/scene-change-detection/blob/main/LICENSE
- Pagina de Intel: https://www.intel.com/content/www/us/en/homepage.html
