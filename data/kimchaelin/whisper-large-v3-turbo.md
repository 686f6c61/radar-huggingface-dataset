# kimchaelin/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es un modelo de reconocimiento automático del habla (ASR) y traducción de voz, desarrollado originalmente por OpenAI y publicado en el paper "Robust Speech Recognition via Large-Scale Weak Supervision". Esta ficha concreta corresponde a la reproducción alojada por el usuario kimchaelin en Hugging Face, que replica la variante turbo del modelo base openai/whisper-large-v3. La arquitectura es un transformer encoder-decoder de tipo seq2seq especializado en audio, con 808,9 millones de parámetros totales y un repositorio de 1,6 GB en formato safetensors.

La innovación clave de la variante turbo es la poda del decoder: se reduce de 32 a 4 capas de decodificación, lo que acelera notablemente la inferencia a costa de una degradación menor de la calidad. El modelo está entrenado sobre más de 5 millones de horas de audio etiquetado y demuestra una fuerte capacidad de generalización zero-shot a dominios y datasets no vistos. Soporta más de 90 idiomas, incluyendo castellano, catalán, gallego y euskera.

Es relevante ahora porque ofrece un equilibrio atractivo entre velocidad y precisión para pipelines de transcripción a gran escala, y su licencia MIT permite uso comercial sin las restricciones habituales de otros modelos ASR. La variante turbo mantiene el contexto de audio de 30 segundos por ventana típico de Whisper y las capacidades de detección de idioma, timestamps y traducción al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (Whisper), decoder podado a 4 capas |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos; max_new_tokens de 448 en decodificacion |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, tipicamente fp16/fp32) |
| Idiomas soportados | mas de 90 idiomas, incluyendo en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder entrenado con supervisión débil a gran escala sobre más de 5 millones de horas de audio etiquetado, según el paper de Radford et al. (arXiv:2212.04356). El encoder procesa espectrogramas Mel de ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La variante large-v3-turbo parte del modelo large-v3 y aplica una poda del decoder, reduciendo sus capas de 32 a 4, lo que produce un modelo mucho más rápido con una degradación de calidad calificada como menor en la model card.

El modelo soporta las heurísticas de decodificación clásicas de Whisper: temperature fallback, condition on previous tokens, umbrales de compresión zlib, umbrales de log-probabilidad y detección de ausencia de voz. También permite fijar el idioma de origen a priori o dejar que el modelo lo detecte automáticamente, y admite las tareas de transcripción y traducción al inglés. No se detallan en la información proporcionada los detalles exactos de la composición del dataset de fine-tuning ni si hubo etapas de RLHF o DPO, que en Whisper no forman parte del pipeline estándar.

## Capacidades

