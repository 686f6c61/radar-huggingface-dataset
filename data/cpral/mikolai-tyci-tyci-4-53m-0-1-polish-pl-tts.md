# cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS

## Resumen

MikołAI Tyci Tyci 4.53M es un sintetizador de voz (text-to-speech) en polaco de tamano muy reducido, desarrollado por el usuario cpral. El modelo genera audio mono a 24 kHz con una unica voz llamada "Poziomka" y su red neuronal cuenta con 4 533 067 parametros, lo que lo situa en la categoria de modelos extremadamente ligeros, aptos para inferencia en CPU.

El sistema combina un frontend linguistico para el polaco que convierte texto en fonemas con una red que predice la duracion de cada fono y la prosodia, y que despues controla un sintetizador con rama armonica y rama de ruido. El texto largo se procesa oracion a oracion. La implementacion procede del proyecto de codigo abierto mikolai-tts-tyci.

Este lanzamiento corresponde al paso 100 000 del entrenamiento y se distribuye bajo licencia OpenMDW 1.1. Su interes practico reside en ofrecer sintesis de voz polaca con un coste computacional minimo, sin dependencia de GPUs, lo que facilita su integracion en aplicaciones locales y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis con frontend linguistico polaco (fonemas), prediccion de duracion y prosodia, y sintetizador con rama armonica y rama de ruido |
| Parametros totales | 4 533 067 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto oracion a oracion) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch) |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | inference.pt (PyTorch) |
| Frecuencia de muestreo | 24 kHz, mono |
| Voces | 1 (Poziomka) |
| Checkpoint | paso 100 000 |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseno en dos etapas. Un frontend especifico para el polaco transforma el texto en fonemas; a continuacion, una red neuronal predice la duracion de cada fono y la prosodia, y finalmente un sintetizador con rama armonica y rama de ruido genera la forma de onda a 24 kHz. El texto de entrada se segmenta en oraciones para su procesamiento.

El entrenamiento se realizo sobre voz sintetica polaca generada por VoxCPM2. De un conjunto inicial de 100 000 clips, el alineamiento texto-audio acepto 87 777 clips, equivalentes a 206,5 horas. El entrenamiento uso ocho GPU con promediado de pesos cada 50 pasos locales. Entre los pasos 22 000 y 40 000, la mitad de las locuciones emplearon prosodia registrada; desde el paso 60 000 el coeficiente de gradiente adversarial se fijo en 6; y a partir del paso 76 000 el presupuesto por GPU fue de 4500 frames y un maximo de 16 locuciones con tasa de aprendizaje constante de 0,0003.

## Capacidades

- Sintesis de voz en polaco a partir de texto escrito.
- Generacion de audio mono a 24 kHz.
- Voz unica ("Poziomka") con control de semilla para reproducibilidad.
- Prediccion de duracion de fonemas y prosodia integrada en el pipeline.
- Procesamiento de textos largos mediante lectura oracion a oracion.
- Inferencia en CPU (el ejemplo de la model card carga el modelo con device="cpu").
- No dispone de tool calling, capacidades de agente, vision ni audio de entrada.
- No es multilingue: solo soporta polaco.

## Casos de uso

- Lectura de articulos y documentos en polaco: el modelo segmenta el texto en oraciones y genera audio de forma secuencial, adecuado para convertir boletines o noticias en locuciones.
- Audiolibros y relatos: la model card incluye ejemplos de narraciones largas (relatos de Wattpad), lo que demuestra su uso para leer ficcion por capitulos.
- Sistemas de respuesta por voz en polaco: integrable en asistentes o contestadores que necesiten una voz sintetica local sin coste de GPU.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles, dado su bajo consumo de recursos.
- Pruebas y prototipado de TTS: al ser un modelo de 4,53 M de parametros, sirve como base ligera para experimentar con prosodia y fonetica polaca.
- Generacion de avisos automatizados: mensajes de recordatorio, confirmacion de citas o notificaciones telefonicas en polaco, como ilustra el ejemplo de la model card sobre una cita de peluqueria.
- Aplicaciones embebidas o sin conexion: su tamano reducido permite ejecutarlo en dispositivos con recursos limitados donde no cabe un modelo TTS mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo esta pensado para ejecutarse en CPU (el ejemplo oficial usa device="cpu").
- GPU recomendadas: no se especifican; al tratarse de 4,53 M de parametros, cualquier GPU moderna es sobradamente suficiente.
- Cabe en cualquier GPU de consumo e incluso en CPU y dispositivos de bajos recursos.
- Opciones de despliegue: paquete Python del proyecto mikolai-tts-tyci (pip install desde GitHub) junto con huggingface_hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud del texto, que se procesa por oraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MikołAI Tyci Tyci 4.53M | 4 533 067 | no disponible (por oraciones) | polaco | OpenMDW 1.1 | PyTorch (.pt) |
| Alternativas TTS ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas oficiales con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta polaco; no es un modelo multilingue.
- Una unica voz ("Poziomka"); no hay variedad de hablantes.
- Entrenado sobre voz sintetica generada por VoxCPM2, por lo que puede heredar artefactos o sesgos acusticos del generador.
- Riesgo de pronunciacion incorrecta en palabras extranas, siglas o nombres propios no cubiertos por el frontend fonetico.
- El procesamiento oracion a oracion puede producir discontinuidades de prosodia entre oraciones.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.
- Licencia OpenMDW 1.1: conviene revisar sus terminos antes de un uso comercial.
- No apto para tareas de generacion de texto, razonamiento, codigo ni vision.

## Enlaces

- Hugging Face: https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS
- Repositorio del proyecto: https://github.com/adamo1139/mikolai-tts-tyci
- Licencia OpenMDW 1.1: https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS/blob/main/LICENSE
- Muestras de audio: https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.1-Polish-PL-TTS/tree/main/probki
