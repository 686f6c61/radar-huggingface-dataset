# adi-gov-tw/Taiwan-Tongues-ASR-CE-pretrained-v1.0

## Resumen

Taiwan-Tongues-ASR-CE-pretrained-v1.0 es un modelo de reconocimiento automático del habla (ASR) desarrollado por adi-gov-tw, un proyecto vinculado a la administración pública taiwanesa, orientado a la transcripción de lenguas habladas en Taiwán. Se trata de un fine-tuning de `openai/whisper-large-v2` (1.609.692.160 parámetros, aproximadamente 1,6 mil millones) que cubre mandarín (`zh`), taiwanés min nan (`nan`), hakka (`hak`) e inglés (`en`).

El modelo se distribuye en formato nativo de Hugging Face `transformers` (`model.safetensors`) con el propósito explícito de servir como punto de partida para fine-tuning adicional sobre corpus multilingües taiwaneses, no como modelo de solo inferencia. Para despliegue en producción sin reentrenamiento, el autor recomienda la variante complementaria en formato CTranslate2 / faster-whisper.

Su relevancia radica en la cobertura de lenguas de bajos recursos (taiwanés y hakka) dentro de una arquitectura Whisper estándar, con licencia Apache 2.0 y un pipeline de entrenamiento reproducible publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.609.692.160 (~1,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible en la model card; el formato safetensors permite cuantización posterior con herramientas estándar |
| Idiomas soportados | `zh` (mandarín), `nan` (min nan / taiwanés), `hak` (hakka), `en` (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `preprocessor_config.json`, `tokenizer.json` y `vocabulary.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper large-v2, un transformer con encoder de audio que procesa espectrogramas mel de 30 segundos y un decoder autorregresivo que genera tokens de texto. El checkpoint base es `openai/whisper-large-v2` y sobre él se ha realizado un fine-tuning supervisado con corpus multilingües taiwaneses.

La model card no detalla el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; remite al repositorio de GitHub del proyecto para la metodología completa. El pipeline de entrenamiento documentado utiliza `torch`, `transformers`, `datasets` y `evaluate`, con datos en formato WebDataset tar (recomendado) o TSV, y scripts `run.sh` / `train_asr.py` parametrizables por código de idioma (`zh`, `nan`, `hak`, `en`). El dataset asociado se publica como `adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-zhtw`.

## Capacidades

- Transcripción automática de voz (ASR) en mandarín, taiwanés min nan, hakka e inglés.
- Fine-tuning adicional sobre corpus propios mediante `transformers` y los scripts del proyecto.
- Soporte multilingüe con selección de idioma por token de tarea (`--language`).
- Compatible con el ecosistema estándar de Whisper (preprocesado mel, tokenizer y vocabulario incluidos).
- No se documentan capacidades de traducción, diarización, tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Transcripción de archivos de audio en mandarín y taiwanés para servicios públicos taiwaneses: el modelo está entrenado específicamente sobre estas variedades, lo que mejora la cobertura frente a Whisper base en `nan` y `hak`.
- Subtitulado automático de contenido audiovisual en hakka: permite generar transcripciones para archivos de patrimonio cultural o medios locales donde los modelos generalistas rinden peor.
- Fine-tuning sobre dominios específicos (por ejemplo, terminología administrativa o médica en mandarín): al distribuirse en safetensors y con scripts de entrenamiento reproducibles, es un punto de partida directo para adaptación.
- Investigación en ASR de bajos recursos: sirve como baseline preentrenado para experimentos con taiwanés y hakka, comparando con Whisper large-v2 original.
- Construcción de corpus etiquetados: transcripción asistida de grabaciones para generar datasets de entrenamiento adicionales.
- Integración en pipelines de accesibilidad: transcripción de reuniones o atención telefónica en inglés y mandarín dentro de flujos `transformers`.
- Evaluación comparativa de modelos ASR multilingües en el contexto lingüístico de Taiwán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB de pesos más overhead de activaciones; en la práctica, entre 4 y 6 GB según longitud de audio y batch.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y fine-tuning; RTX 4090 o RTX 3090 suficientes para inferencia y fine-tuning con batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con fp16; en cuantización de 8 bits puede caber en GPUs de 6-8 GB.
- Opciones de despliegue: `transformers` (formato nativo del repo); para producción en latencia baja, el autor recomienda la variante CTranslate2 / faster-whisper publicada como `adi-gov-tw/Taiwan-Tongues-ASR-CE`. También es convertible a GGUF para llama.cpp/whisper.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Taiwan-Tongues-ASR-CE-pretrained-v1.0 | ~1,6 B | zh, nan, hak, en | Apache 2.0 | safetensors | Fine-tuning de Whisper large-v2 orientado a lenguas de Taiwán; pensado para reentrenamiento |
| openai/whisper-large-v2 | ~1,55 B | ~99 idiomas | MIT | safetensors | Modelo base; cobertura amplia pero sin especialización en `nan`/`hak` |
| openai/whisper-large-v3 | ~1,55 B | ~99 idiomas | MIT | safetensors | Versión más reciente del base, mejores métricas generales |
| Taiwan-Tongues-ASR-CE (inferencia) | ~1,6 B | zh, nan, hak, en | Apache 2.0 | CTranslate2 / faster-whisper | Variante del mismo proyecto optimizada para inferencia |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento para fine-tuning; el autor indica explícitamente que para inferencia directa se use la variante CTranslate2 / faster-whisper.
- No se publican métricas de WER ni benchmarks en la model card, por lo que el rendimiento real en `nan` y `hak` no está cuantificado.
- La composición y el tamaño del corpus de entrenamiento no están detallados; existe riesgo de sesgo hacia las variedades y dominios representados en el dataset.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o acentos no vistos durante el entrenamiento.
- La ventana de audio está limitada a 30 segundos por segmento, como en Whisper estándar; audios más largos requieren troceado.
- Aunque la licencia es Apache 2.0, la model card remite a las condiciones del proyecto Taiwan-Tongues-ASR-CE, que conviene revisar antes de uso comercial.
- No se documentan mecanismos de mitigación de sesgos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/adi-gov-tw/Taiwan-Tongues-ASR-CE-pretrained-v1.0
- Repositorio GitHub del proyecto: https://github.com/adi-gov-tw/Taiwan-Tongues-ASR-CE
- Variante de inferencia (CTranslate2 / faster-whisper): https://huggingface.co/adi-gov-tw/Taiwan-Tongues-ASR-CE
- Dataset asociado: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-zhtw
- Modelo base: https://huggingface.co/openai/whisper-large-v2
