# drakulavich/cohere-transcribe-2.0-nano-coreml

## Resumen

`drakulavich/cohere-transcribe-2.0-nano-coreml` es un espejo de solo lectura del repositorio `FluidInference/cohere-transcribe-2.0-nano-coreml`, mantenido para garantizar que las descargas fijadas (pinned) del proyecto kesha-voice-kit sobrevivan a cambios en el repositorio original. No es un modelo nuevo: contiene exactamente los mismos ficheros que el upstream en la revisión `79acae34e5ca9a7f6c21615788db8fd67305423e`, byte a byte.

El modelo subyacente es Cohere Transcribe 2.0 Nano (450M parámetros, Apache-2.0, publicado el 2026-12-07) convertido a Core ML para su uso con FluidAudio. Se trata de un sistema de reconocimiento automático del habla (ASR) con arquitectura FastConformer (encoder) más un decoder autorregresivo de 4 capas con atención agrupada (GQA) y caché KV estática de 256 posiciones. Soporta 14 idiomas, detección de idioma, transcripciones literales o limpias y ventanas de audio de 35 segundos.

Su relevancia radica en que permite ejecutar ASR de calidad en dispositivos Apple (iOS 17 / macOS 14 en adelante) aprovechando Neural Engine, GPU o CPU, con pesos cuantizados a INT8 por canal (345 MB el encoder) o FP16 (685 MB), además de cabezas opcionales de timestamps por palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decoder autorregresivo de 4 capas con GQA y KV cache estática de 256 slots |
| Parametros totales | 450M (modelo original Cohere Transcribe 2.0 Nano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 s (3500 frames mel a 10 ms hop); decoder con KV cache de 256 slots |
| Tipos de cuantizacion | INT8 por canal (q8, encoder 345 MB) y FP16 (f16, encoder 685 MB); decoder FP16 en ambos casos (160 MB / 151 MB según versión) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc` y `.mlpackage`), vocab.json (SentencePiece, 16.384 entradas), alignment_tokenizer.json (BPE) |

## Arquitectura y entrenamiento

El modelo combina un encoder FastConformer que procesa log-mel spectrograms de 128 bins (ventana 25 ms, hop 10 ms, preemphasis 0.97, normalización por feature) con un decoder autorregresivo de 4 capas con GQA y una caché KV estática de 256 posiciones. La salida del encoder se proyecta a la anchura del decoder (`hidden_states` de shape `[1, 438, 1024]` en FP16). El vocabulario del decoder emplea SentencePiece con 16.384 piezas y fallback de bytes como `<0xNN>`.

La conversión a Core ML añade varias variantes de grafo: `cohere_encoder_v2` expone los estados de los bloques 8 y 18 para las cabezas de timestamps; `cohere_encoder_v3` y `cohere_decoder_cache_external_v4` sustituyen la operación `pow` por `mul` en el cuadrado de RMSNorm (y usan conteos de frames enteros) para evitar un fallo conocido en Neural Engine de algunos chips Apple (reportado en M2 Pro con macOS 15.6) donde `pow` en FP16 devuelve 1.0 para entradas pequeñas y produce decodificación basura. La versión v5 del decoder consume K/V de cross-attention precomputadas (`cohere_cross_kv`, 17 MB) en lugar de `encoder_hidden_states`, manteniendo los mismos tokens con menor coste por paso.

Las cabezas de alineamiento (`cohere_alignment_head`, 51 MB, FP32) implementan CTC para timestamps por palabra (14.965 clases, resolución 80 ms) y detección de fronteras de palabra (resolución 10 ms). No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática de idioma.
- Transcripción literal (verbatim) o limpia (clean).
- Timestamps por palabra mediante CTC (resolución 80 ms) y detección de fronteras de palabra (resolución 10 ms) mediante las cabezas de alineamiento opcionales.
- Procesamiento de audio en ventanas de 35 segundos (pad zero hasta 35 s).
- Ejecución en Neural Engine, GPU o CPU en dispositivos Apple (iOS 17 / macOS 14 o superior).
- Integración con FluidAudio mediante `CoherePipeline` con `model: .transcribe2Nano`.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en apps iOS/macOS: el modelo procesa ventanas de 35 s con 14 idiomas y detección automática, por lo que puede transcribir grabaciones locales sin enviar audio a la nube, usando el encoder INT8 (345 MB) en Neural Engine.
- Subtitulado con timestamps por palabra: las cabezas de alineamiento CTC (resolución 80 ms) y de fronteras de palabra (10 ms) permiten generar subtítulos sincronizados a nivel de palabra, adecuados para vídeo o accesibilidad.
- Dictado por voz en aplicaciones de escritorio: la caché KV estática de 256 slots y el decoder de 4 capas ofrecen decodificación incremental de baja latencia sobre GPU o ANE en macOS 14.
- Transcripción de llamadas de atención al cliente en el dispositivo: la combinación de detección de idioma y 14 idiomas cubre mercados europeos y asiáticos, y el formato Core ML permite ejecución local sin coste por token.
- Archivado y búsqueda de audio corporativo: transcripciones limpias con timestamps por palabra permiten indexar y buscar por texto en archivos de audio de hasta 35 s por ventana, encadenando ventanas.
- Prototipado de pipelines ASR en Swift con FluidAudio: el contrato de entrada/salida documentado (formas, dtypes y operaciones) permite integrar el modelo en apps nativas sin dependencias de Python.
- Evaluación de calidad ASR en entornos Apple: la disponibilidad de variantes q8 y f16 con los mismos pesos permite comparar precisión y rendimiento entre cuantizaciones en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: encoder INT8 345 MB + decoder FP16 160 MB (configuración q8); encoder FP16 685 MB + decoder 160 MB (configuración f16). Con cabezas de alineamiento se añaden 51 MB (FP32) y 17 MB para `cohere_cross_kv`.
- Dispositivos: diseñado para Apple Silicon y dispositivos iOS. Requiere iOS 17 / macOS 14 como mínimo.
- Ejecución en Neural Engine: usar `cohere_encoder_v3` y `cohere_decoder_cache_external_v4` (o v5) para evitar el fallo de `pow` en FP16 reportado en M2 Pro con macOS 15.6.
- GPU/CPU: las variantes v3/v4/v5 también funcionan correctamente en GPU y CPU; los grafos antiguos (`cohere_encoder`, `v2`, `decoder v3`) decodifican basura en ANE en algunos chips.
- Despliegue: FluidAudio (`CoherePipeline` con `model: .transcribe2Nano`) o carga directa de los `.mlmodelc` siguiendo el contrato documentado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son formatos Core ML, no GGUF ni safetensors).
- Latencia y throughput: no disponibles en la información proporcionada. La variante v5 del decoder reduce el coste por paso al consumir K/V de cross-attention precomputadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML) | 450M | 35 s por ventana | 14 | Apache-2.0 | Core ML | Hugging Face (este repo y upstream FluidInference) |
| Cohere Transcribe 2.0 Nano (original) | 450M | 35 s por ventana | 14 | Apache-2.0 | Pesos originales de Cohere | Hugging Face (CohereLabs) |
| cohere-transcribe-03-2026-coreml | no disponible | no disponible | no disponible | no disponible | Core ML | Hugging Face (FluidInference) |

Los nombres de fichero de este repositorio coinciden con los de `cohere-transcribe-03-2026-coreml` para que un mismo host pueda cargar ambos checkpoints. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con otras alternativas ASR.

## Limitaciones y advertencias

- Este repositorio es un espejo de solo lectura mantenido por un tercero (drakulavich) para kesha-voice-kit; no es el repositorio oficial de Cohere ni de FluidInference. Los pesos son los de Cohere sin cambios salvo precisión, según la model card.
- El modelo está limitado a ventanas de audio de 35 segundos; audios más largos requieren segmentación y concatenación por parte del host.
- El decoder tiene una caché KV estática de 256 slots, lo que acota la longitud máxima de transcripción por ventana.
- Fallo conocido en Neural Engine: los grafos `cohere_encoder`, `cohere_encoder_v2` y `cohere_decoder_cache_external_v3` usan `pow` en FP16 para el cuadrado de RMSNorm y pueden producir decodificación basura en ANE en algunos chips (reportado en M2 Pro, macOS 15.6). Usar las variantes v3/v4/v5.
- Solo funciona en el ecosistema Apple (Core ML, iOS 17 / macOS 14 mínimo); no es desplegable en Linux, Windows ni servidores NVIDIA sin reconversión.
- No se dispone de información sobre sesgos, tasas de alucinación ni calidad por idioma en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el mirror no ofrece garantías de mantenimiento ni soporte.
- Al ser un modelo ASR, no realiza traducción, resumen ni razonamiento sobre el contenido transcrito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drakulavich/cohere-transcribe-2.0-nano-coreml
- Upstream FluidInference (revisión fijada): https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/tree/79acae34e5ca9a7f6c21615788db8fd67305423e
- Modelo original Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Repositorio kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue de kesha-voice-kit sobre descargas fijadas: https://github.com/drakulavich/kesha-voice-kit/issues/1740
- Repositorio relacionado cohere-transcribe-03-2026-coreml: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
