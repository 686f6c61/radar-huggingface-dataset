# JifenA/whisper-large-v3-zh-aishell-finetune

## Resumen

`JifenA/whisper-large-v3-zh-aishell-finetune` es un ajuste fino completo (full fine-tune, sin adaptadores) del modelo OpenAI Whisper large-v3, partiendo de los pesos ya convertidos a CTranslate2 publicados como `Systran/faster-whisper-large-v3`. El modelo resultante está especializado en reconocimiento automático del habla (ASR) en mandarín (putonghua) y se distribuye directamente en formato CTranslate2 para cargarse con la librería `faster-whisper`. Lo firma el usuario JifenA y lleva las etiquetas de un trabajo académico (IERG4320 / IEMS5726A).

El ajuste se realizó sobre el espejo de AISHELL-1 (`knoveleng/aishell1-mandarin`), con 3432 enunciados de entrenamiento (4,3 horas de audio) y 100 enunciados reservados para evaluación. Sobre ese conjunto de test, el modelo reduce el CER del corpus del 8,77 % al 8,20 % y el CER medio del 10,02 % al 8,59 % respecto al modelo base.

Su relevancia práctica es limitada pero concreta: es un ejemplo reproducible de fine-tune de bajo coste (21,7 minutos en una RTX 4070 de 12 GB, 6,83 GB de VRAM pico) que mejora ligeramente el reconocimiento de mandarín sin cambiar la interfaz de despliegue de `faster-whisper`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder con entrada de espectrograma mel) |
| Parametros totales | 1,54 B (todos entrenados en el fine-tune) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | CTranslate2: float16 (indicado en el ejemplo de uso); otras precisiones soportadas por CTranslate2 no documentadas en la ficha |
| Idiomas soportados | zh (mandarín); el modelo base soporta multilingüe, pero el fine-tune está orientado a chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelo convertido para `faster-whisper`) |
| Tamano del repositorio | 3,1 GB |
| Modelo base | `Systran/faster-whisper-large-v3` |
| Dataset de entrenamiento | `knoveleng/aishell1-mandarin` (espejo de AISHELL-1) |
| Libreria | ctranslate2 / faster-whisper |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura estándar de Whisper large-v3: un encoder-decoder transformer que recibe características mel-filterbank del audio y genera tokens de transcripción. El fine-tune es de parámetros completos (los 1,54 B), sin LoRA ni adaptadores, partiendo de los pesos de `Systran/faster-whisper-large-v3`.

El entrenamiento usó 3432 enunciados (4,3 horas de audio) del espejo de AISHELL-1, con 100 enunciados reservados para evaluación. Se ejecutó en una NVIDIA GeForce RTX 4070 de 12 GB en bf16 con gradient checkpointing y el optimizador Adafactor, a batch 4 × acumulación 2, learning rate 1e-5 y 429 pasos de optimizador en 21,7 minutos (3,04 s por paso, 6,83 GB de VRAM pico). La pérdida en los 4 canales mel-filterbank está enmascarada y el decoder se entrena con el prompt `<|zh|><|transcribe|><|notimestamps|>` para conservar el comportamiento sin timestamps usado en la aplicación desplegada. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento automático del habla en mandarín (putonghua) a partir de audio.
- Transcripción sin timestamps por defecto, forzada mediante el prompt de decoder `<|zh|><|transcribe|><|notimestamps|>`.
- Decodificación con beam search (el ejemplo de uso emplea `beam_size=5`).
- Ejecución acelerada en GPU mediante CTranslate2 (`compute_type="float16"`).
- No se documentan capacidades de traducción, diarización, tool calling, agentes ni visión; el alcance es ASR en chino.

## Casos de uso

