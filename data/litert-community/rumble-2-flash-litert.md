# litert-community/Rumble-2-Flash-LiteRT

## Resumen

Rumble-2-Flash-LiteRT es un paquete autocontenido para reconocimiento automático del habla (ASR) en dispositivo, distribuido en formato `.litertlm` para el runtime LiteRT-LM Omni de Google. Se trata de una cuantización INT8 del modelo Reson8/Rumble-2-Flash, un modelo de 0,5B parámetros basado en Qwen3-ASR que cubre 45 idiomas. El archivo empaqueta el encoder de audio, el proyector, el decoder Qwen3 de 14 capas con caché KV con estado, el embedder de tokens y el tokenizer de Hugging Face en un único fichero de 596 MB, sin necesidad de Python ni de red en tiempo de inferencia.

El modelo resuelve el problema de la transcripción de voz local en Android y escritorio, eliminando la dependencia de servicios en la nube y permitiendo procesar audio sin enviar datos a terceros. Su relevancia actual radica en que es uno de los pocos bundles ASR listos para LiteRT-LM Omni, con ventanas deslizantes de 5 segundos y un vocabulario de 99.630 tokens. Está pensado para desarrolladores que integran dictado, subtitulado o asistentes de voz en aplicaciones móviles con requisitos de privacidad y latencia.

La licencia Apache 2.0 y el tamaño reducido del artefacto lo hacen adecuado para despliegues comerciales en dispositivos de gama media, aunque requiere un override explícito en tiempo de ejecución debido al remapeo del vocabulario Qwen3 que aplica el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Front-end log-mel de 128 bins, encoder de audio de 18 capas (`tf_lite_audio_encoder_hw`), decoder Qwen3 de 14 capas (`tf_lite_prefill_decode` + `tf_lite_embedder`) |
| Parametros totales | 0,5B (modelo base Reson8/Rumble-2-Flash) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas deslizantes de 5 segundos de audio, fusionadas por solapamiento en la sesión ASR de LiteRT-LM |
| Tipos de cuantizacion | INT8 dynamic-range (pesos del encoder de audio, proyector y decoder) |
| Idiomas soportados | 45 idiomas: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle TFLite con encoder, decoder, embedder, tokenizer y metadatos) |

## Arquitectura y entrenamiento

La arquitectura combina un front-end de extracción de características log-mel de 128 bins con un encoder de audio de 18 capas (`tf_lite_audio_encoder_hw`) y un decoder Qwen3 de 14 capas que opera con caché KV con estado (`tf_lite_prefill_decode`). El vocabulario remapeado del modelo base tiene 99.630 tokens, y el bundle incluye el embedder (`tf_lite_embedder`) y el tokenizer de Hugging Face. El procesamiento se realiza en ventanas deslizantes de 5 segundos que la sesión ASR de LiteRT-LM fusiona por solapamiento, lo que permite transcripciones continuas sin recargar el modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El estilo de transcripción está fijado en el momento de la exportación: números como dígitos (`<digits>`), muletillas eliminadas (`<nofiller>`), palabras repetidas conservadas (`<verbatim>`) y detección automática de idioma. Estos son los valores por defecto de Rumble. La innovación técnica destacable es el empaquetado autocontenido con metadatos `LlmMetadata` y `ExecutorMetadata`, que elimina dependencias de Python y de red en inferencia.

## Capacidades

