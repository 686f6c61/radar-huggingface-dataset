# MAIN-Lab/whisper-tiny-morse

## Resumen

`whisper-tiny-morse` es un ajuste fino de `openai/whisper-tiny.en` (37,4 millones de parametros) desarrollado por MAIN-Lab dentro de su serie de benchmarks (Benchmark #018). El modelo resuelve una tarea muy concreta: transcribir codigo Morse (CW) a partir de audio, incluso con ruido intenso, desvanecimiento de senal, manipulacion irregular del manipulador y presencia de una segunda estacion interferente en el mismo canal.

La relevancia practica radica en que el modelo reporta un 96,6 % de grabaciones transcritas sin ningun error sobre 4.500 clips de test, frente al 0 % del Whisper-tiny.en original y al 40,3 % de `michaellin/whisper-small-morse` (242M), un modelo casi siete veces mas grande. Se entreno integramente en CPU (4 nucleos, unas 8,5 horas, 512.000 clips) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Conviene subrayar que todos los datos de evaluacion son sinteticos: no se ha validado sobre grabaciones reales de radioaficionado, por lo que debe tratarse como un prototipo prometedor para procesamiento de senales CW sinteticas o controladas, no como un decodificador de produccion para el espectro real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ventana de audio recortada de 30 s a 10 s |
| Parametros totales | 37.376.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio de 10 s, 16 kHz mono; no es contexto textual) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors en fp32/fp16 segun el repositorio base) |
| Idiomas soportados | Ingles (etiqueta `en`); la salida real es un alfabeto Morse, no lenguaje natural |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-tiny.en` y mantiene su arquitectura transformer encoder-decoder, con una modificacion clave: la ventana de entrada se reduce de 30 a 10 segundos, lo que reduce el coste computacional y permite segmentar grabaciones largas en clips manejables. Se entrenaron todos los pesos excepto la tabla de posiciones. La tokenizacion se adapta a un token por caracter de salida, dado que la salida es el texto Morse (A-Z, 0-9, espacio y los signos `. , ? / =`).

El entrenamiento es completamente supervisado y sin datos reales: el profesor es la tabla Morse oficial combinada con un sintetizador, de modo que cada etiqueta es exacta. Se realizaron 16.000 pasos de 32 clips (512.000 clips en total), con un esquema de ruido creciente durante el entrenamiento para forzar al modelo a operar en SNR bajas. La funcion de perdida combina 0,6 de entropia cruzada en el decodificador y 0,4 de CTC sobre el encoder; la cabeza CTC solo se emplea en entrenamiento y no forma parte de la inferencia. Todo se ejecuto en CPU (4 nucleos, unas 8,5 horas), sin GPU.

## Capacidades

- Transcripcion automatica de codigo Morse a texto alfanumerico (A-Z, 0-9, espacio y los caracteres `. , ? / =`).
- Tolerancia al ruido: funciona con relacion senal-ruido de 0 dB sin errores (100 % de acierto en el test de estatica) y mantiene un 72,6 % de clips perfectos con ruido seis veces superior a la senal (-8 dB).
- Robustez frente a desvanecimiento de senal (fading de 6 dB): 98,2 % de clips correctos.
- Tolerancia a manipulacion irregular (sloppy hand): 98,6 % de clips correctos.
- Separacion de dos estaciones cercanas en frecuencia (150-300 Hz de separacion): 100 % de acierto.
- Generalizacion entre sintetizadores: 100 % de acierto sobre audio generado con `ebook2cw`, un programa distinto al usado en entrenamiento.
- Velocidades de 10 a 40 palabras por minuto: 100 % de acierto.
- Segmentacion de grabaciones largas mediante `play.py`, que corta en silencios.
- No dispone de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Decodificacion de grabaciones CW sinteticas en entornos de investigacion: validacion de pipelines de procesamiento de senal o generacion de datasets etiquetados, donde el 96,6 % de clips perfectos y la generalizacion entre sintetizadores permiten prototipar rapido sin un decodificador artesanal.
- Procesamiento de archivos WAV de radioaficionado en entornos controlados (repetidores, simuladores, archivos historicos digitalizados): con un clip de 10 segundos y un script de troceado en silencios, se puede transcribir un lote completo por lotes.
- Monitorizacion en tiempo real de un solo canal con SNR alta en un receptor SDR o un transceptor digital: la ventana de 10 s y el bajo coste (37M de parametros) permiten inferencia en CPU o GPU modesta.
- Separacion de estaciones cuando dos operadores transmiten con 150-300 Hz de diferencia: el modelo alcanza el 100 % en esta tarea, algo que los decodificadores clasicos no suelen abordar.
- Construccion de conjuntos de datos etiquetados para entrenar modelos de radio: el propio modelo sirve de oraculo sintetico para etiquetar audio Morse con ruido controlado.
- Educacion y entrenamiento de operadores de radioaficionado: transcripcion de practicas grabadas para evaluar velocidad y precision de copia.
- Clasificacion automatica de senales CW en sistemas de interceptacion o vigilancia espectral, como etapa previa a la decodificacion fina.

## Benchmarks y rendimiento

Resultados reportados en la model card: porcentaje de grabaciones transcritas sin ningun error (500 grabaciones por test).

| Test | Descripcion | Whisper-tiny.en original | whisper-small-morse (242M) | whisper-tiny-morse |
|---|---|---|---|---|
| Clean | senal fuerte, 15-30 wpm | 0 | 87,0 | 99,8 |
| Any speed | 10-40 wpm | 0 | 66,0 | 100 |
| Static | ruido igual a la senal (0 dB) | 0 | 0 | 100 |
| Heavy static | ruido 6 veces la senal (-8 dB) | 0 | 0 | 72,6 |
| Sloppy hand | manipulacion irregular | 0 | 67,2 | 98,6 |
| Fading | caida de senal de 6 dB | 0 | 0 | 98,2 |
| Two stations | segunda estacion a 150-300 Hz | 0 | 57,6 | 100 |
| Random letters | grupos de 5 letras, 6 dB | 0 | 35,4 | 100 |
| Unseen generator | audio de `ebook2cw`, 6 dB | 0 | 49,4 | 100 |
| **All** | | 0 | 40,3 | 96,6 |

Las diferencias frente al siguiente mejor modelo son estadisticamente significativas segun McNemar (p < 0,001). La SNR se define como potencia de senal en key-down sobre potencia de ruido en 2500 Hz. Las palabras de test no se usaron en entrenamiento y los conjuntos de test no se emplearon para seleccionar el checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (37,4M de parametros, ~150 MB de pesos) y alrededor de 0,1 GB de activaciones para clips de 10 s. Cabe holgadamente en cualquier GPU consumer, incluida una RTX 3060 de 6 GB, GTX 1650 o incluso CPU.
- GPU recomendadas: no requiere GPU; cualquier A100, H100, RTX 4090, RTX 3090 o similar es sobredimensionado. El entrenamiento completo se ejecuto en 4 nucleos de CPU.
- Cabe en GPU consumer: si, en todas las RTX desde la serie 20 en adelante y en GPUs integradas con al menos 1 GB de VRAM efectiva.
- Opciones de despliegue: la model card proporciona un ejemplo directo con `transformers` y `soundfile` (`WhisperForConditionalGeneration` + `WhisperProcessor`). No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI, aunque al estar en formato safetensors con arquitectura Whisper estandar es compatible con TGI y con el resto de runtimes de la familia Whisper. El repositorio incluye `play.py` para trocear audio largo.
- Latencia y throughput: no disponibles. El entrenamiento requirio unas 8,5 horas para 512.000 clips en 4 nucleos de CPU, lo que permite estimar una inferencia muy rapida por clip (del orden de milisegundos a decenas de milisegundos en CPU), pero no se publican mediciones formales.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | Acierto global (clips perfectos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MAIN-Lab/whisper-tiny-morse` | 37,4M | 10 s | 96,6 % | Apache-2.0 | Hugging Face, uso libre |
| `michaellin/whisper-small-morse` | 242M | No disponible | 40,3 % | No disponible en la informacion | Hugging Face |
| `openai/whisper-tiny.en` (base sin ajustar) | 37,4M | 30 s | 0 % (en Morse) | Apache-2.0 | Hugging Face |
| Decodificadores clasicos (ggmorse) | No aplica | No aplica | No medido en la model card | No disponible | Herramienta de software |

