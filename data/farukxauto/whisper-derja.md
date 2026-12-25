# FARUKxAUTO/whisper-derja

## Resumen

Whisper Derja es un modelo de reconocimiento automático del habla (ASR) obtenido mediante fine-tuning de `openai/whisper-large-v3` sobre datos de árabe tunecino (derja) con alternancia de códigos entre árabe y francés. Lo publica el usuario FARUKxAUTO en Hugging Face bajo el identificador `FARUKxAUTO/whisper-derja`, con acceso restringido que exige aceptar condiciones de uso.

El modelo aborda un problema específico: el whisper-large-v3 original tiene un rendimiento limitado en dialectos árabes magrebíes y en conversaciones con code-switching árabe-francés, muy frecuentes en Túnez. El fine-tuning busca adaptar el reconocedor a ese registro oral. Cuenta con 1.543.490.560 parámetros (el tamaño estándar de whisper-large-v3) y hereda la arquitectura encoder-decoder transformer con atención de whisper, orientada a transcripción multilingüe.

Es relevante para desarrolladores que necesitan transcripción de audio en contextos tunecinos o magrebíes donde los modelos generalistas fallan, aunque su licencia personalizada y su acceso restringido condicionan su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con atención, fine-tuning de openai/whisper-large-v3) |
| Parámetros totales | 1.543.490.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ar, fr (árabe y francés; el modelo declara soporte de derja tunecina y code-switching) |
| Licencia | farukstt-access-terms (licencia personalizada con acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3`, un encoder-decoder transformer con atención estándar y procesamiento de audio en ventanas de 30 segundos. El fine-tuning se realizó con la librería `transformers` y `generated_from_trainer`, según las etiquetas del repositorio, sobre un conjunto de datos propio denominado "Tunisian ASR Cleaned" (`FARUKxAUTO/tunisian-asr-cleaned`).

No se dispone de información detallada sobre el número de horas de audio, la composición exacta del dataset, el uso de técnicas de aumentación, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de fine-tuning supervisado.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe tunecino (derja) y francés.
- Manejo de code-switching árabe-francés en una misma locución.
- Transcripción de audio de hasta 30 segundos por ventana, con encadenamiento para audios más largos.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Endpoints compatibles según las etiquetas del Hub (`endpoints_compatible`).
- No se documentan capacidades de diarización, traducción, tool calling ni agentes.

## Casos de uso

- Transcripción de llamadas de atención al cliente en Túnez: el modelo puede procesar conversaciones donde el cliente alterna derja y francés, un patrón habitual en servicios telefónicos y bancarios del país.
- Subtitulado de contenido audiovisual magrebí: series, podcasts o vídeos de YouTube en derja tunecina que los modelos Whisper generalistas transcriben con errores frecuentes.
- Generación de actas y notas de reuniones internas: empresas tunecinas con equipos bilingües árabe-francés pueden transcribir reuniones para documentación posterior.
- Análisis de encuestas telefónicas y estudios de mercado: transcripción de respuestas abiertas en derja para su posterior análisis cualitativo o etiquetado.
- Accesibilidad en servicios públicos: subtitulado automático de avisos y comunicados orales en dialecto tunecino para personas con discapacidad auditiva.
- Investigación lingüística y sociolingüística: corpus de habla espontánea en derja con alternancia de códigos para estudios de variación dialectal.
- Prototipado de asistentes de voz locales: base para sistemas de dictado o comandos por voz orientados a usuarios tunecinos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| FarukSTT (whisper-derja) | Tunisian ASR Cleaned | WER | 31,9959 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3-4 GB para los 1.543 millones de parámetros, más overhead de activaciones y buffers de audio.
- GPU recomendadas: A100, H100 o L4 para despliegue en producción; RTX 3090/4090 para inferencia local con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en fp16; en cuantización de 8 bits o inferior cabría en GPUs de 4 GB.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), vLLM no aplica (no es un modelo de texto generativo estándar), TGI no aplica, `faster-whisper` o `whisper.cpp` requerirían conversión previa de pesos; Ollama no soporta Whisper de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-derja (este modelo) | 1.543 M | 30 s por ventana | ar, fr (derja tunecina) | farukstt-access-terms (restringida) | Gated en Hugging Face |
| openai/whisper-large-v3 | 1.543 M | 30 s por ventana | multilingüe (99 idiomas) | MIT | Pública |
| openai/whisper-large-v3-turbo | 809 M | 30 s por ventana | multilingüe | MIT | Pública |
| Modelos ASR específicos de árabe (p. ej. fine-tunes comunitarios) | variable | 30 s por ventana | ar | variable | Pública en su mayoría |

La ventaja diferencial de whisper-derja es su especialización en derja tunecina y code-switching, pero su licencia personalizada y el acceso restringido lo hacen menos adecuado para uso comercial sin revisión legal previa que las alternativas de OpenAI.

## Limitaciones y advertencias

- Licencia personalizada (`farukstt-access-terms`) con acceso restringido: es obligatorio aceptar condiciones en Hugging Face y revisar los términos antes de cualquier uso comercial.
- El WER declarado de 31,9959 sobre el dataset del autor no está verificado y no hay comparación con líneas base en la model card.
- Al ser un fine-tuning sobre whisper-large-v3, hereda los sesgos y errores del modelo original en acentos, ruido de fondo y audio de baja calidad.
- Riesgo de alucinación típico de Whisper en segmentos silenciosos o con ruido, donde puede generar texto inventado.
- El soporte de idiomas declarado es ar y fr; el rendimiento fuera de derja tunecina no está documentado.
- El tamaño del repositorio (132,2 GB) sugiere la presencia de artefactos de entrenamiento (checkpoints, logs de TensorBoard) además de los pesos finales, lo que complica la descarga.
- No hay información sobre el proceso de entrenamiento, composición del dataset ni evaluación independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/FARUKxAUTO/whisper-derja
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset declarado: https://huggingface.co/datasets/FARUKxAUTO/tunisian-asr-cleaned
- Paper de Whisper (referencia de la arquitectura base): https://arxiv.org/abs/2212.04356
