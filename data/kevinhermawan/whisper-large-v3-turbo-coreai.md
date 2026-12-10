# kevinhermawan/whisper-large-v3-turbo-CoreAI

## Resumen

Whisper large-v3-turbo para Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper large-v3-turbo de OpenAI al formato Core AI de Apple, orientado a inferencia en dispositivo (on-device). Lo publica Kevin Hermawan en Hugging Face bajo licencia MIT y con relación de cuantización respecto al modelo original. El objetivo es permitir transcripción de audio local en el ecosistema Apple sin depender de servicios en la nube.

El modelo hereda la arquitectura encoder-decoder de tipo transformer de Whisper, entrenada con supervisión débil a gran escala, y cubre 99 idiomas. La conversión separa el pipeline en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) más metadatos (`tokens.json`, `manifest.json`), lo que facilita ejecutar cada etapa por separado en hardware Apple.

Es relevante para desarrolladores que necesitan ASR multilingüe con privacidad de datos y baja latencia en macOS/iOS, y como referencia de empaquetado de modelos en Core AI. El repositorio ocupa 1,6 GB y, en el momento de la consulta, registra 7 descargas y 0 likes, lo que indica una adopción todavía muy incipiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), pesos en float16; etapa de features en float32 |
| Parámetros totales | no disponible (el modelo base Whisper large-v3-turbo declara 809 M en su model card; este repo no lo especifica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (16 kHz mono) |
| Tipos de cuantización | float16 en encoder y decoder; float32 en el cálculo de features; sin otras variantes publicadas |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`), más `tokens.json` y `manifest.json`; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un encoder que procesa características log-mel de 30 s de audio a 16 kHz y un decoder autorregresivo que genera tokens de texto. La conversión a Core AI divide el grafo en tres modelos: `features.aimodel` calcula las características log-mel en float32, `encoder.aimodel` produce las claves y valores de cross-attention por capa del decoder y `decoder.aimodel` devuelve logits y las puntuaciones de cross-attention de las cabezas de alineación. Los pesos del encoder y del decoder están en float16.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO), más allá de la referencia al paper original de Whisper (Radford et al., 2022, arXiv:2212.04356), que describe entrenamiento con supervisión débil a gran escala. La innovación técnica de esta publicación es el propio proceso de conversión: en la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy generados por los modelos convertidos coinciden con los de `generate` de Transformers, según la model card.

## Capacidades

- Reconocimiento automático del habla (transcripción) en 99 idiomas, incluido castellano.
- Traducción de voz a texto en inglés (capacidad heredada de Whisper; no se detalla explícitamente en la model card).
- Detección de idioma y marcas de tiempo a nivel de segmento mediante las cabezas de alineación expuestas en `decoder.aimodel`.
- Procesamiento por segmentos de 30 s de audio mono a 16 kHz.
- Inferencia en dispositivo (on-device) en el ecosistema Apple mediante Core AI.
- No se documentan tool calling, function calling, modo agente ni capacidades de visión o audio más allá del ASR.

## Casos de uso

- Transcripción local de reuniones en macOS/iOS: el modelo procesa audio en segmentos de 30 s y permite mantener el audio en el dispositivo, sin enviarlo a la nube, lo que encaja en entornos con requisitos de privacidad.
- Subtitulado automático de vídeo: usar las marcas de tiempo de las cabezas de alineación para generar subtítulos sincronizados en 99 idiomas.
- Dictado por voz en aplicaciones Apple: integración del decoder en float16 para transcripción incremental con baja latencia en dispositivo.
- Indexación y búsqueda de archivos de audio: transcribir lotes de grabaciones con el encoder en float16 y almacenar texto para búsqueda posterior.
- Atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad y extracción de texto, manteniendo los datos en la infraestructura propia.
- Investigación en ASR multilingüe: evaluación del pipeline Core AI frente a la implementación de Transformers usando la paridad de tokens greedy como referencia.
- Prototipado de asistentes de voz: combinación con un LLM local para pipelines de voz a texto y texto a voz completamente en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una comprobación cualitativa: en `jfk.flac`, los tokens greedy de los modelos convertidos coinciden con los de `generate` de Transformers.

## Requisitos de hardware

- El repositorio ocupa 1,6 GB; con encoder y decoder en float16, la huella de pesos es del orden de cientos de MB, aunque no se publica el desglose exacto por fichero.
- Diseñado para hardware Apple con soporte Core AI (Mac con Apple Silicon y dispositivos iOS compatibles); no se especifican modelos concretos de chip.
- No se documenta compatibilidad con GPU NVIDIA ni con CUDA.
- Opciones de despliegue: Core AI en el ecosistema Apple; para otros entornos habría que usar el modelo base `openai/whisper-large-v3-turbo` con Transformers, faster-whisper o whisper.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v3-turbo-CoreAI | no disponible (base: 809 M) | 30 s | 99 | MIT | Core AI (`.aimodel`) |
| openai/whisper-large-v3-turbo | 809 M | 30 s | 99 | MIT | safetensors |
| openai/whisper-large-v3 | 1.550 M | 30 s | 99 | MIT | safetensors |
| openai/whisper-small | 244 M | 30 s | 99 | MIT | safetensors |

La ventaja de esta conversión es el empaquetado para Core AI y la inferencia en dispositivo Apple; frente a whisper-large-v3 ofrece menor coste computacional (turbo) y frente a whisper-small mayor precisión esperada, aunque no hay cifras publicadas en este repositorio para respaldar la comparación.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (WER) para esta conversión; la única validación documentada es la paridad de tokens en un único fichero de prueba.
- Ventana fija de 30 s por segmento: audios más largos requieren segmentación externa y pueden perder contexto entre cortes.
- Riesgo de alucinación inherente a Whisper, especialmente en audio con ruido, silencios largos o idiomas con pocos datos.
- Sesgos heredados del entrenamiento original con supervisión débil; no se documenta ninguna mitigación adicional.
- Advertencia del autor: el repositorio no está afiliado, respaldado ni patrocinado por Apple ni por OpenAI.
- La licencia MIT permite uso comercial, pero conviene revisar los términos del modelo base y de Core AI para despliegues en producción.
- Dependencia del ecosistema Core AI: no es directamente utilizable en Linux, Windows o servidores sin GPU Apple.
- Adopción muy baja (7 descargas, 0 likes) y publicación reciente; sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v3-turbo-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper: https://arxiv.org/abs/2212.04356
