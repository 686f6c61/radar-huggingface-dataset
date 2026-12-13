# JifenA/whisper-large-v3-zh-aishell-finetune

## Resumen

Whisper large-v3 fine-tuneado para reconocimiento automático de habla (ASR) en putonghua (mandarín estándar). Lo desarrolla el usuario JifenA en el contexto de un trabajo académico (asignaturas IERG4320 / IEMS5726A) y parte de los pesos de `Systran/faster-whisper-large-v3`, que son los mismos que `openai/whisper-large-v3` pero convertidos a CTranslate2. El ajuste es de parámetros completos sobre las 1,54 mil millones de parámetros del modelo, sin adaptadores, usando el corpus AISHELL-1 en su espejo `knoveleng/aishell1-mandarin`.

El problema que aborda es concreto: mejorar la tasa de error de caracteres (CER) del Whisper large-v3 original en mandarín sobre un dominio acotado de habla de laboratorio (lectura de frases, audio limpio). El resultado publicado es una reducción del CER de corpus del 8,77 % al 8,20 % y del CER medio por utterance del 10,02 % al 8,59 % sobre un shard de test retenido de AISHELL-1. El modelo se distribuye directamente en formato CTranslate2, de modo que se carga con `faster-whisper` sin conversión previa.

Es relevante ahora por su perfil de despliegue: 3,1 GB de repositorio, inferencia en fp16 sobre GPU de consumo y un pipeline estándar de `faster-whisper` con `language="zh"`. No obstante, el alcance del ajuste es limitado (4,3 horas de audio de entrenamiento, 100 utterances de evaluación), por lo que debe tratarse como un experimento reproducible más que como un modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), pesos en formato CTranslate2 |
| Parametros totales | 1,54 mil millones (1.54 B), ajuste completo de todos los parámetros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | el repo se publica en CTranslate2; la model card usa `compute_type="float16"`; no se detallan otras variantes (int8, int8_float16) en la información disponible |
| Idiomas soportados | zh (mandarín, putonghua); el modelo base soporta multilingüe pero el fine-tune está orientado a chino |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (cargable con `faster-whisper`); no se indica disponibilidad de safetensors ni GGUF |
| Tamano del repositorio | 3,1 GB |
| Modelo base | Systran/faster-whisper-large-v3 |
| Dataset de entrenamiento | knoveleng/aishell1-mandarin (espejo de AISHELL-1) |
| Métrica declarada | CER |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con entrada de espectrograma mel y salida de tokens de texto, con 1,54 B de parámetros. El fine-tune es de parámetros completos (no LoRA ni adaptadores) sobre los pesos ya convertidos a CTranslate2 de `Systran/faster-whisper-large-v3`. El entrenamiento se realizó con 3.432 utterances (4,3 horas de audio) del corpus AISHELL-1 y se reservaron 100 utterances para evaluación.

Detalles del recetario: hardware NVIDIA GeForce RTX 4070 de 12 GB, precisión bf16, gradient checkpointing y optimizador Adafactor, con batch 2 y acumulación de gradiente 8, learning rate 1e-5 y 429 pasos de optimizador en 21,7 minutos de reloj. El pico de VRAM fue de 6,83 GB. La pérdida en los 4 canales de mel-filterbank está enmascarada, y el decoder se entrena con el prompt `<|zh|><|transcribe|><|notimestamps|>` para conservar el comportamiento sin timestamps usado por la aplicación desplegada. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en mandarín (putonghua) sobre audio de entrada.
- Salida sin timestamps por diseño (prompt `notimestamps`), orientada a texto plano concatenado.
- Decodificación con beam search (el ejemplo de uso emplea `beam_size=5`).
- Carga directa en `faster-whisper` con `compute_type="float16"` sobre CUDA.
- Soporte de selección explícita de idioma mediante `language="zh"`.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de salida ni modo de razonamiento extendido.
- Capacidad multilingüe heredada del modelo base no validada en este fine-tune; el autor declara únicamente `zh`.

## Casos de uso

