# basyauma-tech/Basyauma-ASR-Lite

## Resumen

Basyauma-ASR-Lite es un modelo de reconocimiento automático del habla (ASR) especializado exclusivamente en japones, desarrollado por basyauma-tech. Su objetivo es transcribir reuniones y lectura en voz alta de forma local, sin conexion, sobre CPU o GPU con CUDA mediante PyTorch, reduciendo muletillas y repeticiones mecanicas de decodificacion para producir actas de reunion legibles.

El modelo emplea una arquitectura de transductor autorregresivo (tipo RNN-T) con un codificador acustico de 24 capas y anchura 1.024, y un predictor de historial de texto de anchura 1.152 con vocabulario de 3.072 tokens mas un token de avance temporal. Segun la model card declara 557.409.094 parametros y 467,0 MB de pesos; los metadatos del Hub informan de 428.655.430 parametros y un repositorio de 0,8 GB. La discrepancia entre ambas cifras no queda aclarada en la informacion disponible.

Es relevante ahora porque ofrece una alternativa ligera, de licencia Apache-2.0 y ejecutable en hardware modesto (4 nucleos de CPU o una GPU消费), con mediciones publicadas frente a un modelo de referencia en transcripcion de reuniones y lectura en voz alta, y con distribuciones en PyTorch, ONNX y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor autorregresivo (codificador acustico de 24 capas, anchura 1.024; predictor de historial de texto de anchura 1.152; proyeccion conjunta de anchura 640) |
| Parametros totales | 557.409.094 segun la model card; 428.655.430 segun los metadatos del Hub (dato discrepante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la entrada es audio de 16 kHz, con división de audios de mas de 30 s en fragmentos de 24-29 s |
| Tipos de cuantizacion | Almacenamiento de las matrices principales del codificador en 6 bits (escalas cada 128 coeficientes), expandidas al cargar; computo en semiprecision en CUDA y precision simple en CPU |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch / safetensors (repo principal); distribuciones adicionales en ONNX y MLX |
| Entrada | Archivo de audio o forma de onda mono a 16 kHz en `numpy.float32` |
| Salida | Texto en japones o cadena vacia si no se detecta voz |
| Vocabulario | 3.072 tokens mas un token de avance temporal |
| Tamano del repositorio | 0,8 GB en el Hub; 467,0 MB de pesos declarados |

## Arquitectura y entrenamiento

El modelo es un transductor autorregresivo de tipo RNN-T. El codificador acustico tiene 24 capas de anchura 1.024; las entradas de caracteristicas espectrales se desplazan aproximadamente 10 ms y se procesan con los mismos coeficientes hasta la capa 8, promediando las dos salidas, mientras que las 16 capas siguientes se calculan una sola vez. Las 193 matrices principales del codificador se almacenan en formato de 6 bits con una escala cada 128 coeficientes. El predictor de historial textual tiene anchura 1.152 y utiliza los 4 instantes de historial mas recientes; la proyeccion conjunta entre caracteristicas acusticas e historial tiene anchura 640 y selecciona entre el vocabulario de 3.072 tokens y el token de avance en el tiempo.

El entrenamiento uso voz publicada en japones (lectura y frases cortas), combinaciones de estas fuentes y ruido sintetico. Se emplearon representaciones intermedias y probabilidades de siguiente token y avance temporal de modelos profesores, incluido un profesor interno ajustado con audio no publico, de modo que la informacion del profesor se refleja de forma indirecta. No se distribuyen las fuentes de audio, las transcripciones de referencia ni los pesos de los profesores. No se indica en la model card el numero total de tokens ni si hubo RLHF o DPO. En inferencia intervinen mecanismos de deteccion de silencio, limite de pasos de decodificacion sin avance y re-reconocimiento de pasadas repetidas para suprimir repeticiones.

## Capacidades

- Transcripcion de audio en japones a texto, sin conexion, tras la descarga del modelo.
- Deteccion de ausencia de voz: devuelve cadena vacia cuando no hay habla.
- Transcribir archivos de audio (conversion automatica a 16 kHz mono promediando canales) o formas de onda de 16 kHz en `numpy.float32`.
- Procesamiento por lotes (`transcribe_batch`) con `batch_size` configurable.
- Segmentacion automatica de audios de mas de 30 s buscando zonas de bajo volumen entre 24 y 29 s.
- Transcripcion guiada por turnos de hablante (`transcribe_segments`) cuando el llamador aporta inicio, fin y etiqueta de hablante; el modelo agrupa segmentos cercanos del mismo hablante y devuelve el texto por linea. El modelo no estima hablantes ni fronteras temporales.
- Reduccion de muletillas, respuestas de asentimiento breves y repeticiones mecanicas, orientada a actas legibles.
- No se declaran capacidades de traduccion, vision, audio aparte de ASR, tool calling ni razonamiento multifase.

## Casos de uso

- Actas de reuniones presenciales o telematicas: el modelo esta disenado para transcribir reuniones japonesas en local, reduciendo muletillas y manteniendo el contenido; con `transcribe_segments` puede aprovechar marcas de hablante obtenidas por un diarizador externo para atribuir intervenciones.
- Transcripcion de lectura en voz alta (articulos, clases, podcast): con CER medido sobre FLEURS japones del 2,640% en CUDA y una velocidad superior a 1.000x tiempo real, es adecuado para lotes grandes de narracion.
- Servicios en entornos aislados o con requisitos de privacidad: la inferencia funciona offline tras la descarga y la licencia Apache-2.0 permite uso comercial, lo que facilita el despliegue en instalaciones sin salida a internet.
- Procesamiento por lotes de archivos en CPU: con 4 nucleos se midio una velocidad de 16,5x tiempo real y CER del 2,609% en FLEURS, suficiente para transcripciones diferidas sin GPU.
- Alimentacion de indices o buscadores internos de reuniones: el texto resultante puede indexarse para busqueda posterior; las grabaciones pueden subirse por `transcribe_batch` con `batch_size` ajustado a memoria.
- Preprocesado en pipelines de documentacion con hardware Apple: existe una distribucion MLX del mismo modelo para ejecucion en entornos Apple Silicon.
- Verificacion de integridad y reproducibilidad en produccion: el repositorio incluye archivos `SHA256SUMS` y permite fijar `--revision`, util para pipelines con control de versiones de modelos.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan Basyauma-ASR-Lite con un modelo de referencia (el profesor cuyo nombre no se detalla en la informacion disponible) en conjuntos distintos.

| Prueba | Metrica | Comparado | Basyauma-ASR-Lite |
|---|---|---|---|
| Reuniones japonesas (9 grabaciones, 2.493 segmentos, 46.640 caracteres), DGX Spark CUDA | CER medio (%) | 22,888 | 21,313 (por turno); 20,722 (agrupando mismo hablante); 19,976 (audio completo) |
| Reuniones japonesas, velocidad | Velocidad tiempo real | 853,5x | 969,9x (por turno); 910,9x (agrupando hablante); 969,6x (audio completo) |
| Reuniones con ruido de cafeteria a 10 dB SNR (6 grabaciones, 853 segmentos) | CER medio (%) | 24,833 | 23,654 (por turno); 22,213 (audio completo) |
| FLEURS japones (266 muestras), CUDA | CER normal / con ruido blanco 10 dB (%) | 2,531 / 3,154 (mismo batching 8) | 2,640 / 3,147 |
| FLEURS japones, CPU de 4 nucleos | CER normal / con ruido (%) | no disponible | 2,609 / 3,147 |
| FLEURS japones, velocidad | Velocidad tiempo real (CUDA / CPU) | no disponible | 1.067,3x / 16,5x (normal); 1.065,7x / 16,5x (con ruido) |
| Lectura en voz alta corta (236 muestras), CUDA | CER (%) | 9,8156 | 10,9105 |
| Otro conjunto de lectura (650 muestras), CUDA | CER (%) | 3,5075 | 3,2565 |

Diferencias en reuniones por turno: el CER medio de Lite es 1,575 puntos menor que el del comparado y la velocidad 1,136 veces mayor (intervalos del 95% por remuestreo: CER -2,268 a -1,029 puntos; velocidad 1,073 a 1,207 veces). Pruebas auxiliares: 1.728 audios sinteticos sin voz produjeron salida vacia en todos los casos; de 480 muestras con frases repetidas, 292 de las 300 correctas antes de la supresion de repeticiones siguieron siendo correctas despues. Mediciones realizadas en DGX Spark (NVIDIA GB10) con CUDA salvo donde se indique CPU; no incluyen carga de modelo, lectura de archivos, diarizacion ni comunicacion.

## Requisitos de hardware

- Pesos de 467,0 MB declarados (repositorio de 0,8 GB), almacenados en 6 bits y expandidos al cargar; el pico de memoria de ejecucion es mayor que el tamano en disco.
- GPU con CUDA: computo en semiprecision; el autor midio ejecucion en DGX Spark (NVIDIA GB10). No se publican requisitos minimos de VRAM; por tamano de pesos y lotes de hasta 8 segmentos, el modelo cabe previsiblemente en GPUs de consumo (las cifras exactas no estan disponibles).
- CPU: se documento una velocidad de 16,5x tiempo real con 4 nucleos y precision simple de PyTorch, con pico de memoria no especificado.
- Opciones de despliegue: script PyTorch incluido (`basyauma_asr_lite.py`, interfaz CLI y clase `BasyaumaASRLite`); distribuciones ONNX y MLX publicadas en el Hub (enlaces en la seccion de enlaces). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Opciones de ejecucion: `--device cpu|cuda`, `--no-graphs` si las graphs de CUDA fallan, `--batch-size 1` para ahorrar memoria; la carga puede fijarse con `--revision`.
- Latencia y rendimiento: velocidad superior a 969x tiempo real en CUDA (reuniones) y 16,5x en CPU (FLEURS); la model card advierte de que no equivalen a la latencia de respuesta de un audio corto aislado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basyauma-ASR-Lite | 557.409.094 (card) / 428.655.430 (Hub) | Audio 16 kHz mono, segmentos de 24-29 s, batch hasta 8 | CER reunion 21,313% (por turno), FLEURS ja 2,640% CUDA / 2,609% CPU | Apache-2.0 | HF: PyTorch, ONNX, MLX |
| Modelo comparado (profesor, nombre no indicado) | no disponible | No disponible | CER reunion 22,888% (por turno), FLEURS ja 2,531% con batching 8 | no disponible | no disponible |
| Otras alternativas ASR japones | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado en la informacion proporcionada es el modelo de referencia del autor; no se aportan nombres, parametros ni licencia de alternativas del mercado, por lo que no se ofrece una comparativa con Whisper, Parakeet u otros modelos. La unica referencia externa asociada a la precision es el conjunto FLEURS japones (ces), y la model card cita un NOTICE con atribuciones, cuyo contenido no esta incluido en la informacion disponible.

## Limitaciones y advertencias

- Ambito restringido al japones; no se declara ningun otro idioma.
- Orientado a actas legibles: pueden omitirse muletillas, asentimientos breves, autocorrecciones y repeticiones reales; en una prueba con 1.464 respuestas breves de asentimiento, solo 4 coincidieron en la comparacion del texto del audio completo. No es fiable como transcripcion literal.
- Errores previsibles con hablantes solapados, silencios largos, ruido intenso, terminologia especializada, nombres propios, cifras y negaciones; recomienda verificar audio original en decisiones, importes y datos criticos.
- La supresion de repeticiones y de silencios reduce pero no elimina errores de decodificacion; no hay garantia de eliminacion total.
- Diferencias de redondeo segun entorno y tamano de lote pueden cambiar la cadena resultante; el procesamiento determinista no esta garantizado.
- Los resultados de reuniones proceden de audio interno dividido en desarrollo y evaluacion, con set de evaluacion no publico; no garantiza la misma precision con otros hablantes, microfonos o dominios.
- El modelo se evalua con y sin ruido; en lectura corta (236 muestras) el CER fue peor que el comparado (10,9105% frente a 9,8156%), aunque mejor en 650 muestras.
- No se detalla la composicion exacta del corpus de entrenamiento ni el uso de datos internos del profesor, lo que dificulta auditar posibles sesgos; no se publican datos de sesgo.
- Licencia Apache-2.0 (uso comercial permitido con atribucion segun NOTICE), aunque el contenido de NOTICE no se incluye en la informacion disponible.
- El modelo no realiza diarizacion ni estimacion de fronteras: la precision de `transcribe_segments` depende de las marcas de hablante y tiempos proporcionados.
- La ejecucion requiere memoria de trabajo superior al tamano de los archivos; no se especifica el pico.
- Hay discrepancia entre el numero de parametros de la model card (557.409.094) y los metadatos del Hub (428.655.430).

## Enlaces

- Repositorio Hugging Face principal: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite
- Distribucion ONNX: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX
- Distribucion MLX: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX
- Licencia: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite/blob/main/LICENSE
- Atribuciones (NOTICE): https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite/blob/main/NOTICE
- Dataset citado (FLEURS): https://huggingface.co/datasets/google/fleurs
- Dataset citado (Common Voice 17.0): https://huggingface.co/datasets/fixie-ai/common_voice_17_0