- Transcripción de audio en mandarín en aplicaciones de voz: el modelo se carga con `faster-whisper` y transcribe ficheros WAV con `language="zh"`, manteniendo el formato sin timestamps que espera la aplicación desplegada.
- Subtitulado o dictado en chino en entornos con GPU modesta: al ser CTranslate2 en float16, se puede servir en GPUs de consumo con latencia baja y sin necesidad de convertir pesos.
- Evaluación académica de fine-tuning de ASR: sirve como referencia reproducible de un ajuste completo de Whisper large-v3 sobre AISHELL-1 con receta y métricas publicadas (CER de corpus y CER medio/mediana).
- Prototipado de pipelines de voz a texto en mandarín con `faster-whisper`, aprovechando la compatibilidad directa con la API de la librería (`WhisperModel`, `transcribe`).
- Benchmarking de cuantización y precisión: permite comparar float16 frente a otras precisiones de CTranslate2 sobre el mismo conjunto de evaluación en chino.
- Integración en servicios de transcripción de dominio acotado (por ejemplo, audio de laboratorio o docencia) donde el vocabulario y las condiciones acústicas se parecen a las de AISHELL-1.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el shard de test reservado de AISHELL-1 (100 enunciados):

| Modelo | CER de corpus | CER medio | CER mediana |
|---|---:|---:|---:|
| `Systran/faster-whisper-large-v3` (base) | 8,77 % | 10,02 % | 0,00 % |
| Este fine-tune | 8,20 % | 8,59 % | 5,56 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,1 GB y el ejemplo usa float16 en GPU. Como referencia, el fine-tune completo requirió 6,83 GB de VRAM pico en entrenamiento con gradient checkpointing.
- GPU recomendadas: no documentadas. El entrenamiento se realizó en una NVIDIA GeForce RTX 4070 de 12 GB.
- GPU de consumo: cabe en GPUs de consumo de gama media-alta con al menos 12 GB para el ajuste; para inferencia en float16 el requisito es menor, aunque el autor no lo especifica.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2 (formato nativo del repo). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se midieron 3,04 s por paso de optimizador y 21,7 minutos totales para 429 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER en AISHELL-1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fine-tune | 1,54 B | 30 s (Whisper) | 8,20 % (corpus), 8,59 % medio | Apache 2.0 | Hugging Face, formato CTranslate2 |
| `Systran/faster-whisper-large-v3` | 1,54 B | 30 s (Whisper) | 8,77 % (corpus), 10,02 % medio | Apache 2.0 | Hugging Face, formato CTranslate2 |
| `openai/whisper-large-v3` | 1,54 B | 30 s (Whisper) | no disponible en la información | Apache 2.0 | Hugging Face, safetensors |

La comparación se limita al modelo base y a la versión original de OpenAI; no se dispone de datos de otros modelos ASR en chino en la información proporcionada.

## Limitaciones y advertencias

- El fine-tune se entrenó con solo 4,3 horas de audio (3432 enunciados), por lo que la mejora observada es pequeña (0,57 puntos de CER de corpus) y puede no generalizar a dominios, acentos o condiciones acústicas distintas de AISHELL-1.
- La evaluación se hizo sobre 100 enunciados reservados, una muestra reducida que limita la fiabilidad estadística de las métricas.
- El modelo está orientado a mandarín; no se documenta el comportamiento en otros idiomas ni en variedades dialectales.
- Riesgo de alucinación en ASR: como cualquier Whisper, puede generar texto plausible en segmentos con ruido o silencio; no se documentan mecanismos de mitigación.
- El prompt de decoder fuerza `<|zh|><|transcribe|><|notimestamps|>`; usarlo con otras opciones (timestamps, traducción) puede degradar el rendimiento respecto al modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset AISHELL-1 y del modelo base para despliegues en producción.
- No se documentan sesgos específicos del fine-tune; los sesgos heredados de Whisper large-v3 no están evaluados en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JifenA/whisper-large-v3-zh-aishell-finetune
- Modelo base: https://huggingface.co/Systran/faster-whisper-large-v3
- Dataset: https://huggingface.co/datasets/knoveleng/aishell1-mandarin
- Repositorio de `faster-whisper`: no disponible en la información proporcionada
- Paper de Whisper: no disponible en la información proporcionada
