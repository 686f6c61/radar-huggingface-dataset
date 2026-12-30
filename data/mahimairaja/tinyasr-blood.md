# mahimairaja/tinyasr.blood

## Resumen
tinyasr.blood es una distribucion ejecutable (runtime y binario precompilado) del modelo de reconocimiento automatico del habla TinyASR de TelegramMessenger, empaquetada por el autor mahimairaja para ejecutarse sobre la GPU de Macs con Apple Silicon mediante Metal. El proyecto no reentrena ni modifica los pesos: aporta un motor propio escrito en el lenguaje Blood y Metal, junto con los ficheros cuantizados en formato TZF y un detector de actividad de voz (Silero VAD) para segmentar audio por silencios.

El problema que resuelve es la transcripcion local de audio sin dependencias de API externas ni coste por minuto, orientada a macOS 15 o posterior sobre Apple Silicon. Segun la model card, procesa 10 minutos de audio en aproximadamente 3 segundos en un MacBook M4 (incluyendo la carga del modelo) cuando la segmentacion se hace por silencios, frente a 3,9 segundos de TinyASR ejecutado con 4 hilos.

Es relevante por su enfoque de inferencia en el dispositivo: un unico binario `tinyasr-blood`, pesos cuantizados y soporte de transcripcion de ficheros y de microfono en tiempo real. El modelo base TinyASR fue entrenado principalmente con YODAS v3 y esta publicado bajo licencia Apache 2.0. Solo el ingles esta probado hasta la fecha, pese a que el paquete de pesos se denomine `en-es-it-pt.tzf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento automatico del habla (TinyASR); el detalle de capas no esta disponible en la informacion proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible (la ventana se gestiona por segmentacion de audio con VAD, en tramos de unos 20 segundos en modo fijo) |
| Tipos de cuantizacion | Pesos cuantizados del modelo base TelegramMessenger/TinyASR (formato TZF, comprimido con gzip); no se detallan los esquemas de cuantizacion |
| Idiomas soportados | Ingles (unico idioma probado; el paquete se etiqueta `en-es-it-pt` pero los otros idiomas no estan verificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | TZF (comprimido como `.tzf.gz`) y ONNX para el detector VAD (`silero_vad.onnx`) |

## Arquitectura y entrenamiento
El modelo de reconocimiento es TinyASR, desarrollado por dkaraush y publicado por TelegramMessenger bajo licencia Apache 2.0. tinyasr.blood no lo reentrena ni lo modifica: distribuye los pesos cuantizados y un motor de inferencia propio implementado en el lenguaje Blood y en Metal, disenado especificamente para GPUs de Apple Silicon. El pipeline completo combina el modelo con Silero VAD (MIT) para recortar el audio en silencios y evitar la perdida de palabras que ocurre cuando se corta cada 20 segundos de forma mecanica.

En cuanto a los datos de entrenamiento, la model card indica que TinyASR se entreno principalmente sobre YODAS v3 (dataset `espnet/yodas3`, licencia CC BY 3.0). No se proporciona informacion sobre el numero de tokens, la composicion exacta del corpus ni sobre etapas de alineamiento o ajuste fino (RLHF/DPO). La innovacion tecnica del paquete es de ingenieria de despliegue: inferencia en Metal con carga de modelo incluida, transcripcion por lotes de ficheros WAV de 16 kHz mono y modo `live` que imprime frases terminadas mientras se habla.

## Capacidades
- Transcripcion de audio a texto en ficheros WAV de 16 kHz, mono y PCM 16 bits (la model card incluye el comando `ffmpeg` de conversion).
- Transcripcion en tiempo real desde el microfono mediante el modo `live`, que emite frases conforme se completan.
- Segmentacion por actividad de voz con Silero VAD para mejorar la precision y reducir el tiempo de proceso.
- Procesamiento local en GPU Metal sin claves de API ni facturacion por minuto.
- Ejecucion sobre macOS 15 o superior en equipos Apple Silicon.
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas de tiempo, tool calling ni otros idiomas verificados.

## Casos de uso
- Dictado y notas de voz en macOS: el modo `live` transcribe frases terminadas al hablar por el microfono, adecuado para uso personal en un MacBook con Apple Silicon sin enviar audio a la nube.
- Transcipcion de reuniones y grabaciones largas: con 10 minutos de audio procesados en unos 3 segundos incluyendo la carga del modelo en un M4, es viable transcribir horas de audio en lotes (`transcribe` sobre ficheros WAV) con coste marginal practicamente nulo.
- Subtitulado offline de contenido audiovisual en ingles: convertir la pista de audio a WAV de 16 kHz mono y transcribir, util cuando no se puede subir material a servicios externos por confidencialidad.
- Procesamiento de audio sensible en entornos regulados: al ejecutarse en el dispositivo con un binario local y sin API, encaja en flujos donde el audio no puede salir del equipo (sanidad, legal, periodismo).
- Prototipado de agentes de voz: integrar el binario en scripts o aplicaciones macOS para obtener texto en tiempo real y alimentar un LLM local, con la ventaja de que la latencia de ASR es baja (segundos para varios minutos de audio).
- Investigacion y evaluacion de ASR en hardware de consumo: comparar rendimiento y calidad frente a TinyASR ejecutado en CPU con 4 hilos, usando la tabla de tiempos publicada por el autor como referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (WER, MMLU u otros) en la informacion disponible. Unicamente hay datos de velocidad medidos en un MacBook M4 con 10 minutos de audio, carga de modelo incluida:

| Segmentacion | tinyasr.blood | TinyASR, 4 hilos |
|---|---|---|
| Cortes por silencios (recomendado) | aproximadamente 3 s | 3,9 s |
| Cortes cada 20 segundos | aproximadamente 1,5 s | 2,3 s |

## Requisitos de hardware
- Plataforma obligatoria: Mac con Apple Silicon y macOS 15 o superior (GPU Metal).
- Uso de memoria/vRAM: no se especifica en la informacion disponible; el repositorio declara un tamano de 0,0 GB, por lo que el paquete es muy pequeno y compatible con equipos de memoria unificada modesta.
- GPU recomendadas: GPU integrada de Apple Silicon (el ejemplo de rendimiento usa un chip M4).
- No hay soporte documentado para GPUs NVIDIA ni para ejecucion en CPU de servidores.
- Opciones de despliegue: binario `tinyasr-blood` descargado desde Hugging Face con `hf download`, con los modos `transcribe` y `live`; pesos en formato TZF y detector `silero_vad.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es de ASR, no de texto generativo).
- Latencia y throughput: alrededor de 3 segundos por cada 10 minutos de audio con cortes por silencios en un M4, es decir, en torno a 200 veces tiempo real.
- Nota: el binario no esta notarizado por Apple, por lo que requiere ejecutar `xattr -c tinyasr-blood` antes de usarlo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyasr.blood | ASR sobre Metal (Apple Silicon) | no disponible | no disponible (segmentacion VAD) | Apache 2.0 | Hugging Face y GitHub |
| TelegramMessenger/TinyASR | ASR (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper (OpenAI) | ASR multilingue | no disponible en esta ficha | ventana de 30 s | MIT | Amplia (llama.cpp, WhisperX, etc.) |
| Silero VAD | Detector de voz (complementario) | no disponible | no aplica | MIT | GitHub y ONNX |

La comparativa detallada con Whisper u otros modelos de reconocimiento del habla no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Solo el ingles esta probado; aunque el paquete de pesos se llame `en-es-it-pt.tzf`, los idiomas espanol, italiano y portugues no estan verificados y pueden dar resultados incorrectos.
- Con cortes fijos cada 20 segundos el autor advierte de que se pueden perder algunas palabras; se recomienda la segmentacion por silencios.
- Sesgos: no hay informacion sobre sesgos de acento, genero o variedades dialectales del ingles.
- Riesgo de alucinacion y errores de transcripcion inherente a un modelo de ASR pequeno; no hay tasas de WER publicadas.
- Restriccion de plataforma: requiere Apple Silicon y macOS 15 o posterior; no funciona en Linux, Windows ni GPUs NVIDIA.
- El binario no esta notarizado por Apple y hay que eliminar la cuarentena con `xattr -c`; en entornos gestionados esto puede chocar con politicas de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de TinyASR y su entrenamiento usa YODAS v3 (CC BY 3.0), cuyas condiciones de atribucion deben revisarse al redistribuir derivados.
- El proyecto es independiente y no esta afiliado a los autores de TinyASR; con 0 descargas y 1 like, la validacion comunitaria es practicamente inexistente.
- No se documentan marcas de tiempo, diarizacion ni deteccion de idioma.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mahimairaja/tinyasr.blood
- Repositorio GitHub: https://github.com/mahimairaja/tinyasr.blood
- Release v0.1.0: https://github.com/mahimairaja/tinyasr.blood/releases/tag/v0.1.0
- Licencia del modelo: https://huggingface.co/mahimairaja/tinyasr.blood/blob/main/LICENSE
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Autoria de TinyASR: https://github.com/dkaraush/tinyasr
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Silero VAD: https://github.com/snakers4/silero-vad
- Motor Blood: https://github.com/anomalyco/blood
