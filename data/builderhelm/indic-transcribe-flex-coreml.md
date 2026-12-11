# BuilderHelm/indic-transcribe-flex-coreml

## Resumen

Indic-Transcribe Flex · Core ML es una conversión a Core ML del modelo de reconocimiento automático de voz (ASR) Indic-Transcribe Flex, desarrollado originalmente por Bodhan AI en colaboración con AI4Bharat. La conversión la firma BuilderHelm y está pensada para ejecutar transcripción de voz totalmente offline sobre Apple Silicon, sin depender de servicios en la nube. El paquete se distribuye como tres `mlpackage` (frontend de extracción de características, encoder y decoder con caché de atención) más el tokenizador original.

El modelo cubre 27 lenguas de la India y el inglés indio, con soporte explícito de Hinglish (hindi romanizado) y un modo de detección automática de idioma. El repositorio ocupa 2,4 GB e incluye pesos en FP16 para encoder y decoder, y FP32 para el frontend. Está integrado en el producto ZenVoice para Mac, lo que da una idea del caso de uso principal: dictado y transcripción de ficheros en local.

Su relevancia actual radica en dos factores: por un lado, la cobertura amplia de lenguas indias (incluidas lenguas de bajos recursos como bhili, haryanvi, santali o bodo) en un único modelo; por otro, el despliegue on-device en Apple Silicon, que evita enviar audio a terceros y permite funcionar sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (arquitectura exacta del modelo base no disponible), exportado a Core ML en tres paquetes: frontend de features, encoder y decoder con caché de atención con estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; cada petición acepta como máximo 30 segundos de audio a 16 kHz mono |
| Tipos de cuantizacion | FP16 (encoder y decoder), FP32 (frontend) |
| Idiomas soportados | 27: as, bgc (bhili), bhb (bhili), bho, bn, brx, doi, en, gu, hi, hne, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Indic Open Model License (licencia "other", heredada del modelo base) |
| Formato de pesos | Core ML `.mlpackage` (encoder, decoder_cached, frontend) + `tokenizer.json` + `manifest.json` con checksums SHA-256 |

## Arquitectura y entrenamiento

La información disponible describe el proceso de conversión, no el entrenamiento original. El modelo base es `bodhan-ai/indic-transcribe-flex`, de Bodhan AI / AI4Bharat, y BuilderHelm lo ha exportado a Core ML en tres paquetes: un frontend que extrae características de audio a 16 kHz mono en FP32, un encoder acústico en FP16 y un decoder en FP16 con una caché de atención con estado (`decoder_cached.mlpackage`) que reutiliza el estado de atención durante la generación token a token.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras fases de alineación. Tampoco se especifica la arquitectura interna del transformer subyacente. La innovación destacable de esta ficha es la propia conversión: el uso de un decoder con caché de atención persistente en Core ML y la preservación del tokenizador y de los prompts de idioma originales, lo que permite modos de salida nativo, romanizado y mixto.

## Capacidades

- Transcripción de voz a texto en 27 lenguas indias más inglés indio.
- Modo de salida en escritura nativa (por ejemplo, devanagari para hindi).
- Modo de salida romanizada para Hinglish (hindi en alfabeto latino).
- Modo mixto de salida expuesto por el SDK.
- Detección automática de idioma si se omite el código de idioma.
- Selección explícita de idioma mediante código ISO para el resto de lenguas.
- Ejecución totalmente local y offline en Apple Silicon, sin llamadas de red.
- Integración con el runtime BuilderHelmAudio en Swift, con API asíncrona (`transcribe(file:language:mode:)`).
- Transcripción de ficheros de audio y dictado en tiempo real (según la descripción del producto ZenVoice).
- No se documentan capacidades de traducción, diarización de hablantes ni marcas de tiempo a nivel de palabra.

## Casos de uso

- Dictado offline en macOS: integración en una app de escritorio mediante BuilderHelmAudio para convertir voz en texto sin enviar audio a servidores, adecuado para entornos con requisitos de privacidad.
- Transcripción de reuniones y notas de voz en lenguas indias: el modelo permite procesar ficheros de hasta 30 segundos por petición, por lo que se trocearía el audio en segmentos y se encadenarían las transcripciones.
- Atención al cliente en centros de contacto multilingües de la India: transcripción local de llamadas en hindi, tamil, telugu, bengalí o maratí para generar resúmenes o alimentar analítica, sin depender de APIs externas.
- Subtitulado de contenido audiovisual: generación de subtítulos en escritura nativa o romanizada para vídeos en lenguas indias, útil para plataformas educativas o de streaming regional.
- Accesibilidad: dictado por voz para usuarios con movilidad reducida en su propia lengua, con la ventaja de que el procesamiento es local y de baja latencia en Apple Silicon.
- Investigación lingüística y documentación de lenguas de bajos recursos: el soporte de bhili, haryanvi, santali, bodo o dogri permite transcribir corpus orales que apenas tienen herramientas ASR disponibles.
- Aplicaciones de campo sin conectividad: trabajo de campo en zonas rurales donde la transcripción debe realizarse en el dispositivo, sin cobertura de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER sobre corpus, MMLU, etc.) en la información disponible. La model card proporciona únicamente comprobaciones de concordancia de transcripción entre la conversión Core ML y las referencias del modelo original:

