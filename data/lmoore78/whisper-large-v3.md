# Lmoore78/whisper-large-v3

## Resumen

Lmoore78/whisper-large-v3 es una réplica o copia del modelo Whisper large-v3 de OpenAI, publicado en el Hub de Hugging Face bajo la cuenta de usuario Lmoore78. Whisper es un modelo de reconocimiento automático del habla (ASR) y traducción de voz, presentado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., OpenAI, 2022). El modelo resuelve dos tareas principales: transcribir audio a texto en el mismo idioma y traducir audio de otros idiomas a inglés.

La relevancia de Whisper large-v3 radica en su capacidad de generalización zero-shot: fue entrenado con más de 5 millones de horas de audio etiquetado de forma débil (1 millón de horas con etiquetas débiles y 4 millones con pseudo-etiquetas generadas por large-v2), lo que le permite funcionar correctamente en dominios y datasets no vistos durante el entrenamiento. La versión large-v3 introduce dos cambios respecto a large-v2: el espectrograma de entrada usa 128 bins Mel en lugar de 80, y se añade un token de idioma para el cantonés.

Arquitectónicamente es un transformer encoder-decoder de tipo secuencia-a-secuencia, con aproximadamente 1.550 millones de parámetros (dato no confirmado en la información proporcionada; se indica como referencia habitual de la familia large, pero no verificable en esta ficha). El repositorio ocupa 24,7 GB, lo que sugiere que contiene múltiples formatos de pesos (safetensors, PyTorch, JAX) o checkpoints adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) para ASR y traducción de voz |
| Parametros totales | No disponible en la información proporcionada (el recuento de parámetros del Hub no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos por segmento, según el diseño estándar de Whisper; no confirmado en la información) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | 99 idiomas listados en la model card (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, PyTorch y JAX (según los tags del repositorio) |

## Arquitectura y entrenamiento

Whisper large-v3 emplea una arquitectura transformer encoder-decoder diseñada para tareas de secuencia-a-secuencia sobre audio. El encoder procesa espectrogramas Mel de 128 bins (frente a los 80 bins de large y large-v2) y el decoder genera tokens de texto de forma autorregresiva. Esta arquitectura permite abordar conjuntamente transcripción y traducción mediante tokens de tarea especiales.

El entrenamiento se realizó sobre 5 millones de horas de audio: 1 millón de horas con etiquetas débiles y 4 millones de horas con pseudo-etiquetas generadas por Whisper large-v2. El modelo se entrenó durante 2,0 épocas sobre esta mezcla de datos. La principal innovación de la familia Whisper es su enfoque de supervisión débil a gran escala, que prioriza la cobertura y diversidad de datos frente a la calidad de las etiquetas, logrando una fuerte generalización zero-shot. La versión large-v3 reduce los errores entre un 10 % y un 20 % respecto a large-v2 en una amplia variedad de idiomas. No se menciona en la información proporcionada el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) en 99 idiomas, con detección automática del idioma de origen.
- Traducción de voz a inglés (task="translate") desde cualquiera de los idiomas soportados.
- Predicción de timestamps a nivel de frase (return_timestamps=True) y a nivel de palabra (return_timestamps="word").
- Decodificación con heurísticas configurables: temperature fallback, condition on previous tokens, umbral de compresión zlib, umbral de logprob y umbral de no-speech.
- Procesamiento de audio de longitud arbitraria mediante el pipeline de Transformers (segmentación automática en ventanas de 30 segundos).
- Procesamiento por lotes (batch) de múltiples archivos de audio en paralelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión. Es un modelo exclusivamente de audio a texto.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo puede transcribir audio de larga duración con timestamps a nivel de frase o palabra, lo que facilita la generación de actas y la búsqueda posterior en el texto. Su soporte de 99 idiomas permite reuniones multilingües con detección automática del idioma.
- Subtitulado automático de vídeo: combinando return_timestamps="word" con el pipeline de Transformers se pueden generar subtítulos sincronizados. La reducción de errores del 10-20 % frente a large-v2 mejora la calidad del subtitulado en producción.
- Traducción de contenido audiovisual a inglés: con task="translate", el modelo convierte audio en cualquier idioma soportado directamente a texto en inglés, útil para doblaje, localización o indexación de contenido extranjero.
- Atención al cliente basada en voz: integrado en un pipeline de ASR más un LLM posterior, el modelo transcribe llamadas o mensajes de voz de clientes en múltiples idiomas, permitiendo enrutamiento automático y análisis de sentimiento sobre la transcripción.
- Generación de actas y notas clínicas o legales: la transcripción con timestamps y la capacidad multilingüe permiten documentar sesiones en entornos profesionales donde la precisión y la trazabilidad temporal son críticas.
- Indexación y búsqueda de archivos de audio: transcribiendo grandes volúmenes de audio (podcasts, archivos históricos, grabaciones) se habilita la búsqueda textual sobre el contenido hablado, con soporte para 99 idiomas.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva, aprovechando el procesamiento por lotes y la detección automática de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que large-v3 reduce los errores entre un 10 % y un 20 % respecto a large-v2 en una amplia variedad de idiomas, sin cifras concretas de WER por dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (24,7 GB) incluye múltiples formatos de pesos y no permite inferir la VRAM necesaria para una sola copia del modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el modelo es compatible con la librería Transformers de Hugging Face mediante AutoModelForSpeechSeq2Seq, AutoProcessor y el pipeline "automatic-speech-recognition". No se mencionan en la información otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lmoore78/whisper-large-v3 | No disponible (recuento sin verificar) | No disponible (ventana estándar de 30 s por segmento) | 10-20 % menos errores que large-v2 (según model card) | Apache 2.0 | Hub de Hugging Face (0 descargas, 0 likes) |
| openai/whisper-large-v2 | No disponible en la información | No disponible | Referencia base de la comparación | Apache 2.0 | Hub de Hugging Face (modelo original de OpenAI) |
| openai/whisper-large | No disponible en la información | No disponible | Anterior a large-v2 | Apache 2.0 | Hub de Hugging Face (modelo original de OpenAI) |

