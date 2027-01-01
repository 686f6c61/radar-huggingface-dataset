# ExclusiveMoviesOfficial/whisper-base

## Resumen

`ExclusiveMoviesOfficial/whisper-base` es un espejo (mirror) del modelo `openai/whisper-base`, republicado por EXCLUSIVE MOVIES LTD sin modificar los pesos. El modelo original es un sistema de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por OpenAI, presentado en el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., 2022). La organización que publica este repositorio no ha entrenado, ajustado ni evaluado el modelo: los 14 archivos compartidos con el origen son idénticos byte a byte (verificado por sha256).

Whisper base es un transformer encoder-decoder de tipo secuencia-a-secuencia con 74 millones de parámetros, entrenado sobre 680 000 horas de audio etiquetado mediante supervisión débil a gran escala. Su relevancia radica en que ofrece transcripción y traducción multilingüe (99 idiomas declarados) sin necesidad de fine-tuning, con un coste computacional muy bajo que permite ejecutarlo en hardware de consumo.

Este repositorio concreto tiene interés práctico únicamente como copia de referencia: los pesos son los de OpenAI y la licencia aplicable es Apache-2.0 (la del modelo fuente), no la licencia propia declarada por el publicador (`proprietary-exclusive-movies-ltd`), que según la propia model card no se aplica a estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia) |
| Parametros totales | 72 593 920 (aproximadamente 74 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos en Whisper; no se indica longitud de contexto textual) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache-2.0 (licencia del modelo fuente segun la model card); el campo `license` del Hub figura como `other` con nombre `proprietary-exclusive-movies-ltd`, que el publicador declara no aplicable a los pesos |
| Formato de pesos | safetensors, PyTorch, TensorFlow y JAX (tags del repositorio) |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder (secuencia a secuencia). El modelo base fue entrenado por OpenAI sobre 680 000 horas de datos de habla etiquetados mediante supervisión débil a gran escala. Las variantes multilingües, como esta, se entrenaron conjuntamente para reconocimiento del habla (transcripción en el mismo idioma que el audio) y traducción del habla (transcripción a un idioma distinto del audio). El modelo acepta audio de hasta 30 segundos por ventana y predice transcripciones o traducciones sin necesidad de fine-tuning.

No se dispone de información sobre detalles adicionales de entrenamiento (composición exacta del dataset, uso de RLHF o DPO, técnicas de decodificación especulativa) en la documentación proporcionada. Este repositorio en particular no aporta ningún entrenamiento ni modificación: es una copia byte a byte del checkpoint `openai/whisper-base` en la revisión `e37978b90ca9030d5170a5c07aadb050351a65bb`.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 99 idiomas.
- Traducción del habla a otro idioma (speech translation).
- Transcripción sin necesidad de fine-tuning gracias a la generalización del entrenamiento con supervisión débil.
- Gestión de audio en ventanas de 30 segundos.
- Inferencia en PyTorch, TensorFlow y JAX, con pesos en safetensors.
- No dispone de soporte de tool calling, agentes, visión ni modo de razonamiento: es un modelo exclusivamente de audio a texto.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte audio de hasta 30 segundos por ventana en texto en cualquiera de los 99 idiomas soportados, con un coste mínimo al tener solo 74 M de parámetros.
- Subtitulado automático de vídeo: generación de subtítulos en el idioma original o traducción a otro idioma, útil para canales de contenido o catálogos audiovisuales.
- Atención al cliente con transcripción de llamadas: conversión de grabaciones telefónicas a texto para análisis posterior, indexación o búsqueda.
- Accesibilidad: transcripción en tiempo casi real de audio para personas con discapacidad auditiva, ejecutable en hardware de consumo.
- Procesamiento por lotes de archivos de audio: pipelines de transcripción masiva en servidores sin GPU de gama alta, dado el reducido tamaño del modelo.
- Dictado por voz en aplicaciones: integración como motor ASR local en aplicaciones de escritorio o móviles con recursos limitados.
- Traducción de contenido hablado: transcripción y traducción de pódcasts o grabaciones en idiomas extranjeros a otro idioma de salida.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el `model-index` de la model card (no verificados, `verified: false`):

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | Test WER | 5,01 % |
| LibriSpeech (other), test | en | Test WER | 12,85 % |
| Common Voice 11.0, test (config hi) | hi | Test WER | 131 % |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks. El valor de WER del 131 % en Common Voice 11.0 (hindi) indica un rendimiento muy pobre en ese idioma para esta configuración base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, pero con 72,6 M de parámetros en precisión completa (fp32, ~290 MB de pesos) el modelo cabe holgadamente en cualquier GPU de consumo; en fp16 ocupa aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 4090, RTX 3090, GPUs de portátil e incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas, incluidas integradas con suficiente memoria.
- Opciones de despliegue: el pipeline `automatic-speech-recognition` de Hugging Face Transformers; también es compatible con formatos de inferencia locales habituales, aunque la información proporcionada no detalla opciones concretas como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (espejo de whisper-base) | 72,6 M | 99 | Apache-2.0 (fuente); campo Hub `other` | Hugging Face (mirror) |
| openai/whisper-base | 74 M | 99 | Apache-2.0 | Hugging Face (original) |
| openai/whisper-tiny | 39 M | 99 | Apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M | 99 | Apache-2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 99 | Apache-2.0 | Hugging Face |

Los datos de rendimiento comparativo entre estas variantes no están disponibles en la información proporcionada. La diferencia fundamental entre este repositorio y `openai/whisper-base` es únicamente de procedencia: los pesos son idénticos.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no ha sido entrenado, evaluado ni validado por el publicador. Para uso en producción se recomienda utilizar el repositorio original `openai/whisper-base`.
- La licencia declarada en el campo `license` del Hub es `other` (`proprietary-exclusive-movies-ltd`), pero la propia model card aclara que la licencia aplicable a los pesos es Apache-2.0, la del modelo fuente. Conviene revisar esta discrepancia antes de un uso comercial.
- Riesgo de alucinación: los modelos Whisper pueden generar transcripciones plausibles pero incorrectas en audio con mucho ruido, silencios o idiomas poco representados.
- Rendimiento muy limitado en idiomas con pocos datos: el WER declarado del 131 % en hindi (Common Voice 11.0) evidencia un rendimiento deficiente en esa configuración.
- Limitación de contexto de audio: el modelo procesa ventanas de 30 segundos, por lo que audios más largos requieren fragmentación y ensamblaje.
- Sesgos conocidos: no se detallan sesgos específicos en la información proporcionada; el modelo hereda los del entrenamiento con 680 000 horas de datos de origen heterogéneo.
- El valor de licencia del campo del Hub y la licencia del texto de la model card no coinciden; verificar con el repositorio fuente antes de desplegar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base
- Modelo original: https://huggingface.co/openai/whisper-base
- Paper: https://arxiv.org/abs/2212.04356
- Repositorio de código original: https://github.com/openai/whisper
- Aviso de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Busqueda de checkpoints de Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
