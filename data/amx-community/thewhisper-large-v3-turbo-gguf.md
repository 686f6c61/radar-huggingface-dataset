# amx-community/TheWhisper-large-v3-turbo-GGUF

## Resumen

TheWhisper large-v3-turbo es un modelo de reconocimiento automático del habla (ASR) desarrollado por TheStage AI como un ajuste fino de openai/whisper-large-v3-turbo. Esta ficha describe la versión cuantizada en formato GGUF publicada por la comunidad amx-community, pensada para su ejecución con el motor audio.cpp. El modelo resuelve la transcripción de audio multilingüe en 40 idiomas y se distribuye como un único archivo de 934 MB que integra pesos, tokenizador y configuración.

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder con aproximadamente 809 millones de parámetros, diseñado para transcripción de audio. La versión aquí descrita aplica cuantización Q8_0 a 232 matrices grandes de pesos, manteniendo otros 355 tensores en F16, lo que reduce el tamaño frente a los 3,24 GB del checkpoint original en FP32.

La relevancia de esta ficha radica en que documenta una conversión específica que requiere un fork del motor audio.cpp (rama `amx`), ya que el audio.cpp upstream no soporta correctamente vocabularios Whisper estándar en la familia `crisperwhisper`. El tokenizador de TheStage difiere del de OpenAI en 582 de sus 50.257 tokens BPE, lo que hace imprescindible usar los archivos embebidos en el GGUF en lugar de un tokenizador Whisper convencional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parámetros totales | aproximadamente 809 millones (derivado de whisper-large-v3-turbo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 30 segundos por segmento de audio |
| Tipos de cuantización | Q8_0 (232 matrices) + F16 (355 tensores) |
| Idiomas soportados | 40 idiomas: en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

El modelo base es TheWhisper large-v3-turbo, un ajuste fino de TheStage AI sobre openai/whisper-large-v3-turbo. Whisper large-v3-turbo emplea una arquitectura transformer encoder-decoder con atención estándar, optimizada para reducir el número de capas del decoder respecto a large-v3 manteniendo la calidad de transcripción. El checkpoint original de TheStage se publica en FP32 (model.safetensors, 3,24 GB), a diferencia del turbo de OpenAI que se distribuye en F16.

La conversión a GGUF realizada por amx-community siguió un proceso específico: primero se convirtieron todos los tensores de FP32 a F16 conservando metadatos, y después se aplicó el conversor `audiocpp_gguf` del fork `amx` con la especificación de modelo `crisperwhisper`. El resultado cuantiza las 232 matrices grandes a Q8_0 y mantiene 355 tensores en F16, con los mismos nombres y formas que el GGUF turbo estándar. Se embeben diez archivos del checkpoint original (tokenizador, configuración, vocabulario, etc.) sin modificaciones, de modo que no se requieren archivos externos en tiempo de ejecución. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Transcripción automática de voz (ASR) multilingüe en 40 idiomas.
- Detección automática de idioma a partir de los primeros 30 segundos de audio (opción `language=auto`).
- Procesamiento de audio de formato largo mediante ventanas con búsqueda desde la última palabra conservada (seeking).
- Soporte de backend CPU con optimizaciones: flash attention, GELU erf vectorizado e Intel AMX cuando la CPU lo soporta.
- Soporte de backend CUDA y Metal (con GELU exacto en estos backends).
- Salida de transcripción a archivo de texto (`--text-out`).
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa audio de formato largo mediante ventanas de 30 segundos con seeking, lo que permite transcribir grabaciones extensas de forma continua en cualquiera de los 40 idiomas soportados.
- Subtitulado automático de vídeo: genera transcripciones en texto plano que pueden convertirse en subtítulos, con detección automática de idioma para contenido multilingüe.
- Atención al cliente basada en voz: transcripción de llamadas grabadas para su análisis posterior, con soporte de ruso, inglés, español y otros idiomas europeos y asiáticos.
- Investigación lingüística y corpus: generación de transcripciones normalizadas (con `whisper_normalizer`) para estudios de fonética o análisis de discurso en múltiples idiomas.
- Despliegue en CPU sin GPU: gracias al backend CPU optimizado con Intel AMX, puede ejecutarse en servidores sin acelerador gráfico, útil para entornos con restricciones de hardware.
- Procesamiento por lotes en pipelines de datos: la CLI `audiocpp_cli` permite integrar la transcripción en scripts automatizados para grandes volúmenes de audio.
- Transcripción en dispositivos de borde: el tamaño de 934 MB en Q8_0 permite su despliegue en equipos con recursos limitados frente a los 3,24 GB del checkpoint FP32.

## Benchmarks y rendimiento

La model card incluye resultados parciales en FLEURS test (conjuntos completos de ruso `ru_ru`, 775 clips, e inglés `en_us`, 647 clips), con WER de corpus calculado con jiwer tras `whisper_normalizer`. La tabla proporcionada en la información disponible está truncada y no muestra los valores numéricos de WER para los modelos comparados. Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el archivo Q8_0 (934 MB), más overhead del runtime; el checkpoint FP32 original requiere 3,24 GB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el fork soporta backend CUDA y Metal.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del GGUF Q8_0 (inferior a 1 GB), es viable en GPUs de consumo con suficiente VRAM, aunque no se detallan modelos concretos.
- Opciones de despliegue: `audiocpp_cli` del fork amx-community/audio.cpp (rama `amx`, tag `amx-2026-12-03-17765ca`), con backends CPU, CUDA o Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TheWhisper large-v3-turbo GGUF (este) | ~809 M | ventanas de 30 s | 40 | CC BY 4.0 | GGUF Q8_0/F16 |
| openai/whisper-large-v3-turbo | ~809 M | ventanas de 30 s | ~99 | MIT (según modelo original) | safetensors F16 |
| CrisperWhisper 2.0 Large | no disponible | ventanas de 30 s | no disponible | no disponible | audio.cpp |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas de WER entre estos modelos.

## Limitaciones y advertencias

- El modelo requiere el fork `amx` de audio.cpp; el audio.cpp upstream no soporta correctamente vocabularios Whisper estándar en la familia `crisperwhisper` porque antepone tokens de modo transcripción de CrisperWhisper que un vocabulario Whisper plano no tiene.
- El tokenizador de TheStage difiere del de OpenAI en 582 de 50.257 tokens BPE; usar un tokenizador Whisper estándar produciría transcripciones incorrectas.
- La configuración de generación de TheStage tiene `suppress_tokens` vacío, frente a los 88 tokens suprimidos en el turbo de OpenAI; esto puede afectar al comportamiento en casos límite.
- El modelo está pensado para ASR; no soporta tool calling, agentes ni otras capacidades de texto.
- Riesgo de alucinación en segmentos de audio con ruido, silencio o habla solapada, inherente a los modelos Whisper.
- La licencia CC BY 4.0 permite uso comercial con atribución; debe conservarse la atribución a TheStage AI y a OpenAI.
- Los resultados de benchmarks publicados están incompletos (tabla truncada), por lo que no es posible validar el rendimiento cuantitativo frente a alternativas.
- El modelo se distribuye con 0 descargas y 0 likes en el momento de la ficha, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/amx-community/TheWhisper-large-v3-turbo-GGUF
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio audio.cpp (fork amx): https://github.com/amx-community/audio.cpp
- Tag del fork: https://github.com/amx-community/audio.cpp/tree/amx-2026-12-03-17765ca
- Repositorio audio.cpp upstream: https://github.com/0xShug0/audio.cpp
- CrisperWhisper 2.0 Large: https://huggingface.co/nyralabs/CrisperWhisper2.0_large
