# Intel/scene-change-detection

## Resumen

Scene Change Detection es un caso de uso de analitica de video publicado por Intel en Hugging Face bajo el paraguas de sus ejemplos de "Metro Analytics". No es un modelo neuronal: es un algoritmo clasico de vision por computador implementado con OpenCV que detecta cambios abruptos o sostenidos en la escena que capta una camara, como un corte de plano, un reposicionamiento de camara PTZ o una variacion grande del campo de vision. Para ello compara el histograma de color de cada fotograma con el del fotograma anterior mediante la distancia de Bhattacharyya y emite un evento cuando la distancia supera un umbral configurable.

La relevancia de esta ficha es metodologica: Intel argumenta explicitamente que el scoring por histograma es mas robusto y mucho mas barato que ejecutar un detector de objetos para esta senal concreta, por lo que el caso de uso evita deliberadamente una red neuronal. El repositorio pesa 0.0 GB y contiene unicamente scripts de ejemplo y un video de prueba, no pesos de modelo. Se ejecuta en CPU con OpenCV, sin necesidad de OpenVINO ni DLStreamer.

El proposito practico es servir como bloque de preprocesado y validacion dentro de pipelines de analitica de video: alertas de reposicionamiento de camara, segmentacion de grabaciones largas en escenas para indexado, validacion de que un feed ha cambiado a la fuente esperada o reinicializacion de trackers cuando cambia la escena. Para comprension semantica de la escena (por ejemplo, distinguir "anden" de "vestibulo") la propia model card recomienda combinarlo con su caso de uso de deteccion de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable; vision clasica con comparacion de histogramas (OpenCV) |
| Parametros totales | No aplicable (no es un modelo neuronal) |
| Parametros activos | No aplicable |
| Longitud de contexto | No aplicable |
| Tipos de cuantizacion | No aplicable |
| Idiomas soportados | en (solo documentacion; el algoritmo es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no contiene pesos; incluye scripts Python y video de prueba) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El algoritmo convierte cada fotograma de BGR a HSV, calcula un histograma 2D sobre los canales de tono y saturacion con 50 bins de tono (rango 0-180) y 60 bins de saturacion (rango 0-256), lo normaliza al rango [0, 1] con normalizacion min-max y lo compara con el histograma del fotograma anterior usando `cv2.compareHist` con la metrica `HISTCMP_BHATTACHARYYA`. La distancia resultante cae en el intervalo [0, 1], donde valores mas altos indican mayor cambio; el umbral por defecto del ejemplo es `CHANGE_THRESHOLD = 0.45`.

La innovacion tecnica no esta en el metodo sino en la decision de ingenieria: sustituir un detector neuronal por una senal estadistica de bajo coste para una tarea donde la semantica no aporta valor. El repositorio incluye un script `export_and_quantize.sh` que, pese al nombre, no exporta ni cuantiza ningun modelo: descarga varios clips de ejemplo y los une con cortes duros en `test_video.mp4` (cuatro escenas de 2 segundos) para producir un cambio de escena cada dos segundos que el detector pueda marcar. El script requiere `ffmpeg`.

## Capacidades

- Deteccion de cortes de plano y cambios abruptos de contenido mediante distancia de Bhattacharyya entre histogramas HSV consecutivos.
- Deteccion de reposicionamiento de camara (incluidas camaras PTZ que pasan a una vista nueva).
- Segmentacion de grabaciones largas en escenas para indexado y navegacion.
- Validacion de contenido: confirmar que un feed ha conmutado a la fuente esperada.
- Prefiltro para analitica posterior: reinicializar trackers u otros componentes cuando cambia la escena.
- Registro de eventos por terminal: imprime una linea por cada cambio detectado con numero de fotograma y distancia, y un total al finalizar el video.
- Generacion de video anotado (`output_opencv.mp4`) con la etiqueta de distancia y marca de cambio superpuesta en cada fotograma.
- Ejecucion en CPU sin dependencias de aceleradores; no soporta NPU porque la comparacion de histogramas no es una carga neuronal.
- No ofrece comprension semantica de la escena; para eso debe combinarse con el caso de uso de deteccion de objetos del mismo autor.

## Casos de uso