- Transcripción de voz a texto en 45 idiomas con detección automática de idioma.
- Procesamiento de audio en streaming mediante ventanas deslizantes de 5 segundos fusionadas por solapamiento.
- Normalización de la salida: números como dígitos, eliminación de muletillas y conservación de repeticiones literales.
- Entrada de audio WAV de cualquier frecuencia de muestreo y número de canales, remuestreada internamente a 16 kHz mono.
- Ejecución en CPU en Android arm64 y escritorio (macOS/Linux); GPU no probada según la model card.
- Inferencia sin Python y sin red, con el tokenizer y los metadatos embebidos en el bundle.
- Integración mediante API C++ (`OmniEngine::Create`) y mediante la herramienta `omni_runner` con el parche `omni_runner_skip_until.patch`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Dictado por voz en aplicaciones Android: el bundle se integra con Termux o con la API C++ para capturar audio del micrófono, transcribirlo localmente en ventanas de 5 segundos y evitar enviar datos a servidores externos.
- Subtitulado en tiempo real de reuniones o clases: la sesión ASR de LiteRT-LM fusiona ventanas solapadas de 5 segundos, lo que permite generar subtítulos continuos en 45 idiomas sin conexión.
- Asistentes de voz con requisito de privacidad: al ejecutarse íntegramente en dispositivo con un fichero de 596 MB, cumple con normativas que prohíben la transmisión de audio a la nube.
- Transcripción de notas de voz en aplicaciones de productividad: el formato de salida con números como dígitos y muletillas eliminadas produce texto listo para indexar o resumir con otro modelo.
- Accesibilidad para personas con discapacidad auditiva: la detección automática de idioma y el soporte de 45 lenguas permiten generar transcripciones en contextos multilingües sin configuración manual.
- Procesamiento por lotes en escritorio: `omni_runner` compilado con Bazel para macOS o Linux permite transcribir ficheros WAV desde línea de comandos en pipelines de datos.
- Integración en aplicaciones C++ nativas: la API `OmniEngine::Create` con `Speech2TextMetadata` permite incrustar el modelo en apps Android o de escritorio sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del bundle: 596 MB en disco (INT8 dynamic-range).
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el bundle de 596 MB sugiere un consumo de memoria del orden de 1-2 GB incluyendo caché KV y buffers de audio.
- Backend probado: CPU. La GPU figura como "untested" en la model card.
- Cabe en dispositivos Android arm64 de gama media y en cualquier GPU de consumo si se habilita el backend GPU (no verificado).
- Despliegue mediante LiteRT-LM Omni: `omni_runner` (compilado con Bazel y Android NDK r28b+), API C++ (`//omni:omni_engine`, `//omni:omni_session`, `//omni/speech2text:qwen3_asr`) y Termux en Android.
- Requiere el override `--asr_decode_skip_until_token_id=99623` en `omni_runner` o `metadata.set_decode_skip_until_token_id(99623)` en C++; sin él las transcripciones salen vacías.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Rumble-2-Flash-LiteRT | 0,5B | Ventanas de 5 s | 45 | Apache 2.0 | `.litertlm` (INT8) | On-device, LiteRT-LM Omni, requiere override de token |
| Whisper small | ~244M | 30 s | ~99 | MIT | safetensors, GGUF, etc. | Ecosistema amplio, no optimizado para LiteRT |
| Qwen3-ASR (stock) | no disponible | no disponible | no disponible | no disponible | no disponible | Runtime por defecto de LiteRT-LM; token `<asr_text>` en 151704 |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- El token `<asr_text>` del vocabulario remapeado es 99623, distinto del valor por defecto 151704 del runtime `qwen3-asr` de LiteRT-LM; sin el override las transcripciones son vacías.
- El valor no puede embeberse en el fichero porque un `.litertlm` solo contiene una sección de capacidad de nivel superior y este modelo usa `LlmMetadata`.
- El backend GPU no ha sido probado; solo se garantiza CPU.
- El estilo de transcripción está fijado en la exportación (dígitos, sin muletillas, verbatim) y no es configurable en tiempo de inferencia.
- Es exclusivamente ASR: no soporta generación de texto, código, matemáticas, tool calling ni agentes.
- Riesgo de alucinación en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; no se dispone de datos de sesgos.
- La ventana de 5 segundos limita la coherencia en transcripciones muy largas, aunque la fusión por solapamiento mitiga el efecto.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia y procedencia de los datos de entrenamiento del modelo base Reson8/Rumble-2-Flash.
- Requiere compilar `omni_runner` con Bazel, Android NDK r28b+ y aplicar `omni_runner_skip_until.patch` sobre el commit `7ee9bdb` de LiteRT-LM.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Rumble-2-Flash-LiteRT
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- LiteRT-LM Omni: https://github.com/google-ai-edge/LiteRT-LM/tree/main/omni
- Guía de compilación de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/getting-started/build-and-run.md
- Commit de referencia: https://github.com/google-ai-edge/LiteRT-LM/commit/7ee9bdb
