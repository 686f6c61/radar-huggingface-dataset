# MagmaStudios/VERO-Voice

## Resumen

VERO-Voice es un modelo de texto a voz (TTS) en espanol e ingles desarrollado por Magma Studios (Angelo Fontela) mediante un ajuste fino con LoRA sobre ResembleAI/chatterbox, un TTS multilingue de aproximadamente 0,5B parametros. El modelo no se entrena desde cero: hereda el decodificador de voz y el codificador de hablante de la base y aprende, mediante el adaptador LoRA, el fraseo, las pausas y la respiracion caracteristicas de dos voces propias (una en espanol, una en ingles).

El objetivo es ofrecer un TTS conversacional con prosodia natural para respuestas cortas, integrado como motor de la pestana de voz de la aplicacion VERO 3.0 MODELS. Su relevancia practica esta en que se puede ejecutar en hardware modesto (el ajuste se hizo en una unica T4 de 15 GB en unos 55 minutos) y se distribuye con licencia MIT, lo que facilita su uso comercial y su integracion en pipelines de sintesis de voz.

El repositorio ocupa 2,2 GB e incluye los pesos del T3 con el LoRA fusionado en fp16, el decodificador y el codificador de la base, dos ficheros de condicionamiento por hablante (uno por idioma), las grabaciones de referencia y muestras verificadas. El modelo esta pensado para frases cortas y no incorpora capacidades de clonacion de voz orientadas a suplantar personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en ResembleAI/chatterbox (T3 multilingue) con adaptador LoRA fusionado |
| Parametros totales | ~0,5B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (orientado a frases cortas, <30 s de audio) |
| Tipos de cuantizacion | fp16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | espanol e ingles (entrenados); otras lenguas de la base no afinadas |
| Licencia | MIT |
| Formato de pesos | safetensors (`t3_mtl23ls_v2.safetensors`) y `.pt` (`s3gen.pt`, `ve.pt`, `conds_es.pt`, `conds_en.pt`) |

## Arquitectura y entrenamiento

El modelo parte de ResembleAI/chatterbox, un sistema TTS multilingue de unos 0,5B parametros cuyo componente T3 gestiona 23 idiomas. Sobre ese T3 se aplico un LoRA con r=16 y alpha=32 sobre todas las proyecciones (210 capas fusionadas), con condicionamiento por hablante. El entrenamiento consistio en 2.400 pasos con batch efectivo de 8, learning rate 1e-4 con warmup y decaimiento coseno, en precision fp16, sobre una unica NVIDIA T4 de 15 GB durante aproximadamente 55 minutos.

Los datos de entrenamiento son 2.101 clips que suman 4,1 horas de audio real: 2,6 horas en espanol procedentes de VoxPopuli (CC0) y 1,5 horas en ingles de LibriTTS-R (CC-BY 4.0). El decodificador de voz y el codificador de hablante se mantienen congelados de la base; el LoRA aprende el fraseo, las pausas y la respiracion. El timbre concreto de cada voz proviene de las referencias `conds_es.pt` y `conds_en.pt`, que incluyen un prompt de 6 segundos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en espanol e ingles con prosodia conversacional: pausas, respiraciones y fraseo natural.
- Dos voces propias listas para usar, una por idioma, definidas por ficheros de condicionamiento (`conds_es.pt`, `conds_en.pt`).
- Control de expresividad indirecto a traves de la puntuacion del texto (comas, puntos, signos de interrogacion y exclamacion).
- Generacion de audio para respuestas cortas, orientada a dialogos conversacionales.
- Integracion en la aplicacion VERO 3.0 MODELS mediante carga local (`from_local()`).
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes conversacionales de voz: el modelo genera respuestas habladas breves con pausas naturales, adecuado para turnos de dialogo cortos donde la prosodia importa mas que la duracion.
- Lectura de respuestas en aplicaciones de chat o agentes: al integrarse con un LLM que produzca texto corto, VERO-Voice sintetiza la salida en espanol o ingles con cadencia humana.
- Audiolibros y narracion de fragmentos cortos: util para parrafos o secciones breves, dado que las frases de mas de 30 segundos pueden perder el final.
- Locucion para contenido educativo o divulgativo: permite generar explicaciones habladas en dos idiomas con una sola infraestructura.
- Accesibilidad: conversion de texto a voz para interfaces que necesiten lectura en voz alta en espanol e ingles.
- Prototipado rapido de productos de voz: su licencia MIT y su bajo requisito de hardware (cabe en una T4) permiten desplegar un TTS funcional sin entrenamiento desde cero.
- Demos y pruebas de concepto en entornos con GPU consumer: al estar en fp16 y ~0,5B parametros, se puede ejecutar en GPUs de gama media para validar experiencias de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un fichero `verification.json` con duracion, RMS, tiempo de generacion y transcripcion automatica de las muestras, pero no se proporcionan cifras comparativas de metricas estandar (MOS, WER, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el ajuste se realizo en una T4 de 15 GB; los pesos en fp16 de un modelo de ~0,5B mas el decodificador y el codificador caben holgadamente en GPUs consumer con 8-16 GB, aunque no se documenta una cifra exacta de VRAM en inferencia.
- GPU recomendadas: NVIDIA T4 (validada durante el entrenamiento), asi como A100, H100 o RTX 4090 para mayor throughput; GPUs consumer de gama media son suficientes para uso individual.
- Cabe en GPU consumer: si, segun el hardware usado en el entrenamiento (T4 de 15 GB) y el tamano del modelo.
- Opciones de despliegue: la model card muestra uso mediante la libreria `chatterbox` (`ChatterboxMultilingualTTS.from_pretrained`) y carga local con `from_local()`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El unico dato temporal es el entrenamiento (~55 min en T4), no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto / uso | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Voice (MagmaStudios) | ~0,5B (base) + LoRA | es, en | MIT | TTS conversacional, frases cortas | Hugging Face |
| ResembleAI/chatterbox | ~0,5B | 23 idiomas (T3) | MIT | TTS multilingue base | Hugging Face |
| Otros TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con su modelo base, ResembleAI/chatterbox: VERO-Voice anade un LoRA afinado en espanol e ingles con dos voces propias, pero restringe el uso a esos dos idiomas y a frases cortas. No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Frases de mas de 30 segundos pueden perder el final; el modelo esta disenado para respuestas cortas.
- Numeros, siglas y nombres propios poco frecuentes pueden pronunciarse de forma irregular; se recomienda escribirlos tal como se pronuncian.
- No imita emociones a la carta; la expresividad depende de la puntuacion del texto de entrada.
- No es un sistema de clonacion de voz para suplantar personas; el autor pide respetar los derechos de las voces grabadas.
- Otras lenguas distintas del espanol e ingles, aunque presentes en la base, no fueron entrenadas y pueden sonar peor.
- Riesgo de alucinacion en el sentido de prosodia o pronunciacion incorrecta en textos atipicos; no se documentan sesgos especificos.
- Licencia MIT, lo que permite uso comercial, pero los datos de entrenamiento (VoxPopuli CC0, LibriTTS-R CC-BY 4.0) imponen obligaciones de atribucion sobre las fuentes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; su validacion externa es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Voice
- Dataset de entrenamiento: https://huggingface.co/datasets/MagmaStudios/VERO-Voice-Dataset
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Demo / aplicacion: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- VoxPopuli (datos espanol, CC0): no disponible en la informacion proporcionada
- LibriTTS-R / LibriSpeech (datos ingles, CC-BY 4.0): no disponible en la informacion proporcionada
