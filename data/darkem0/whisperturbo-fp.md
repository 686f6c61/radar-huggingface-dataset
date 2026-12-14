# darkem0/whisperturbo-fp

## Resumen

WhisperTurbo-FP es un ajuste fino (fine-tune) de `openai/whisper-large-v3-turbo` desarrollado por el autor de Hugging Face `darkem0` (Emre Aslan), especializado en reconocimiento automático del habla (ASR) en turco. Parte de la arquitectura Whisper Large-v3 Turbo de OpenAI, con 32 capas de encoder y 4 de decoder, y un total de 808.878.080 parámetros de pesos completos según los metadatos del Hub. El modelo se distribuye bajo licencia Apache-2.0 y en formato safetensors, con un tamaño de repositorio de 1,6 GB.

El objetivo declarado del autor es maximizar la relación precisión-por-segundo y precisión-por-VRAM en ASR turco. Según la model card, alcanza un WER del 3,23 % en FLEURS-TR Fixed (743 clips) y un 8,42 % de WER con normalización TR-Norm en el subconjunto de desarrollo de MediaSpeech (252 clips), con un throughput de 493,1× tiempo real en una RTX 5070 Ti (FP16 + SDPA, beam=1, 540 s de audio procesados en 1,095 s y un pico de 2.121 MiB de VRAM). Es relevante ahora porque el turco cuenta con pocos modelos ASR open-weight ajustados y evaluados de forma reproducible; este modelo publica evidencias de evaluación con splits excluidos del entrenamiento.

