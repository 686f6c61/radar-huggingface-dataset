# mattt/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs. La conversión la firma mattt (Mattt Thompson) y está pensada para ejecutarse de forma nativa en Apple Silicon a través de la librería AnySpeechRecognizer, que expone la misma API que el `SpeechTranscriber` de Apple. El modelo base se distribuye bajo licencia Apache 2.0 y cubre 14 idiomas.

El problema que resuelve es el de la transcripción local en dispositivos Apple sin depender de servicios en la nube: la conversión divide el modelo en tres componentes Core ML (encoder de audio, decoder de texto con caché KV y alineador de palabras) con pesos en float16, lo que permite transcribir audio con marcas de tiempo a nivel de palabra en un Mac. El repositorio ocupa 0,94 GB y el pico de memoria residente durante la transcripción de un archivo de 5 minutos es de 1,57 GB.

La relevancia actual radica en que ofrece una alternativa on-device con calidad cercana al modelo original: en LibriSpeech test-clean el WER es del 1,94 %, idéntico al de transformers con decodificación greedy, y en FLEURS alemán la diferencia es de apenas 0,04 puntos porcentuales. Es una opción interesante para desarrolladores de aplicaciones macOS/iOS que necesiten ASR multilingüe con timestamps sin salir del ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + decoder de texto con caché KV + alineador de palabras (conversión Core ML del modelo original) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 35 segundos por resultado final |
| Tipos de cuantizacion | Pesos en float16 (encoder y decoder); no se documentan otras cuantizaciones |
| Idiomas soportados | 14: arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`): AudioEncoder, TextDecoder y WordAligner |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo original de Cohere Labs, dividida en tres programas Core ML con estado: un encoder de audio (735,17 MB) que procesa la señal acústica, un decoder de texto (151,53 MB) con caché KV para la generación autorregresiva y un alineador de palabras (53,85 MB) que produce las marcas de tiempo. Los pesos del encoder y del decoder se almacenan en float16. El modelo requiere programas ML con estado, disponibles desde iOS 18 y macOS 15.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de esta conversión no los detalla. La innovación técnica destacable es la propia conversión: se verificó contra el modelo original en transformers sobre 28 clips de prueba (dos por idioma), obteniendo 28 transcripciones idénticas, 2.049 de 2.050 tokens coincidentes y, de 953 palabras, 951 con tiempos idénticos y las 953 dentro de un margen de 20 ms. Las herramientas de conversión fueron Python 3.12.12, PyTorch 2.8.0, transformers 5.27.0 y coremltools 9.0 sobre macOS 27.0.1.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con identificación automática del idioma por segmento (o selección manual por parte del llamador).
- Marcas de tiempo a nivel de palabra mediante el componente WordAligner.
- Procesamiento de archivos de audio completos, con resultados finales por segmento de hasta 35 segundos.
- Integración con la API de `SpeechTranscriber` de Apple a través de AnySpeechRecognizer.
- Ejecución local en Apple Silicon, sin llamadas a servicios externos.
- No ofrece resultados parciales (volátiles), valores de confianza ni transcripciones alternativas.
- No se documenta soporte de tool calling, agentes ni otras modalidades (visión, audio generativo).

## Casos de uso

- Transcripción de reuniones en macOS: la app puede procesar grabaciones de audio y generar actas con marcas de tiempo por palabra, útil para saltar a momentos concretos de la conversación; el pico de memoria de 1,57 GB permite hacerlo en un portátil sin GPU dedicada.
- Subtitulado de vídeo multilingüe: el modelo identifica el idioma por segmento en 14 lenguas, lo que simplifica pipelines de subtitulado para contenido con varios idiomas o invitados extranjeros.
- Búsqueda en archivos de audio: los timestamps a nivel de palabra permiten indexar transcripciones y construir búsqueda por palabra clave dentro de podcasts o grabaciones largas.
- Dictado en aplicaciones de productividad: integrado vía AnySpeechRecognizer con la API de `SpeechTranscriber`, se puede ofrecer dictado local en apps macOS sin enviar audio a la nube, relevante para sectores con requisitos de privacidad.
- Accesibilidad: generación de transcripciones con tiempos para personas con discapacidad auditiva en contenido en inglés, español, francés, alemán, japonés y otros diez idiomas.
- Análisis de llamadas de atención al cliente: transcripción local de grabaciones para extraer texto y tiempos, con la ventaja de que los datos no abandonan el dispositivo; conviene trocear el audio en segmentos de hasta 35 segundos.
- Investigación en ASR: la conversión sirve como referencia para comparar el rendimiento de Core ML frente a transformers en el mismo hardware, con cifras publicadas de WER y CER.

## Benchmarks y rendimiento

| Conjunto de prueba | Medida | Tasa de error (Core ML) | Transformers, mismos archivos |
|---|---|---|---|
| LibriSpeech test-clean (252 archivos) | WER | 1,94 % | 1,94 % |
| LibriSpeech test-other (281 archivos) | WER | 3,34 % | 3,36 % |
| LibriSpeech test-clean, archivos de 3 a 8 minutos (6 archivos) | WER | 1,33 % | no ejecutado |
| LibriSpeech test-other, archivos de 3 a 8 minutos (6 archivos) | WER | 2,20 % | no ejecutado |
| FLEURS alemán (100 archivos) | WER | 3,80 % | 3,84 % |
| FLEURS francés (100 archivos) | WER | 5,59 % | 5,59 % |
| FLEURS japonés (100 archivos) | CER | 4,42 % | 4,42 % |

Mediciones realizadas el 2026-12-08 con `Tools/natural-speech-eval.py` de AnySpeechRecognizer. El WER cuenta palabras tras pasar a minúsculas y eliminar puntuación; el CER cuenta caracteres tras normalización NFKC y minúsculas, sin puntuación, símbolos ni espacios. Los conjuntos FLEURS son los primeros 100 archivos de test de cada idioma.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el modelo usa memoria unificada. Pico de huella física de 0,56 GB y pico de memoria residente de 1,57 GB al transcribir un archivo de 5 minutos en un Mac.
- GPU recomendadas: Apple Silicon; la conversión se probó únicamente en un Mac con M4 Max.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente; no se ha probado en iPhone ni iPad.
- Opciones de despliegue: Core ML a través de AnySpeechRecognizer (variante `.transcribe2Nano`), con descarga y verificación de assets mediante `AssetInventory` o carga desde un directorio local.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisitos de sistema: Core ML con programas ML con estado, iOS 18 y macOS 15 o superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Core ML (esta ficha) | no disponible | 35 s por segmento | 14 | Apache 2.0 | Core ML |
| Cohere Transcribe 2.0 Nano (original) | no disponible | 35 s por segmento | 14 | Apache 2.0 | transformers |
| Whisper (variantes de OpenAI) | no disponible en la información | no disponible | multilingüe | MIT | múltiples |
| SpeechTranscriber de Apple | no disponible | no disponible | no disponible | propietaria | API del sistema |

No se dispone de datos de benchmarks comparativos con Whisper u otros modelos ASR en la información proporcionada; la comparación directa disponible es con el modelo original en transformers, cuyas tasas de error son prácticamente idénticas (diferencias de 0,00 a 0,04 puntos porcentuales en los conjuntos medidos).

## Limitaciones y advertencias

- Solo transcribe archivos; no ofrece resultados parciales o volátiles, lo que impide su uso en dictado en tiempo real.
- Cada resultado final cubre un segmento de hasta 35 segundos de audio; es necesario trocear grabaciones largas.
- No devuelve valores de confianza ni transcripciones alternativas, y el idioma identificado no se reporta al llamador.
- La model card original desaconseja la identificación automática de idioma en clips de menos de 4 segundos.
- La conversión solo se ha probado en un Mac con M4 Max; no hay validación en iPhone ni iPad.
- No se documentan sesgos específicos del modelo, pero al ser un sistema ASR hereda los sesgos acústicos y lingüísticos de sus datos de entrenamiento; el riesgo de alucinación existe en pasajes con ruido o audio poco claro.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del modelo original de Cohere Labs.
- Requiere iOS 18 o macOS 15 como mínimo por el uso de programas ML con estado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mattt/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- AnySpeechRecognizer: https://github.com/mattt/AnySpeechRecognizer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
