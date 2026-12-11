# GreenIO-On-Device/typhoon-asr-realtime-th-f8

## Resumen

Typhoon ASR Realtime TH F8 es un modelo de reconocimiento automatico del habla (ASR) en tailandes, desarrollado por GreenIO-On-Device como un ajuste fino del modelo scb10x/typhoon-asr-realtime. El modelo emplea una arquitectura FastConformer con decodificador RNNT (transducer), implementada sobre NVIDIA NeMo, y esta disenado especificamente para inferencia en dispositivos de borde (edge) con aceleracion NPU Qualcomm Hexagon, en concreto sobre la plataforma QCS6490. Se distribuye con cuantizacion A16W8, lo que reduce el peso del repositorio a unos 0,8 GB.

El problema que aborda es la transcripcion de voz en tiempo real en tailandes sobre hardware de bajas prestaciones y sin conectividad a la nube, un escenario habitual en asistentes de voz embebidos, comandos por voz y dispositivos IoT. Al estar ajustado sobre el corpus tailandes (FLEURS, LOTUSDIS y Porjai Thai voice dataset), el modelo esta especializado en un unico idioma, lo que limita su uso fuera del tailandes pero mejora la precision en el dominio objetivo.

Es relevante ahora porque demuestra el flujo completo de adaptacion de un modelo ASR de tamano moderado a un acelerador NPU de gama media mediante cuantizacion mixta A16W8, un patron cada vez mas comun para desplegar ASR local sin depender de servicios en la nube. La licencia CC-BY-SA 4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decodificador RNNT (transducer), NeMo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por chunk, no especificada) |
| Tipos de cuantizacion | A16W8 (activaciones 16 bits, pesos 8 bits) sobre NPU Qualcomm |
| Idiomas soportados | Tailandes (th) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | NeMo (repo de 0,8 GB); no se especifican GGUF/safetensors |

## Arquitectura y entrenamiento

El modelo parte de scb10x/typhoon-asr-realtime, un ASR basado en FastConformer con decodificador RNNT orientado a transcripcion en tiempo real. El ajuste fino realizado por GreenIO-On-Device se apoya en tres conjuntos de datos en tailandes: google/fleurs, nectec/LOTUSDIS y CMKL/Porjai-Thai-voice-dataset-central. No se detalla en la informacion disponible el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas.

La innovacion principal documentada es la adaptacion del modelo a la NPU Hexagon de Qualcomm mediante QNN y cuantizacion A16W8, lo que permite ejecutar el transducer en el dispositivo con un consumo de memoria reducido. No se especifican detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia mas alla de la cuantizacion para NPU.

## Capacidades

- Reconocimiento automatico del habla en tailandes, orientado a transcripcion en tiempo real.
- Arquitectura transducer (RNNT) adecuada para streaming y baja latencia.
- Ejecucion en dispositivos de borde con NPU Qualcomm Hexagon (QCS6490).
- Cuantizacion A16W8 para reducir huella de memoria y acelerar inferencia en NPU.
- Uso previsto en asistentes de voz y comandos por voz embebidos.
- Soporte de un unico idioma (tailandes); no se documenta multilingue.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Asistentes de voz embebidos en tailandes: el modelo transcribe comandos y consultas en tiempo real sobre la NPU del dispositivo, sin enviar audio a la nube, lo que reduce latencia y preserva la privacidad.
- Comandos por voz en dispositivos IoT: integracion en electrodomesticos o terminales industriales con QCS6490 para reconocer ordenes cortas en tailandes de forma local.
- Subtitulado en directo de reuniones o eventos en tailandes: el caracter de streaming del RNNT permite generar subtitulos con baja latencia sobre hardware de gama media.
- Transcripcion de notas de voz en aplicaciones moviles: procesamiento on-device de grabaciones cortas para dictado en tailandes sin conexion.
- Automatizacion de call centers locales: preprocesado de audio en el borde para filtrar o clasificar llamadas en tailandes antes de enviar texto a un backend.
- Accesibilidad para usuarios tailandeses: conversion de voz a texto en tiempo real en dispositivos de asistencia con recursos limitados.
- Kioscos y terminales de atencion al publico: reconocimiento de comandos hablados en tailandes en entornos con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,8 GB; la inferencia cuantizada A16W8 requiere un orden de magnitud similar en memoria del dispositivo.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon en plataforma QCS6490 (objetivo principal del ajuste).
- Cabe en GPU de consumo: no se documenta soporte CUDA; el modelo esta orientado a NPU Qualcomm.
- Opciones de despliegue: runtime NeMo y Qualcomm QNN; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no de ASR transducer).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Orientacion |
|---|---|---|---|---|
| Typhoon ASR Realtime TH F8 | FastConformer + RNNT | Tailandes | CC-BY-SA 4.0 | Edge / NPU Qualcomm |
| scb10x/typhoon-asr-realtime (base) | FastConformer + RNNT | Tailandes | no disponible | Servidor / general |
| Whisper (variantes) | Transformer encoder-decoder | Multilingue | MIT (variantes) | General / GPU |
| Otros ASR tailandeses | no disponible | Tailandes | no disponible | no disponible |

La comparativa con alternativas concretas de ASR tailandes para edge no esta disponible en la informacion proporcionada; los datos de parametros y rendimiento de los competidores no se detallan.

## Limitaciones y advertencias

- Modelo mono-idioma: solo reconoce tailandes; no se documenta soporte de otros idiomas.
- Especializado en dominio de voz y comandos; el rendimiento fuera de ese dominio (audio ruidoso, acentos no vistos) no esta documentado.
- Riesgo de errores de transcripcion y alucinacion en audio ambiguo o con ruido de fondo, inherente a los modelos transducer.
- Sesgos potenciales derivados de los corpus de entrenamiento (FLEURS, LOTUSDIS, Porjai), cuya composicion demografica no se detalla.
- Licencia CC-BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; revisar implicaciones para productos propietarios.
- Orientado a NPU Qualcomm QCS6490; el despliegue en otras plataformas requiere conversion y validacion adicionales.
- No se documentan requisitos de memoria, latencia ni limites de longitud de audio en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/typhoon-asr-realtime-th-f8
- Modelo base: https://huggingface.co/scb10x/typhoon-asr-realtime
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset LOTUSDIS: https://huggingface.co/datasets/nectec/LOTUSDIS
- Dataset Porjai Thai voice: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- NeMo (NVIDIA): https://github.com/NVIDIA/NeMo
- Qualcomm QNN: https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct
