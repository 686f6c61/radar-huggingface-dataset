# naiss-se/snabbast-tillsammans-8l

## Resumen

Snabbast Tillsammans 8L es un modelo de reconocimiento automatico del habla (ASR) especializado en sueco, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) dentro de la familia Tillsammans. El modelo parte del encoder acustico sueco de 32 capas de `KBLab/kb-whisper-large`, que se congela, y poda el decodificador de Whisper de 32 a 8 capas mediante destilacion por divergencia KL sobre logits suaves, con el objetivo de maximizar la velocidad de transcripcion sin renunciar a una precision aceptable en sueco.

La propuesta de valor es clara: procesa una hora de audio sueco en 11,1 segundos sobre una NVIDIA H100 (323,7x RTFx con VAD y batching), lo que supone una latencia por clip 2,7 veces menor que el modelo de 32 capas del que deriva. Frente a `openai/whisper-large-v3-turbo`, ofrece aproximadamente el doble de precision en dialectos regionales suecos (6,278% WER frente a 12,604%) con una velocidad practicamente identica.

El modelo tiene 913,8 millones de parametros, licencia Apache 2.0 estricta y se distribuye tanto en pesos estandar de Hugging Face `transformers` como en formato CTranslate2 listo para `faster-whisper`. Esta pensado para despliegues de transcripcion a gran escala en sueco donde el coste por hora de audio y la latencia son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con encoder de 32 capas congelado y decodificador podado a 8 capas |
| Parametros totales | 913.822.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper de 30 s por segmento; procesamiento long-form via VAD y batching) |
| Tipos de cuantizacion | CTranslate2 `int8_float16` (incluido en `ct2_fp16/`); pesos `transformers` en bfloat16 |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz del repo) y CTranslate2 (`ct2_fp16/`) |

## Arquitectura y entrenamiento

El modelo es un Whisper con encoder acustico de 32 capas heredado de `KBLab/kb-whisper-large` (revision "strict"), que permanece congelado, y un decodificador reducido de 32 a 8 capas. Las 8 capas del decodificador se inicializan a partir de las capas `[0, 4, 9, 13, 18, 22, 27, 31]` del decodificador original, seleccionadas para preservar la representacion en profundidad. El entrenamiento emplea destilacion online con encoder compartido: una perdida combinada de `0.85 * KL(T=2.0) + 0.15 * CE` sobre los logits del profesor, con KL final de 0,246, usando los token IDs exactos generados por el profesor.

El corpus de destilacion comprende 252,4 horas de habla sueca con licencia abierta: `KTH/nst` (CC0-1.0) y `KBLab/rixvox-v2` (CC-BY 4.0). No se menciona RLHF ni DPO; el objetivo es puramente de compresion del decodificador manteniendo la fidelidad al profesor. La innovacion principal es la poda agresiva del decodificador (4x) combinada con destilacion KL sobre logits suaves, que permite velocidades cercanas a `whisper-large-v3-turbo` (4 capas de decodificador) pero con un encoder sueco especifico de mayor calidad.

## Capacidades

- Transcripcion de voz a texto en sueco, tanto en clips cortos como en audio de larga duracion.
- Procesamiento long-form mediante VAD (Silero) y batching, con throughput de hasta 323,7x RTFx en H100.
- Inferencia por clip con beam search (beam=5) y `condition_on_previous_text=False` para mayor estabilidad.
- Reconocimiento robusto de dialectos regionales suecos (Klang Dialects), con aproximadamente la mitad de WER que `whisper-large-v3-turbo`.
- Compatibilidad con dos stacks: `transformers` (pipeline ASR) y `faster-whisper` (CTranslate2).
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion; es un modelo ASR puro y monoidioma.
- No dispone de modo thinking ni capacidades multilingues: solo sueco.

## Casos de uso

- Transcripcion masiva de archivos de audio y video en sueco: con 323,7x RTFx en H100, una hora de audio se procesa en 11,1 segundos, lo que permite indexar archivos completos de podcasts o television en minutos.
- Subtitulado automatico de contenido audiovisual sueco: la baja latencia por clip (63-71x RTFx en bs=1) y el beam search permiten generar subtitulos con marcas temporales en pipelines de postproduccion.
- Actas y minutas de reuniones: el procesamiento long-form con VAD y batching gestiona conversaciones multi-hablante de una o varias horas sin fragmentacion manual.
- Atencion al cliente y centros de contacto: transcripcion de llamadas en tiempo casi real para analitica, cumplimiento y busqueda de texto completo, con coste por hora muy reducido.
- Investigacion linguistica y dialectologia: el modelo mantiene un WER de 6,278% en dialectos regionales, adecuado para corpus de habla no estandar donde `whisper-large-v3-turbo` falla el doble.
- Accesibilidad y documentacion institucional: transcripcion de plenos, audiencias y archivos publicos suecos con licencia Apache 2.0, sin restricciones de uso comercial.
- Preprocesado para pipelines NLP: conversion de audio a texto para alimentar busqueda, resumen o clasificacion en sistemas que operan exclusivamente en sueco.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre NVIDIA H100 (NAISS Berzelius):

