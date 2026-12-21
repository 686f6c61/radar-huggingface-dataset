# mouthful/wav2vec2-large-lv60-german-phone-coreml

## Resumen

mouthful/wav2vec2-large-lv60-german-phone-coreml es una conversion a Core ML del reconocedor de fonemas aleman wav2vec2-large-lv60-german-phone, desarrollado por el usuario mouthful para el juego de pronunciacion Mouthful en iPhone. El modelo parte de wav2vec2-large-lv60 (arquitectura transformer de Facebook/Meta para representaciones de habla auto-supervisadas) afinado para clasificacion de fonemas en aleman y posteriormente exportado a Core ML en formato ML Program con precision fp16.

La relevancia de esta ficha radica en que ilustra el flujo completo de despliegue en dispositivo (on-device) de un modelo de reconocimiento fonetico: conversion directa desde el modelo Hugging Face a Core ML, compilacion a `model.mlmodelc` (602 MB) y ejecucion en la GPU del iPhone con latencias de 22 a 101 ms para clips de 2 a 12 segundos. El modelo no esta pensado para servidor sino para inferencia local en iOS, lo que lo hace interesante para aplicaciones de aprendizaje de idiomas y evaluacion de pronunciacion sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer), convertido a Core ML ML Program (fp16) |
| Parametros totales | no disponible (derivado de wav2vec2-large, tamano de repo 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 2, 4, 6, 8 o 12 s (32.000 a 192.000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (Core ML ML Program); no se documentan otras |
| Idiomas soportados | aleman (fonemas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`model.mlmodelc` compilado), mas `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo base es wav2vec2-large-lv60, un transformer encoder de wav2vec2 2.0 preentrenado de forma auto-supervisada sobre audio sin etiquetar y afinado despues para reconocimiento de fonemas en aleman (mouthful/wav2vec2-large-lv60-german-phone). La salida es una secuencia de logits por frame con decodificacion CTC: un frame cada 20 ms, y para una entrada de longitud n muestras se conservan los primeros `(len - 400) // 320 + 1` frames. El token de padding (`pad_token_id` en `config.json`) coincide con el blank de CTC.

La conversion a Core ML se realizo con `coremltools` en formato ML Program con precision fp16, sin reentrenamiento adicional. La entrada es un tensor `xm` de forma (1, 2, n): el canal 0 contiene la forma de onda a 16 kHz normalizada a media cero y varianza unitaria, rellenada con ceros hasta n; el canal 1 indica con 1 las muestras reales y con 0 el padding. n debe ser uno de 32000, 64000, 96000, 128000 o 192000. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento de fonemas en aleman a partir de audio de 16 kHz.
- Salida de logits por frame (cada 20 ms) compatible con decodificacion CTC.
- Procesamiento por lotes de longitud fija: 2, 4, 6, 8 o 12 segundos de audio con padding enmascarado mediante el segundo canal de entrada.
- Inferencia on-device en iOS mediante Core ML (ML Program, fp16).
- Ejecucion en GPU (`MLComputeUnitsCPUAndGPU`); el autor desaconseja el Neural Engine por perdida de precision.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones moviles de aprendizaje de aleman: el modelo convierte el audio del usuario en una secuencia de fonemas y permite comparar contra la transcripcion esperada para dar un veredicto de aprobado/suspenso, tal como hace el juego Mouthful.
- Correccion de pronunciacion sin conexion: al ejecutarse en la GPU del iPhone con latencias de 22 a 101 ms para clips de 2 a 12 s, es viable en escenarios sin red (aulas, viajes, modo avion).
- Feedback en tiempo casi real en interfaces de practica: la latencia de 22 ms para clips de 2 s permite ciclos de grabacion-evaluacion repetidos sin sensacion de espera.
- Clasificacion de fonemas para investigacion linguistica de campo: permite transcribir muestras de habla alemana en un dispositivo movil sin infraestructura de servidor.
- Filtrado previo en pipelines de reconocimiento de voz: al ser un modelo fonetico ligero, puede usarse como etapa de verificacion de calidad de audio antes de enviar a un ASR mayor.
- Prototipado rapido en iOS con Core ML: el paquete incluye `model.mlmodelc`, `vocab.json` y `config.json`, lo que simplifica la integracion en proyectos Xcode para validar ideas de producto.
- Evaluacion comparativa de precision fp16 en dispositivo: el autor reporta 0 discrepancias de veredicto frente al modelo ONNX fp16 en 594 clips de prueba, lo que lo hace util como referencia de validacion de conversiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER, PER) en la informacion disponible. El autor si reporta dos metricas propias:

| Metrica | Valor |
|---|---|
| Coincidencia de veredictos con ONNX fp16 (594 clips de prueba) | 594/594 (0 flips) |
| Cambio mediano de puntuacion frente a ONNX fp16 | 0 |
| Diferencia de puntuacion en la mayoria de clips | 0,1 o menos |
| Latencia en iPhone 17 (GPU, modelo coreano de mismo tamano) | 22 / 42 / 54 / 75 / 101 ms para 2 / 4 / 6 / 8 / 12 s de audio |
| Perdida de precision en Neural Engine | logits cambian aproximadamente 9 veces mas que en GPU |

## Requisitos de hardware

- Inferencia pensada para iPhone con GPU (MLComputeUnitsCPUAndGPU); el Neural Engine no se recomienda por degradacion de precision.
- Tamano del paquete compilado: 602 MB (`model.mlmodelc`), repo de 0,6 GB.
- No se documentan requisitos de VRAM para servidor ni despliegue en GPU de escritorio.
- No cabe en GPUs consumer convencionales en formato Core ML, ya que el formato es especifico de Apple; para uso en servidor habria que partir del modelo base en Hugging Face.
- Opciones de despliegue: Core ML en iOS/macOS. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia medida en iPhone 17: 22 ms (2 s de audio) a 101 ms (12 s de audio); throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-german-phone-coreml | no disponible (base wav2vec2-large) | audio de 2 a 12 s | 0 flips frente a ONNX fp16 en 594 clips; 22-101 ms en iPhone 17 | Apache 2.0 | Core ML, Hugging Face |
| mouthful/wav2vec2-large-lv60-german-phone | no disponible (base wav2vec2-large) | audio variable | referencia del modelo convertido | Apache 2.0 | Hugging Face (formato original) |
| wav2vec2-large-lv60 (base de Meta) | no disponible en la informacion | audio variable | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar con otros reconocedores de fonemas alemanes o con alternativas moviles como Whisper en Core ML.

## Limitaciones y advertencias

- El modelo esta especializado en aleman; no se documenta soporte para otros idiomas.
- La entrada debe ser audio a 16 kHz normalizado a media cero y varianza unitaria, con longitudes exactas de 2, 4, 6, 8 o 12 s; longitudes distintas requieren padding manual y enmascarado.
- El Neural Engine degrada la precision de los logits aproximadamente 9 veces mas que la GPU; usar `MLComputeUnitsCPUAndGPU`.
- El modelo es un reconocedor fonetico, no un ASR completo: no genera texto ni puntuacion.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un clasificador por frames CTC, el riesgo se limita a errores de etiquetado fonetico.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ruido, acentos o habla espontanea.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base wav2vec2-large-lv60.
- El artefacto es exclusivo de Core ML; no es portable a otros runtimes sin reconversion.
- Las metricas de latencia se midieron con un modelo coreano del mismo tamano de red, no con este modelo aleman.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-german-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-german-phone
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
