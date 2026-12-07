# ghostwriter-app/lang-id-voxlingua107-ecapa-gguf

## Resumen

`ghostwriter-app/lang-id-voxlingua107-ecapa-gguf` es una conversión al formato GGUF del modelo `speechbrain/lang-id-voxlingua107-ecapa`, un sistema de identificación de idioma hablado (spoken language identification) desarrollado originalmente por el equipo de SpeechBrain y entrenado sobre el corpus VoxLingua107. La conversión la mantiene el usuario `ghostwriter-app` y está pensada para ejecutarse con la librería `transcribe.cpp`, una implementación en C++ orientada a inferencia local de modelos de audio.

El modelo resuelve una tarea concreta: dada una grabación de voz, devolver una lista de idiomas candidatos ordenados por probabilidad. No transcribe audio ni traduce; es un clasificador de idioma entre 107 etiquetas posibles. La arquitectura subyacente es ECAPA-TDNN, la misma familia usada habitualmente en verificación de hablante, adaptada aquí con capas completamente conectadas adicionales tras el embedding y entrenada con entropía cruzada.

Su relevancia práctica está en el tamaño: el modelo original ronda los 21,2 millones de parámetros y las cuantizaciones GGUF ocupan entre 27 MB (Q8_0) y 85 MB (F32), lo que permite enrutar pipelines multilingües de ASR en hardware muy modesto. La licencia Apache-2.0 heredada del modelo base facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (SpeechBrain) |
| Parametros totales | 21.244.679 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; puntua hasta los primeros 30 s de audio |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | 107 idiomas (ab, af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, ceb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, gl, gn, gu, gv, ha, haw, hi, hr, ht, hu, hy, ia, id, is, it, iw, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sco, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, war, yi, yo, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F32, F16, Q8_0) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura ECAPA-TDNN, originalmente concebida para reconocimiento de hablante y reutilizada aquí para identificación de idioma. Frente a la variante estándar de speaker recognition, incorpora más capas completamente conectadas ocultas después de la capa de embedding, y se entrena con pérdida de entropía cruzada en lugar de las funciones de pérdida basadas en margen típicas de verificación de hablante. Según la model card original, esta modificación mejora la calidad de los embeddings extraídos para tareas posteriores.

El entrenamiento se realizó sobre el dataset VoxLingua107, con grabaciones muestreadas a 16 kHz y un solo canal. La conversión a GGUF parte del commit `0253049` del repositorio upstream (fijado el 2026-10-05) y fue validada numéricamente contra la referencia de SpeechBrain en el commit `aa4d0f47` de `transcribe.cpp` el 2026-10-08. No se detalla en la información disponible el número exacto de horas de audio ni la composición por idioma del corpus de entrenamiento.

## Capacidades

- Identificación de idioma hablado sobre 107 etiquetas, devolviendo candidatos ordenados por probabilidad.
- Restricción opcional de la salida a un subconjunto de idiomas elegido por el llamante (parámetro `--allow` en la CLI).
- Puntuación de los primeros 30 segundos de audio; útil para clips cortos o fragmentos iniciales de una grabación.
- Entrada estandarizada a WAV mono a 16 kHz (la librería original normaliza automáticamente; en `transcribe.cpp` se recomienda convertir con ffmpeg).
- Exposición mediante API C con rol específico `LANGID` (`include/transcribe/langid.h`).
- No soporta streaming (`streaming: false` según metadatos de la model card).
- No soporta traducción (`translate: false`).
- No soporta detección de idioma dentro de una transcripción (`lang_detect: false`).
- No genera timestamps (`timestamps: none`).

## Casos de uso

- Enrutamiento previo en pipelines de ASR multilingüe: ejecutar este clasificador sobre los primeros segundos de cada clip para decidir qué modelo de reconocimiento de voz cargar (por ejemplo, un modelo específico para español frente a uno para alemán), evitando cargar todos los modelos simultáneamente en memoria.
- Moderación y analítica de contenido de audio: clasificar automáticamente el idioma de llamadas, notas de voz o grabaciones subidas por usuarios para etiquetar, filtrar o enrutar según el idioma detectado.
- Transcripción de reuniones internacionales: identificar el idioma de cada intervención en una reunión grabada antes de pasarla al motor de ASR correspondiente, ya que el modelo puntúa segmentos de hasta 30 s.
- Investigación lingüística y corpus: etiquetar grandes volúmenes de grabaciones de campo con el idioma detectado, aprovechando el reducido tamaño del modelo (27 MB en Q8_0) para procesar miles de ficheros en CPU.
- Despliegue en dispositivos de borde: integrar el clasificador en aplicaciones de escritorio o embebidas mediante `transcribe.cpp` y su API C, sin dependencias de Python ni de GPU.
- Preprocesado en sistemas de subtitulado o doblaje: detectar el idioma de origen de un vídeo antes de seleccionar el pipeline de traducción o de subtitulado adecuado.
- Filtrado de datasets de entrenamiento: descartar muestras cuyo idioma detectado no coincide con el declarado, usando el clasificador como paso de control de calidad.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor de la conversión, medidos sobre FLEURS multilingual (3.000 enunciados, primeros 5 s de cada clip, sin recorte de silencios, media sobre 15 idiomas FLEURS, precisión top-1 en abierto sobre las 107 etiquetas):