| Modelo | Capas decodificador | Tiempo por 1 hora | RTFx H100 (bs=1 / VAD 30m) | FLEURS sv_se WER (CER) | Klang Dialects WER (CER) |
|---|---|---|---|---|---|
| `naiss-se/tillsammans` | 32L | 17,6 s | 24-28x / 204,5x | 4,815% / 4,977% | 2,288% / 2,427% |
| `naiss-se/snabbast-tillsammans-16l` | 16L | 13,6 s | 44-63x / 263,9x | 7,589% (2,526%) | 3,926% (1,379%) |
| `naiss-se/snabbast-tillsammans-8l` (este modelo) | 8L | 11,1 s | 63-71x / 323,7x | 10,149% (3,285%) | 6,278% (2,041%) |
| `openai/whisper-large-v3-turbo` (zero-shot) | 4L | 10,6 s | 67-79x / 340,0x | 8,778% (2,561%) | 12,604% (4,456%) |
| `KlangAI/pianissimo-sv` (0.6B FastConformer-TDT) | TDT | 5,0 s | 710-737x | 6,498% (2,303%) | 4,892% (1,737%) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en CTranslate2 `int8_float16`; alrededor de 4 GB en bfloat16 con `transformers` (913,8 M de parametros).
- GPU recomendadas: NVIDIA H100 para maximo throughput (323,7x RTFx); A100 valida para produccion; RTX 4090 y RTX 3090 sobradamente capaces para inferencia por clip.
- Cabe en GPU de consumo: si, incluidas RTX 3060 (12 GB), RTX 4070 y superiores; en `int8_float16` incluso tarjetas de 6-8 GB.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (recomendado, incluye `BatchedInferencePipeline`), `transformers` pipeline, y servidores compatibles con CTranslate2.
- Latencia y throughput: 11,1 s por hora de audio en H100 con VAD y `bs=32`, `beam=5`; 63-71x RTFx en modo single-clip (`bs=1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / enfoque | WER Klang | WER FLEURS sv_se | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `naiss-se/snabbast-tillsammans-8l` | 913,8 M | Whisper 8L decodificador, sueco | 6,278% | 10,149% | Apache 2.0 | HF + CT2 |
| `naiss-se/snabbast-tillsammans-16l` | no disponible | Whisper 16L decodificador, sueco | 3,926% | 7,589% | Apache 2.0 | HF + CT2 |
| `openai/whisper-large-v3-turbo` | no disponible | Whisper 4L decodificador, multilingue | 12,604% | 8,778% | MIT (OpenAI) | HF |
| `KlangAI/pianissimo-sv` | 0,6 B | FastConformer-TDT, sueco | 4,892% | 6,498% | no disponible en la informacion | HF |

## Limitaciones y advertencias

- Modelo monoidioma: solo transcribe sueco; no soporta otros idiomas ni traduccion.
- Precision inferior al modelo base de 32 capas: 10,149% WER en FLEURS frente a 4,815%, y 6,278% en dialectos frente a 2,288%. La poda del decodificador sacrifica calidad por velocidad.
- Mayor tasa de error que `whisper-large-v3-turbo` en FLEURS (10,149% frente a 8,778%), aunque mejor en dialectos.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comportamiento comun en la familia Whisper; se recomienda VAD y `condition_on_previous_text=False`.
- Sesgos inheridos de los corpus de entrenamiento (`KTH/nst` y `KBLab/rixvox-v2`); no se documenta analisis de sesgos por acento, edad o genero.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo deriva de `KBLab/kb-whisper-large` (tambien Apache 2.0), por lo que conviene verificar la cadena de licencias en produccion.
- Sin datos publicados sobre rendimiento fuera de H100; el throughput en GPU de consumo sera proporcionalmente menor.
- Sin informacion sobre limites de longitud de contexto en la model card; el procesamiento long-form depende de la segmentacion por VAD.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/snabbast-tillsammans-8l
- Coleccion Tillsammans Swedish Speech Recognition: https://huggingface.co/collections/naiss-se/tillsammans-swedish-speech-recognition-6b15f0404e5f1f493787fd24
- Modelo hermano de 16 capas: https://huggingface.co/naiss-se/snabbast-tillsammans-16l
- Modelo base de la familia: https://huggingface.co/naiss-se/tillsammans
- Modelo base acustico: https://huggingface.co/KBLab/kb-whisper-large
- Informe tecnico: https://huggingface.co/naiss-se/tillsammans/blob/main/paper/tillsammans_paper.pdf
- Dataset KTH/nst: https://huggingface.co/datasets/KTH/nst
- Dataset KBLab/rixvox-v2: https://huggingface.co/datasets/KBLab/rixvox-v2
- Modelo de referencia OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo comparativo KlangAI: https://huggingface.co/KlangAI/pianissimo-sv
