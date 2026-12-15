# Intel/motion-detection

## Resumen

Motion Detection es un caso de uso de analitica de video publicado por Intel en Hugging Face bajo el identificador `Intel/motion-detection`. No es un modelo de aprendizaje profundo: se trata de una implementacion de vision por computador clasica basada en el subtractor de fondo adaptativo MOG2 de OpenCV, que separa los pixeles de primer plano en movimiento de un fondo aprendido y los agrupa en cajas delimitadoras. El repositorio contiene codigo de ejemplo y un script de descarga de video de prueba, no pesos de red neuronal.

La propuesta es deliberadamente ligera: en lugar de cargar un detector neuronal como YOLO26, utiliza sustraccion de fondo para disparar analiticas mas costosas solo cuando hay movimiento. Esta orientado a despliegues de "Metro Analytics" en el borde (edge AI) con CPU, y tambien soporta decodificacion GStreamer mediante DLStreamer. Su relevancia actual radica en servir como pre-filtro barato en pipelines de videovigilancia y monitorizacion perimetral, reduciendo ancho de banda y computo.

El repositorio tiene un tamano de 0.0 GB, 108 descargas y 1 like en el momento de la consulta, con licencia MIT e idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sustraccion de fondo clasica (OpenCV MOG2), no es una red neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica, no es MoE) |
| Longitud de contexto | no disponible (no aplica, procesa video fotograma a fotograma) |
| Tipos de cuantizacion | no disponible (no aplica; el autor indica que no se exporta ni cuantiza modelo) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay pesos; el repositorio incluye scripts Python y un video de prueba) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento supervisado. El pipeline aplica `cv2.createBackgroundSubtractorMOG2` con `history=200`, `varThreshold=25` y `detectShadows=True` sobre cada fotograma. Las sombras detectadas por MOG2 se marcan con valor 127 y se descartan mediante un umbral binario a 200, seguido de una operacion morfologica de apertura con un kernel de 3x3 para eliminar ruido. Los contornos resultantes se filtran por area minima (`MIN_AREA = 500` pixeles) y se convierten en cajas delimitadoras.

El motor de inferencia es OpenCV sobre CPU; opcionalmente se puede usar DLStreamer con decodificacion GStreamer (`decodebin3 ! videoconvert` hacia `appsink`) para mantener el pipeline sin cabecera y evitar elementos VA-API de copia cero que fallan sobre SSH. El autor indica explicitamente que el objetivo NPU no aplica porque la sustraccion de fondo no es una carga neuronal. No hay datos de entrenamiento, RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion generica de regiones de movimiento en primer plano (sin clasificar el objeto).
- Generacion de cajas delimitadoras por contorno con filtrado por area minima.
- Supresion de sombras y ruido mediante umbralizado y morfologia.
- Salida de video anotado (`output_opencv.mp4` / `output_dlstreamer.mp4`) y registro por fotograma del numero de regiones.
- Procesamiento fotograma a fotograma sobre video local (`test_video.mp4`).
- Ejecucion en CPU con OpenCV; opcion de decodificacion GStreamer via DLStreamer.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision semantica, audio ni modo de pensamiento.

## Casos de uso

