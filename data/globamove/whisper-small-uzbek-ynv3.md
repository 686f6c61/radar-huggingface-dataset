# GlobaMove/whisper-small-uzbek-ynv3

## Resumen

Whisper Small · Uzbek v3 es un checkpoint de reconocimiento automatico del habla (ASR) derivado de `openai/whisper-small` y ajustado para transcribir uzbeko (`uz`). Lo publica la organizacion GlobaMove, que preserva los pesos y el procesador del checkpoint original de Yorkinjon (`whisper-small-uzbek-ynv3`), por lo que se trata de una redistribucion mas que de un entrenamiento nuevo.

El modelo resuelve la transcripcion de voz a texto en uzbeko, un idioma de bajos recursos con relativamente pocos modelos ASR publicos de calidad. Con 241,7 millones de parametros y una arquitectura Whisper estandar (encoder-decoder transformer con espectrogramas mel), es lo bastante ligero para ejecutarse en GPU de consumo y en CPU con cuantizacion.

Su relevancia actual es practica: ofrece un punto de partida abierto (licencia Apache 2.0) con una tasa de error de palabra reportada del 33,69 % en el split de test de uzbeko de Common Voice 17.0, lo que permite integrar transcripcion en uzbeko en pipelines propios sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, entrada de espectrograma mel) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con cuantizacion a 8/4 bits via herramientas externas) |
| Idiomas soportados | uzbeko (`uz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder que procesa audio convertido a espectrograma mel y genera tokens de texto, con capacidad de deteccion de idioma y marcas de tiempo. El ajuste fino se realizo sobre el dataset `mozilla-foundation/common_voice_17_0` en su porcion de uzbeko.

Los hiperparametros reportados en la model card de origen son: learning rate 1e-5, batch de entrenamiento 2 con acumulacion de gradientes de 8 (batch efectivo 16), semilla 42, optimizador AdamW (`adamw_torch`, betas 0.9/0.999, epsilon 1e-8), scheduler lineal con 500 pasos de warmup, 8000 pasos de entrenamiento y precision mixta nativa (AMP). La perdida de validacion bajo de 0,5668 (paso 1000) a 0,3481 (paso 8000), y el WER de validacion paso de 49,31 % a 33,69 %. El entrenamiento se realizo con Transformers 4.49.0, PyTorch 2.6.0+cu118, Datasets 3.3.2 y Tokenizers 0.21.0. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en uzbeko a partir de audio (formato WAV y otros soportados por el pipeline de `transformers`).
- Deteccion de idioma y generacion de marcas de tiempo, heredadas de la arquitectura Whisper.
- Procesamiento de audio de hasta 30 segundos por ventana (caracteristica estandar de Whisper).
- Uso directo mediante `pipeline("automatic-speech-recognition")` de la libreria `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los metadatos del Hub).
- No se documentan capacidades de vision, audio generativo, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en uzbeko: el modelo convierte grabaciones de audio en texto para su posterior analisis, clasificacion o archivado, aprovechando la ventana de 30 segundos por segmento de Whisper para dividir llamadas largas.
- Subtitulado de contenido audiovisual en uzbeko: se puede integrar en un pipeline que trocea el audio en segmentos, transcribe cada uno y ensambla los subtitulos con marcas de tiempo.
- Generacion de actas y notas de reuniones: transcripcion de grabaciones de reuniones en uzbeko para alimentar sistemas de resumen o busqueda documental.
- Entrada de voz en aplicaciones: dictado y comandos por voz en interfaces dirigidas a hablantes de uzbeko, con el modelo ejecutandose en local o en un servidor propio.
- Accesibilidad: conversion de discursos, charlas o clases en uzbeko a texto para personas con discapacidad auditiva.
- Analisis de medios y monitorizacion: transcripcion masiva de audio de radio, television o redes sociales en uzbeko para busqueda de palabras clave y analisis de opinion.
- Investigacion en ASR de bajos recursos: base para experimentos de fine-tuning adicional, evaluacion de tecnicas de adaptacion o comparacion de sistemas en uzbeko.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del entrenamiento/validacion reportados en la model card de origen, medidos sobre el split de test de uzbeko de Common Voice 17.0:

| Metrica | Valor |
|---|---|
| WER (test uzbeko, Common Voice 17.0) | 33,6874 % |
| Validation loss final (paso 8000) | 0,3481 |
| Training loss final (paso 8000) | 0,2024 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (241,7 M de parametros) mas overhead de activaciones, en torno a 1,5-2 GB en total.
- En FP16/BF16: alrededor de 0,5 GB de pesos, con un total estimado de 1-1,5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo sin problema; tambien es viable en CPU con cuantizacion (por ejemplo, con `whisper.cpp` o `faster-whisper`).
- Opciones de despliegue: `transformers` (pipeline de ASR), vLLM no aplica (no es un LLM), llama.cpp/whisper.cpp, faster-whisper, Ollama no soporta Whisper de forma nativa, TGI no aplica. Los endpoints de Hugging Face son compatibles segun los metadatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER uzbeko | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobaMove/whisper-small-uzbek-ynv3 | 241,7 M | 30 s por ventana | 33,69 % (CV17) | Apache 2.0 | Hugging Face |
| openai/whisper-small (multilingue) | 241,7 M | 30 s por ventana | no disponible | Apache 2.0 | Hugging Face |
| Yorkinjon/whisper-small-uzbek-ynv3 (origen) | 241,7 M | 30 s por ventana | 33,69 % (CV17) | Apache 2.0 | Hugging Face |

El modelo es esencialmente identico en pesos al checkpoint de Yorkinjon; la unica diferencia es la redistribucion bajo la organizacion GlobaMove. Frente al `whisper-small` original de OpenAI, el ajuste fino en uzbeko deberia mejorar la transcripcion en ese idioma, aunque no se dispone de la cifra de WER del original para cuantificar la mejora.

## Limitaciones y advertencias

- WER del 33,69 % en uzbeko: un tercio de las palabras pueden contener errores, lo que limita su uso en escenarios que exijan transcripcion exacta sin revision humana.
- Riesgo de errores en nombres propios, fechas y numeros; la propia model card recomienda revisarlos contra la grabacion.
- Entrenado solo con Common Voice 17.0 en uzbeko: el dominio y la variabilidad de acentos o ruido de fondo pueden estar poco cubiertos.
- Ventana de audio de 30 segundos por segmento; audios mas largos requieren troceado y ensamblado externos.
- No es un modelo multilingue en la practica: esta ajustado para uzbeko y no se garantiza su rendimiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset Common Voice (CC0 en su mayoria, con terminos de uso propios) si se redistribuye.
- Es una redistribucion de pesos existentes; no hay evidencia de mejoras respecto al checkpoint original de Yorkinjon.
- Sin datos publicados de latencia, throughput ni cuantizaciones verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlobaMove/whisper-small-uzbek-ynv3
- Checkpoint original de Yorkinjon: https://huggingface.co/Yorkinjon/whisper-small-uzbek-ynv3/tree/4fd4d73e328007fa7c65a75435bba509255d79ac
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Organizacion GlobaMove: https://huggingface.co/GlobaMove
