# ggufvault/whisper-large-v3-GGUF

## Resumen

`ggufvault/whisper-large-v3-GGUF` es una version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-large-v3`, publicada por el usuario `ggufvault`. El modelo base tiene 1.540 millones de parametros y una arquitectura encoder-decoder de tipo transformer (`WhisperForConditionalGeneration`) disenada para transcribir y traducir audio a texto en multiples idiomas.

La relevancia de esta ficha radica en que ofrece los pesos del modelo en cuantizaciones de 8, 5 y 4 bits (`q8_0`, `q5_0` y `q4_0`) con tamanos de 1,66 GB, 1,08 GB y 0,89 GB respectivamente, lo que permite desplegar un modelo ASR de gran calidad en hardware de consumo y en entornos de CPU sin GPU dedicada. Los ficheros se ejecutan mediante `whisper.cpp`, `llama.cpp`, Ollama, LM Studio y otros runtimes compatibles con GGML.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial y su integracion en productos y pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhisperForConditionalGeneration (encoder-decoder transformer) |
| Parametros totales | 1,54 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos en Whisper; longitud de contexto textual no especificada) |
| Tipos de cuantizacion | q8_0, q5_0, q4_0 |
| Idiomas soportados | en, zh, de, es, ru, ko, fr, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ficheros `.bin` y `.gguf` compatibles con whisper.cpp / llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `openai/whisper-large-v3` emplea una arquitectura encoder-decoder de transformer con atencion completa, disenada especificamente para tareas de reconocimiento y traduccion de voz. El encoder procesa segmentos de audio de 30 segundos y el decoder genera la transcripcion o traduccion token a token. Esta version en GGUF mantiene la misma arquitectura y parametros del modelo original, unicamente transformados a precisiones reducidas mediante las herramientas de cuantizacion de `llama.cpp`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF ni de innovaciones tecnicas adicionales introducidas en esta version cuantizada. La model card indica que las cuantizaciones q8_0 se consideran practicamente indistinguibles del modelo en BF16, mientras que q5_0 y q4_0 reducen el tamano a costa de una posible perdida de precision no cuantificada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en audio de hasta 30 segundos por segmento.
- Transcripcion en los idiomas en, zh, de, es, ru, ko, fr y ja.
- Traduccion de audio a texto (capacidad heredada del modelo Whisper, no detallada en la model card).
- Ejecucion local en CPU y GPU mediante whisper.cpp y llama.cpp.
- Compatible con Ollama, LM Studio, Jan y Open WebUI.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de vision o procesamiento de audio continuo mas alla de los segmentos estandar de Whisper.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el modelo q8_0 (1,66 GB) se ejecuta en un portatil con 2,3 GB de RAM/VRAM y permite transcribir grabaciones de hasta 30 segundos por segmento sin enviar datos a la nube.
- Subtitulado automatico de videos en multiples idiomas: usando q5_0 (1,08 GB) en un equipo con 1,7 GB disponibles se pueden generar subtitulos en espanol, ingles, aleman y otros idiomas soportados.
- Asistentes de voz en dispositivos con recursos limitados: q4_0 (0,89 GB) cabe en dispositivos con 1,5 GB de RAM, lo que lo hace viable en Raspberry Pi, mini-PCs o moviles en despliegue offline.
- Pipelines de transcripcion en servidores sin GPU: whisper.cpp con q8_0 en CPU con AVX2 ofrece una alternativa sin dependencias cloud para procesar lotes de audio.
- Generacion de actas y resumenes a partir de audio corporativo: integrar la salida del modelo en un pipeline posterior de LLM para estructurar transcripciones.
- Investigacion en ASR en espanol: el modelo soporta espanol y puede usarse como linea base para evaluacion o fine-tuning sobre dominios especificos.
- Extraccion de texto de archivos de audio para accesibilidad: conversion de contenido hablado en texto indexable para buscadores o sistemas de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo base pertenece al `hf-asr-leaderboard`, pero no se proporcionan metricas numericas (WER, MMLU u otras) en los materiales facilitados.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion:
  - q8_0: fichero de 1,66 GB; minimo ~2,3 GB de RAM/VRAM.
  - q5_0: fichero de 1,08 GB; minimo ~1,7 GB de RAM/VRAM.
  - q4_0: fichero de 0,89 GB; minimo ~1,5 GB de RAM/VRAM.
- El modelo cabe en GPUs de consumo: cualquier GPU con 2,3 GB o mas de VRAM (por ejemplo, GTX 1060 6 GB, RTX 3060, RTX 4090) puede ejecutar q8_0. Tambien es viable en CPU con AVX2/AVX512 con las cuantizaciones mas bajas.
- Opciones de despliegue: whisper.cpp (`whisper-cli -m whisper-large-v3-q8_0.bin -f audio.wav`), llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- La model card no ofrece latencias ni throughput estimados. La unica indicacion de rendimiento es que q8_0 es la opcion recomendada para maxima calidad y que las cuantizaciones K-Quant son rapidas tanto en CPU como en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/whisper-large-v3-GGUF | 1,54 B | 8 (en, zh, de, es, ru, ko, fr, ja) | q8_0, q5_0, q4_0 | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 (base) | 1,54 B | multilingue | BF16/FP16 | Apache 2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion q4_0 y q5_0 puede degradar la precision en comparacion con el modelo base en BF16; la model card no cuantifica esa perdida.
- Whisper tiene sesgos conocidos hacia audio de alta calidad y voces con acentos no estandar; no se documentan en la model card los sesgos especificos del modelo base.
- Riesgo de alucinacion en transcripciones de audio con ruido, silencios largos o musica de fondo, comportamiento documentado en modelos Whisper pero no detallado en esta ficha.
- Los idiomas soportados se limitan a ocho; el rendimiento en otros idiomas no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero la model card recomienda revisar el original de `openai/whisper-large-v3` antes de desplegar en produccion.
- El modelo base no esta disenado para transcripciones de audio superiores a 30 segundos por segmento; las transcripciones largas requieren segmentacion previa.
- No se documentan limitaciones de contexto textual porque el modelo es de audio y su contexto se mide en segmentos de audio, no en tokens de texto.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/whisper-large-v3-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Fichero q8_0: https://huggingface.co/ggufvault/whisper-large-v3-GGUF/resolve/main/whisper-large-v3-q8_0.bin
- Fichero q5_0: https://huggingface.co/ggufvault/whisper-large-v3-GGUF/blob/main/whisper-large-v3-q5_0.bin
- Fichero q4_0: https://huggingface.co/ggufvault/whisper-large-v3-GGUF/blob/main/whisper-large-v3-q4_0.bin
- Motor de cuantizacion llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de cuantizacion: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizacion GGUF: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del autor: https://huggingface.co/ggufvault
