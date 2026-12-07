# Daniel178452/whisper-large-v3-gguf

## Resumen

Whisper Large v3 en formato GGUF es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper Large v3 de OpenAI, publicada por el usuario Daniel178452 como copia fiel del repositorio de handy-computer. El modelo original, presentado en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356), resuelve dos tareas: transcripción de voz a texto en 100 idiomas y traducción de voz de cualquiera de esos idiomas al inglés. Esta conversión concreta está pensada para ejecutarse localmente sin conexión mediante el motor transcribe.cpp, una implementación alternativa a whisper.cpp.

La relevancia de esta ficha radica en que empaqueta el Whisper Large v3 en un único fichero GGUF Q8_0 de 1,67 GB, lo que permite desplegarlo en una GPU de consumo con un consumo de VRAM reducido. El autor declara un 13,00 % de tasa de error de palabra (WER) en portugués de Brasil, medido sobre tres conjuntos de evaluación propios de la aplicación surr, frente al 13,51 % que obtiene la variante Turbo. La copia existe para garantizar la disponibilidad de la descarga desde la aplicación de dictado por voz surr para KDE Plasma.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper, con 1.543.516.688 parámetros totales, y mantiene la licencia Apache 2.0 del original. No se trata de un modelo nuevo ni de un ajuste fino: es una cuantización del checkpoint oficial de OpenAI, sin cambios en los pesos más allá de la conversión a Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 1.543.516.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, según el diseño de Whisper) |
| Tipos de cuantizacion | Q8_0 (único fichero publicado) |
| Idiomas soportados | 100 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), compatible con transcribe.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Large v3, un transformer encoder-decoder entrenado por OpenAI con supervisión débil a gran escala sobre 680.000 horas de audio multilingüe y multitarea. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales de idioma, tarea (transcripción o traducción) y marcas de tiempo. Esta conversión GGUF no reentrena ni modifica los pesos: aplica cuantización Q8_0 de 8 bits por bloque sobre el checkpoint original, lo que reduce el tamaño a 1,67 GB manteniendo una fidelidad numérica alta respecto al modelo en precisión completa.

No se dispone de información sobre datos de entrenamiento específicos de esta conversión, proceso de RLHF o DPO, ni innovaciones técnicas adicionales más allá de la propia cuantización. La model card indica expresamente que se trata de una copia fiel del repositorio handy-computer/whisper-large-v3-gguf en la revisión e3e29be, con el mismo SHA-256, y que el único cambio es el empaquetado en el formato GGUF propio de transcribe.cpp (no compatible con los ficheros ggml-*.bin de whisper.cpp).

## Capacidades

- Transcripción de voz a texto en 100 idiomas, con detección automática de idioma o selección manual.
- Traducción de voz de cualquiera de los idiomas soportados al inglés (capacidad que la variante Turbo no ofrece, según la model card).
- Generación de marcas de tiempo a nivel de segmento para subtítulos (por ejemplo, salida en formato SRT).
- Procesamiento local sin conexión a internet, con la privacidad que ello implica.
- Robustez ante ruido y acentos gracias al entrenamiento a gran escala del modelo original.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente ASR.

## Casos de uso

- Dictado por voz en el escritorio: integrado en la aplicación surr para KDE Plasma, el usuario mantiene pulsada la tecla Pausa, habla y el texto se pega en la posición del cursor, sin que el audio salga del equipo. Es adecuado por su WER del 13,00 % en portugués de Brasil y su ejecución local.
- Generación de subtítulos para vídeo: a partir de un fichero de audio o vídeo, la CLI de surr permite producir un SRT con `--output meeting.srt`, usando las marcas de tiempo del modelo. Útil para subtitular reuniones o material formativo.
- Transcripción de reuniones y entrevistas: con la CLI `surr --transcribe meeting.mp3 --provider local --model whisper-large-v3-q8_0 --language pt`, se obtiene la transcripción completa sin enviar datos a la nube, lo que encaja en entornos con requisitos de confidencialidad.
- Traducción de audio al inglés: para contenido en cualquiera de los 100 idiomas soportados, el modelo puede generar directamente texto en inglés, útil en la localización de pódcast o vídeos.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones históricas para indexarlas y hacerlas consultables por texto, aprovechando el procesamiento por lotes vía transcribe.cpp.
- Investigación en ASR: punto de partida reproducible para comparar cuantizaciones o motores de inferencia, dado que el fichero es una copia verificable con SHA-256 publicado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Modelo comparado | Fuente |
|---|---|---|---|
| WER pt-BR (media de 3 conjuntos de surr) | 13,00 % | Whisper Large v3 Turbo: 13,51 % | Model card del autor |

No se han publicado en la información disponible resultados de benchmarks estándar (MLU, HumanEval, GSM8K u otros) para esta conversión concreta. Los únicos datos numéricos aportados son el WER en portugués de Brasil medido por la aplicación surr.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 1,67 GB; se recomienda al menos 2-3 GB de VRAM libre para inferencia con contexto de audio.
- GPU recomendadas: cualquier GPU con soporte Vulkan (el motor transcribe.cpp admite compilación con `-DTRANSCRIBE_VULKAN=ON`); tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, con 1,67 GB de pesos Q8_0 es viable en la mayoría de GPU modernas de gama media.
- En CPU: la model card advierte que es más lento que la propia velocidad del habla, por lo que no es recomendable para uso interactivo sin GPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), la aplicación surr (versión 0.6 o superior). No es compatible con whisper.cpp por el formato de fichero.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper Large v3 GGUF Q8_0 (este) | 1.543.516.688 | segmentos de 30 s | 100 | Apache 2.0 | GGUF |
| Whisper Large v3 (original OpenAI) | 1.543.516.688 | segmentos de 30 s | 100 | Apache 2.0 | safetensors / PyTorch |
| Whisper Large v3 Turbo | no disponible en la información | segmentos de 30 s | 100 | Apache 2.0 | safetensors / PyTorch |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye otros sistemas ASR. La diferencia clave frente al original es el formato y la cuantización (menor tamaño, ejecución local); frente a Turbo, este modelo conserva la traducción al inglés y obtiene mejor WER en portugués de Brasil según la medición del autor.

## Limitaciones y advertencias

- Es una copia fiel sin cambios: cualquier sesgo o limitación del Whisper Large v3 original se hereda íntegramente.
- Riesgo de alucinación: los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido; conviene validar transcripciones en producción.
- El WER del 13,00 % procede de una medición propia del autor sobre tres conjuntos de surr, no de un benchmark independiente; no debe generalizarse a otros idiomas o dominios.
- En CPU la inferencia es más lenta que la velocidad del habla, lo que limita su uso interactivo sin GPU.
- No es compatible con whisper.cpp: los ficheros ggml-*.bin de ese motor no abren este GGUF.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los ficheros NOTICE y LICENSE incluidos en el repositorio.
- El repositorio tiene 0 likes y unas 1.048 descargas en el momento de la consulta; es una copia de disponibilidad, no un proyecto mantenido de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/whisper-large-v3-gguf
- Fichero Q8_0: https://huggingface.co/Daniel178452/whisper-large-v3-gguf/resolve/main/whisper-large-v3-Q8_0.gguf
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Repositorio origen de la conversión: https://huggingface.co/handy-computer/whisper-large-v3-gguf
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación surr: https://github.com/DanielFreitasDev/surr
- Paper de Whisper: https://arxiv.org/abs/2212.04356
