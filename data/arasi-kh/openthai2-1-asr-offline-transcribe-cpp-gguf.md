# arasi-kh/OpenThai2.1-ASR-Offline-transcribe-cpp-GGUF

## Resumen
OpenThai2.1-ASR-Offline-transcribe-cpp-GGUF es una conversion no oficial del modelo de reconocimiento automatico del habla (ASR) iapp/OpenThai2.1-ASR-Offline-20261212, realizada por Isara Khambut (arasi-kh) a formato GGUF Q8_0 para su uso con transcribe.cpp y la aplicacion de dictado Hex. El modelo original lo desarrolla iApp Technology Co., Ltd. y esta especializado en transcripcion de tailandes, con capacidad para reconocer palabras en ingles escritas en alfabeto latino.

El modelo base parte de OpenAI Whisper large-v3-turbo y ha sido ajustado (fine-tune) para tailandes, con 808.904.208 parametros (aproximadamente 809M) y una ventana de contexto derivada de la arquitectura Whisper. Esta conversion permite ejecutar la transcripcion de forma local y offline en equipos de consumo, sin depender de servicios en la nube, lo que resulta relevante para aplicaciones de dictado, subtitulado y transcripcion en entornos con requisitos de privacidad o sin conectividad.

La relevancia actual radica en que facilita el despliegue en local de un ASR tailandes de calidad mediante un unico archivo GGUF de 886 MB, integrable en Hex v3.9.0 o en la CLI de transcribe.cpp. No obstante, se trata de una conversion no oficial, sin soporte de iApp, y la precision del formato Q8_0 no ha sido medida exhaustivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), fine-tune de whisper-large-v3-turbo |
| Parametros totales | 808.904.208 (~809M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Whisper large-v3-turbo; no se especifica en la informacion) |
| Tipos de cuantizacion | Q8_0 (233 tensores en Q8_0, 356 tensores pequenos en F32) |
| Idiomas soportados | th (tailandes), en (ingles) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | GGUF (compatible con transcribe.cpp; no compatible con whisper.cpp ni llama.cpp) |
| Tamano del archivo | 886 MB (`OpenThai2.1-ASR-Offline-20261212-Q8_0.gguf`) |
| SHA-256 | `943b03ea343086b459df975c6521cc62f449881f02ddd760ef59576d23c367df` |
| Libreria | transcribe.cpp |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Whisper de OpenAI (encoder-decoder transformer), concretamente un fine-tune de whisper-large-v3-turbo. El modelo original fue entrenado por iApp Technology para reconocimiento de voz en tailandes, con capacidad para transcribir palabras en ingles usando alfabeto latino. Esta version GGUF es una conversion pura de formato: no hubo reentrenamiento ni fine-tuning adicional.

El proceso de conversion, reproducible segun la model card, consistio en convertir los safetensors originales (F32) a GGUF mediante el convertidor de transcribe.cpp (rama `hex/0.6.0-allowed-languages`, commit `e5570b1e4584eacfb075d245366dc22a940e0f6e`), usando la variante `whisper-large-v3-turbo`, y posteriormente cuantizar a Q8_0. Como el convertidor no tiene entrada para este fine-tune, se escribio temporalmente el nombre estandar de Whisper y la licencia MIT en los metadatos, que luego se reescribieron con `scripts/fix_metadata.py` para reflejar el nombre y la licencia correctos (OpenThai Community License 1.1). Los tensores son identicos byte a byte a la salida del convertidor y la transcripcion de un clip de prueba es la misma antes y despues de reescribir los metadatos.

## Capacidades
- Reconocimiento automatico del habla en tailandes (th) con soporte para palabras en ingles escritas en alfabeto latino.
- Transcripcion offline y local, sin necesidad de conexion a internet ni servicios en la nube.
- Entrada de audio en WAV mono a 16 kHz (se recomienda convertir con `ffmpeg -i in.mp3 -ar 16000 -ac 1 audio.wav`).
- Integracion con la aplicacion de dictado Hex (probado con Hex v3.9.0 en MacBook Air M2, 16 GB) y con la CLI de transcribe.cpp.
- No anade puntuacion automaticamente a la transcripcion.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso
- Dictado por voz en tailandes: el modelo puede integrarse en la aplicacion Hex para convertir voz a texto en tiempo real en un MacBook Air M2 con 16 GB, gracias a que el archivo Q8_0 de 886 MB cabe en memoria unificada y se ejecuta en CPU.
- Transcripcion de audio offline en entornos sin conectividad: al ser un modelo local en GGUF, permite transcribir grabaciones en tailandes en equipos aislados o con requisitos de privacidad, sin enviar audio a servidores externos.
- Subtitulado de contenido audiovisual tailandes: se puede procesar audio de programas de television o videos (como los clips de TVSpeech usados en la prueba rapida) y generar transcripciones en tailandes con palabras en ingles en alfabeto latino.
- Procesamiento por lotes en pipelines de datos: mediante la CLI `transcribe-cli -m <gguf> --language th audio.wav` se pueden transcribir grandes volumenes de archivos WAV en servidores o estaciones de trabajo con CPU, sin GPU dedicada.
- Investigacion en ASR tailandes: el modelo sirve como punto de partida reproducible (conversion documentada paso a paso) para experimentar con cuantizacion Q8_0 y comparar con los pesos F32 originales.
- Aplicaciones de accesibilidad: integracion en herramientas de dictado para usuarios tailandeses que necesiten escribir texto por voz en equipos de consumo con recursos limitados.
- Prototipado rapido de asistentes de voz locales: el modelo puede combinarse con otros componentes en una arquitectura local para construir prototipos de asistentes que entiendan tailandes sin depender de APIs.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente una prueba rapida (smoke test) con dos clips de unos 30 segundos de un programa de television tailandes del conjunto de test TVSpeech, ejecutada en backend CPU:

