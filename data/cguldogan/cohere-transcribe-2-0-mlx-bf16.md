# cguldogan/cohere-transcribe-2.0-MLX-bf16

## Resumen

Cohere Transcribe 2.0 MLX (bf16) es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0 de Cohere y Cohere Labs, adaptada al formato y a la librería MLX para su ejecución eficiente en hardware Apple Silicon. El modelo original es un sistema ASR de 2.147 millones de parámetros que combina un encoder Conformer con un decoder Transformer, diseñado para transcribir audio en 14 idiomas con detección automática de lengua y marcas de tiempo a nivel de palabra.

Esta conversión concreta, publicada por el usuario cguldogan, mantiene los pesos en bfloat16 y el layout de MLX, y se integra en mlx-audio, la librería de audio para MLX. Su relevancia radica en que permite ejecutar un modelo ASR de tamaño medio en equipos Apple (por ejemplo, un M4 Pro) con un consumo de memoria máximo de 4,5 GB y una velocidad de 46 veces el tiempo real, algo poco habitual para un modelo de esta categoría en hardware de consumo.

El modelo resuelve el problema de la transcripción multilingüe de alta calidad con alineación temporal precisa, ofreciendo dos modos de salida (verbatim y limpio) y detección automática de idioma. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder Transformer |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio segmentado en tramos de 35 s) |
| Tipos de cuantizacion | bfloat16 (esta conversion); el modelo base admite otras segun runtime |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX, bf16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura secuencial encoder-decoder: un encoder Conformer procesa el audio de entrada y un decoder Transformer genera la transcripción token a token. Sobre el encoder se montan dos cabezas pequeñas dedicadas a la predicción de marcas de tiempo a nivel de palabra, lo que permite obtener alineaciones temporales sin un modelo de forced alignment independiente. El modelo original cuenta con 2.147 millones de parámetros y está pensado para operar sobre fragmentos de audio de hasta 35 segundos, que en esta implementación se dividen en puntos de silencio para grabaciones más largas.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original de CohereLabs es la referencia para esos datos. La conversión a MLX se realizó con la herramienta `mlx_audio.convert` a partir de la revisión `48365bd` del repositorio fuente, con dtype bfloat16, y omite el archivo `fp8_scales.safetensors`, que contiene datos de calibración para vLLM y otros runtimes GPU que mlx-audio no utiliza.

La innovación técnica destacable de esta versión es la portabilidad a MLX: el mismo checkpoint ejecutado en mlx-audio produce transcripciones idénticas al original en 56 de 56 casos, y la conversión bf16 conserva 51 de 56 transcripciones idénticas a la referencia en float32, con un error medio de caracteres del 0,27 % y una diferencia media en los tiempos de palabra de 1,2 ms.

## Capacidades

- Transcripción automática de voz en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática del idioma de entrada mediante `language="auto"`.
- Dos modos de transcripción: verbatim (conserva muletillas y repeticiones) y limpio (elimina ruido conversacional).
- Marcas de tiempo a nivel de palabra mediante dos cabezas sobre el encoder.
- Segmentación automática de audio largo en puntos de silencio, con tiempos relativos a la grabación completa.
- Procesamiento de audio en formato WAV y otros formatos soportados por mlx-audio.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.
- No soporta visión, audio generation ni modo thinking.

## Casos de uso

- Subtitulado automático de vídeo y pódcasts: el modelo genera transcripciones con marcas de tiempo por palabra, lo que permite crear archivos de subtítulos (SRT/VTT) alineados con precisión y listos para plataformas de vídeo.
- Actas y notas de reuniones: con el modo limpio se obtienen transcripciones legibles de conversaciones multi-participante, y el modo verbatim permite conservar fielmente lo dicho para auditoría o análisis lingüístico.
- Transcripción multilingüe en atención al cliente: al detectar el idioma automáticamente y cubrir 14 lenguas, se puede procesar audio de soporte en distintos mercados sin configurar un modelo por idioma.
- Indexación y búsqueda de archivos de audio: las marcas de tiempo por palabra facilitan la creación de índices buscables y la localización exacta de fragmentos dentro de grabaciones largas.
- Accesibilidad: generación de subtítulos en directo o diferidos para contenido audiovisual, con la ventaja de ejecutarse localmente en un Mac sin depender de servicios en la nube.
- Investigación lingüística y análisis de corpus orales: el modo verbatim, que conserva muletillas y repeticiones, resulta útil para estudios de habla espontánea y análisis de discurso.
- Prototipado y demos en Apple Silicon: con 4,5 GB de memoria pico y 46x tiempo real en un M4 Pro, es viable integrarlo en aplicaciones de escritorio macOS para transcripción local.