- Disparo de camaras inactivas: el pipeline emite "Motion Detected" cuando aparece movimiento y permite despertar analiticas mas pesadas (por ejemplo, un detector YOLO26) solo en esos fotogramas, ahorrando computo en el borde.
- Monitorizacion perimetral y fuera de horario: alertar ante cualquier movimiento en una zona restringida sin necesidad de clasificar el objeto, usando el conteo de regiones por fotograma.
- Reduccion de ancho de banda: grabar o transmitir unicamente los fotogramas con movimiento, ya que el script marca cada fotograma con `Motion Detected` o `No Motion`.
- Pre-filtro para deteccion: colocar la comprobacion de movimiento barata delante de un pipeline YOLO26 costoso, de modo que el detector solo se ejecute cuando `len(regions) > 0`.
- Analitica de transporte metro: el caso de uso declarado por Intel es "Metro Analytics", aplicable a estaciones y pasillos donde interesa detectar presencia de personas sin identificarlas.
- Prototipado rapido en CPU: validar pipelines de video con OpenCV o DLStreamer en entornos sin GPU ni NPU, gracias a que no requiere pesos ni cuantizacion.
- Integracion en pipelines GStreamer: usar `decodebin3 ! videoconvert` con `appsink` para alimentar el analisis en despliegues sin cabecera (por ejemplo, servidores accedidos por SSH).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de precision, recall, latencia ni throughput; solo indica que la sustraccion de fondo clasica es "la opcion mas eficiente y fiable" para disparar por cambio en el fotograma, sin cuantificar.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el pipeline corre en CPU con OpenCV y no carga pesos.
- GPU recomendadas: no disponible; el autor indica CPU para OpenCV y CPU/GPU para DLStreamer, sin modelos concretos.
- Cabe en cualquier CPU consumer: el requisito declarado es Python 3.11+ y OpenCV; el entorno virtual debe crearse con `--system-site-packages` para acceder a OpenVINO y DLStreamer instalados en el sistema.
- Opciones de despliegue: OpenCV (CPU) y DLStreamer con GStreamer (`decodebin3 ! videoconvert ! appsink`); el autor enlaza las guias de instalacion de OpenVINO GenAI y DLStreamer para Ubuntu.
- Latencia y throughput estimados: no disponible. El script imprime el numero de regiones por fotograma y el total de fotogramas con movimiento, pero no publica cifras de rendimiento.
- NPU: no aplicable segun el autor, porque la sustraccion de fondo no es una carga neuronal.

## Comparativa con modelos similares

| Aspecto | Intel/motion-detection | Detector neuronal (p. ej. YOLO26, citado por el autor) | Otras tecnicas de sustraccion de fondo (p. ej. MOG, KNN de OpenCV) |
|---|---|---|---|
| Tipo | Vision clasica (MOG2) | Red neuronal de deteccion | Vision clasica |
| Parametros | No aplica | No disponible en la informacion | No aplica |
| Contexto | No aplica (fotograma a fotograma) | No aplica | No aplica |
| Que detecta | Regiones de movimiento genericas | Clase del objeto (persona, vehiculo, etc.) | Regiones de movimiento genericas |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Repositorio Hugging Face con scripts y video de prueba | No disponible | Incluida en OpenCV |

El propio autor senala que un detector neuronal como YOLO26 es la mejor opcion cuando se necesita saber *que* se mueve, mientras que la sustraccion de fondo clasica es preferible para disparar por "algo ha cambiado en el fotograma". No se proporcionan comparativas cuantitativas con alternativas concretas.

## Limitaciones y advertencias

- No clasifica objetos: solo indica que hay movimiento, no que sea una persona, un vehiculo o un animal.
- No es un modelo de IA: no hay pesos, ni cuantizacion, ni inferencia neuronal; el repositorio contiene codigo de ejemplo y un script de descarga de video.
- Sensibilidad a condiciones de escena: la sustraccion de fondo MOG2 depende de un fondo estable; cambios de iluminacion, camaras en movimiento o escenas muy dinamicas pueden generar falsos positivos.
- Umbrales fijos: `MIN_AREA = 500`, `varThreshold=25` e `history=200` estan fijados en el ejemplo y pueden requerir ajuste por escena.
- Limitacion de idioma: el repositorio declara unicamente ingles (`en`).
- Sin datos de rendimiento: no hay benchmarks, latencias ni tasas de acierto publicadas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; el autor no anade restricciones adicionales en la informacion disponible.
- Dependencias de entorno: requiere Python 3.11+, OpenCV y, para DLStreamer, la pila GStreamer y las guias de instalacion de OpenVINO GenAI y DLStreamer en Ubuntu; el ejemplo advierte de que los elementos VA-API de copia cero fallan sobre SSH.
- El repositorio tiene un tamano de 0.0 GB y muy baja adopcion (108 descargas, 1 like), lo que sugiere que es material de ejemplo mas que un componente mantenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/motion-detection
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de descarga de video de prueba: https://huggingface.co/Intel/motion-detection/resolve/main/export_and_quantize.sh
- Centro de descargas de Intel (resultado de busqueda): https://www.intel.fr/content/www/fr/fr/download-center/home.html
- Pagina principal de Intel (resultado de busqueda): https://www.intel.com/content/www/us/en/homepage.html
- Intel Driver & Support Assistant (resultado de busqueda): https://www.intel.com/content/www/us/en/support/detect.html
- Articulo de Wikipedia sobre Intel (resultado de busqueda): https://fr.wikipedia.org/wiki/Intel
