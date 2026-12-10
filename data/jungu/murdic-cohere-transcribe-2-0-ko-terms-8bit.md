# JUNGU/murdic-cohere-transcribe-2.0-ko-terms-8bit

## Resumen

murdic-cohere-transcribe-2.0-ko-terms-8bit es un modelo de reconocimiento automatico del habla (ASR) en coreano, especializado en terminologia tecnica de IA y desarrollo de software. Lo publica el autor JUNGU bajo el paraguas del proyecto murdic, una aplicacion de dictado para macOS. Se construye mediante fine-tuning del modelo base CohereLabs/cohere-transcribe-2.0 (revision 48365bd), fusionando los pesos ajustados con el modelo original y convirtiendo el resultado a formato MLX con cuantizacion de 8 bits (afin, grupo de 64).

El problema que resuelve es concreto: los modelos ASR genericos cometen errores sistematicos con jerga tecnica en coreano (nombres de frameworks, siglas, terminos de IA). Este ajuste eleva la tasa de acierto en terminos de un 83,15% a un 98,27% sobre un conjunto de evaluacion propio de 463 terminos, a costa de una latencia media ligeramente superior (309,52 ms frente a 289,40 ms por frase en un Apple M5).

El modelo tiene 2.147.268.983 parametros y un repositorio de 2,6 GB. Esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-audio, lo que lo hace util para dictado local en macOS sin depender de la nube. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (modelo ASR de Cohere, arquitectura no detallada en la model card) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (afin, grupo de 64); formato MLX |
| Idiomas soportados | coreano (ko); solo se ha evaluado en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (8 bits) |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0, un modelo ASR identificado con la arquitectura cohere_asr_v2. La model card no detalla la estructura interna (transformer, encoder-decoder, atencion, etc.), por lo que ese dato no esta disponible. El proceso aplicado por el autor consiste en un fine-tuning sobre el modelo base, la fusion de los pesos ajustados con el modelo original y una conversion posterior a MLX 8 bits.

El conjunto de entrenamiento es pequeno y equilibrado: 1.766 frases de voz sintetica generada con Higgs TTS que contienen terminologia coreana de IA y desarrollo, 1.766 frases del corpus Zeroth-Korean (lectura en voz alta) y 1.766 frases de FLEURS ko. En total, 5.298 frases. No se incluyeron voces de usuarios reales en el entrenamiento. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado orientado a vocabulario.

## Capacidades

- Transcripcion de voz a texto en coreano, con soporte de modo de transcripcion limpia (`transcript_mode="clean"`).
- Reconocimiento reforzado de terminologia tecnica de IA y desarrollo de software en coreano.
- Entrada de audio a 16 kHz, canal unico, en formato float.
- Generacion de marcas de tiempo por palabra mediante `word_timestamps=True`, aunque el autor indica que no lo ha probado y que el repositorio no incluye la carpeta `alignment_tokenizer/`.
- Integracion con la aplicacion murdic para macOS (descarga y uso desde el menu de modelos).
- No se documentan capacidades de traduccion, diarizacion de hablantes, deteccion de idioma ni tool calling.

## Casos de uso

- Dictado tecnico en macOS: la aplicacion murdic usa este modelo para transcribir dictado de desarrolladores que mencionan frameworks, siglas y terminos de IA, reduciendo correcciones manuales gracias al 98,27% de acierto en terminos.
- Documentacion de reuniones de ingenieria en coreano: transcripcion local de conversaciones tecnicas donde abundan nombres de librerias y acronimos, sin enviar audio a servicios externos.
- Subtitulado de tutoriales y charlas de desarrollo: generacion de transcripciones de contenido educativo en coreano con vocabulario especializado.
- Notas de voz para investigacion: conversion de apuntes hablados sobre papers, modelos y metricas en texto revisable, aprovechando el refuerzo de terminos.
- Asistentes de voz locales para IDE o terminal: integracion del modelo en flujos de dictado de comandos y comentarios de codigo en coreano sobre Apple Silicon.
- Prototipado de pipelines ASR en MLX: uso como referencia de un modelo ASR cuantizado a 8 bits ejecutable en hardware Apple, util para comparar latencia y calidad frente al modelo base.
- Accesibilidad: dictado para usuarios con movilidad reducida que trabajan en entornos tecnicos en coreano, con procesamiento en el dispositivo.

## Benchmarks y rendimiento

Mediciones realizadas por el autor en MLX 8 bits, `transcript_mode="clean"`, sin pistas de terminos, salida antes del postprocesado de la app, Apple M5, 2026-12-10.

| Metrica | Este modelo | Cohere 2.0 8 bits original |
|---|---|---|
| Acierto en terminos (E3, 463 terminos) | 98,27% (455/463) | 83,15% |
| Terminos en voz real (54 terminos) | 50/54 | no publicado en la model card |
| CER en FLEURS ko val | 3,56% | no publicado en la model card |
| Tiempo medio por frase | 309,52 ms | 289,40 ms (medicion con carga distinta) |
| Repeticiones en salida | 0 en 1.318 frases | no disponible |

El conjunto E3 es una evaluacion propia de murdic con terminologia coreana de IA y desarrollo; sus frases no se usaron en el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR y no estan en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada: unos 2,4 GB para los pesos en 8 bits; el repositorio ocupa 2,6 GB.
- Hardware objetivo: Apple Silicon (el autor reporta mediciones en un Apple M5). No se documenta soporte para GPU NVIDIA.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior; no se ha verificado en otros hardware.
- Despliegue: libreria mlx-audio 0.6.10 o superior, mediante `mlx_audio.stt.load`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia: 309,52 ms de media por frase en Apple M5. No se publica throughput agregado ni consumo de memoria en ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| murdic-cohere-transcribe-2.0-ko-terms-8bit | 2.147.268.983 | no disponible | coreano | Apache 2.0 | MLX 8 bits |
| CohereLabs/cohere-transcribe-2.0 | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 | safetensors |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | multilingue | MIT (variantes abiertas) | safetensors, GGUF, MLX |

La comparacion cuantitativa con Whisper u otros modelos ASR no esta disponible en la informacion proporcionada. El unico contraste documentado es frente al modelo base Cohere 2.0 en 8 bits, con una mejora de 15,12 puntos porcentuales en acierto de terminos.

## Limitaciones y advertencias

- Solo se ha evaluado en coreano; el rendimiento en otros idiomas es desconocido.
- Diferencia de formato numerico: de 21 frases en las que el modelo original usa cifras arabigas o el signo `%`, en 11 este modelo emplea numerales en hangul.
- Las marcas de tiempo por palabra no se han probado y falta la carpeta `alignment_tokenizer/` en el repositorio.
- El entrenamiento uso exclusivamente voz sintetica y corpus de lectura; no se incluyeron voces reales de usuarios, lo que puede limitar la robustez ante acentos, ruido o habla espontanea.
- El conjunto de evaluacion E3 es propio del autor; no es un benchmark independiente ni replicado por terceros.
- Riesgo de alucinacion y repeticiones en audio de baja calidad: el autor reporta cero repeticiones en 1.318 frases, pero en condiciones controladas.
- El modelo esta empaquetado para MLX y Apple Silicon; no hay garantia de funcionamiento en otras plataformas sin conversion adicional.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben respetarse igualmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JUNGU/murdic-cohere-transcribe-2.0-ko-terms-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
