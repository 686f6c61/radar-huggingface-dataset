# litert-community/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2.0 para LiteRT-LM y MediaPipe es una conversión cuantizada del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0, publicada por la comunidad litert-community. El repositorio contiene dos ficheros `.litertlm` de 2,15 GB cada uno (int8), pensados para inferencia en dispositivo (on-device) en Android y en servidores x86-64 Linux mediante LiteRT-LM y MediaPipe.

El modelo transcribe voz en inglés con puntuación y mayúsculas, manteniendo muletillas como "uh" (modo verbatim del modelo original). Acepta audio a 16 kHz y trabaja con una ventana de entrada de 30 segundos. Su relevancia actual radica en que permite ASR local sin depender de la nube, con ejecución verificada en CPU de Pixel 8a, Snapdragon Galaxy S26 y servidores Ubuntu 24.04.

La información disponible no detalla la arquitectura interna ni el número de parámetros del modelo original; los datos se limitan a los ficheros convertidos, los requisitos de runtime y las pruebas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos) |
| Tipos de cuantizacion | int8 (dos ficheros `.litertlm` de 2,15 GB) |
| Idiomas soportados | en (inglés; el exportador admite ar, de, el, es, fr, it, ja, ko, nl, pl, pt, vi, zh y auto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / MediaPipe, TFLite empaquetado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base CohereLabs/cohere-transcribe-2.0 ni sobre su proceso de entrenamiento en la documentación proporcionada. Los ficheros publicados son conversiones cuantizadas a int8 del modelo original, empaquetadas en formato `.litertlm` para su uso con LiteRT-LM y MediaPipe.

Un detalle técnico relevante es que la conversión no exporta las cabezas de timestamps del modelo original, por lo que los ficheros resultantes no generan marcas de tiempo por palabra. Además, el tokenizador empaquetado cuenta con un vocabulario de 16.384 tokens y carece del token `<|translate|>`, lo que provoca problemas si se configura un idioma de sesión en LiteRT-LM v0.20.0 a v0.20.2 (el runtime reconstruye el prompt con tokens de control de Whisper fuera del vocabulario). La recomendación es dejar el idioma de sesión sin definir.

## Capacidades

- Transcripción de voz en inglés con puntuación y mayúsculas.
- Modo verbatim: conserva muletillas como "uh".
- Entrada de audio a 16 kHz con ventana de 30 segundos.
- Ejecución en dispositivo (on-device) en CPU, tanto en Android como en Linux x86-64.
- Compatibilidad con MediaPipe 1.2.0 (primer fichero) y LiteRT-LM v0.19.0 o v0.20.0+ (según fichero).
- No soporta timestamps por palabra.
- No soporta GPU en Android (falla la compilación del modelo con el delegado GPU).
- No probado en NPU.
- El exportador permite generar versiones en otros idiomas (árabe, alemán, griego, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita, chino y detección automática), aunque solo se ha probado inglés.

## Casos de uso

- Transcripción local en aplicaciones Android: integrar el fichero `.litertlm` en una app construida sobre LiteRT-LM v0.19.0 o v0.20.2 para dictado o notas de voz sin conexión, aprovechando la ejecución verificada en CPU de Pixel 8a y Galaxy S26.
- Procesamiento por lotes en servidor Linux: usar MediaPipe 1.2.0 en un servidor Ubuntu 24.04 x86-64 para transcribir ficheros WAV de 16 kHz mono en pipelines internos, sin GPU.
- Subtitulado de clips cortos: la ventana de 30 segundos encaja con fragmentos de audio breves; el resultado incluye puntuación y mayúsculas, lo que reduce el postprocesado.
- Accesibilidad en dispositivos móviles: transcripción en tiempo real de conversaciones o clases en inglés directamente en el terminal, sin enviar audio a servicios externos.
- Prototipado de asistentes de voz: servir como componente ASR en prototipos con LiteRT-LM antes de escalar a un modelo mayor o a otro idioma.
- Generación de versiones multilingües: a partir del checkpoint original y el script `export_cohere_asr_v2.py`, exportar el modelo a español, francés, alemán u otros idiomas soportados por el conversor y empaquetarlo con `pack_speech2text.py`.
- Evaluación de ASR on-device: comparar latencia y calidad de transcripción en CPU móvil frente a soluciones en la nube en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en las pruebas realizadas; la inferencia se ha ejecutado en CPU. Tamaño de cada fichero: 2,15 GB en disco.
- GPU recomendadas: no disponible; en Android la ejecución con `--backend=gpu` falla (`Failed to compile model`, `Failed to modify graph with delegate`) en Pixel 8a con LiteRT-LM v0.19.0 y v0.20.2.
- Cabe en dispositivos móviles: verificado en CPU de Pixel 8a (Android) y Snapdragon Galaxy S26 (SM-S942Q, Android 16, API 31+).
- Servidores: verificado en CPU de x86-64 Ubuntu 24.04 con MediaPipe 1.2.0 y LiteRT-LM v0.20.2.
- Opciones de despliegue: MediaPipe 1.2.0 (Python), LiteRT-LM `omni_runner` (Android arm64 y Linux). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos comparativos con otros modelos ASR.

## Limitaciones y advertencias

- Solo se ha probado inglés; ambos ficheros están configurados para inglés. Para otros idiomas hay que reexportar desde el checkpoint original.
- No genera timestamps por palabra (las cabezas correspondientes no se exportaron).
- En LiteRT-LM v0.20.0 a v0.20.2, configurar el idioma de sesión con un código de Whisper (incluso `en`) provoca que el prompt se reconstruya con tokens fuera del vocabulario de 16.384 tokens; dejar el idioma de sesión sin definir.
- El fichero v2 no funciona con LiteRT-LM v0.19.0 (error en `stateless_decoder.cc:96` en Pixel 8a).
- GPU en Android no funcional; usar `--backend=cpu`.
- NPU no probada.
- Ventana de audio limitada a 30 segundos por entrada.
- Riesgo de errores de transcripción y de sesgo lingüístico propios de un modelo entrenado y ajustado solo para inglés; no se documentan sesgos específicos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Notas del conversor ASR (hf-to-litertlm): https://github.com/john-rocky/hf-to-litertlm/blob/1cf1c308078921d092ca67ad8dc9e3ecbbef1baa/docs/asr-route.md#cohere-transcribe-2-cohere_asr_v2-the-whisper-type
