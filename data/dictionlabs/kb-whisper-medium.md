# DictionLabs/kb-whisper-medium

## Resumen

KB-Whisper Medium es un modelo de reconocimiento automático del habla (ASR) especializado en sueco, desarrollado por la Biblioteca Nacional de Suecia (KBLab) y publicado por DictionLabs. Se trata de un ajuste fino de `openai/whisper-medium` (816.967.680 parámetros) entrenado sobre el corpus `KBLab/rixvox-v2`, que reúne más de 50.000 horas de audio en sueco. El modelo resuelve un problema concreto: el bajo rendimiento de Whisper en sueco, un idioma con recursos limitados en comparación con el inglés.

La relevancia de este modelo radica en su mejora medida frente al original: reduce la tasa de error por palabra (WER) de forma notable (6,6 en FLEURS, 5,4 en CommonVoice y 5,8 en NST frente a 12,1, 15,8 y 17,1 de la versión de OpenAI del mismo tamaño). Además, la familia incluye versiones en GGML (whisper.cpp), ONNX y CTranslate2 (compatible con faster-whisper y WhisperX), lo que facilita su despliegue en producción con distintos motores de inferencia.

Este repositorio corresponde al tamaño medium de la suite. El modelo es monolingüe (sueco), se distribuye bajo licencia Apache 2.0 y está orientado a transcripción de audio en ese idioma, con soporte de marcas temporales mediante librerías de terceros como WhisperX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer seq2seq para ASR) |
| Parámetros totales | 816.967.680 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estándar de Whisper) |
| Tipos de cuantización | float16, int8, GGML (whisper.cpp), CTranslate2, ONNX; cuantizaciones específicas no detalladas |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); también GGML, ONNX y CTranslate2 |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder de 816.967.680 parámetros. Se ha realizado un ajuste fino sobre `KBLab/rixvox-v2`, un corpus de más de 50.000 horas de habla en sueco. No se detalla en la model card la composición exacta del dataset, el número de tokens de entrenamiento por modalidad ni si se emplearon técnicas de RLHF o DPO; tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Un detalle destacable es que el modelo se ofrece en dos variantes de estilo de transcripción accesibles mediante el argumento `revision` en `from_pretrained()`: `revision="strict"` (transcripción más literal) y `revision="subtitle"` (estilo más condensado, por defecto como "Stage 2"). Esto permite ajustar la verbosidad de las transcripciones según el caso de uso. La familia completa incluye checkpoints en Hugging Face, whisper.cpp (GGML), ONNX y CTranslate2.

## Capacidades

- Reconocimiento automático del habla en sueco, con salida de transcripción de texto.
- Generación de marcas temporales a nivel de segmento (`return_timestamps=True` en la pipeline de transformers).
- Marcas temporales a nivel de palabra mediante WhisperX combinado con un modelo de alineación como `KBLab/wav2vec2-large-voxrex-swedish`.
- Soporte de distintos motores de inferencia: transformers, faster-whisper (CTranslate2), WhisperX y whisper.cpp (GGML).
- Dos estilos de transcripción seleccionables: `strict` (verbatim) y `subtitle` (condensado).
- No se documentan capacidades de visión, audio más allá de ASR, ni tool calling o agentes, al tratarse de un modelo específico de ASR.

## Casos de uso

- Subtitulado automático de vídeo en sueco: el estilo `subtitle` produce transcripciones condensadas adecuadas para subtítulos, y WhisperX permite obtener timestamps por palabra para generar archivos SRT o VTT sincronizados.
- Gestión de archivos de audio de la Biblioteca Nacional: transcripción masiva de grabaciones históricas o culturales en sueco, con la variante `strict` para archivos que requieren transcripción literal fiel.
- Atención al cliente por voz en sueco: transcripción de llamadas o mensajes de voz con WER bajo (5,4-6,6 en los benchmarks publicados) para alimentar sistemas de análisis o búsqueda.
- Generación de actas y notas de reuniones en sueco: transcripción con timestamps para identificar quién habló y cuándo, integrable en pipelines de post-procesado.
- Investigación lingüística y fonética: corpus transcritos con alineación a nivel de palabra mediante WhisperX para análisis de discurso y estudios del habla.
- Accesibilidad: conversión de audio en sueco a texto para personas con discapacidad auditiva, con latencia reducida usando faster-whisper en GPU.
- Analítica de medios y monitorización de contenidos: transcripción de emisiones de radio o televisión en sueco para búsqueda de palabras clave y clasificación posterior.

## Benchmarks y rendimiento

La model card publica comparativas de WER (menor es mejor) entre los modelos de KBLab y los de OpenAI del mismo tamaño, evaluados en FLEURS, CommonVoice y NST:

