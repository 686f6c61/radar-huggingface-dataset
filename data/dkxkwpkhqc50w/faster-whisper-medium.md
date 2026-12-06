# dkXKwPKhQc50W/faster-whisper-medium

## Resumen

Este repositorio contiene la conversion del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-medium` al formato de CTranslate2, un motor de inferencia optimizado para CPU y GPU que reduce el consumo de memoria y acelera la decodificacion respecto a la implementacion original de PyTorch. El autor del repositorio es el usuario `dkXKwPKhQc50W`, que actua como empaquetador del modelo original desarrollado por OpenAI; no se trata por tanto de un modelo nuevo, sino de una distribucion lista para usar con `faster-whisper` y otras herramientas basadas en CTranslate2.

Whisper medium es un transformer encoder-decoder de tipo seq2seq entrenado para transcripcion y traduccion de voz, con aproximadamente 769 millones de parametros. El modelo original se entreno sobre 680.000 horas de audio con supervision debil y soporta mas de 90 idiomas, lo que lo convierte en una opcion muy extendida para pipelines de transcripcion multilingue. Esta version concreta pesa unos 1,5 GB en el repositorio y se distribuye con pesos en FP16.

La relevancia de esta conversion radica en el rendimiento en produccion: CTranslate2 aplica cuantizacion y optimizaciones de kernels que permiten ejecutar Whisper medium en CPU con latencias razonables y en GPU consumer con menor huella de VRAM que la version nativa. La licencia MIT del modelo original se mantiene en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) de tipo Whisper |
| Parametros totales | ~769 millones (modelo original whisper-medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (Whisper procesa audio en fragmentos de 30 s) |
| Tipos de cuantizacion | pesos almacenados en FP16; CTranslate2 permite cambiar el tipo en carga (`compute_type`): float32, float16, int8, int8_float16, int8_float32 |
| Idiomas soportados | mas de 90 idiomas, entre ellos en, es, zh, de, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido); pesos en FP16; el original esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper medium: un encoder transformer que procesa espectrogramas mel de 80 canales sobre ventanas de 30 segundos, y un decoder autorregresivo que genera tokens de texto condicionados por el audio y por tokens especiales de idioma y tarea (transcripcion o traduccion). El modelo original se entreno con 680.000 horas de audio multilingue y multitarea recopiladas por OpenAI, con supervision debil a partir de transcripciones existentes, sin RLHF ni DPO posteriores documentados en la informacion disponible.

La conversion a CTranslate2 se realizo con `ct2-transformers-converter` aplicando cuantizacion `float16` y copiando el `tokenizer.json`. CTranslate2 introduce optimizaciones como la fusion de operaciones, el uso de kernels eficientes y la posibilidad de decodificacion con cuantizacion int8, lo que reduce el uso de memoria y acelera la inferencia respecto a PyTorch. No se documentan innovaciones adicionales de decodificacion especulativa en esta conversion.

## Capacidades

- Transcripcion automatica del habla (ASR) en mas de 90 idiomas, con deteccion automatica del idioma de entrada.
- Traduccion de voz a texto: transcribe audio en un idioma y genera la salida en ingles (tarea de traduccion de Whisper).
- Segmentacion temporal con marcas de inicio y fin por segmento, util para subtitulado y alineacion.
- Manejo de audio con ruido moderado y distintos acentos, gracias al entrenamiento masivo del modelo original.
- Integracion con `faster-whisper` mediante la API `WhisperModel`, con soporte de `compute_type` para ajustar precision y memoria.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo; su unica modalidad de salida es texto.

## Casos de uso

- Subtitulado automatico de video: el modelo genera segmentos con marcas temporales (`segment.start`, `segment.end`) que se pueden exportar directamente a formatos SRT o VTT para plataformas de video.
- Transcripcion de reuniones y actas: con audio de hasta 30 segundos por ventana y procesamiento por segmentos, se puede transcribir una reunion completa encadenando fragmentos y conservando la estructura temporal.
- Atencion al cliente con analitica de voz: transcripcion de llamadas grabadas para su posterior analisis de sentimiento o busqueda, aprovechando el soporte multilingue para mercados con varios idiomas.
- Generacion de subtitulos multilingues: la tarea de traduccion de Whisper permite transcribir audio en espanol y emitir texto en ingles, o combinar con traduccion posterior para otros idiomas.
- Accesibilidad: conversion de contenido hablado (podcasts, clases, videos) a texto para personas con discapacidad auditiva, con despliegue en CPU mediante cuantizacion int8.
- Investigacion en lingüistica computacional: transcripcion de corpus orales en decenas de idiomas, incluidos idiomas de bajos recursos cubiertos por Whisper, para estudios comparativos.
- Pipelines de voz en produccion: integracion en servicios de transcripcion bajo demanda usando CTranslate2 en servidores sin GPU, con `compute_type="int8"` para reducir requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion concreta. El modelo original `openai/whisper-medium` reporta en su model card tasas de error (WER) por idioma, pero esos datos no se incluyen en la informacion proporcionada y no se reproducen aqui para no inventar cifras.

## Requisitos de hardware

- VRAM estimada: en FP16, aproximadamente 1,5-2 GB para los pesos; con `compute_type="int8"` la huella baja a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 funcionan sin problema. La ganancia con GPUs de gama alta es de latencia, no de capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en iGPU con cuantizacion int8.
- Despliegue: `faster-whisper` (recomendado), CTranslate2 directamente, y servidores basados en CTranslate2. Tambien existen conversiones equivalentes para llama.cpp/Ollama, pero esta version concreta esta pensada para CTranslate2.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del `compute_type` elegido. En CPU con int8 suele ser viable para transcripcion por lotes; en GPU la latencia por segmento de 30 s es baja, aunque no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-whisper-medium (este) | ~769 M | 30 s por ventana | >90 | MIT | CTranslate2 |
| openai/whisper-medium (original) | ~769 M | 30 s por ventana | >90 | MIT | PyTorch / safetensors |
| openai/whisper-small | ~244 M | 30 s por ventana | >90 | MIT | PyTorch / safetensors |
| openai/whisper-large-v3 | ~1.550 M | 30 s por ventana | >90 | MIT | PyTorch / safetensors |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de esta conversion frente a alternativas de otros desarrolladores (por ejemplo, modelos ASR de Meta o NVIDIA) en la informacion proporcionada. Frente a whisper-small, este modelo ofrece mayor precision a costa de mas parametros; frente a whisper-large-v3, es mas ligero y adecuado para despliegues con recursos limitados.

## Limitaciones y advertencias

- Riesgo de alucinacion: Whisper puede generar texto que no corresponde al audio, especialmente en silencios, musica o audio de baja calidad; se recomienda usar deteccion de actividad vocal (VAD) y revisar salidas.
- Sesgos: el entrenamiento con supervision debil puede introducir sesgos de dominio (acentos, genero, edad) y peor rendimiento en idiomas de bajos recursos.
- Ventana de audio fija de 30 segundos: audios mas largos requieren segmentacion, lo que puede romper palabras en los cortes si no se gestiona con solapamiento.
- Idioma: aunque soporta mas de 90 idiomas, la calidad varia mucho; el rendimiento en espanol es bueno pero no equivalente al de ingles.
- Licencia MIT: permite uso comercial y modificacion, pero se debe conservar el aviso de copyright; el autor de esta conversion no ofrece garantias.
- Produccion: no es un modelo de razonamiento ni de dialogo; no debe usarse para tareas de comprension semantica o generacion libre. La cuantizacion int8 puede degradar ligeramente la precision frente a FP16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dkXKwPKhQc50W/faster-whisper-medium
- Modelo original: https://huggingface.co/openai/whisper-medium
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/systran/faster-whisper
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
