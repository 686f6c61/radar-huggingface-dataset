# Intel/motion-detection

## Resumen

Motion Detection es un caso de uso de analitica de video publicado por Intel bajo el identificador `Intel/motion-detection` en Hugging Face. No se trata de un modelo de aprendizaje profundo ni de una red neuronal: es una implementacion de referencia basada en sustraccion de fondo clasica mediante el algoritmo MOG2 (Mixture of Gaussians 2) de OpenCV, que separa los pixeles de primer plano en movimiento de un fondo aprendido y los agrupa en cajas delimitadoras. El repositorio contiene codigo de ejemplo en Python, no pesos entrenados.

El objetivo del componente es proporcionar una senal binaria de movimiento ("algo ha cambiado en el encuadre") con un coste computacional minimo, sirviendo como disparador o prefiltro para pipelines de analitica mas costosos. Intel lo enmarca dentro de su catalogo de casos de uso "Metro Analytics", orientado a despliegues en el borde (edge AI) sobre CPU, con soporte de decodificacion via GStreamer/DLStreamer y ejecucion nativa con OpenCV.

Es relevante ahora porque ejemplifica un patron de diseno eficiente en vision por computador: reservar los modelos neuronales (por ejemplo, un detector tipo YOLO) para cuando realmente hay movimiento, y usar vision clasica para el resto del tiempo. El repositorio tiene 124 descargas y 1 like en el momento de la consulta, con licencia MIT y un tamano de repositorio de 0.0 GB, coherente con la ausencia de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sustraccion de fondo clasica (OpenCV MOG2, mezcla adaptativa de gaussianas); no es una red neuronal |
| Parametros totales | no disponible (no aplicable: no hay pesos entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplicable: procesa fotogramas de video) |
| Tipos de cuantizacion | no disponible (no aplicable; la model card indica "Supported Precisions: Not applicable") |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el componente no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene scripts Python y un video de muestra) |

## Arquitectura y entrenamiento

El componente no emplea una arquitectura de aprendizaje profundo. Se basa en el sustraccion de fondo MOG2 de OpenCV (`cv2.createBackgroundSubtractorMOG2`), que modela cada pixel del fondo como una mezcla de gaussianas adaptativas y clasifica como primer plano los pixeles que no encajan en dicho modelo. En el ejemplo publicado se configura con `history=200`, `varThreshold=25` y `detectShadows=True`; posteriormente se aplica un umbral binario para descartar las sombras (MOG2 las marca con el valor 127), una apertura morfologica con kernel de 3x3 para eliminar ruido, y una extraccion de contornos con filtrado por area minima (`MIN_AREA = 500` pixeles) para generar las cajas delimitadoras.

No existe entrenamiento, ajuste fino, RLHF ni dataset de entrenamiento en el sentido habitual: el "aprendizaje" es el propio modelo estadistico del fondo que se actualiza en linea fotograma a fotograma. La innovacion tecnica del caso de uso no esta en el algoritmo, sino en su integracion: se ofrecen dos variantes de ejemplo, una con OpenCV puro sobre CPU y otra con la pila de decodificacion GStreamer de DLStreamer (`decodebin3 ! videoconvert` con `appsink`), disenada para funcionar en entornos sin interfaz grafica y evitar los elementos de copia cero VA-API que fallan sobre SSH.

## Capacidades

- Deteccion generica de regiones de primer plano en movimiento, sin clasificar el objeto (no distingue personas, vehiculos ni animales).
- Generacion de cajas delimitadoras por region de movimiento agrupada, con filtrado por area minima configurable.
- Supresion de sombras mediante el modo `detectShadows` de MOG2 y umbralizado posterior.
- Salida de video anotado con las cajas dibujadas y texto de estado ("Motion Detected" / "No Motion") superpuesto en el fotograma.
- Registro por consola del numero de regiones de movimiento por fotograma y del total de fotogramas con movimiento.
- Ejecucion sobre CPU con OpenCV; soporte de decodificacion por hardware mediante DLStreamer (CPU/GPU) en la variante GStreamer.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision semantica, audio ni modo de pensamiento: no es un modelo de lenguaje ni un modelo fundacional.

## Casos de uso

