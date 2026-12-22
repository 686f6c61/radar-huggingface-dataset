# mouthfool/wav2vec2-xls-r-300m-english-phoneme-coreml

## Resumen

`wav2vec2-xls-r-300m-english-phoneme-coreml` es la conversion a Core ML (formato ML Program, precision fp16) del reconocedor de fonemas en ingles `mouthful/wav2vec2-xls-r-300m-english-phoneme`, desarrollado por el usuario mouthfool para el juego de pronunciacion Mouthful en iPhone. El modelo original parte de la arquitectura wav2vec2 XLS-R de 300 millones de parametros, afinada para reconocimiento de fonemas (phone recognition) mediante una cabeza CTC.

El objetivo de esta version es ejecutar la inferencia completamente en dispositivo (on-device) en hardware Apple, sin depender de red ni de servidores. El paquete compilado `model.mlmodelc` ocupa 602 MB y acepta entradas de audio de 2, 4, 6, 8 o 12 segundos a 16 kHz, devolviendo logits por frame (un frame cada 20 ms) que se decodifican con CTC.

Su relevancia es practica: demuestra un flujo de conversion de un modelo de reconocimiento fonetico a Core ML con verificacion de equivalencia numerica frente al modelo ONNX fp16 original, y documenta decisiones de despliegue concretas (uso de GPU frente a Neural Engine, gestion de padding, recorte de frames). No es un modelo de proposito general, sino un artefacto de despliegue para una aplicacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 XLS-R (transformer, encoder convolucional + capas transformer, cabeza CTC) |
| Parametros totales | 300 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 2, 4, 6, 8 o 12 s (n = 32000, 64000, 96000, 128000, 192000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (ML Program); el modelo base ONNX tambien en fp16 |
| Idiomas soportados | ingles (fonemas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`model.mlmodelc` compilado, ML Program, fp16); incluye `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 XLS-R: un extractor de caracteristicas convolucional sobre la forma de onda a 16 kHz seguido de un encoder transformer, con una cabeza de clasificacion CTC para emitir secuencias de fonemas. El modelo base `mouthful/wav2vec2-xls-r-300m-english-phoneme` es un fine-tuning de XLS-R 300M para reconocimiento de fonemas en ingles; la model card no detalla el dataset de fine-tuning, el numero de tokens de audio ni si hubo etapas adicionales de entrenamiento.

La innovacion de esta ficha es el proceso de conversion a Core ML: se exporta a ML Program en fp16 con `coremltools`, se compila a `model.mlmodelc` y se documenta el contrato de entrada/salida. La entrada `xm` es un tensor float32 de forma (1, 2, n): el canal 0 contiene la forma de onda normalizada a media cero y varianza unitaria, rellenada con ceros hasta n; el canal 1 es una mascara (1 para muestras reales, 0 para padding). La salida son logits de forma (1, n_frames, vocab), de los que deben conservarse los primeros `(len - 400) // 320 + 1` frames, con un frame cada 20 ms. El token `pad_token_id` de `config.json` actua como blank de CTC.

## Capacidades

- Reconocimiento de fonemas en ingles a partir de audio de 16 kHz.
- Clasificacion CTC por frame (un frame cada 20 ms) con logits por token del vocabulario definido en `vocab.json`.
- Procesamiento de clips de duracion fija (2, 4, 6, 8 o 12 s) con enmascarado de padding para clips mas cortos.
- Inferencia on-device en hardware Apple mediante Core ML (GPU recomendada).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No es un modelo multilingue: esta especializado en fonemas en ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Juego de pronunciacion en iPhone (Mouthful): el modelo evalua la pronunciacion del usuario comparando la secuencia de fonemas reconocida con la esperada, y emite un veredicto de aprobado/suspenso; la model card confirma que los veredictos coincidieron con el modelo ONNX fp16 en los 52 clips de prueba.
- Evaluacion de pronunciacion en aplicaciones de aprendizaje de idiomas: permite dar retroalimentacion fonetica por fonema sin enviar audio a la nube, lo que reduce latencia y preserva la privacidad.
- Transcripcion fonetica offline: conversion de audio en ingles a secuencias de fonemas para analisis linguistico o corpus foneticos en dispositivos Apple.
- Control por voz en aplicaciones iOS: reconocimiento de comandos cortos mediante comparacion de secuencias de fonemas, con clips de 2 a 4 segundos.
- Sistemas de accesibilidad: deteccion de palabras clave o comandos hablados en tiempo real en el dispositivo, con latencias de decenas de milisegundos.
- Investigacion en fonetica computacional: extraccion de alineamientos foneticos por frame (resolucion de 20 ms) para estudios de duracion y coarticulacion.
- Integracion en pipelines de evaluacion de calidad de audio: deteccion de errores de pronunciacion o de audio degradado comparando la salida CTC con transcripciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (como WER fonetico o PER) en la informacion disponible. La model card solo reporta datos de equivalencia y velocidad:

| Metrica | Valor |
|---|---|
| Equivalencia con ONNX fp16 | 0 flips en 52 clips de prueba; diferencia de score de 0,1 o menos en la mayoria; cambio mediano de score 0 |
| Latencia (iPhone 17, GPU, modelo coreano de mismo tamano de red) | ~22 / 42 / 54 / 75 / 101 ms para 2 / 4 / 6 / 8 / 12 s de audio |
| Penalizacion de Neural Engine | los logits cambian ~9 veces mas que en GPU (no usar ANE) |

## Requisitos de hardware

- VRAM/almacenamiento: el paquete compilado `model.mlmodelc` ocupa 602 MB; el repo completo, 0,6 GB.
- GPU recomendadas: hardware Apple con GPU (iPhone 17 medido en la model card); en Mac, GPU integrada de Apple Silicon.
- No se recomienda el Neural Engine: su aritmetica en media precision altera los logits unas 9 veces mas que la GPU.
- Cabe en dispositivos consumer Apple (iPhone, iPad, Mac con Apple Silicon); no esta pensado para GPU NVIDIA ni para despliegue en servidor.
- Opciones de despliegue: Core ML (`MLComputeUnitsCPUAndGPU`) en iOS/macOS; el modelo base puede ejecutarse con ONNX Runtime o frameworks de wav2vec2 (no detallado en la model card).
- Latencia estimada: entre 22 ms (2 s de audio) y 101 ms (12 s de audio) en iPhone 17 con GPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-xls-r-300m-english-phoneme-coreml | 300 M | audio de 2-12 s a 16 kHz | reconocimiento de fonemas en ingles (Core ML) | Apache 2.0 | Hugging Face (mouthfool) |
| mouthful/wav2vec2-xls-r-300m-english-phoneme | 300 M | audio a 16 kHz | reconocimiento de fonemas en ingles (modelo base) | Apache 2.0 | Hugging Face (mouthful) |
| wav2vec2 XLS-R 300M (original, facebook) | 300 M | audio a 16 kHz | representaciones auto-supervisadas multilingues | Apache 2.0 (segun el modelo original) | Hugging Face |

No se dispone de datos de rendimiento comparativos (PER/WER) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en fonemas en ingles; no es multilingue.
- Entrada restringida a duraciones fijas (2, 4, 6, 8 o 12 s) con padding y mascara; clips mas largos requieren segmentacion manual.
- La salida requiere recorte de frames (`(len - 400) // 320 + 1`) y decodificacion CTC; un uso incorrecto del padding o del blank produce transcripciones erroneas.
- No usar el Neural Engine: la precision fp16 del ANE degrada los logits (~9 veces mas que en GPU).
- Riesgo de alucinacion fonetica en audio ruidoso o con acentos no representados en el fine-tuning; no hay datos publicados de robustez.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados en la model card.
- Solo se ha validado la equivalencia con ONNX fp16 en 52 clips; no hay evaluacion a gran escala.
- El modelo es un artefacto de despliegue para una aplicacion concreta (Mouthful) y no una solucion general de ASR.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-xls-r-300m-english-phoneme-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-xls-r-300m-english-phoneme
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