- Alertas de reposicionamiento de camara PTZ: ejecutar el detector sobre el flujo de una camara motorizada y emitir un evento cuando la distancia de Bhattacharyya supere el umbral, senal de que la camara ha pasado a una vista distinta y las calibraciones o zonas de interes previas ya no son validas.
- Segmentacion de grabaciones largas: procesar archivos de vigilancia de varias horas para dividirlos en escenas indexables, de modo que un operador pueda saltar entre segmentos sin revisar el metraje completo; el coste por fotograma es minimo al no haber inferencia neuronal.
- Validacion de conmutacion de fuentes en un centro de control: comprobar que el feed mostrado corresponde a la fuente esperada y lanzar una alerta si el contenido cambia sin que se haya ordenado una conmutacion.
- Prefiltro para pipelines de analitica: colocar el detector antes de un tracker multiobjeto y reinicializar el tracker cuando se detecte un cambio de escena, evitando asociaciones erroneas de identidades entre planos distintos.
- Monitorizacion de calidad de stream: detectar caidas a pantalla negra, congelaciones con cambio brusco de contenido o sustituciones de senal en despliegues de videovigilancia urbana y de transporte.
- Etiquetado y curacion de datasets de video: generar automaticamente marcas de corte para dividir clips antes de anotacion manual o de entrenar modelos de video, reduciendo el trabajo de revision frame a frame.
- Prototipado rapido en entornos con hardware limitado: al ejecutarse solo con OpenCV en CPU, permite validar la logica de eventos de un producto de analitica antes de invertir en infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta el comportamiento esperado sobre el video de prueba de cuatro escenas, con distancias de Bhattacharyya en torno a 0.949, 0.988 y valores similares en los cortes situados aproximadamente en 2, 4 y 6 segundos, muy por encima del umbral de 0.45.

## Requisitos de hardware

- VRAM: no aplicable; el algoritmo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna; no hay carga neuronal que acelerar.
- Cabe en cualquier CPU de proposito general, incluidos equipos de escritorio y dispositivos de borde, al ser procesamiento OpenCV puro.
- NPU no aplicable: la comparacion de histogramas no es una carga neuronal.
- Software: Python 3.11 o superior, OpenCV (accesible via los paquetes de OpenVINO instalados en el sistema, de ahi el flag `--system-site-packages` al crear el entorno virtual) y `ffmpeg` para construir el video de prueba.
- Despliegue: ejecucion directa del script `opencv_sample.py`; no se contemplan servidores de inferencia como vLLM, TGI, llama.cpp u Ollama porque no hay modelo que servir.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; por la naturaleza del calculo (un histograma 2D de 50x60 bins y una comparacion por fotograma) el coste es del orden de microsegundos a pocos milisegundos por fotograma en CPU moderna.

## Comparativa con modelos similares

| Alternativa | Tipo | Coste computacional | Requiere GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/scene-change-detection | Histograma HSV + Bhattacharyya (OpenCV) | Muy bajo, CPU | No | MIT | Hugging Face |
| Detectores de corte basados en diferencias de pixeles o MAD | Vision clasica | Muy bajo, CPU | No | Segun implementacion | Multiples implementaciones abiertas |
| Detectores de shot boundary neuronales (por ejemplo, redes sobre features de CNN) | Aprendizaje profundo | Medio-alto | Recomendable | Segun modelo | Requiere pesos y runtime de inferencia |
| Detector de objetos del mismo autor (Intel/object-detection) | Neuronal | Medio | Opcional (OpenVINO) | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No comprende la semantica de la escena: no distingue tipos de ubicacion ni objetos, solo cambios globales de distribucion de color.
- Sensible a cambios de iluminacion global, conmutaciones automaticas de ganancia o balances de blancos, que pueden disparar falsos positivos sin que haya cambio real de escena.
- Sensible a la ausencia de textura o color: escenas con paletas muy uniformes o en blanco y negro pueden reducir la separacion entre escenas y aumentar los falsos negativos.
- El umbral de 0.45 es un valor de ejemplo sobre un video de prueba construido con cortes duros; en produccion requiere calibracion por camara y condiciones de iluminacion.
- Un plano continuo nunca dispara un cambio de escena, de modo que movimientos suaves de camara o cambios graduales pueden pasar desapercibidos.
- El repositorio no contiene pesos ni modelo entrenado; no debe tratarse como un modelo desplegable en servidores de inferencia.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte indicados en la informacion disponible.
- La documentacion y las etiquetas estan en ingles; el algoritmo en si es independiente del idioma.
- El script `export_and_quantize.sh` no exporta ni cuantiza ningun modelo pese a su nombre; solo prepara el video de prueba y requiere `ffmpeg`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/scene-change-detection
- Script de preparacion del video de prueba: https://huggingface.co/Intel/scene-change-detection/resolve/main/export_and_quantize.sh
- Caso de uso de deteccion de objetos del mismo autor (referenciado en la model card): https://huggingface.co/Intel/object-detection
- OpenCV, documentacion de `compareHist`: https://docs.opencv.org/
- OpenVINO: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Pagina principal de Intel: https://www.intel.com/content/www/us/en/homepage.html
