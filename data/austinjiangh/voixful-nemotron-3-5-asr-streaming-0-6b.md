# AustinJiangH/voixful-nemotron-3.5-asr-streaming-0.6b

## Resumen

voixful-nemotron-3.5-asr-streaming-0.6b es una conversión al formato Apple Core AI del modelo de reconocimiento automático del habla (ASR) `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicada por el desarrollador AustinJiangH. El modelo original de NVIDIA es un RNN-T (transducer) con arquitectura cache-aware streaming, pensado para dictado en tiempo real de baja latencia sobre Apple Silicon. Esta conversión aplica cuantización de 4 bits mediante palettization sobre las capas feed-forward del encoder, manteniendo el resto en fp16, lo que reduce el artefacto a 1,1 GB.

El problema que resuelve es el despliegue de ASR multilingüe directamente en dispositivo (on-device), sin depender de servicios en la nube, preservando la privacidad del audio del usuario. Cubre 40 locales, con el idioma seleccionable mediante prompt o detección automática, y se integra en el motor Voixful (v0.3.0+) y en PrivoVoice.

Es relevante para desarrolladores que construyen aplicaciones de dictado, subtitulado o asistentes de voz en macOS sobre chips de Apple, donde el soporte nativo de Core AI y el formato `.aimodel` permiten ejecución acelerada en CPU/GPU/Neural Engine. El autor advierte que la precisión en clips cortos es buena en inglés, ligeramente degradada en alemán y español, y claramente degradada en japonés respecto al modelo fp16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder cache-aware streaming |
| Parametros totales | 0,6B (según el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming, sin ventana fija declarada) |
| Tipos de cuantizacion | 4-bit palettization (solo capas feed-forward del encoder); resto en fp16 |
| Idiomas soportados | 40 locales: en, es, fr, it, pt, nl, de, tr, ru, ar, hi, ja, ko, vi, uk, pl, sv, cs, nb, da, bg, fi, hr, sk, zh, hu, ro, et (lista completa de locales no disponible) |
| Licencia | OpenMDW-1.1 (heredada del modelo base de NVIDIA); pipeline de conversión Apache-2.0 |
| Formato de pesos | Apple Core AI `.aimodel` (directorio) + sidecars `*.aimodel.transducer.{json,bin}` |

## Arquitectura y entrenamiento

El modelo base de NVIDIA es un RNN-T (transducer) con encoder cache-aware streaming, una arquitectura diseñada para emitir transcripciones de forma incremental a medida que llega el audio, manteniendo estado en caché entre chunks para evitar recomputación. Esta característica es la que habilita la baja latencia en dictado continuo. El modelo cubre 40 locales y permite fijar el idioma mediante un prompt o delegar en detección automática.

La conversión de AustinJiangH no reentrena el modelo: transforma los pesos al formato Apple Core AI y aplica palettization de 4 bits únicamente a las capas feed-forward del encoder. El autor documenta que palettizar el encoder completo a 4 bits rompía la salida en idiomas distintos del inglés, de ahí la decisión de mantener el resto en fp16, lo que da como resultado un artefacto de 1,1 GB. No se dispone de información sobre el dataset de entrenamiento original, número de tokens de audio, ni sobre si hubo ajuste con RLHF/DPO, ya que la model card de esta conversión no lo detalla.

## Capacidades

- Reconocimiento automático del habla (ASR) en streaming con latencia baja, adecuado para dictado en tiempo real.
- Transcripción multilingüe en 40 locales, con selección de idioma por prompt (`--language de-DE`) o detección automática (`--language auto`).
- Ejecución on-device sobre Apple Silicon mediante Core AI, sin enviar audio a servicios externos.
- Ruta de decodificación rápida en CPU opcional, habilitada por los sidecars `*.aimodel.transducer.{json,bin}`.
- Integración con los motores Voixful (v0.3.0+) y PrivoVoice.
- No se documentan capacidades de traducción, diarización de hablantes, timestamps por palabra ni tool calling.

## Casos de uso

- Dictado en aplicaciones macOS: el modelo se ejecuta on-device vía Core AI y transcribe en streaming mientras el usuario habla, lo que permite inserción de texto incremental en editores sin round-trips a la nube.
- Notas de voz privadas: al no salir el audio del dispositivo, encaja en apps de grabación de reuniones o notas personales donde la confidencialidad es requisito.
- Asistentes de voz locales: la detección automática de idioma y el soporte de 40 locales permiten atender a usuarios multilingües sin configurar manualmente el idioma.
- Subtitulado en directo de contenido reproducido en el Mac: el streaming cache-aware mantiene el ritmo del audio con baja latencia, adecuado para subtítulos aproximados en tiempo real.
- Transcripción de clips cortos en inglés: es el escenario donde el autor reporta mejor precisión, útil para comandos de voz o búsqueda por voz.
- Integración en pipelines de accesibilidad: dictado para usuarios con movilidad reducida en aplicaciones nativas de Apple Silicon, con independencia de conectividad.
- Preprocesado de audio en flujos de agentes locales: transcripción previa a un LLM ejecutado también en local, manteniendo toda la cadena en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una evaluación cualitativa: precisión buena en inglés en clips cortos, ligeramente degradada en alemán y español, y claramente degradada en japonés frente al modelo fp16. Para uso exclusivamente en inglés, el autor recomienda `voixful-nemotron-speech-streaming-en-0.6b` por mayor precisión.

## Requisitos de hardware

- Plataforma: macOS 27 sobre Apple Silicon (requisito declarado); no se soportan otras plataformas con este artefacto.
- Almacenamiento: 1,1 GB para el directorio `.aimodel`, más los sidecars opcionales de decodificación.
- Memoria: no se publica VRAM/RAM estimada; al ejecutarse sobre memoria unificada de Apple Silicon, el modelo de 0,6B en 4-bit/fp16 mixto es manejable en equipos de gama consumer, aunque no hay cifras oficiales.
- GPUs: no aplica el ecosistema CUDA; el despliegue es vía Core AI en chips M-series de Apple.
- Opciones de despliegue: motor Voixful 0.3.0+ (`voixful transcribe clip.wav --model ... --language ...`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numéricamente; el diseño streaming busca baja latencia, pero no se aportan métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| voixful-nemotron-3.5-asr-streaming-0.6b (esta ficha) | 0,6B | streaming, no disponible | 40 locales | OpenMDW-1.1 | Apple Core AI `.aimodel` |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | 0,6B | streaming, no disponible | 40 locales | OpenMDW-1.1 | pesos originales NVIDIA (no disponible el detalle) |
| voixful-nemotron-speech-streaming-en-0.6b | 0,6B | streaming, no disponible | inglés | no disponible | Apple Core AI `.aimodel` |

La comparación con alternativas de otros fabricantes (Whisper, Parakeet, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Degradación de precisión documentada: ligera en alemán y español, clara en japonés respecto al modelo fp16. No usar en producción para japonés sin validación previa.
- La palettization de 4 bits se aplicó solo a las capas feed-forward del encoder; intentos de cuantizar el encoder completo rompían la salida no inglesa, lo que indica sensibilidad de la arquitectura a la cuantización agresiva.
- Requiere macOS 27 y Voixful 0.3.0 o superior; no es portable a Linux, Windows ni CUDA con este artefacto.
- Licencia OpenMDW-1.1 heredada de NVIDIA: es necesario revisar los términos del modelo base antes de uso comercial; el pipeline de conversión es Apache-2.0, pero los pesos no.
- Riesgo de alucinación en ASR: en audio ruidoso o con acentos no representados puede generar transcripciones plausibles pero incorrectas; no se documentan métricas de WER.
- Sin datos publicados sobre sesgos por idioma, acento o dialecto; los 40 locales no implican cobertura uniforme de variantes regionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.
- Los sidecars `*.aimodel.transducer.{json,bin}` deben mantenerse junto al directorio `.aimodel`, no dentro; un mal empaquetado desactiva la ruta rápida de decodificación en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-nemotron-3.5-asr-streaming-0.6b
- Modelo base NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo alternativo en inglés: https://huggingface.co/AustinJiangH/voixful-nemotron-speech-streaming-en-0.6b
- Motor Voixful: https://github.com/AustinJiangH/voixful
- PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
