# kevinhermawan/whisper-large-v3-CoreAI

## Resumen

Whisper large-v3 CoreAI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper large-v3 de OpenAI al formato CoreAI de Apple, pensada para ejecución en dispositivo (on-device) dentro del ecosistema de Apple. El trabajo de conversión lo firma Kevin Hermawan y se distribuye con licencia MIT, la misma del modelo original. El objetivo es permitir la transcripción de audio local sin depender de servicios en la nube, manteniendo la fidelidad de los tokens generados respecto a la implementación de referencia en Transformers.

El modelo hereda la arquitectura transformer encoder-decoder de Whisper large-v3, con aproximadamente 1.550 millones de parámetros y una ventana de audio de 30 segundos por pasada. Soporta cerca de 100 idiomas, incluyendo el castellano, y está optimizado para tareas de transcripción y traducción al inglés. Al estar cuantizado a float16 en encoder y decoder, reduce el peso del repositorio a unos 3,1 GB.

Su relevancia actual radica en la creciente demanda de ASR privado y de baja latencia en dispositivos Apple, donde el procesamiento local evita enviar audio sensible a servidores externos. La conversión divide el modelo en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) que facilitan el despliegue por etapas en hardware CoreAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | ~1.550 millones (heredados de Whisper large-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por pasada (ventana fija de Whisper) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de features |
| Idiomas soportados | ~99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT (Copyright OpenAI 2022) |
| Formato de pesos | CoreAI (`.aimodel`), más `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3 de OpenAI: un transformer encoder-decoder entrenado con supervisión débil a gran escala sobre audio y texto emparejados de internet (paper arXiv:2212.04356). El encoder procesa log-mel spectrograms de 30 segundos a 16 kHz y el decoder genera tokens de forma autorregresiva con atención cruzada sobre las representaciones del encoder.

La conversión a CoreAI no reentrena el modelo, sino que lo descompone en tres artefactos: `features.aimodel` (calcula log-mel en float32 y emite float16), `encoder.aimodel` (produce claves y valores de atención cruzada por capa) y `decoder.aimodel` (genera logits y puntuaciones de atención de las cabezas de alineación). Según la model card, en la grabación de prueba `jfk.flac` los tokens greedy del modelo convertido coinciden con `generate` de Transformers, lo que valida la fidelidad de la conversión. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO específicos de esta conversión.

## Capacidades

- Reconocimiento automático del habla (transcripción) en cerca de 99 idiomas, incluido el castellano.
- Traducción de voz a texto en inglés (capacidad heredada de Whisper).
- Detección de idioma y marcas temporales a nivel de palabra mediante las cabezas de alineación.
- Ejecución on-device en el ecosistema CoreAI de Apple, sin conexión a red.
- Procesamiento por ventanas de 30 segundos, apto para audio largo mediante segmentación.
- Salida de logits y puntuaciones de atención cruzada, útiles para post-procesado y alineación.
- No se documenta soporte de tool calling ni de agentes multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de reuniones y notas de voz en apps de iOS/macOS: el modelo corre localmente en CoreAI y evita enviar audio confidencial a la nube, procesando ventanas de 30 segundos.
- Subtitulado automático de vídeo en dispositivos Apple: la salida con marcas temporales permite generar subtítulos sincronizados sin infraestructura de servidor.
- Dictado por voz en aplicaciones de productividad: la baja latencia del procesamiento on-device mejora la experiencia frente a llamadas a API remotas.
- Traducción de audio a inglés para contenido en otros idiomas: la capacidad de traducción heredada de Whisper permite generar transcripciones en inglés a partir de audio en castellano u otros idiomas.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones para construir índices de texto consultables en local.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en dispositivos Apple, sin dependencia de conectividad.
- Análisis de llamadas de atención al cliente en local: transcripción de conversaciones para extracción de métricas sin salida de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los tokens greedy del modelo convertido coinciden con `generate` de Transformers en la grabación `jfk.flac`, lo que constituye una verificación de equivalencia funcional, no una evaluación de precisión (WER) sobre corpus estándar.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 3,1 GB; el encoder y el decoder en float16 requieren en torno a 1,5-2 GB de memoria en ejecución, más el modelo de features en float32.
- GPU recomendadas: el formato CoreAI está orientado a hardware Apple (chips de la serie M y A con soporte CoreAI); no se documenta soporte para GPU NVIDIA.
- Cabe en hardware consumer Apple: sí, en equipos con chip de la serie M y en dispositivos iOS compatibles con CoreAI.
- Opciones de despliegue: runtime CoreAI de Apple; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, al ser un formato propietario de Apple.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v3-CoreAI | ~1.550 M | 30 s | ~99 | MIT | CoreAI |
| openai/whisper-large-v3 | ~1.550 M | 30 s | ~99 | MIT | safetensors |
| openai/whisper-large-v3-turbo | ~809 M | 30 s | ~99 | MIT | safetensors |
| distil-whisper/distil-large-v3 | ~756 M | 30 s | inglés principalmente | MIT | safetensors |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de esta conversión frente a alternativas ASR de otros autores. La diferencia clave frente a `whisper-large-v3` original es el formato CoreAI y la cuantización float16, orientados a ejecución on-device en Apple.

## Limitaciones y advertencias

- La conversión no incluye evaluación de WER sobre corpus estándar; la equivalencia se verificó solo en una grabación de prueba.
- Whisper large-v3 es conocido por alucinaciones en audio con ruido, silencios largos o música; la conversión no corrige este comportamiento.
- Ventana fija de 30 segundos: audios más largos requieren segmentación externa y pueden perder contexto entre ventanas.
- El rendimiento varía notablemente entre idiomas; los idiomas con menos datos de entrenamiento presentan mayor tasa de error.
- El formato CoreAI limita el despliegue al ecosistema Apple; no es portable a otras plataformas sin reconversión.
- Licencia MIT permite uso comercial, pero el repositorio no está afiliado ni respaldado por Apple u OpenAI; los nombres de producto pertenecen a sus titulares.
- No apto para usos de identificación biométrica ni para decisiones de alto riesgo sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v3-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper: https://arxiv.org/abs/2212.04356