- Disparador de camaras inactivas: el componente monitoriza el flujo y solo activa la analitica pesada (por ejemplo, un detector YOLO26) cuando detecta movimiento, reduciendo el consumo de CPU/GPU en despliegues con muchas camaras.
- Monitorizacion perimetral y fuera de horario: alerta ante cualquier movimiento en un area restringida, con la ventaja de que no requiere un modelo entrenado ni datos etiquetados para funcionar.
- Reduccion de ancho de banda: grabar o transmitir unicamente los fotogramas que contienen movimiento, descartando los fotogramas estaticos en entornos de videovigilancia remota.
- Prefiltro de pipelines de deteccion: situar la comprobacion de movimiento delante de un pipeline costoso de deteccion de objetos, de modo que el detector neuronal solo se ejecute en segmentos con actividad.
- Analitica de afluencia en entornos metro/transporte: conteo aproximado de episodios de actividad en andenes o pasillos como metrica de bajo coste, sin identificacion de personas.
- Prototipado rapido y pruebas de concepto: validar una idea de analitica de video en minutos con OpenCV y sin infraestructura de inferencia neuronal, usando el video de muestra incluido en el repositorio.
- Procesamiento en el borde con DLStreamer: integrar la comprobacion de movimiento en una tuberia GStreamer sobre hardware Intel, con decodificacion acelerada y salida anotada a fichero MP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, latencia ni throughput, y al no existir pesos ni conjunto de evaluacion supervisado no procede comparar con modelos neuronales.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable; el componente se ejecuta en CPU y no requiere memoria de GPU.
- GPU recomendadas: no aplicable para la variante OpenCV; la variante DLStreamer puede usar GPU Intel integrada o discreta para la decodificacion de video.
- Cabe en cualquier CPU consumer: los requisitos declarados son Python 3.11 o superior y OpenCV; para la variante DLStreamer se requieren OpenVINO y DLStreamer instalados a nivel de sistema (la model card indica crear el entorno virtual con `--system-site-packages` para acceder a ellos).
- Opciones de despliegue: script Python con OpenCV (`opencv_sample.py`) o pipeline GStreamer/DLStreamer (`dlstreamer_sample.py`). No aplican vLLM, llama.cpp, Ollama ni TGI, al no existir pesos de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la resolucion del video, del numero de regiones y del hardware. La model card no publica cifras.
- Aceleradores neuronales (NPU): explicitamente no aplicables, ya que la sustraccion de fondo no es una carga de trabajo neuronal.

## Comparativa con modelos similares

| Componente | Tipo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Intel/motion-detection | Sustraccion de fondo clasica (MOG2) | no aplicable | no aplicable | Video | MIT | Hugging Face, 124 descargas |
| Detector neuronal tipo YOLO26 (mencionado en la model card) | CNN de deteccion de objetos | no disponible en la informacion | no aplicable | Imagen/video | no disponible | no disponible |
| Otras variantes de sustraccion de fondo de OpenCV (KNN, MOG) | Vision clasica | no aplicable | no aplicable | Video | Licencia de OpenCV | Incluidas en OpenCV |

La comparacion relevante es funcional: un detector neuronal como YOLO26 responde a *que* se mueve (persona, vehiculo), mientras que este componente solo responde a *si* algo se mueve, con un coste mucho menor. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No clasifica objetos: cualquier cambio de pixel por encima del umbral se marca como movimiento, incluidos cambios de iluminacion, sombras residuales, lluvia, nieve, vibracion de camara o movimiento de vegetacion.
- Sensibilidad a cambios globales de iluminacion y a camaras no estaticas; el modelo de fondo asume una camara fija.
- Requiere un periodo de adaptacion inicial (`history=200` en el ejemplo) durante el cual las detecciones pueden ser poco fiables.
- Los umbrales (`varThreshold`, `MIN_AREA`, kernel morfologico) son parametros manuales que deben ajustarse por escena; no hay aprendizaje automatico de estos valores.
- Riesgo de falsos positivos y falsos negativos inherente a la vision clasica; no se publican metricas de precision ni recall.
- La etiqueta de idioma del repositorio es `en`, pero el componente no procesa lenguaje; la documentacion esta en ingles.
- Licencia MIT: permite uso comercial y modificacion con atribucion; el repositorio incluye cabeceras SPDX en los scripts.
- El repositorio no contiene pesos ni modelo exportado; la funcion `export_and_quantize.sh` solo descarga un video de muestra, pese a su nombre.
- La model card advierte de que la validacion previa se realizo con la pila de desarrollo RC1; conviene revisar la matriz de soporte de dispositivos antes de desplegar.
- No apto para tareas que requieran semantica, razonamiento, texto, audio o interaccion conversacional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/motion-detection
- Script de descarga del video de muestra: https://huggingface.co/Intel/motion-detection/resolve/main/export_and_quantize.sh
- Documentacion de OpenCV sobre sustraccion de fondo: https://docs.opencv.org/
- DLStreamer (Intel): https://github.com/open-edge-platform/dlstreamer
- OpenVINO (Intel): https://github.com/openvinotoolkit/openvino
- Pagina corporativa de Intel: https://www.intel.com/content/www/us/en/homepage.html
- Centro de descargas de Intel: https://www.intel.com/content/www/us/en/download-center/home.html