La información proporcionada solo permite comparar con las versiones anteriores de la misma familia Whisper. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Este repositorio es una copia o réplica publicada por un usuario (Lmoore78) con 0 descargas y 0 likes; no es el repositorio oficial de OpenAI. Se recomienda verificar la integridad de los pesos y considerar el repositorio oficial openai/whisper-large-v3 para uso en producción.
- La model card advierte que parte del contenido fue escrito por el equipo de Hugging Face y parte copiado de la model card original; no hay garantía de que los pesos correspondan exactamente al checkpoint oficial.
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible. Los umbrales no_speech_threshold y logprob_threshold están diseñados para mitigarlo, pero no lo eliminan.
- El modelo está diseñado para ventanas de audio de 30 segundos; el pipeline de Transformers segmenta automáticamente audios más largos, pero la coherencia entre segmentos puede degradarse en grabaciones muy largas.
- Aunque se listan 99 idiomas, el rendimiento varía significativamente entre ellos; los idiomas con menos datos de entrenamiento tienen tasas de error mucho mayores.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las obligaciones de atribución y aviso de cambios.
- No se han publicado datos de benchmarks ni de requisitos de hardware en la información disponible, lo que dificulta la evaluación previa al despliegue.
- El tamaño del repositorio (24,7 GB) es considerable; conviene descargar solo los archivos de pesos necesarios (safetensors) para evitar consumir espacio innecesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lmoore78/whisper-large-v3
- Artículo original (arXiv): https://huggingface.co/papers/2212.04356
- Repositorio oficial de OpenAI (referencia): https://huggingface.co/openai/whisper-large-v3
- Versión anterior large-v2 (referencia): https://huggingface.co/openai/whisper-large-v2
- Versión anterior large (referencia): https://huggingface.co/openai/whisper-large
- Documentación del pipeline de ASR de Transformers: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.AutomaticSpeechRecognitionPipeline