La ficha se basa únicamente en la información disponible en el Hub y la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large-v3 Turbo (transformer encoder-decoder, 32 capas de encoder / 4 de decoder) |
| Parametros totales | 808.878.080 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por chunk, según los ejemplos de la model card) |
| Tipos de cuantizacion | no disponible explícitamente; la model card menciona FP16 y compatibilidad con faster-whisper, whisper.cpp y MLX |
| Idiomas soportados | tr (turco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 32 capas de encoder y 4 de decoder (frente a las 32/32 del Whisper Large-v3 estándar), lo que reduce el coste de decodificación manteniendo la capacidad del encoder. El pipeline es `automatic-speech-recognition` y se usa con la librería `transformers`, con compatibilidad declarada con faster-whisper, whisper.cpp y MLX para inferencia local.

No se detallan en la información disponible el número de tokens de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que los splits de test y dev evaluados (FLEURS test 743 clips, MediaSpeech dev 252 clips y μ-Bench 846 clips) están excluidos del entrenamiento, con 0 solapamiento de archivos de audio y 0 de 5-gramas de texto. El autor publica ficheros de evidencia (`evidence/fleurs-tr-fixed.json`, `evidence/global-995.json`, `evidence/mubench-846.json`, `evidence/throughput-5070ti.json`). Se mencionan normalizadores propios de evaluación (balbal-normalizer, TR-Norm v1, TR-v7, Balbal metrics_v2), lo que indica un cuidado explícito por la comparabilidad de métricas.

## Capacidades

- Reconocimiento automático del habla en turco (transcripción de audio a texto).
- Evaluado en dominios diversos: lectura (FLEURS), habla de radiodifusión (MediaSpeech) y telefonía de 8 kHz (μ-Bench).
- Compatible con inferencia local mediante faster-whisper, whisper.cpp y MLX, además de `transformers`.
- API de inferencia con `WhisperProcessor` y `WhisperForConditionalGeneration`, con soporte de `language="tr"`, `task="transcribe"`, beam search y `length_penalty`.
- Paquete CLI/Python propio: `pip install whisperturbo-fp` y clase `WhisperTurboFP`.
- No se declaran capacidades de traducción, diarización de hablantes, tool calling, agentes ni visión/audio multimodal más allá de la transcripción.

## Casos de uso

- Transcripción de audio de radiodifusión: el modelo está evaluado en MediaSpeech (8,42 % WER TR-Norm en 252 clips), lo que lo hace adecuado para subtitulado y archivado de programas de televisión o radio en turco, donde el vocabulario formal y los cambios de hablante son frecuentes.
- Atención al cliente telefónica: μ-Bench evalúa telefonía de 8 kHz y el modelo obtiene 10,05 % WER con normalizador Balbal-v2, por lo que sirve para transcribir llamadas de centros de contacto antes de enviarlas a un sistema de análisis o a un LLM posterior.
- Generación de subtítulos para contenido en turco: el throughput de 493,1× tiempo real en RTX 5070 Ti permite procesar horas de audio en segundos, útil en pipelines de subtitulado por lotes.
- Sistemas de búsqueda y recuperación sobre audio: la transcripción con WER bajo (3,23 % en FLEURS-TR Fixed) permite indexar podcasts, entrevistas y notas de prensa para búsqueda textual posterior.
- Asistentes de voz en local: con un pico de 2.121 MiB de VRAM en FP16 y soporte de whisper.cpp/MLX, puede desplegarse en portátiles o equipos de sobremesa para dictado y comandos de voz sin enviar audio a la nube.
- Evaluación y benchmarking de ASR turco: el modelo publica evidencias con splits excluidos del entrenamiento y normalizadores documentados, lo que lo convierte en una referencia reproducible para comparar otros sistemas ASR en turco.
- Accesibilidad: transcripción de reuniones, clases o vídeos en turco para generar actas o subtítulos automáticos con coste de cómputo reducido.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Dataset | Métrica | Valor |
|---|---|---|
| FLEURS-TR Fixed (tr_tr, test, 743 clips) | WER (fixed-v1, balbal-normalizer) | 3,23 % |
| FLEURS-TR Fixed (tr_tr, test, 743 clips) | CER (fixed-v1, balbal-normalizer) | 0,89 % |
| FLEURS (tr_tr, test, 743 clips) | WER (original refs, balbal-normalizer) | 4,06 % |
| FLEURS (tr_tr, test, 743 clips) | WER (TR-Norm v1) | 5,26 % |
| MediaSpeech (tr, local dev subset, 252 clips) | WER (TR-Norm v1) | 8,42 % |
| μ-Bench Turkish (846 clips) | WER (Balbal metrics_v2 normalizer) | 10,05 % |
| μ-Bench Turkish (846 clips) | CER (Balbal metrics_v2 normalizer) | 4,86 % |
| μ-Bench Turkish (846 clips) | WER (TR-v7 normalizer) | 18,30 % |

La model card menciona además un 5,00 % de WER en FLEURS tr_tr con normalizador TR-v2 y un 8,18 % en MediaSpeech con TR-v2, así como que el 3,23 % de FLEURS-TR Fixed es el WER más bajo entre nueve modelos turcos open-weight comparados. No se publican resultados de benchmarks de otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,07 GiB (2.121 MiB) de pico en FP16 con SDPA, beam=1 y batch de 12 chunks de 30 s, según la evidencia del autor en RTX 5070 Ti.
- GPU recomendadas: el autor reporta mediciones en RTX 5070 Ti; no se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, con un pico de ~2,1 GiB en FP16, por lo que es viable en GPU consumer con al menos 4 GB de VRAM; no se detallan modelos concretos probados.
- Opciones de despliegue: `transformers` (WhisperProcessor + WhisperForConditionalGeneration), faster-whisper, whisper.cpp, MLX y el paquete propio `whisperturbo-fp` (CLI y Python).
- Latencia y throughput: 493,1× tiempo real en RTX 5070 Ti con batch 12, beam=1 y 540 s de audio procesados en 1,095 s (FP16 + SDPA).

## Comparativa con modelos similares

No se dispone de datos detallados de los modelos comparables en la información proporcionada. La model card menciona que el modelo obtiene el WER más bajo en FLEURS-TR Fixed entre nueve modelos turcos open-weight, pero no se listan sus nombres, tamaños ni resultados. Como referencia estructural, el modelo base es `openai/whisper-large-v3-turbo` (Apache-2.0, 809M parámetros, multilingüe), del que este es un fine-tune especializado en turco.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WhisperTurbo-FP (darkem0) | 808.878.080 | no disponible (chunks de 30 s) | apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | ~809M (modelo base) | no disponible (chunks de 30 s) | apache-2.0 | Hugging Face |
| Otros modelos turcos open-weight comparados | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta turco (`tr`); no se declaran capacidades multilingües pese a partir de un modelo base multilingüe.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La evaluación en MediaSpeech se realizó sobre un subconjunto local de desarrollo de 252 clips, no sobre el conjunto de test completo.
- La variabilidad del WER según el normalizador es alta: en μ-Bench pasa de 10,05 % (Balbal-v2) a 18,30 % (TR-v7), lo que exige fijar el normalizador al comparar resultados.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en audio con ruido, acentos no estándar o habla solapada.
- No se detallan los datos de entrenamiento ni el proceso de ajuste, lo que dificulta evaluar riesgos de sobreajuste o sesgos de dominio.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero se recomienda revisar los términos del modelo base de OpenAI.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/darkem0/whisperturbo-fp
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Colección Turkish ASR del autor: https://huggingface.co/collections/darkem0/turkish-speech-recognition-asr-6b1f150d02cea42b069a276c
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/emre-aslan-626584223/
- Dataset FLEURS-TR Fixed: https://huggingface.co/datasets/erayyapagci/fleurs-tr-fixed
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset MediaSpeech: https://huggingface.co/datasets/ymoslem/MediaSpeech
- Dataset μ-Bench: https://huggingface.co/datasets/sierra-research/mu-bench
- Audio de ejemplo: https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/sample_tr.wav
