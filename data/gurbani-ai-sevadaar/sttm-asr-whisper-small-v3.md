# Gurbani-AI-sevadaar/sttm-asr-whisper-small-v3

## Resumen

`sttm-asr-whisper-small-v3` es un modelo de reconocimiento automático del habla (ASR) especializado en recitación de Gurbani (Sehaj Path) y kirtan en panyabí, desarrollado por Gurbani-AI-sevadaar. Se obtiene mediante ajuste fino (fine-tuning) del modelo base `openai/whisper-small` de OpenAI sobre corpus propios de transcripciones de YouTube en escritura gurmukhi.

El modelo resuelve un problema muy concreto: la transcripción fiable de recitaciones religiosas sijs, un dominio con vocabulario, pronunciación y estructura muy alejados del panyabí conversacional que cubren los modelos Whisper genéricos. Con 241,7 millones de parámetros y una ventana de contexto de audio de 30 segundos (la típica de la familia Whisper-small), está pensado para integrarse en pipelines de subtitulado, indexación de audio y herramientas de accesibilidad para contenido religioso.

Es relevante porque los modelos ASR multilingües suelen degradarse notablemente en dominios especializados y en escrituras minoritarias como el gurmukhi. Este ajuste fino reporta un WER del 16,31 % en recitación de Sehaj Path, muy por debajo de lo esperable en un Whisper-small sin especializar. El acceso está restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio (ventana estándar de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | panyabí (pa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de `openai/whisper-small`, con 241,7 millones de parámetros. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto autorregresivamente. No se ha modificado la arquitectura base; el trabajo se centra en el ajuste fino supervisado sobre datos específicos del dominio.

Los datos de entrenamiento provienen de tres datasets del autor: `surindersinghssj/gurbani-sehajpath-yt-captions-canonical`, `surindersinghssj/gurbani-sehajpath` y `surindersinghssj/gurbani-kirtan-yt-captions-300h-canonical` (este último sugiere del orden de 300 horas de kirtan). No se dispone de información sobre el número exacto de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. El checkpoint final corresponde al paso 12.000, con un mejor checkpoint intermedio en el paso 11.000.

## Capacidades

- Reconocimiento automático del habla en panyabí, con salida en escritura gurmukhi.
- Transcripción especializada de recitación de Gurbani (Sehaj Path).
- Transcripción de kirtan (canto devocional sij), aunque con mayor tasa de error.
- Procesamiento de audio de hasta 30 segundos por ventana (característica de Whisper).
- Compatible con la librería `transformers` y con endpoints compatibles de Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático de vídeos de recitación de Gurbani: el modelo genera transcripciones en gurmukhi con un WER del 16,31 % en el conjunto de evaluación, adecuado para subtítulos revisables por un humano.
- Indexación y búsqueda de contenido religioso en YouTube: transcribir horas de Sehaj Path permite construir índices de texto buscables y localizar pasajes concretos.
- Herramientas de accesibilidad para personas sordas o con discapacidad auditiva en comunidades sijs: transcripción en tiempo casi real de ceremonias y kirtan.
- Archivado y documentación de recitaciones: convertir grabaciones históricas en texto estructurado para preservación cultural.
- Asistencia a estudiantes de Gurbani: generar transcripciones de referencia para comparar con la recitación propia.
- Análisis de kirtan para musicología o estudios religiosos: extraer texto cantado para clasificación temática, siempre con revisión humana dado el WER del 54,8 % en kirtan.
- Integración en aplicaciones móviles o web de comunidades sijs mediante la API de inferencia de Hugging Face o despliegue local con `transformers`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Sehaj Path (held-out eval) | WER (paso 12.000, final) | 16,31 |
| Sehaj Path (held-out eval) | CER (paso 12.000, final) | 5,25 |
| Sehaj Path (held-out eval) | Mejor WER (paso 11.000) | 15,84 |
| Sehaj Path (held-out eval) | Mejor CER (paso 11.000) | 5,15 |
| Kirtan (held-out eval) | WER (paso 12.000, final) | 54,8 |
| Kirtan (held-out eval) | CER (paso 12.000, final) | 28,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parámetros); en fp16 alrededor de 0,5 GB, más memoria para activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer y también en CPU (inferencia más lenta pero viable para audio corto).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face, y conversión a otros formatos no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sttm-asr-whisper-small-v3 | 241,7 M | 30 s audio | Gurbani / kirtan en panyabí | Apache 2.0 | Gated en HF |
| openai/whisper-small | 244 M | 30 s audio | ASR multilingüe general | MIT | Abierto en HF |
| openai/whisper-medium | 769 M | 30 s audio | ASR multilingüe general | MIT | Abierto en HF |
| whisper-large-v3 | 1.550 M | 30 s audio | ASR multilingüe general | MIT | Abierto en HF |

El modelo se diferencia de los Whisper genéricos por el ajuste fino al dominio Gurbani y kirtan. No se dispone de datos de comparación directa con otros modelos especializados en panyabí o Gurbani.

## Limitaciones y advertencias

- El WER en kirtan es del 54,8 %, lo que indica un rendimiento bajo en canto con música de fondo; no es fiable sin revisión humana en ese dominio.
- El modelo está especializado en un dominio religioso concreto; su rendimiento en panyabí conversacional general no está documentado y probablemente sea inferior al de Whisper-small base.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o música intensa, comportamiento típico de Whisper.
- Solo soporta el idioma panyabí (pa); no es multilingüe.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del acceso gated y de los datasets de origen.
- La ventana de 30 segundos obliga a segmentar audios largos, con posible pérdida de contexto entre segmentos.

## Enlaces

- Hugging Face: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-whisper-small-v3
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset Sehaj Path canonical: https://huggingface.co/datasets/surindersinghssj/gurbani-sehajpath-yt-captions-canonical
- Dataset Sehaj Path: https://huggingface.co/datasets/surindersinghssj/gurbani-sehajpath
- Dataset Kirtan 300h canonical: https://huggingface.co/datasets/surindersinghssj/gurbani-kirtan-yt-captions-300h-canonical