| | Texto (extracto) |
|---|---|
| Referencia | ...ทำให้การเมืองเดี๋ยวนี้มันถึง fluid มาก... สถาบันนึงคือ NGO... เรียกว่า think tank... |
| Este archivo | ...ทำให้การเมืองเดี๋ยวนี้มันถึง fluid มาก... สถาบันหนึ่งคือ NGO... เรียกว่าติงแตง... |

El autor indica explicitamente que se trata de una prueba de humo y no de un benchmark, y que la precision de Q8_0 no se ha medido en un conjunto de test completo. Para cifras de precision, remite a la model card original (medidas sobre los pesos F32 originales).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el archivo Q8_0 ocupa 886 MB, por lo que la huella en memoria es del orden de 1 GB o algo superior durante la inferencia.
- GPU recomendadas: no se especifican; la prueba documentada se realizo en backend CPU.
- Cabe en GPU de consumo: si, el tamano del archivo (886 MB) es compatible con cualquier GPU de consumo moderna, aunque no se han publicado pruebas especificas en GPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli` y libreria), aplicacion Hex v3.9.0 (Local transcription). No funciona con whisper.cpp ni llama.cpp.
- Latencia y throughput estimados: no disponibles; la unica referencia es que se probo en un MacBook Air (M2, 16 GB) con Hex v3.9.0, sin cifras de latencia publicadas.
- Entrada de audio: WAV mono a 16 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1-ASR-Offline-transcribe-cpp-GGUF (este) | ~809M | no disponible | th, en | OpenThai Community License 1.1 | GGUF Q8_0, 886 MB |
| iapp/OpenThai2.1-ASR-Offline-20261212 (original) | ~809M | no disponible | th, en | OpenThai Community License 1.1 | safetensors F32 |
| OpenAI whisper-large-v3-turbo (modelo base) | no disponible en la informacion | no disponible | multilingue (no detallado) | MIT | pesos originales de OpenAI |

El modelo original y esta conversion comparten arquitectura, parametros y licencia; la diferencia principal es el formato (safetensors F32 frente a GGUF Q8_0) y el tamano en disco. Frente a whisper-large-v3-turbo, este modelo esta especializado en tailandes mediante fine-tune y cambia la licencia a OpenThai Community License 1.1.

## Limitaciones y advertencias
- Conversion no oficial: no esta hecha, respaldada ni soportada por iApp Technology; los usuarios deben remitirse a la model card original para benchmarks y limites.
- Precision de Q8_0 no medida: la cuantizacion puede degradar la precision respecto a los pesos F32 originales; la prueba rapida muestra diferencias en la transcripcion (por ejemplo, "think tank" frente a "ติงแตง").
- No anade puntuacion: las transcripciones carecen de signos de puntuacion automaticos.
- Idiomas limitados: solo tailandes e ingles; no se documenta soporte para otros idiomas.
- Compatibilidad restringida: el archivo GGUF solo funciona con transcribe.cpp y Hex; no es compatible con whisper.cpp ni con llama.cpp.
- Metadatos reescritos: durante la conversion se escribio temporalmente el nombre estandar de Whisper y la licencia MIT en los metadatos, que luego se corrigieron; conviene verificar los metadatos si se reutiliza el archivo en otras herramientas.
- Restricciones de licencia: OpenThai Community License 1.1 permite uso gratuito para investigacion, docencia, uso personal y pruebas; el uso comercial es gratuito si los ingresos anuales de todo el grupo son de 10 millones de USD o menos; organizaciones mayores necesitan una licencia Enterprise de iApp (sale@iapp.co.th). Al compartir el modelo deben conservarse los archivos LICENSE y NOTICE.
- Riesgo de alucinacion: no se documenta de forma especifica para este modelo; como todo ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no vistos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/arasi-kh/OpenThai2.1-ASR-Offline-transcribe-cpp-GGUF
- Modelo base original: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212
- transcribe.cpp (repositorio): https://github.com/anomalyco/transcribe.cpp
- Hex (aplicacion de dictado): https://github.com/anomalyco/hex
- Perfil del autor: https://huggingface.co/arasi-kh
- Contacto de licencias Enterprise de iApp: sale@iapp.co.th
