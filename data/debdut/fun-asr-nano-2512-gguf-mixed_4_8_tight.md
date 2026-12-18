# debdut/fun-asr-nano-2512-gguf-mixed_4_8_tight

## Resumen

Fun-ASR-Nano-2512 (GGUF Mixed 4/8 Tight) es una conversión al formato GGUF del modelo de reconocimiento automático del habla Fun-ASR-Nano-2512, desarrollado originalmente por FunAudioLLM y convertido por el usuario debdut. Se trata de un modelo ASR especializado en transcripción multilingüe con soporte de marcas de tiempo, hotwords, contexto y streaming, construido sobre una arquitectura denominada `fun-asr-nano` con un vocabulario BPE de Qwen3 de 151.936 tokens.

El paquete GGUF concreto (`fun-asr-nano-2512-mixed_4_8_tight.gguf`, 574,26 MB) aplica una cuantización mixta 4/8 bits "tight", lo que reduce el peso del modelo de los 829,8 millones de parámetros originales a un archivo manejable para despliegue local. La relevancia actual radica en que facilita la distribución de un modelo ASR multilingüe (12 idiomas, incluyendo chino, inglés, japonés, coreano, cantonés, vietnamita, indonesio, tailandés, malayo, tagalo, árabe e hindi) en entornos con recursos limitados.

Es importante señalar que el runtime `transcribe-cpp` todavía no implementa la arquitectura `fun-asr-nano`, por lo que la inferencia GGUF no está disponible aún en ese motor; el modelo es funcional únicamente a través de los runtimes que soporten dicha arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fun-asr-nano` (ASR; frontend `kaldi_fbank_lfr`, 16 kHz, 80 mels, LFR 7/6) |
| Parametros totales | 829.812.800 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixed 4/8 tight (variante `mixed_4_8_tight`) |
| Idiomas soportados | zh, en, ja, ko, yue, vi, id, th, ms, tl, ar, hi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`fun-asr-nano-2512-mixed_4_8_tight.gguf`, 574,26 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `fun-asr-nano`, un sistema de reconocimiento automático del habla que integra un frontend de extracción de características `kaldi_fbank_lfr` (frecuencia de muestreo de 16 kHz, 80 filtros mel, configuración LFR 7/6) con el banco de filtros mel y la ventana embebidos en el propio GGUF. El vocabulario es un BPE de Qwen3 con 151.936 tokens, lo que sugiere una tokenización multilingüe compartida con la familia Qwen3.

Los metadatos del GGUF declaran explícitamente cuatro capacidades: marcas de tiempo (`stt.capability.timestamps`), hotwords (`stt.capability.hotwords`), contexto (`stt.capability.context`) y streaming (`stt.capability.streaming`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización mixta 4/8 bits "tight" es la innovación de despliegue destacable de esta conversión, al reducir el tamaño del archivo a 574,26 MB manteniendo la estructura de metadatos del modelo original.

## Capacidades

- Reconocimiento automático del habla multilingüe en 12 idiomas: chino, inglés, japonés, coreano, cantonés, vietnamita, indonesio, tailandés, malayo, tagalo, árabe e hindi.
- Generación de marcas de tiempo (`timestamps = true`).
- Soporte de hotwords (`hotwords = true`) para sesgar el reconocimiento hacia términos específicos.
- Soporte de contexto (`context = true`) para condicionar la transcripción.
- Soporte de streaming (`streaming = true`) para transcripción en tiempo real.
- Frontend de audio embebido (`kaldi_fbank_lfr`, 16 kHz, 80 mels, LFR 7/6) con banco de filtros mel y ventana incluidos en el GGUF.
- Tokenización BPE multilingüe de Qwen3 con 151.936 tokens.
- No se dispone de información sobre tool calling, function calling, capacidades de agente o visión.

## Casos de uso

- Transcripción de reuniones multilingües: el modelo puede procesar audio en 12 idiomas con marcas de tiempo, permitiendo generar actas con segmentación temporal por intervención gracias a `stt.capability.timestamps`.
- Subtitulado automático de vídeo: el soporte de streaming y marcas de tiempo permite generar subtítulos sincronizados en tiempo real o en post-procesado para contenido en chino, inglés, japonés o coreano.
- Atención al cliente con reconocimiento de términos de dominio: el soporte de hotwords permite sesgar la transcripción hacia nombres de producto, códigos o jerga específica del negocio, mejorando la precisión en llamadas de soporte.
- Dictado y notas de voz en dispositivos con recursos limitados: el GGUF cuantizado de 574,26 MB puede desplegarse en equipos con poca VRAM o en CPU, adecuado para aplicaciones de dictado local.
- Búsqueda y indexación de archivos de audio: la transcripción con marcas de tiempo y contexto permite construir índices buscables de grabaciones largas en múltiples idiomas.
- Análisis de contenido en redes sociales y medios: el modelo puede transcribir audio en idiomas del sudeste asiático (vietnamita, indonesio, tailandés, malayo, tagalo) para moderación o análisis de tendencias.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en entornos multilingües, aprovechando el modo streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 574,26 MB en disco; con overhead de runtime y buffers de audio, se estima un consumo de VRAM en torno a 1-2 GB, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: no disponible (no se han publicado recomendaciones específicas).
- Compatibilidad con GPU de consumo: por el tamaño del archivo (574,26 MB), es presumible que quepa en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.), aunque no hay confirmación oficial.
- Opciones de despliegue: el formato es GGUF, pero el runtime `transcribe-cpp` no implementa aún la arquitectura `fun-asr-nano`, por lo que la inferencia GGUF no está disponible en ese motor. No se dispone de información sobre soporte en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo original de referencia es FunAudioLLM/Fun-ASR-Nano-2512, del que esta conversión GGUF deriva directamente; no se han encontrado datos de benchmarks ni comparativas con otras alternativas ASR en la información disponible.

## Limitaciones y advertencias

- La inferencia GGUF no está disponible aún en `transcribe-cpp`, ya que este runtime no implementa la arquitectura `fun-asr-nano`; el modelo no puede ejecutarse en ese motor en el momento de la publicación.
- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación en transcripciones: no se dispone de datos específicos, aunque es un riesgo inherente a los modelos ASR en audio ruidoso o con acentos no representados.
- La longitud de contexto no está documentada, lo que limita la planificación de transcripciones de audio largo.
- La cuantización mixta 4/8 bits puede introducir degradación en la precisión de transcripción respecto al modelo original en fp16/bf16; no se han publicado métricas comparativas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo original FunAudioLLM/Fun-ASR-Nano-2512.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face (conversión GGUF): https://huggingface.co/debdut/fun-asr-nano-2512-gguf-mixed_4_8_tight
- Modelo original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
