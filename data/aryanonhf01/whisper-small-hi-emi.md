# Aryanonhf01/whisper-small-hi-emi

## Resumen

whisper-small-hi-emi es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, especializado en hindi. Lo publica el usuario Aryanonhf01 en Hugging Face y esta entrenado sobre el conjunto de datos google/fleurs. El modelo resuelve la tarea de transcripcion de audio a texto en hindi, partiendo de la arquitectura encoder-decoder transformer de Whisper, que combina un encoder convolucional y transformer con un decoder autorregresivo entrenado sobre pares audio-texto.

El modelo conserva el tamano de Whisper Small, con aproximadamente 242 millones de parametros, y esta pensado para transcripcion de voz en hindi en entornos donde no se requieren modelos de mayor tamano. Su relevancia radica en que adapta un modelo multilingue generico a un idioma concreto con un conjunto de evaluacion estandar (FLEURS), lo que facilita la comparacion con otros ajustes de Whisper para hindi.

La informacion publicada por el autor es limitada: la model card esta generada automaticamente por el Trainer y no incluye descripcion detallada, usos previstos ni limitaciones. Los unicos datos de rendimiento disponibles son los de validacion durante el entrenamiento (WER de 28,98 y CER de 11,66 en el ultimo checkpoint).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El encoder procesa espectrogramas mel de audio en ventanas de 30 segundos y el decoder genera la transcripcion de forma autorregresiva. El ajuste fino se realizo sobre el dataset google/fleurs en hindi, sin que la model card detalle el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los hiperparametros de entrenamiento documentados son: learning rate de 1e-05, batch de entrenamiento de 16, batch de evaluacion de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 100 pasos de warmup, 1000 pasos de entrenamiento y precision mixta nativa AMP. El entrenamiento se realizo con Transformers 4.57.6, PyTorch 2.14.1+cu130, Datasets 3.6.0 y Tokenizers 0.22.2. No se documentan innovaciones tecnicas adicionales mas alla del ajuste fino estandar.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi: transcribe audio a texto.
- Generacion de transcripciones a partir de ventanas de audio de hasta 30 segundos, segun el diseno de Whisper.
- Capacidad multilingue limitada al hindi: el ajuste fino esta orientado a un unico idioma.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla de la entrada de audio propia del ASR.
- No se documentan capacidades de traduccion, diarizacion ni marcas de tiempo.

## Casos de uso

- Transcripcion de reuniones y entrevistas en hindi: el modelo convierte grabaciones de audio en texto para actas o busqueda posterior, aprovechando su especializacion en hindi.
- Subtitulado automatico de contenido audiovisual en hindi: genera transcripciones base que luego pueden revisarse o sincronizarse como subtitulos.
- Atencion al cliente en hindi: transcripcion de llamadas o mensajes de voz para su analisis, clasificacion o registro en sistemas de CRM.
- Archivado y busqueda de audio: conversion de archivos de audio en hindi a texto indexable para busqueda interna.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en hindi.
- Preprocesado para pipelines de NLP en hindi: transcripcion de voz como paso previo a analisis de sentimiento, resumen o extraccion de entidades.
- Prototipado e investigacion: punto de partida para experimentos de ASR en hindi con un modelo pequeno y licencia permisiva.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los de validacion durante el entrenamiento, declarados por el autor:

| Checkpoint (step) | Epoca | Validation loss | WER | CER |
|---|---|---|---|---|
| 250 | 1,8797 | 0,3760 | 38,8683 | 16,5034 |
| 500 | 3,7594 | 0,3101 | 27,8476 | 10,6583 |
| 750 | 5,6391 | 0,3426 | 28,4209 | 10,9041 |
| 1000 | 7,5188 | 0,3589 | 28,9756 | 11,6604 |

El mejor WER se obtuvo en el paso 500 (27,85), mientras que el checkpoint final (paso 1000) presenta un WER de 28,98 y un CER de 11,66. El model-index oficial no incluye resultados adicionales. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para los pesos (242 M de parametros), mas memoria para activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB para los pesos, mas overhead de inferencia.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), vLLM no aplica de forma nativa a Whisper, llama.cpp no soporta Whisper de forma estandar; alternativas habituales son faster-whisper o Whisper de OpenAI con conversion de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-hi-emi | 241.734.912 | ventanas de 30 s | hindi | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | ventanas de 30 s | multilingue | apache-2.0 | Hugging Face |
| openai/whisper-base | ~74 M | ventanas de 30 s | multilingue | apache-2.0 | Hugging Face |
| openai/whisper-medium | ~769 M | ventanas de 30 s | multilingue | apache-2.0 | Hugging Face |

El modelo se compara de forma natural con el Whisper Small original, del que deriva, y con variantes de mayor y menor tamano de la familia Whisper. No se dispone de datos de rendimiento de estos modelos en hindi dentro de la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta sesgos conocidos, usos previstos ni limitaciones; se desconoce el comportamiento fuera del dominio de FLEURS.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto no presente en el audio, especialmente con ruido o audio de baja calidad.
- Limitacion de idioma: entrenado unicamente para hindi; su rendimiento en otros idiomas no esta garantizado.
- Limitacion de contexto de audio: Whisper procesa ventanas de 30 segundos; audios mas largos requieren segmentacion.
- El WER de validacion (28,98 en el checkpoint final) indica un margen de error considerable; no es adecuado para transcripcion critica sin revision humana.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan restricciones adicionales de uso comercial mas alla de la licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aryanonhf01/whisper-small-hi-emi
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
- Paper de Whisper: https://arxiv.org/abs/2212.04356
