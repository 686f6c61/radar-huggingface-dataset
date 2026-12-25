# Allinsama/openai__whisper-large-v3-turbo

## Resumen

Allinsama/openai__whisper-large-v3-turbo es una réplica en el Hub de Hugging Face del modelo Whisper large-v3-turbo de OpenAI, publicado por el usuario Allinsama. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción de voz, derivado de Whisper large-v3 mediante poda de las capas del decodificador (de 32 a 4), lo que reduce drásticamente el coste de inferencia a cambio de una degradación menor de la calidad.

El modelo resuelve la transcripción de audio multilingüe y la traducción de voz a inglés en un único modelo encoder-decoder basado en transformer. Con 808.878.080 parámetros (frente a los aproximadamente 1.550 millones de large-v3) y una ventana de audio de 30 segundos por segmento, es relevante ahora porque permite desplegar ASR de calidad cercana a large-v3 en GPU de consumo con latencia mucho menor.

La ficha describe el modelo tal como aparece en el Hub: pesos en safetensors, licencia MIT y soporte nativo en la librería transformers. No hay métricas propias publicadas en la información disponible para esta réplica concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con decodificador podado a 4 capas |
| Parametros totales | 808.878.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como tokens de texto; ventana de audio de 30 segundos por segmento y hasta 448 tokens generados por segmento |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se publican en safetensors; admite carga en float16/float32 segun el ejemplo de la model card) |
| Idiomas soportados | 99 idiomas, entre ellos es, en, zh, de, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-large-v3 |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 1.6 GB |

## Arquitectura y entrenamiento

Whisper large-v3-turbo es una versión finetuneada de Whisper large-v3 podado: mantiene el encoder de large-v3 y reduce las capas del decodificador de 32 a 4. El resultado es el mismo modelo con un decodificador mucho más ligero, lo que acelera la inferencia a costa de una ligera pérdida de calidad. La arquitectura es un transformer encoder-decoder estándar de Whisper, que procesa audio en ventanas de 30 segundos y genera texto con tokens especiales de idioma, tarea y timestamps.

Según la model card original de Whisper, el entrenamiento se realizó con más de 5 millones de horas de datos etiquetados, lo que confiere al modelo una fuerte capacidad de generalización zero-shot a dominios y datasets diversos. No se dispone en la información proporcionada de detalles sobre el proceso de poda concreto, el dataset exacto del finetune de la variante turbo ni si hubo etapas de RLHF o DPO (Whisper es un modelo supervisado, no un LLM con alineamiento por preferencias).

## Capacidades

- Transcripción automática de voz (ASR) en 99 idiomas, con detección automática del idioma de origen o especificación manual.
- Traducción de voz a inglés (task="translate") desde cualquiera de los idiomas soportados.
- Predicción de timestamps a nivel de frase y a nivel de palabra (return_timestamps=True o "word").
- Decodificación con heurísticas de Whisper: temperature fallback, condition on previous tokens, umbrales de compresión, logprob y no-speech.
- Procesamiento de audio de longitud arbitraria mediante segmentación en ventanas de 30 segundos.
- Transcripción por lotes (batch_size) para paralelizar varios archivos.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni visión; es un modelo específico de audio a texto.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio de varias horas en texto con timestamps por frase, segmentando automáticamente en ventanas de 30 segundos y gestionando cambios de idioma con detección automática.
- Subtitulado automático de vídeo: la predicción de timestamps a nivel de palabra permite generar subtítulos SRT/VTT alineados con el audio en cualquiera de los 99 idiomas soportados.
- Atención al cliente con análisis de llamadas: transcripción masiva de grabaciones para extraer texto indexable, con la ventaja de que el decodificador de 4 capas reduce el coste por hora de audio frente a large-v3.
- Traducción de contenido audiovisual a inglés: el modo translate convierte directamente audio en francés, español, alemán u otros idiomas a texto en inglés sin pipeline intermedio.
- Accesibilidad y dictado en aplicaciones: integración en apps de escritorio o móvil con GPU de consumo, dado el tamaño reducido (808 millones de parámetros) y la licencia MIT permisiva.
- Generación de datasets de texto a partir de archivos de audio: transcripción por lotes de corpus de audio para entrenar o evaluar otros modelos, con control de calidad mediante umbrales de logprob y compresión.
- Búsqueda y archivado de contenido hablado: indexación de pódcasts, clases o entrevistas convirtiendo audio en texto con marcas temporales para búsqueda posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card hace referencia a una "minor quality degradation" frente a large-v3 y enlaza a la discusión de GitHub de OpenAI sobre la variante turbo, pero no incluye cifras concretas de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en float32 (tamaño del repo) y alrededor de 0,8-1 GB en float16; el ejemplo de la model card usa torch_dtype=float16 en CUDA.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para float16; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU con float32 (más lento).
- Opciones de despliegue: transformers (AutomaticSpeechRecognitionPipeline), con soporte de accelerate para carga más rápida y uso de safetensors; el tag endpoints_compatible indica compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la información proporcionada; la model card solo indica que es "way faster" que large-v3 gracias a la reducción del decodificador de 32 a 4 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Notas |
|---|---|---|---|---|
| Allinsama/openai__whisper-large-v3-turbo | 808.878.080 | Ventana de 30 s por segmento | MIT | Réplica del turbo; decodificador de 4 capas |
| openai/whisper-large-v3 | No disponible en la informacion (aprox. 1.550 millones según la documentación de Whisper) | Ventana de 30 s por segmento | MIT | Modelo base; decodificador de 32 capas, más calidad y más lento |
| openai/whisper-large-v2 | No disponible en la informacion | Ventana de 30 s por segmento | MIT | Generación anterior, 99 idiomas |
| Distil-Whisper (variantes) | No disponible en la informacion | Ventana de 30 s por segmento | No disponible en la informacion | Destilación de Whisper para inglés, más rápido |

## Limitaciones y advertencias

- La poda del decodificador de 32 a 4 capas implica una degradación de calidad respecto a large-v3, según la propia model card; conviene validar WER en el dominio concreto antes de producción.
- Riesgo de alucinación en pasajes de silencio, ruido o música: Whisper puede generar texto inventado; se recomienda usar no_speech_threshold, logprob_threshold y compression_ratio_threshold.
- Ventana de audio fija de 30 segundos por segmento: audios más largos requieren segmentación y pueden perder contexto entre segmentos.
- El rendimiento en idiomas de bajos recursos incluidos en la lista de 99 puede ser notablemente inferior al de inglés.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor de esta réplica no ofrece garantías sobre los pesos.
- Esta réplica concreta (Allinsama/openai__whisper-large-v3-turbo) tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente; para producción conviene considerar el repositorio oficial openai/whisper-large-v3-turbo.
- No se dispone de información sobre cuantizaciones GGUF/ONNX en este repositorio; solo safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Allinsama/openai__whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper (Robust Speech Recognition via Large-Scale Weak Supervision): https://huggingface.co/papers/2212.04356
- Discusión de OpenAI sobre whisper large-v3-turbo: https://github.com/openai/whisper/discussions/2363
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
