# ExclusiveMoviesOfficial/whisper-base

## Resumen

Whisper base es un modelo de reconocimiento automático del habla (ASR) y traducción de voz, desarrollado originalmente por OpenAI y publicado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). El repositorio analizado, `ExclusiveMoviesOfficial/whisper-base`, es un espejo sin modificaciones de los pesos de `openai/whisper-base` en la revisión `e37978b90ca9030d5170a5c07aadb050351a65bb`, redistribuido bajo licencia Apache 2.0. No se ha entrenado, ajustado ni evaluado por el publicador del espejo.

El modelo emplea una arquitectura Transformer encoder-decoder (sequence-to-sequence) con 74 millones de parámetros (72.593.920 según los metadatos del Hub) y fue entrenado sobre 680.000 horas de audio etiquetado mediante supervisión débil a gran escala. Su relevancia radica en su capacidad de generalizar a múltiples dominios y datasets sin necesidad de fine-tuning, cubriendo más de 90 idiomas tanto para transcripción como para traducción de voz a texto en otro idioma.

La versión "base" es la segunda configuración más pequeña de la familia Whisper (por encima de "tiny" y por debajo de "small", "medium" y "large"), lo que la convierte en una opción ligera para despliegues con recursos limitados donde se prioriza la latencia y el consumo de memoria sobre la precisión máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 72.593.920 (aproximadamente 74 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos en la arquitectura Whisper) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 90 idiomas, incluyendo en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

Whisper es un modelo Transformer encoder-decoder entrenado sobre 680.000 horas de datos de habla etiquetados mediante supervisión débil a gran escala. El encoder procesa la señal de audio (espectrograma mel logarítmico de 30 segundos) y el decoder genera la transcripción token a token, permitiendo tanto tareas de reconocimiento (transcribir en el mismo idioma del audio) como de traducción (transcribir a un idioma distinto del audio original).

Los modelos multilingües de Whisper se entrenaron conjuntamente en tareas de ASR y traducción de voz. La familia incluye cinco configuraciones de tamaño: tiny (39 M), base (74 M), small (244 M), medium (769 M) y large (1550 M), con variantes English-only y multilingües para las cuatro primeras y solo multilingüe para la mayor. La innovación principal del trabajo original es demostrar que la supervisión débil a gran escala produce una fuerte capacidad de generalización zero-shot a muchos datasets y dominios sin necesidad de fine-tuning.

## Capacidades

- Reconocimiento automático del habla (ASR) en más de 90 idiomas, prediciendo transcripciones en el mismo idioma que el audio.
- Traducción de voz a texto: transcribe audio en un idioma y genera texto en otro idioma.
- Generalización zero-shot a dominios y datasets no vistos durante el entrenamiento, sin necesidad de fine-tuning.
- Detección de actividad de voz y segmentación de audio de hasta 30 segundos por ventana.
- Manejo de audio con ruido, acentos y condiciones variables gracias al entrenamiento con datos diversos a gran escala.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido (no es un modelo de propósito general tipo LLM).
- No soporta visión ni audio como entrada multimodal más allá del audio para transcripción.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo convierte audio de hasta 30 segundos por segmento en texto, permitiendo generar actas y resúmenes en múltiples idiomas sin infraestructura pesada.
- Subtitulado automático de vídeo: dado su soporte de más de 90 idiomas y su capacidad de traducción de voz, puede generar subtítulos en el idioma original o traducidos para plataformas de contenido.
- Atención al cliente basada en voz: integrado en pipelines de telefonía o call centers, transcribe llamadas en tiempo casi real para su posterior análisis, clasificación o almacenamiento.
- Accesibilidad para personas con discapacidad auditiva: convierte discursos, clases o conferencias en texto en directo con un modelo ligero que puede ejecutarse en hardware modesto.
- Análisis de contenido audiovisual a gran escala: procesamiento por lotes de archivos de audio para indexación, búsqueda por palabras clave o moderación de contenido en plataformas de medios.
- Investigación lingüística y sociolingüística: transcripción de corpus orales en decenas de idiomas para estudios comparativos, con la ventaja de no requerir fine-tuning por idioma.
- Asistentes de voz para dispositivos con recursos limitados: su tamaño de 74 M parámetros permite desplegarlo en dispositivos edge o en GPUs de gama media para transcripción local sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor original del modelo (no verificados por el publicador del espejo):

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | Test WER | 5,01 % |
| LibriSpeech (other), test | en | Test WER | 12,85 % |
| Common Voice 11.0, test | hi | Test WER | 131 % |