- Reconocimiento automático del habla (transcripción) en más de 90 idiomas, incluyendo castellano, catalán, gallego y euskera.
- Traducción de voz a texto en inglés (tarea `translate`) desde cualquiera de los idiomas soportados.
- Detección automática del idioma del audio, con posibilidad de forzarlo manualmente.
- Predicción de timestamps a nivel de frase (`return_timestamps=True`) y a nivel de palabra (`return_timestamps="word"`).
- Procesamiento de audios de duración arbitraria mediante el pipeline de Transformers, que segmenta en ventanas de 30 segundos.
- Procesamiento por lotes de múltiples audios en paralelo mediante `batch_size`.
- Heurísticas de decodificación robusta: temperature fallback, umbral de compresión, umbral de log-probabilidad y detección de no-habla.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el pipeline segmenta audios largos en ventanas de 30 segundos y devuelve timestamps por frase, lo que permite generar actas con marcas temporales y atribución aproximada de intervenciones.
- Subtitulado automático de vídeo: con `return_timestamps="word"` se obtienen alineaciones a nivel de palabra adecuadas para generar ficheros SRT o VTT con sincronización fina.
- Generación de actas y notas de voz en aplicaciones móviles: el tamaño reducido del decoder turbo (4 capas) permite inferencia rápida en GPUs de consumo, facilitando el despliegue en servidores modestos o estaciones de trabajo.
- Traducción de contenido audiovisual al inglés: la tarea `translate` convierte directamente audio en inglés escrito, útil para indexación y búsqueda de contenido en otros idiomas.
- Indexación y búsqueda semántica de archivos de audio: transcribir grandes volúmenes de grabaciones (podcasts, llamadas, archivos históricos) para alimentar motores de búsqueda o sistemas RAG sobre texto.
- Atención al cliente y análisis de llamadas: transcripción de conversaciones telefónicas multilingües con detección automática de idioma, útil para control de calidad y análisis de sentimiento posterior.
- Accesibilidad: generación de subtítulos en tiempo casi real para personas con discapacidad auditiva, aprovechando la velocidad de la variante turbo frente a large-v3.
- Investigación lingüística y corpus: transcripción masiva de grabaciones en idiomas de bajos recursos (incluidos varios de la lista de 90+ idiomas) para construir corpus anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de WER, MMLU ni métricas comparativas; únicamente indica que la variante turbo es "mucho más rápida" que large-v3 con una "degradación de calidad menor", sin cuantificar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos (808,9 M de parámetros), más overhead de activaciones y buffers de audio; en la práctica, menos de 4 GB en fp16.
- En fp32, los pesos ocupan unos 3,2 GB; sigue cabiendo en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs integradas modestas con suficiente memoria.
- Cabe holgadamente en GPUs de consumo; es uno de los puntos fuertes de la variante turbo frente a large-v3.
- Opciones de despliegue: Transformers con `pipeline("automatic-speech-recognition")`, vLLM (soporte ASR según versión), llama.cpp/whisper.cpp para CPU, faster-whisper (CTranslate2) para inferencia optimizada, y servidores TGI cuando haya soporte de audio.
- Latencia y throughput: no se proporcionan cifras concretas en la información disponible; la model card solo afirma que turbo es sustancialmente más rápido que large-v3 gracias a la reducción de 32 a 4 capas de decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-turbo (esta ficha) | 808,9 M | 30 s por ventana | 90+ | MIT | Decoder de 4 capas, mas rapido que large-v3 |
| openai/whisper-large-v3 | ~1,55 B | 30 s por ventana | 90+ | MIT | Decoder de 32 capas, mayor calidad, mas lento |
| openai/whisper-large-v2 | ~1,55 B | 30 s por ventana | 90+ | MIT | Generacion anterior, sin mejoras de v3 |
| distil-whisper (variantes) | variable (tipicamente ~756 M) | 30 s por ventana | principalmente en | MIT | Destilado para ingles, no multilingue completo |

Los datos de parámetros de whisper-large-v3 y large-v2 se basan en el conocimiento público del modelo base; la información proporcionada solo confirma los 808,9 M de esta variante turbo y su base openai/whisper-large-v3. No se dispone de comparativas de WER cuantitativas en la información disponible.

## Limitaciones y advertencias

- La poda del decoder de 32 a 4 capas introduce una degradación de calidad respecto a large-v3; la model card no cuantifica cuánto, por lo que conviene validar el WER en el dominio concreto antes de producción.
- Whisper puede alucinar texto en segmentos con silencio, ruido o música; los umbrales `no_speech_threshold` y `compression_ratio_threshold` mitigan pero no eliminan el problema.
- El contexto de audio está limitado a ventanas de 30 segundos; audios más largos requieren segmentación y pueden sufrir inconsistencias en fronteras.
- El rendimiento varía mucho entre idiomas: los idiomas con pocos datos de entrenamiento (varios de los 90+ listados) presentan tasas de error significativamente mayores que inglés, castellano o francés.
- La tarea de traducción solo produce inglés como idioma destino; no traduce entre dos idiomas distintos del inglés.
- Riesgo de sesgos heredados del corpus de entrenamiento (>5 M horas de audio web), incluyendo variación dialectal y acentos subrepresentados.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base openai/whisper-large-v3 y citar el paper original.
- Esta reproducción concreta (kimchaelin/whisper-large-v3-turbo) tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente de que los pesos coincidan exactamente con los de openai/whisper-large-v3-turbo. Para producción se recomienda usar el repositorio oficial de OpenAI.
- El código de ejemplo de la model card referencia `openai/whisper-large-v3-turbo`, no el ID de este repositorio, lo que refuerza la recomendación de verificar la procedencia de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kimchaelin/whisper-large-v3-turbo
- Modelo base oficial: https://huggingface.co/openai/whisper-large-v3
- Variante turbo oficial de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper "Robust Speech Recognition via Large-Scale Weak Supervision": https://huggingface.co/papers/2212.04356
- Discusión en GitHub sobre la variante turbo: https://github.com/openai/whisper/discussions/2363
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Documentación del pipeline ASR de Transformers: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.AutomaticSpeechRecognitionPipeline