| Comparacion | Coincidencias exactas |
|---|---|
| Core ML frente a la referencia nativa de Bodhan | 26 / 27 |
| Core ML frente a la referencia romanizada de Hinglish | 3 / 3 |
| ZenVoice en macOS 27 con encoder en CPU frente a la referencia Core ML anterior | 28 / 33 |

Las diferencias se atribuyen a una vocal en sindhi (primera comparación) y a haryanvi, bhili, bodo y dos filas de la misma vocal sindhi (tercera). El autor indica explícitamente que estas pruebas miden concordancia de transcripción y que no hay una tasa de error de palabras (WER) a nivel de corpus.

## Requisitos de hardware

- Plataforma: Apple Silicon exclusivamente (macOS 15 o posterior para el runtime BuilderHelmAudio).
- Espacio en disco: 2,4 GB para el repositorio completo (tres `mlpackage` + tokenizador + manifiesto).
- VRAM/memoria unificada: no se especifica un mínimo; el encoder y el decoder en FP16 más el frontend FP32 deben caber en memoria unificada, pero no se publica la cifra exacta.
- GPU recomendadas: cualquier chip Apple Silicon soportado por Core ML; no aplica a GPU NVIDIA o AMD.
- No cabe en GPU de consumo x86 ni en CUDA: el formato Core ML no es portable a esos entornos.
- Opciones de despliegue: Core ML a través del runtime BuilderHelmAudio (Swift); no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, que además no encajan con un modelo ASR.
- Nota de rendimiento: en macOS 27, BuilderHelmAudio ejecuta el encoder en CPU para evitar una aserción de GPU de Core ML. No se publican cifras de latencia ni de throughput (RTF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic-Transcribe Flex · Core ML (este) | no disponible | 30 s por petición, 16 kHz mono | 27 lenguas indias + inglés indio | Indic Open Model License | Core ML, Apple Silicon |
| Whisper large-v3 | 1.550 M (según literatura pública) | 30 s por ventana | ~99 idiomas, cobertura india limitada | MIT (según literatura pública) | Múltiples formatos, amplia comunidad |
| Modelos ASR específicos de AI4Bharat (familia Indic) | no disponible | no disponible | Lenguas indias | variable | Principalmente PyTorch |

La comparación con Whisper large-v3 se ofrece como referencia de categoría; los datos de Whisper provienen del conocimiento público general y no de la información proporcionada en esta ficha. No se dispone de datos de benchmarks comparativos directos entre este modelo y alternativas en la información disponible.

## Limitaciones y advertencias

- Duración de audio: cada petición acepta como máximo 30 segundos de audio a 16 kHz mono; audios más largos requieren troceado manual.
- Plataforma: solo Apple Silicon y Core ML; no es ejecutable en Linux, Windows ni GPU NVIDIA sin reconversión.
- Cobertura de idiomas desigual: bhili y haryanvi requieren selección explícita y no funcionan en detección automática.
- Sin WER publicado: las únicas métricas son de concordancia con la referencia del modelo base, no de precisión absoluta frente a transcripciones humanas.
- Riesgo de errores en lenguas de bajos recursos: las diferencias observadas en las pruebas se concentran en haryanvi, bhili, bodo y sindhi.
- Licencia: Indic Open Model License, con condiciones que deben revisarse antes de uso comercial; el campo `license` figura como "other" y no como licencia permisiva estándar.
- Dependencia del runtime: requiere el paquete BuilderHelmAudio y macOS 15 o superior; el soporte en macOS 27 presenta una limitación conocida (encoder en CPU por aserción de GPU).
- Sin garantías de soporte a largo plazo: el repositorio tiene 53 descargas y 0 likes, lo que sugiere una base de usuarios muy reducida y mantenimiento incierto.
- No se documentan capacidades de diarización, marcas de tiempo ni traducción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BuilderHelm/indic-transcribe-flex-coreml
- Repositorio Core ML alternativo citado en la model card: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Perfil del autor: https://huggingface.co/BuilderHelm
- Runtime BuilderHelmAudio (GitHub): https://github.com/BuilderHelm/BuilderHelmAudio
- Pull request del runtime: https://github.com/BuilderHelm/BuilderHelmAudio/pull/9
- Producto ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Licencia: https://huggingface.co/BuilderHelm/indic-transcribe-flex-coreml/blob/main/LICENSE.md