| Tamaño | Modelo | FLEURS | CommonVoice | NST |
|---|---|---|---|---|
| medium | KBLab (kb-whisper-medium) | 6,6 | 5,4 | 5,8 |
| medium | OpenAI (whisper-medium) | 12,1 | 15,8 | 17,1 |
| small | KBLab (kb-whisper-small) | 7,3 | 6,4 | 6,6 |
| small | OpenAI (whisper-small) | 20,6 | 26,4 | 26,4 |
| large-v3 | KBLab (kb-whisper-large) | 5,4 | 4,1 | 5,2 |
| large-v3 | OpenAI (whisper-large-v3) | 7,8 | 9,5 | 11,3 |

La model card indica que el mejor modelo de la suite reduce el WER medio un 47 % frente a `whisper-large-v3` de OpenAI, y que `kb-whisper-small` supera a `openai/whisper-large-v3` (un modelo seis veces mayor). No se publican resultados de otros benchmarks (p. ej. MMLU, HumanEval) por tratarse de un modelo exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,6 GB en float16 (tamaño del repo de pesos), aproximadamente 0,8-1 GB en int8.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4070 o superiores ofrecen margen amplio. En entornos de servidor, A100, H100 o L4/L40S cubren sin problema el modelo y permiten procesamiento por lotes.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas actuales (requiere ~1,6 GB en fp16).
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), faster-whisper (CTranslate2, recomienda float16 o int8 en GPU), WhisperX (batch_size ajustable según VRAM), whisper.cpp (GGML) para CPU o hardware modesto, y ONNX.
- Latencia y throughput: no son datos publicados en la información disponible; faster-whisper y el procesamiento por lotes por `batch_size` en WhisperX son las vías documentadas para mejorarlas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (audio) | WER medio (FLEURS/CV/NST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/kb-whisper-medium | 816.967.680 | 30 s por ventana | 6,6 / 5,4 / 5,8 | Apache 2.0 | HF, GGML, ONNX, CTranslate2 |
| KBLab/kb-whisper-small | no disponible | 30 s por ventana | 7,3 / 6,4 / 6,6 | no disponible | HF |
| KBLab/kb-whisper-large | no disponible | 30 s por ventana | 5,4 / 4,1 / 5,2 | no disponible | HF |
| openai/whisper-medium | 816.967.680 (mismo base) | 30 s por ventana | 12,1 / 15,8 / 17,1 | Apache 2.0 | HF, GGML, ONNX, CTranslate2 |

El modelo base `openai/whisper-medium` es la referencia directa de la que deriva `kb-whisper-medium`; la mejora en sueco es de aproximadamente la mitad de WER en los tres benchmarks. `kb-whisper-small` consigue un WER algo mayor pese a ser más pequeño, mientras que `kb-whisper-large` es ligeramente mejor que `kb-whisper-medium` a un coste computacional mayor.

## Limitaciones y advertencias

- Modelo monolingüe: solo entrenado y evaluado en sueco; no debe usarse para otros idiomas sin revalidación.
- Sistemas ASR Whisper pueden alucinar texto en silencios o audio ruidoso; la model card recomienda `condition_on_previous_text=False` en faster-whisper para reducir alucinaciones cuando no se usan prompts.
- La ventana de contexto es de 30 segundos por chunk; audios largos requieren troceado (la pipeline lo gestiona con `chunk_length_s`).
- Los resultados de WER publicados corresponden a los benchmarks indicados (FLEURS, CommonVoice, NST) y pueden no trasladarse a dominios con acento, ruido o vocabulario técnico diferentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar también las condiciones del modelo base `openai/whisper-medium` (también Apache 2.0).
- Existen dos revisiones de estilo de transcripción; usar la incorrecta para el caso de uso (p. ej. `strict` en subtítulos) produce resultados verbosos o condensados no deseados.
- El número de descargas y likes del repositorio es 0 en la fecha de consulta, por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/kb-whisper-medium
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de entrenamiento: https://huggingface.co/datasets/KBLab/rixvox-v2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset CommonVoice 16.1: https://huggingface.co/datasets/mozilla-foundation/common_voice_16_1
- Dataset NST: https://www.nb.no/sprakbanken/en/resource-catalogue/oai-nb-no-sbr-56/
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Repositorio WhisperX: https://github.com/m-bain/whisperX
- Modelo de alineación wav2vec2 sueco: https://huggingface.co/KBLab/wav2vec2-large-voxrex-swedish
- Paper referenciado (arXiv 2505.17538): https://arxiv.org/abs/2505.17538
