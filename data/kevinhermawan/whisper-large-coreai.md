# kevinhermawan/whisper-large-CoreAI

## Resumen

Whisper large en formato Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper large de OpenAI, adaptado por Kevin Hermawan para ejecutarse en el dispositivo mediante el formato Core AI de Apple. El modelo original, publicado en 2022 junto con el artículo "Robust Speech Recognition via Large-Scale Weak Supervision", es un transformer encoder-decoder entrenado con 680 000 horas de audio supervisado de forma débil y destaca por su robustez ante ruido, acentos y dominios diversos sin necesidad de ajuste fino.

Esta versión concreta no altera los pesos en cuanto a comportamiento, sino que los reempaqueta en tres artefactos (`features.aimodel`, `encoder.aimodel` y `decoder.aimodel`) junto con `tokens.json` y `manifest.json`, de modo que la inferencia pueda ejecutarse localmente en hardware Apple a través de Core AI. El encoder y el decoder se almacenan en float16, mientras que el modelo de características (log-mel) computa en float32. El resultado es una alternativa de ASR on-device con licencia MIT y soporte para más de 90 idiomas.

La relevancia actual radica en la demanda de transcripción privada y de baja latencia sin depender de la nube, y en la posibilidad de integrar un modelo ASR maduro y ampliamente validado dentro del ecosistema de Apple. El repositorio ocupa 3,1 GB y registra un uso muy bajo (9 descargas, 0 likes) en el momento de la consulta, lo que sugiere que se trata de una conversión reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large) |
| Parametros totales | 1550 M (aproximado, segun el modelo base Whisper large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (log-mel de 30 s, 16 kHz mono) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de caracteristicas; no se documentan otras cuantizaciones |
| Idiomas soportados | 90+ idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`), float16; no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base Whisper large es un transformer encoder-decoder con aproximadamente 1550 millones de parámetros. El encoder procesa características log-mel de 30 segundos de audio a 16 kHz mono, y el decoder genera tokens de texto de forma autorregresiva. En esta conversión, el encoder calcula las claves y valores de cross-attention de cada capa del decoder, y el decoder produce logits y las puntuaciones de cross-attention de las cabezas de alineación. El modelo de características transforma las muestras de audio en log-mel.

El entrenamiento original de Whisper se realizó sobre 680 000 horas de audio supervisado de forma débil, combinando datos multilingües y multitarea (transcripción, traducción al inglés y detección de idioma). La model card de esta conversión no aporta detalles adicionales sobre el proceso de entrenamiento ni sobre ajustes posteriores (RLHF, DPO); únicamente documenta la conversión a Core AI y verifica que, en la grabación `jfk.flac`, los tokens greedy del modelo convertido coinciden con `generate` de Transformers.

## Capacidades

- Reconocimiento automático del habla (transcripción) en más de 90 idiomas.
- Traducción de voz a texto en inglés (capacidad heredada del modelo base Whisper).
- Detección de idioma y multitarea mediante tokens especiales definidos en `manifest.json`.
- Ejecución on-device en hardware Apple a través de Core AI, con inferencia local.
- Procesamiento de segmentos de audio de 30 segundos con ventana log-mel de 16 kHz mono.
- Salida de logits y puntuaciones de alineación para tareas de sincronización temporal (alignment heads).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción privada en dispositivos Apple: al ejecutarse on-device, el audio no sale del dispositivo, lo que resulta adecuado para notas de voz, reuniones y dictado personal.
- Subtitulado y generación de transcripciones multilingües: el soporte de más de 90 idiomas permite transcribir contenido en distintos idiomas sin servicios en la nube.
- Traducción de voz a inglés: útil para convertir grabaciones en otros idiomas a texto en inglés dentro de flujos locales.
- Accesibilidad: dictado y conversión de voz a texto para usuarios con movilidad reducida, con baja latencia al no depender de red.
- Procesamiento por lotes de archivos de audio de hasta 30 segundos por segmento: adecuado para pipelines locales de indexación o archivado de audio.
- Sincronización temporal de transcripciones: las cabezas de alineación permiten obtener marcas temporales para subtítulos o búsqueda dentro de audio.
- Prototipado en el ecosistema Apple: integración en apps de macOS/iOS que necesiten ASR sin backend, aprovechando el formato Core AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en la grabación `jfk.flac`, los tokens greedy del modelo convertido coinciden con `generate` de Transformers, lo que valida la fidelidad de la conversión pero no aporta métricas de WER ni comparativas.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 3,1 GB; con encoder y decoder en float16 y el modelo de características en float32, se requiere espacio suficiente para cargar los tres artefactos en memoria unificada del dispositivo Apple.
- GPU recomendadas: hardware Apple compatible con Core AI (no se especifican modelos concretos en la información disponible).
- Cabe en hardware de consumo Apple: sí, al estar diseñado para ejecución on-device; no se documentan requisitos mínimos exactos.
- Opciones de despliegue: Core AI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-CoreAI | ~1550 M | 30 s de audio | 90+ | MIT | Core AI (float16) |
| openai/whisper-large | ~1550 M | 30 s de audio | 90+ | MIT | PyTorch/safetensors |
| openai/whisper-large-v3 | ~1550 M | 30 s de audio | 90+ | MIT | PyTorch/safetensors |

La comparativa se limita al modelo base y a su versión v3 por falta de datos de rendimiento en la información disponible; no se dispone de métricas comparativas de WER ni de latencia para esta conversión.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al heredar el modelo base Whisper, pueden persistir sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinación en audio con ruido, silencios largos o habla no inteligible, comportamiento típico de Whisper.
- El procesamiento se realiza en segmentos de 30 segundos; audios más largos requieren segmentación externa.
- El rendimiento puede variar según el idioma y el dominio; no se aportan métricas por idioma en esta conversión.
- La licencia MIT permite uso comercial, pero el repositorio no está afiliado ni respaldado por Apple u OpenAI.
- El formato Core AI limita el despliegue a hardware y herramientas compatibles con Apple; no es portable a otros runtimes sin reconversión.
- El uso registrado es muy bajo (9 descargas), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large
- Artículo: https://arxiv.org/abs/2212.04356
