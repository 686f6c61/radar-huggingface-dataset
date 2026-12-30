# mohammadraziei/telegram-tinyasr-onnx-all

## Resumen

TinyASR ONNX es una conversión no oficial a formato ONNX del modelo de reconocimiento automático del habla (ASR) TinyASR, desarrollado originalmente por Telegram Messenger (repositorio de código en GitHub de dkaraush). La conversión la mantiene Mohammad Raziei y su propósito es ofrecer modelos pequeños de transcripción de voz que se ejecuten en CPU únicamente con `onnxruntime`, sin dependencias de frameworks pesados.

El paquete cubre 44 idiomas y variantes (entre ellos español, inglés, francés, portugués, italiano, alemán, árabe, chino, japonés, coreano, hindi y varias lenguas eslavas, escandinavas y del sudeste asiático), organizados en checkpoints monolingües, bilingües y multilingües por familia lingüística. La inferencia es únicamente offline (no streaming) y no se han publicado métricas de precisión (WER/CER).

Su relevancia radica en el despliegue: al estar en ONNX con cuantización int8 y float32, se puede integrar en aplicaciones locales, dispositivos sin GPU y servicios en contenedor con un coste mínimo. La licencia es GPL-3.0, heredada de TinyASR, lo que condiciona el uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ASR (conversión ONNX del modelo TinyASR; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentación recomendada de 15 a 25 s en el script `transcribe.py`) |
| Tipos de cuantizacion | float32 (`f32`) e int8 (`i8`) |
| Idiomas soportados | 44 variantes: af, as, be, bg, bn, bs, da, el, en, es, et, fa, fi, gu, he, hr, hu, hy, is, it, ja (con variantes ja-Hira y ja-Kana), ka, kk, km, ko, ku (ku-Kurmanji, ku-Sorani), ky, lt, lv, mk, mn, my, nl, no (no-Bokmål, no-Nynorsk), or, pa, pt, si, sl, sr (incluida sr-Latn), sv |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (directorios `onnx/<checkpoint>/{f32,i8}` o `onnx/<checkpoint>/<language>/{f32,i8}`) |

## Arquitectura y entrenamiento

El modelo es una conversión a ONNX del modelo base TelegramMessenger/TinyASR. La model card no detalla la arquitectura interna (capas, atención, convolución, tamaño del encoder/decoder), el número de parámetros ni el número de tokens o composición del dataset de entrenamiento. Se indica que los checkpoints de tipo Zipformer (como `en-fa`) se convirtieron a partir del paquete INT4 original, por lo que sus ficheros `f32` no ofrecen mayor precisión que esa fuente.

La conversión se construyó con herramientas propias (`tools/tinyasr.py export --all` y `tools/release.py`), con código de decodificación proveniente de sherpa-onnx y código de Zipformer proveniente de icefall (ambos Apache-2.0). No se menciona uso de RLHF, DPO ni técnicas de alineación; al tratarse de un modelo ASR, la salida es texto transcrito, no generación libre.

## Capacidades

- Reconocimiento automático del habla en 44 idiomas y variantes, con checkpoints monolingües, bilingües y multilingües por familia lingüística (por ejemplo `en-es-it-pt`, `bg-sr-hr-bs-sl-mk`, `nl-sv-no-da-is-af`).
- Inferencia exclusivamente en CPU mediante `onnxruntime`, sin GPU.
- Soporte de entrada desde ficheros WAV, FLAC y MP3 de forma directa, además de arrays de muestras mono float32 en [-1, 1] con cualquier frecuencia de muestreo.
- Segmentación automática de ficheros largos en puntos de silencio por parte del script `transcribe.py` (bloques de 15 a 25 s).
- API Python simple (`load`, `transcribe` y `model.transcribe(samples, sample_rate)`).
- Variantes específicas para escrituras alternativas: serbio latino (`sr_latn`), japonés en Hiragana y Katakana, kurdo en Kurmanji y Sorani, noruego Bokmål y Nynorsk.
- No soporta streaming ni tool calling; no tiene capacidades de visión, audio generativo ni razonamiento multi-step propios de un LLM.

## Casos de uso