No se han publicado comparaciones frente a otros modelos neuronales de Morse ni frente a decodificadores clasicos en la informacion disponible. La diferencia de tamano entre `whisper-tiny-morse` y `whisper-small-morse` es de 6,5x a favor del primero en eficiencia, con 2,4x mas acierto global.

## Limitaciones y advertencias

- Entrenamiento y evaluacion exclusivamente con audio sintetico: no se ha probado sobre grabaciones reales de radioaficionado. El rendimiento en el espectro real puede degradarse de forma significativa.
- 8 de los 9 tests provienen del mismo sintetizador que el entrenamiento, lo que sesga los resultados a favor del modelo. Solo un test (el generador `ebook2cw`) emplea una fuente independiente.
- Entrenamiento de comparacion poco equitativo: el modelo de referencia `whisper-small-morse` se entreno con audio de su autor y se ejecuto con su prompt de transcripcion, lo que puede no reflejar su mejor rendimiento.
- El modelo procesa clips de como maximo 10 segundos. Grabaciones mas largas deben trocearse, y el script `play.py` lo hace cortando en silencios, lo que puede partir palabras si hay pausas internas.
- La salida se limita a un alfabeto reducido (A-Z, 0-9, espacio y `. , ? / =`); no se reportan signos prosignos adicionales ni caracteres extendidos.
- Riesgo de alucinacion no cuantificado: en tareas de transcripcion con ruido extremo, Whisper tiende a repetir tokens o a inventar secuencias plausibles; no se publican tasas de insercion, sustitucion o borrado.
- El modelo no se ha validado en tareas de reconocimiento de habla natural; usarlo fuera del ambito Morse producira salidas sin sentido.
- El repositorio no documenta explicitamente compatibilidad con cuantizacion (GGUF, GPTQ, AWQ) ni con runtimes de produccion como vLLM u Ollama; habria que validarlo antes de desplegarlo.
- Licencia Apache-2.0 sin restricciones comerciales, pero se recomienda revisar el aviso de copyright del modelo base `openai/whisper-tiny.en`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MAIN-Lab/whisper-tiny-morse
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Modelo de comparacion: https://huggingface.co/michaellin/whisper-small-morse
- Repositorio de codigo: carpeta `morse/` en el repositorio de MAIN Lab (enlace no disponible en la informacion proporcionada)
- Audio de ejemplo: `assets/heavy_static.wav` dentro del repositorio del modelo
- Script de utilidades: `play.py` dentro del repositorio del modelo