- Transcripción de reuniones y notas de voz en mandarín: el modelo procesa audio en ventanas de 30 s y devuelve texto concatenado sin timestamps, adecuado para generar actas o resúmenes posteriores en un pipeline ASR + LLM.
- Subtitulado interno de material audiovisual en chino: al conservar el comportamiento sin timestamps, encaja en flujos donde los subtítulos se alinean después con otra herramienta o donde solo se necesita el texto.
- Indexación y búsqueda de archivos de audio: transcripción masiva con `faster-whisper` en GPU de consumo para alimentar un índice de texto sobre grabaciones en mandarín.
- Prototipado académico y reproducción de experimentos: el recetario de entrenamiento es explícito (comando `finetune.py`, hiperparámetros y hardware), lo que permite replicar el ajuste sobre AISHELL-1 u otros corpus.
- Evaluación comparativa de ASR en chino: sirve como punto de referencia fine-tuneado frente al large-v3 base con la misma métrica CER sobre el mismo shard de test.
- Asistencia a la transcripción en entornos con GPU de 12 GB: el pico de VRAM en entrenamiento (6,83 GB) y la inferencia en fp16 permiten desplegarlo en estaciones de trabajo con RTX 4070 o similares.
- Preprocesado para sistemas de diálogo por voz en mandarín: la salida de texto puede alimentar un motor de intenciones o un LLM, siempre que el dominio de audio se parezca al de AISHELL-1 (habla leída, limpia).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un shard de test retenido de AISHELL-1 (100 utterances):

| Modelo | CER de corpus | CER medio |
|---|---:|---:|
| Systran/faster-whisper-large-v3 (base) | 8,77 % | 10,02 % |
| Este fine-tune | 8,20 % | 8,59 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta 6,83 GB de pico durante el entrenamiento en bf16 con gradient checkpointing, por lo que la inferencia en fp16 debería quedar por debajo de esa cifra.
- GPU recomendadas: NVIDIA GeForce RTX 4070 (12 GB) es el hardware usado en el entrenamiento; cualquier GPU con al menos ~7 GB de VRAM y soporte CUDA es candidata para fp16.
- Cabe en GPU de consumo: sí, según el hardware de entrenamiento reportado; no se confirma en tarjetas de 8 GB ni en GPUs sin CUDA.
- Opciones de despliegue: `faster-whisper` con backend CTranslate2 (`WhisperModel("REPO_ID", device="cuda", compute_type="float16")`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | CER en AISHELL-1 (test retenido) | Licencia | Formato |
|---|---|---|---|---|---|
| Este fine-tune (JifenA) | 1,54 B | ventanas de 30 s | 8,20 % corpus / 8,59 % medio | apache-2.0 | CTranslate2 |
| Systran/faster-whisper-large-v3 | 1,54 B | ventanas de 30 s | 8,77 % corpus / 10,02 % medio | apache-2.0 | CTranslate2 |
| openai/whisper-large-v3 | 1,54 B | ventanas de 30 s | no disponible en la información proporcionada | apache-2.0 | safetensors / PyTorch |

La comparación se limita al modelo base del que deriva, ya que no se aportan datos de otros sistemas ASR en chino (por ejemplo, modelos especializados en mandarín) en la información disponible.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño: 4,3 horas de audio y 3.432 utterances, lo que limita la generalización fuera del dominio de AISHELL-1 (habla leída, audio limpio, sin ruido de fondo ni solapamientos).
- Evaluación sobre solo 100 utterances: la mejora de CER (0,57 puntos de corpus, 1,43 puntos de media) tiene un margen de error amplio y no se reportan intervalos de confianza ni múltiples semillas.
- Sin timestamps por diseño: el prompt `notimestamps` impide obtener marcas temporales, lo que descarta su uso directo en subtitulado sincronizado.
- Idioma restringido a `zh`: no se valida el comportamiento multilingüe heredado del base; usarlo con otros idiomas puede degradar la calidad sin aviso.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido; no se documentan mecanismos de mitigación.
- Sesgos: no se documentan análisis de sesgo por acento, género o variedad dialectal; el corpus AISHELL-1 está sesgado hacia hablantes de mandarín estándar.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar las condiciones del corpus AISHELL-1 para usos derivados.
- Madurez: 0 descargas y 0 likes en el momento de la ficha, sin revisión comunitaria; tratarlo como artefacto experimental.
- Formato único CTranslate2: no hay safetensors ni GGUF publicados, lo que limita su uso fuera de `faster-whisper` sin conversión adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JifenA/whisper-large-v3-zh-aishell-finetune
- Modelo base: https://huggingface.co/Systran/faster-whisper-large-v3
- Dataset: https://huggingface.co/datasets/knoveleng/aishell1-mandarin
- Repositorio de `faster-whisper`: no disponible en la información proporcionada
- Paper de Whisper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