## Benchmarks y rendimiento

La model card de esta conversión no incluye benchmarks estándar (WER sobre FLEURS, Common Voice, etc.), pero sí una verificación de fidelidad frente al modelo original:

| Metrica | Resultado |
|---|---|
| Transcripciones idénticas a la referencia transformers (56 clips FLEURS) | 51/56 |
| Error medio de caracteres frente a la referencia | 0,27 % |
| Diferencia media en tiempos de palabra (palabras coincidentes) | 1,2 ms |
| Coincidencia con el checkpoint sin convertir en mlx-audio | 56/56 |
| Coincidencia del checkpoint en float32 en mlx-audio con la referencia | 54/56 |
| Velocidad en M4 Pro (marcas de tiempo activadas) | 46x tiempo real |
| Memoria pico | 4,5 GB |
| Tamano en disco | 4,34 GB |

Las diferencias restantes frente a la referencia en float32 se atribuyen principalmente a la precisión bf16 (puntuación y algunas palabras), no al port a MLX. Para benchmarks de precisión ASR del modelo original, la model card de CohereLabs/cohere-transcribe-2.0 es la fuente indicada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,5 GB de memoria pico en inferencia con bf16, según la model card.
- Hardware objetivo: Apple Silicon (MLX). La medición de velocidad corresponde a un M4 Pro.
- No está pensado para GPU NVIDIA/AMD: al ser un port MLX, requiere el framework MLX de Apple; para GPUs convencionales debe usarse el modelo original con transformers o vLLM.
- Cabe en equipos de consumo Apple con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB para margen con el sistema operativo.
- Despliegue: mlx-audio (instalación desde GitHub, ya que el soporte no está en una release de PyPI en el momento de la publicación), con API Python (`mlx_audio.stt.load`) y CLI (`python -m mlx_audio.stt.generate`).
- Latencia y throughput: 46x tiempo real en M4 Pro con marcas de tiempo activadas; sin batching, beam search ni API de forced alignment independiente.
- El modelo base puede desplegarse en GPU con transformers o vLLM, pero esta conversión concreta no.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo por palabra | Licencia | Runtime |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 MLX (bf16) | 2,15 B | 14 | Sí | Apache 2.0 | MLX (Apple Silicon) |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,15 B | 14 | Sí | Apache 2.0 | transformers, vLLM, GPU |
| Whisper large-v3 (referencia de la categoría) | 1,55 B | ~99 | A nivel de segmento (no por palabra nativo) | MIT | Múltiples (incl. whisper.cpp, MLX) |
| Whisper large-v3-turbo | 0,81 B | ~99 | A nivel de segmento | MIT | Múltiples |

La comparación con Whisper es la más habitual en ASR open source: Whisper cubre más idiomas y tiene un ecosistema de despliegue más amplio, mientras que Cohere Transcribe 2.0 ofrece marcas de tiempo por palabra nativas y modos verbatim/limpio, con 14 idiomas y licencia Apache 2.0. No se dispone de datos de WER comparativos en la información proporcionada para establecer una comparación cuantitativa de precisión.

## Limitaciones y advertencias

- El port MLX usa decodificación greedy y secuencial: no hay batching, beam search ni API de forced alignment independiente, lo que limita el throughput en cargas masivas.
- `language="auto"` no informa del idioma detectado, solo lo aplica internamente.
- El audio se procesa en tramos de hasta 35 segundos divididos en silencios; audios con ruido continuo o sin pausas claras pueden segmentarse de forma subóptima.
- Para clips de menos de 4 segundos se recomienda pasar el idioma explícitamente para evitar errores de detección.
- La precisión bf16 introduce diferencias menores frente a float32 (puntuación y algunas palabras), con un 0,27 % de CER medio en la verificación realizada.
- Riesgo de alucinación inherente a los modelos generativos: en audio con ruido, silencios largos o habla solapada puede producir texto no presente en la señal.
- Sesgos lingüísticos y dialectales no documentados en la información disponible; el rendimiento puede variar entre los 14 idiomas y entre variedades regionales.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo original para condiciones adicionales de atribución.
- Requiere Apple Silicon: no es desplegable en GPU NVIDIA/AMD en este formato.
- El soporte en mlx-audio no está en una release de PyPI en el momento de la publicación; hay que instalar desde GitHub, lo que implica riesgo de cambios en la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/cohere-transcribe-2.0-MLX-bf16
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Pull request de soporte en mlx-audio: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversión: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