| Cuantizacion | Tamano | Precision top-1 (FLEURS) |
|---|---:|---:|
| F32 | 85 MB | 85,23 % |
| F16 | 45 MB | 85,17 % |
| Q8_0 | 27 MB | 86,30 % |

Rendimiento medido (RTF, real-time factor; mayor es mejor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 (max) | CPU | 122,91 |
| Apple M4 (max) | Metal | 1.319,2 |
| AMD Ryzen 7 4750U | CPU | 42,16 |
| AMD Ryzen 7 4750U | Vulkan | 101,7 |

Mediciones realizadas en `transcribe.cpp` commit `cf62265a` el 2026-10-08. La coincidencia numérica con la referencia de SpeechBrain por cada GGUF se documenta en la página del modelo en `transcribe.cpp`.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cualquier cuantización; el modelo completo en F32 ocupa 85 MB.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también funciona en CPU sin aceleración.
- GPU recomendadas: no requiere GPU dedicada; con Metal en Apple M4 el RTF alcanza 1.319,2 y con Vulkan en Ryzen 4750U llega a 101,7.
- Despliegue: exclusivamente mediante `transcribe.cpp` (compilación con CMake, binario `transcribe-cli` y API C con rol `LANGID`). No se distribuyen pesos en formato safetensors ni GGUF para llama.cpp/Ollama, dado que no es un modelo de lenguaje.
- Latencia y throughput: con RTF de 42,16 en CPU de un Ryzen 4750U, procesar 5 s de audio lleva del orden de 0,12 s; en Metal sobre M4, del orden de 4 ms para el mismo clip.
- Almacenamiento: 27 MB (Q8_0), 45 MB (F16) o 85 MB (F32).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | Licencia | Formato |
|---|---:|---:|---|---|---|
| lang-id-voxlingua107-ecapa (este, GGUF) | 21,2 M | 107 | hasta 30 s | Apache-2.0 | GGUF |
| speechbrain/lang-id-voxlingua107-ecapa (original) | 21,2 M | 107 | hasta 30 s | Apache-2.0 | PyTorch/SpeechBrain |
| whisper-large-v3 (detección de idioma integrada) | 1.550 M | ~99 | 30 s | MIT | safetensors, GGUF |
| MMS-LID (Meta) | no disponible | 126 | no disponible | CC-BY-NC 4.0 | PyTorch |

Frente al modelo original de SpeechBrain, esta conversión ofrece la misma precisión con un consumo de memoria muy inferior y sin dependencia de Python. Frente a soluciones como Whisper, que detectan idioma como subproducto de la transcripción, este modelo es dos órdenes de magnitud más pequeño y mucho más rápido, a costa de no transcribir. Frente a MMS-LID, cubre menos idiomas pero con licencia permisiva para uso comercial.

## Limitaciones y advertencias

- No es un modelo de transcripción: no genera texto, solo etiquetas de idioma.
- Solo puntúa los primeros 30 segundos del audio; clips más largos se truncan a efectos de clasificación.
- Requiere entrada WAV mono a 16 kHz; el audio en otros formatos debe convertirse previamente (por ejemplo, con ffmpeg).
- No soporta streaming: hay que disponer del clip completo (o al menos de sus primeros 30 s) antes de clasificar.
- Rendimiento variable según idioma: la precisión top-1 del 85-86 % es una media sobre 15 idiomas de FLEURS; en idiomas con menos datos o cercanos entre sí (por ejemplo, variedades eslavas o escandinavas) la precisión puede ser notablemente inferior.
- Riesgo de confusión entre idiomas tipológicamente próximos y en grabaciones con ruido, música o habla solapada.
- La model card original no detalla sesgos demográficos ni de acento; conviene validar sobre el dominio objetivo antes de producción.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero se recomienda conservar el fichero `NOTICE` que documenta la derivación.
- El repositorio de la conversión registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La fecha de creación del repositorio (2026-12-07) es posterior a la de validación indicada en la model card (2026-10-08); conviene verificar la integridad de los artefactos antes de desplegar.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/ghostwriter-app/lang-id-voxlingua107-ecapa-gguf
- Modelo base en Hugging Face: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Commit del modelo base referenciado: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa/commit/0253049
- Repositorio `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp/tree/aa4d0f47
- Página del modelo en `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/lang-id-voxlingua107-ecapa.md
- Dataset VoxLingua107: https://cs.taltech.ee/staff/tanel.alumae/data/voxlingua107/
- Paper de referencia (arXiv): https://arxiv.org/abs/2106.04624
- Fichero de licencia de esta conversión: https://huggingface.co/handy-computer/lang-id-voxlingua107-ecapa-gguf/blob/main/LICENSE
- Fichero NOTICE de esta conversión: https://huggingface.co/handy-computer/lang-id-voxlingua107-ecapa-gguf/blob/main/NOTICE
