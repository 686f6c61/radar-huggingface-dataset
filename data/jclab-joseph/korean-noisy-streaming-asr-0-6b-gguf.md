# jclab-joseph/korean-noisy-streaming-asr-0.6b-gguf

## Resumen

Korean Noisy Streaming ASR 0.6B GGUF es una conversion no oficial a formato GGUF del modelo TARARARAK/korean-noisy-streaming-asr-0.6b, realizada por el usuario jclab-joseph para que pueda ejecutarse en transcribe.cpp. El modelo original es un sistema de reconocimiento automatico del habla (ASR) en coreano, disenado para funcionar en modo streaming y ser robusto frente a ruido, con aproximadamente 638 millones de parametros. Deriva a su vez de nvidia/nemotron-3.5-asr-streaming-0.6b.

La relevancia de esta ficha reside en que permite desplegar un ASR coreano de 0.6B en CPU mediante transcribe.cpp sin necesidad de GPU, algo util para aplicaciones de transcripcion en tiempo real en entornos con recursos limitados. El repositorio ocupa 0.8 GB e incluye unicamente una cuantizacion Q8_0 de 751 MB.

Es importante senalar que esta es una conversion de formato: no se ha reentrenado ni ajustado el modelo, y el autor de la conversion remite a la model card original para usos y benchmarks. La licencia es OpenMDW-1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de nvidia/nemotron-3.5-asr-streaming-0.6b; arquitectura concreta no especificada en la informacion disponible) |
| Parametros totales | 637.991.968 (~0.64B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | coreano (ko) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que el modelo base TARARARAK/korean-noisy-streaming-asr-0.6b deriva de nvidia/nemotron-3.5-asr-streaming-0.6b, un modelo de ASR en streaming de 0.6B parametros. Esta conversion GGUF no introduce cambios arquitectonicos: solo transforma los pesos al formato GGUF para su uso en transcribe.cpp.

Segun la model card original citada, el entrenamiento utilizo datos de AI Hub: el conjunto «소음 환경 음성인식 데이터» (datos de reconocimiento de voz en entornos ruidosos, identificador 568) y «한국어 음성» (KsponSpeech, identificador 123), con financiacion del Ministerio de Ciencia y TIC de Corea del Sur a traves de la NIA. Para la sintesis de ruido se emplearon los corpus DEMAND y MUSAN (CC BY 4.0). No se dispone de informacion sobre el numero de tokens, composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en coreano en modo streaming.
- Robustez frente a ruido: el modelo esta entrenado especificamente para entornos ruidosos, con datos de AI Hub y ruido sintetizado con DEMAND y MUSAN.
- Ejecucion en CPU mediante transcribe.cpp (verificado con la version 0.6.0).
- Transcripcion de audio en formato de flujo continuo, apta para aplicaciones en tiempo real.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, tool calling ni procesamiento multimodal.

## Casos de uso

- Transcripcion en tiempo real en dispositivos sin GPU: el modelo corre en CPU con transcribe.cpp, por lo que puede integrarse en aplicaciones de escritorio o servidores modestos para transcripcion continua de audio coreano.
- Subtitulado en directo de contenido en coreano: el modo streaming permite emitir texto parcial conforme llega el audio, adecuado para subtitulos en vivo con latencia baja.
- Asistentes de voz para entornos ruidosos: el entrenamiento especifico con ruido lo hace apto para captacion de voz en oficinas, call centers o espacios con ruido de fondo.
- Notas de reunion en coreano: transcripcion de reuniones grabadas o en directo, aprovechando la tolerancia al ruido de multiples hablantes (babble).
- Automatizacion de atencion al cliente telefonica: conversion de llamadas en coreano a texto para su posterior analisis o enrutado.
- Investigacion en ASR robusto: como punto de partida o linea base para experimentos con modelos de 0.6B en coreano, al estar disponible en GGUF y con licencia OpenMDW-1.1.
- Integracion en pipelines de transcripcion por lotes: procesamiento de archivos de audio en CPU en entornos donde no hay GPU disponible, con un unico archivo Q8_0 de 751 MB.

## Benchmarks y rendimiento

Los unicos datos disponibles son las comprobaciones rapidas realizadas por el autor de la conversion en CPU con transcribe.cpp 0.6.0, que no son comparables con los resultados de la model card original:

| Prueba | Conjunto | CER |
|---|---|---|
| Coreano limpio (sin ruido) | 43 utterances de FLEURS coreano | 5.1% |
| Ruido babble a SNR 5 dB | 32 utterances | 9.8% |

El autor advierte explicitamente que estas pruebas son una comprobacion sanity de la conversion y que no se han medido grabaciones de entornos ruidosos reales. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo Q8_0 ocupa 751 MB y puede cargarse en memoria RAM en CPU.
- GPU recomendadas: ninguna imprescindible; funciona en CPU. Para aceleracion opcional se podria usar cualquier GPU, aunque no se documenta soporte GPU especifico en transcribe.cpp.
- Cabe en cualquier equipo consumer: al ejecutarse en CPU y ocupar menos de 1 GB, es apto para portatiles, Raspberry Pi o servidores sin GPU.
- Opciones de despliegue: transcribe.cpp (verificado en version 0.6.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato GGUF especifico para transcribe.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (jclab-joseph/korean-noisy-streaming-asr-0.6b-gguf) | ~0.64B | no disponible | coreano | OpenMDW-1.1 | GGUF | Hub (0 descargas) |
| TARARARAK/korean-noisy-streaming-asr-0.6b | ~0.64B | no disponible | coreano | no disponible en esta ficha | no disponible | Hub (modelo base) |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0.6B | no disponible | no disponible | no disponible | no disponible | Hub (origen de la cadena) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: el autor de la conversion no es el autor del modelo; el rendimiento debe validarse contra la model card original.
- Solo un tipo de cuantizacion (Q8_0): no hay variantes mas ligeras (Q4, Q5) ni mayor precision (FP16) en este repositorio.
- Pruebas insuficientes: los unicos datos de rendimiento provienen de 43 utterances limpios y 32 con ruido sintetico; no hay evaluacion en ruido real.
- Cobertura linguistica limitada al coreano: no soporta otros idiomas.
- Contexto: no se especifica la longitud maxima de audio o contexto, lo que dificulta planificar ventanas de transcripcion.
- Riesgo de alucinacion y errores de transcripcion: como todo ASR, puede producir sustituciones o incoherencias, especialmente con ruido o hablantes no vistos.
- Licencia OpenMDW-1.1: es necesario revisar los terminos concretos para uso comercial y atribucion (incluye requisitos de NOTICE y trazas a AI Hub, DEMAND y MUSAN).
- Repositorio sin descargas ni likes: no hay evidencia comunitaria de uso en produccion.
- Formato especifico: los pesos GGUF estan preparados para transcribe.cpp, no para motores ASR habituales (Whisper.cpp, vLLM, etc.).

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/jclab-joseph/korean-noisy-streaming-asr-0.6b-gguf
- Modelo base: https://huggingface.co/TARARARAK/korean-noisy-streaming-asr-0.6b
- Modelo origen (NVIDIA): https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- AI Hub: https://aihub.or.kr
- Licencia OpenMDW-1.1: archivo LICENSE en el repositorio del modelo