- Transcripción local de notas de voz en aplicaciones de escritorio: integrar `onnxruntime` con el checkpoint `es` en int8 permite transcribir audios cortos sin conexión y sin GPU en equipos de usuario.
- Subtitulado de contenido audiovisual en español, inglés, portugués e italiano: el checkpoint multilingüe `en-es-it-pt` cubre los cuatro idiomas y el script `transcribe.py` segmenta automáticamente los silencios de pistas largas.
- Procesado por lotes en servidores sin acelerador: al funcionar solo con CPU y ONNX, se pueden procesar colas de ficheros MP3/FLAC en contenedores pequeños sin reservar GPU.
- Atención al cliente telefónica con transcripción previa: grabar las llamadas, convertirlas a WAV mono 16 kHz con ffmpeg y pasar cada segmento al checkpoint del idioma correspondiente para obtener el texto que luego se analiza.
- Aplicaciones en dispositivos con recursos limitados (Raspberry Pi, mini-PC): la versión int8 reduce el consumo de memoria y permite desplegar transcripción en entornos embebidos.
- Investigación en lingüística de lenguas minorizadas: los checkpoints dedicados a kurdo, georgiano-armenio, indo-iraní (gu, bn, pa, si, or, as) o báltico (lt, lv) facilitan la obtención de transcripciones automáticas de corpus lingüísticos.
- Moderación y análisis de audio en foros o grupos: transcribir mensajes de voz a texto para aplicar filtros de contenido, clasificación o búsqueda sobre el material.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica de forma explícita: "Accuracy has not been benchmarked".

## Requisitos de hardware

- VRAM estimada: 0 GB por diseño; el modelo está pensado para ejecutarse solo en CPU con `onnxruntime`.
- GPU recomendadas: no necesaria. No hay datos publicados de soporte o rendimiento en GPU.
- Cabe en cualquier equipo con CPU moderna (portátil, Raspberry Pi, contenedor sin GPU); no se detallan requisitos mínimos de RAM, aunque el tamaño total del repositorio es de 17,7 GB por incluir todos los checkpoints en f32 e i8, y el autor recomienda descargar solo el checkpoint necesario (por ejemplo, `onnx/fa/i8`).
- Opciones de despliegue: `onnxruntime` en Python (`pip install -r requirements.txt`), o directamente la API de `onnxruntime` en otros lenguajes. El autor planea integrarlo en su librería `libspeech`.
- Latencia y throughput estimados: no disponible. El script segmenta audios en bloques de 15 a 25 s, lo que sugiere un procesado por tramos, pero no se ofrecen cifras de tiempo real.

## Comparativa con modelos similares

No se han proporcionado datos suficientes para comparar con alternativas concretas; a continuación se ofrece una comparación cualitativa con alternativas conocidas de ASR en CPU/ONNX, sin cifras de rendimiento:

| Modelo | Idiomas | Formato | Licencia | Contexto/segmentacion |
|---|---|---|---|---|
| TinyASR ONNX (este) | 44 variantes | ONNX (f32/int8) | GPL-3.0 | Offline, tramos de 15-25 s |
| Whisper (OpenAI) en ONNX | ~99 idiomas | ONNX / GGUF | MIT | Offline, ventanas de 30 s |
| Vosk | ~20 idiomas | Kaldi/ONNX | Apache-2.0 / GPL | Offline, streaming opcional |

La principal diferencia práctica de TinyASR ONNX frente a Whisper ONNX es la licencia (GPL-3.0 frente a MIT) y el número de idiomas; frente a Vosk, TinyASR ONNX no ofrece streaming.

## Limitaciones y advertencias

- Solo offline: no soporta transcripción en streaming. Para ficheros largos es necesario segmentar (el script lo hace en tramos de 15 a 25 s).
- Precisión sin evaluar: no hay métricas públicas de WER/CER, por lo que no se puede garantizar calidad en producción sin validación previa.
- Los checkpoints Zipformer (como `en-fa`) se convirtieron desde el formato INT4, por lo que la versión `f32` no es más precisa que la fuente cuantizada.
- En modelos bilingües, el texto transcrito puede salir vacío en audios largos cuando el idioma dominante es el otro.
- Licencia GPL-3.0: impone obligaciones de copyleft. El uso en productos propietarios o servicios cerrados requiere revisión legal, al igual que la integración en software distribuido.
- La conversión es no oficial (no distribuida por Telegram Messenger); el autor original no respalda este formato ONNX.
- Sesgos: no se ha documentado evaluación de sesgos por acento, género o dialecto; los modelos multilingües cubren familias lingüísticas concretas y pueden tener peor rendimiento fuera de ellas.
- Formatos de entrada: solo WAV, FLAC y MP3 directos; otros formatos (M4A, OGG, etc.) requieren conversión previa con ffmpeg.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mohammadraziei/telegram-tinyasr-onnx-all
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Código fuente de TinyASR: https://github.com/dkaraush/tinyasr
- Proyecto del autor (integración futura): https://github.com/MohammadRaziei/libspeech
- sherpa-onnx (código de decodificación): https://github.com/k2-fsa/sherpa-onnx
- icefall (código Zipformer): https://github.com/k2-fsa/icefall
