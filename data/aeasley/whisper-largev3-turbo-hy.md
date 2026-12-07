# aeasley/whisper-largev3-turbo-hy

## Resumen

Whisper large-v3-turbo-hy es un ajuste fino (fine-tuning) del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo, especializado en armenio (código de idioma `hy`). Lo desarrolla el usuario aeasley y se distribuye bajo licencia MIT. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con aproximadamente 809 millones de parámetros, y ha sido reentrenado sobre los conjuntos de datos Common Voice 20.0 Armenian y Google FLEURS Armenian para mejorar la transcripción en ese idioma.

El problema que resuelve es concreto: el armenio es un idioma de bajos recursos en el ecosistema ASR, y los modelos multilingües generalistas suelen presentar tasas de error elevadas en él. Este ajuste fino reduce la tasa de error de palabras (WER) hasta un 16,94 % en el conjunto de evaluación declarado por el autor, partiendo de un WER de 24,15 % en el primer punto de control registrado.

Es relevante para desarrolladores que necesiten transcripción de audio en armenio con un modelo de tamaño medio, desplegable en hardware asequible y con licencia permisiva. No obstante, la información publicada es escasa: la model card está generada automáticamente y no detalla composición del dataset, horas de audio ni metodología de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | armenio (hy) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper large-v3-turbo: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de transcripción. La variante turbo de Whisper reduce el número de capas del decoder respecto a large-v3, lo que disminuye el coste de inferencia manteniendo el encoder completo. El modelo ajustado conserva los 808,9 millones de parámetros del checkpoint base.

El entrenamiento se realizó con los datasets Chillarmo/common_voice_20_armenian y google/fleurs sobre la configuración armenia. Los hiperparámetros declarados son: learning rate de 1e-5, batch size de 16, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 500 pasos de warmup, 4000 pasos totales, semilla 42 y precisión mixta nativa (AMP). El autor no especifica el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o RLHF (no aplicable en ASR supervisado).

## Capacidades

- Reconocimiento automático del habla (ASR) en armenio, con salida de texto plano.
- Transcripción de audio de hasta 30 segundos por segmento, con posibilidad de segmentación externa para audios más largos.
- Detección y etiquetado de idioma heredado del modelo base (aunque el ajuste se centra en armenio).
- Generación de marcas de tiempo a nivel de segmento (capacidad propia de la familia Whisper).
- No soporta tool calling ni function calling: es un modelo puramente de transcripción.
- No dispone de modo de razonamiento ni de capacidades de agente multi-paso.
- Capacidades multilingües limitadas al armenio tras el ajuste; el resto de idiomas del modelo base pueden degradarse.

## Casos de uso

- Transcripción de reuniones y entrevistas en armenio: el modelo convierte audio de hasta 30 segundos por segmento en texto, adecuado para actas y documentación interna cuando se segmenta el audio previamente.
- Subtitulado automático de vídeo en armenio: combinado con un segmentador de audio (por ejemplo, VAD), permite generar subtítulos con marcas de tiempo para plataformas de contenido.
- Atención al cliente por voz en armenio: integrado en un pipeline ASR + LLM, transcribe las llamadas para su análisis posterior o para alimentar un sistema de respuesta.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de fondos de audio en armenio para indexación y búsqueda por texto.
- Investigación lingüística y corpus: generación de transcripciones para estudios de fonética, morfología o análisis de discurso en armenio.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en entornos donde el armenio es la lengua principal.
- Evaluación comparativa de ASR: como referencia ajustada para medir la mejora frente al modelo base en tareas concretas de armenio.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card. La evaluación se realizó sobre el conjunto de validación del propio entrenamiento, no sobre un benchmark externo independiente.

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0,0902 |
| WER (evaluacion final) | 16,9355 % |

Evolución durante el entrenamiento:

| Paso | Epoca | Training loss | Validation loss | WER (%) |
|---|---|---|---|---|
| 1000 | 0,8681 | 0,0905 | 0,1134 | 24,1524 |
| 2000 | 1,7361 | 0,0505 | 0,0960 | 20,0846 |
| 3000 | 2,6042 | 0,0274 | 0,0898 | 17,9110 |
| 4000 | 3,4722 | 0,0136 | 0,0902 | 16,9355 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de estos datos de validación interna. No hay comparación con el modelo base ni con otros modelos ASR en armenio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos, más overhead de activaciones y buffers de audio; en la práctica, unos 3-4 GB con batch pequeño.
- VRAM estimada en fp32: alrededor de 3,2 GB solo para pesos, más overhead; unos 5-6 GB en total.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores; también en GPUs de 8 GB con cuantización o batch reducido.
- Opciones de despliegue: transformers (Pipeline de automatic-speech-recognition), vLLM no aplica para ASR de Whisper de forma estándar, llama.cpp no soporta Whisper, TGI no soporta Whisper de forma nativa, faster-whisper (compatible con pesos convertidos) y WhisperX para pipelines con diarización.
- Latencia y throughput: no disponibles en la información proporcionada. La variante turbo del modelo base está diseñada para reducir la latencia frente a large-v3, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER armenio |
|---|---|---|---|---|---|
| aeasley/whisper-largev3-turbo-hy | 808,9 M | 30 s por segmento | hy | MIT | 16,94 % (validacion propia) |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | multilingue (99 idiomas) | MIT | no disponible |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | multilingue (99 idiomas) | MIT | no disponible |
| openai/whisper-small | 244 M | 30 s por segmento | multilingue | MIT | no disponible |

La comparación con alternativas específicas para armenio no está disponible en la información proporcionada. No se han publicado métricas del modelo base en el mismo conjunto de evaluación, por lo que no es posible cuantificar la mejora real frente a openai/whisper-large-v3-turbo.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta la composición del dataset, el número de horas de audio ni la metodología de evaluación; la reproducibilidad es limitada.
- El WER del 16,94 % se mide sobre el conjunto de validación del propio entrenamiento, lo que puede sobreestimar el rendimiento en datos reales no vistos.
- El ajuste se centra exclusivamente en armenio; el rendimiento en otros idiomas del modelo base puede haberse degradado y no está documentado.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible.
- Sensibilidad a la calidad del audio: acentos regionales, ruido de fondo, solapamiento de hablantes y audio telefónico pueden aumentar el WER de forma significativa.
- Sesgos: no se han documentado análisis de sesgo por género, edad o dialecto; el modelo puede tener peor rendimiento en variedades dialectales del armenio poco representadas en Common Voice y FLEURS.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda verificar las condiciones de los datasets de entrenamiento (Common Voice y FLEURS tienen sus propias licencias).
- Solo 58 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad ni de uso en producción.
- No soporta tool calling ni integración directa en pipelines de agentes sin un componente externo de segmentación y orquestación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aeasley/whisper-largev3-turbo-hy
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset Common Voice 20.0 Armenian: https://huggingface.co/datasets/Chillarmo/common_voice_20_armenian
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