El WER de 131 % en Common Voice 11.0 para hindi indica un rendimiento muy deficiente en ese idioma concreto con la configuración base, lo que sugiere que los idiomas de bajos recursos pueden requerir modelos de mayor tamaño o fine-tuning específico. No se han publicado en la información disponible resultados comparativos adicionales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precisión FP32 para los pesos (74 M parámetros); con cuantización a FP16 o int8 se reduce a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs de gama baja como GTX 1050, RTX 3050 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers (PyTorch, TensorFlow, JAX), llama.cpp (con conversión a GGUF), whisper.cpp, faster-whisper, vLLM (soporte limitado para ASR), Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 74 M parámetros, se espera una latencia baja (del orden de décimas de segundo por segmento de 30 segundos en GPU moderna), pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base (este) | 74 M | 30 s por ventana | Mas de 90 | Apache 2.0 | Hugging Face |
| whisper-tiny | 39 M | 30 s por ventana | Mas de 90 | Apache 2.0 | Hugging Face |
| whisper-small | 244 M | 30 s por ventana | Mas de 90 | Apache 2.0 | Hugging Face |
| whisper-medium | 769 M | 30 s por ventana | Mas de 90 | Apache 2.0 | Hugging Face |
| whisper-large | 1550 M | 30 s por ventana | Solo multilingue | Apache 2.0 | Hugging Face |

La configuración base ofrece un equilibrio entre precisión y recursos: es más precisa que tiny pero menos que small, medium o large. Para aplicaciones donde la precisión es crítica en idiomas de bajos recursos, se recomienda evaluar configuraciones superiores. No se dispone de datos comparativos con modelos ASR de otros autores (como Wav2Vec 2.0 o Conformer) en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no modificado de `openai/whisper-base`; el publicador no ha entrenado, ajustado ni evaluado el modelo, y no respalda las afirmaciones de benchmarks del autor original.
- Riesgo de alucinación en transcripciones: Whisper puede generar texto plausible pero incorrecto en segmentos con silencio, ruido o audio de baja calidad, especialmente en idiomas de bajos recursos.
- Rendimiento desigual entre idiomas: el WER de 131 % en hindi (Common Voice 11.0) evidencia que la configuración base no es adecuada para todos los idiomas; los idiomas con menos datos de entrenamiento pueden tener una precisión muy pobre.
- Ventana de audio limitada a 30 segundos por segmento; audios más largos requieren segmentación previa y pueden perder contexto entre segmentos.
- Sesgos conocidos: al entrenarse con datos de internet a gran escala, puede heredar sesgos de género, acento, dialecto y dominio presentes en los datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin embargo, el publicador del espejo indica que su propia licencia no aplica a estos pesos.
- Para producción en dominios especializados (médico, legal, técnico) se recomienda fine-tuning o validación exhaustiva, ya que el modelo no está adaptado a vocabulario específico.
- No soporta tareas de razonamiento, generación de texto libre ni tool calling; su uso está restringido a ASR y traducción de voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base
- Modelo original: https://huggingface.co/openai/whisper-base
- Repositorio de código original: https://github.com/openai/whisper
- Articulo original: https://arxiv.org/abs/2212.04356
- Aviso de procedencia del espejo: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Familia de modelos Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
