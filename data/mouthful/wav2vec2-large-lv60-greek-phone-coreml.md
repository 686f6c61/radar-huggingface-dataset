# mouthful/wav2vec2-large-lv60-greek-phone-coreml

## Resumen

`mouthful/wav2vec2-large-lv60-greek-phone-coreml` es la conversion a Core ML (ML Program, precision fp16) del modelo de reconocimiento de fonemas en griego `mouthful/wav2vec2-large-lv60-greek-phone`, basado en la arquitectura wav2vec2-large de Facebook/Meta (variante lv60). El autor, `mouthful`, lo publica para su juego de pronunciacion en iPhone, de modo que la inferencia se ejecute en el dispositivo sin depender de la nube.

El modelo recibe audio a 16 kHz (normalizado a media cero y varianza unitaria) empaquetado en un tensor de dos canales con una mascara de relleno, y devuelve logits por fotograma listos para decodificacion CTC. El paquete Core ML compilado ocupa 602 MB y se distribuye con vocabulario y configuracion auxiliares.

Su relevancia es practica: demuestra un flujo completo de exportacion de un modelo wav2vec2 de reconocimiento fonetico a Core ML con cuantizacion fp16, con validacion de paridad numerica frente a la version ONNX fp16 y con tiempos de inferencia medidos en hardware Apple. Es un modelo de nicho (fonemas griegos, uso en un juego concreto) y no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer sobre representaciones convolucionales de audio), variante lv60 |
| Parametros totales | no disponible (la arquitectura wav2vec2-large ronda los 300 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de texto; ventana de audio de 2, 4, 6, 8 o 12 s (32000, 64000, 96000, 128000 o 192000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (Core ML ML Program); el modelo base dispone de versiones ONNX fp16 segun la model card |
| Idiomas soportados | griego (reconocimiento de fonemas); no se detallan otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (`model.mlmodelc` compilado, ML Program, fp16), mas `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo base es un wav2vec2-large-lv60 afinado para reconocimiento de fonemas en griego. wav2vec2 combina un extractor convolucional de caracteristicas sobre la forma de onda con un transformer que produce representaciones contextuales por fotograma; la salida se entrena con perdida CTC, de ahi que la model card indique que `pad_token_id` en `config.json` corresponde al token blank de CTC.

La conversion a Core ML se realizo con `coremltools` en formato ML Program y precision fp16. El modelo toma un tensor `xm` de forma (1, 2, n) en float32: el canal 0 contiene la forma de onda a 16 kHz normalizada a media cero y varianza unitaria, rellenada con ceros hasta `n`; el canal 1 vale 1 en las muestras reales y 0 en el relleno. La salida son logits de forma (1, n_frames, vocab), con un fotograma cada 20 ms; deben conservarse los primeros `(len - 400) // 320 + 1` fotogramas. La model card recomienda ejecutar en GPU (`MLComputeUnitsCPUAndGPU`) y evitar el Neural Engine, porque su aritmetica de media precision altera los logits aproximadamente nueve veces mas.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens o horas de audio, ni sobre si hubo ajuste fino supervisado adicional o tecnicas de regularizacion.

## Capacidades

- Reconocimiento de fonemas en griego a partir de audio a 16 kHz, con salida de logits por fotograma (20 ms) para decodificacion CTC.
- Procesamiento por lotes de un unico audio con ventanas de duracion fija (2, 4, 6, 8 o 12 s) mediante relleno con mascara.
- Inferencia en dispositivo en Core ML, con ejecucion en GPU y sin dependencia de red.
- No es un modelo de generacion de texto, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues mas alla del griego.
- La paridad funcional declarada es con el modelo ONNX fp16: las decisiones de aprobado/suspenso del juego coincidieron en los 534 clips de prueba (0 discrepancias; diferencias de puntuacion de 0,1 o menos en la mayoria, mediana de cambio 0).

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones moviles: el modelo devuelve logits de fonemas por fotograma que, tras decodificacion CTC, permiten comparar la secuencia reconocida con la esperada y generar una puntuacion de pronunciacion en el propio iPhone, sin enviar audio a un servidor.
- Juegos educativos de idiomas: integracion directa en Xcode como `model.mlmodelc` de 602 MB, con ventanas de 2 a 12 s que cubren desde palabras sueltas hasta frases completas.
- Aplicaciones sin conectividad: el procesamiento local evita latencia de red y problemas de privacidad al no salir el audio del dispositivo.
- Transcripcion fonetica de material didactico de griego: conversion de grabaciones de clase a una secuencia de fonemas util para generar ejercicios o subtitulos foneticos.
- Investigacion en fonetica computacional: uso del modelo como extractor de probabilidades foneticas por fotograma para analisis de alineamiento o de errores de pronunciacion.
- Prototipado de pipelines de voz en Apple Silicon: sirve como referencia de exportacion wav2vec2 a Core ML con fp16 y de las precauciones necesarias con el Neural Engine.
- Herramientas de accesibilidad para hablantes de griego: reconocimiento de comandos o palabras clave mediante coincidencia de secuencias foneticas, con coste de computo bajo en GPU del telefono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (por ejemplo, tasas de error de fonemas sobre corpus publicos) en la informacion disponible. Los unicos datos de rendimiento son:

| Metrica | Valor |
|---|---|
| Paridad con ONNX fp16 (juego aprobado/suspenso) | 534/534 clips coincidentes, 0 discrepancias |
| Diferencia de puntuacion frente a ONNX fp16 | 0,1 o menos en la mayoria; mediana de cambio 0 |
| Latencia en iPhone 17 (GPU), audio de 2 s | ~22 ms |
| Latencia en iPhone 17 (GPU), audio de 4 s | ~42 ms |
| Latencia en iPhone 17 (GPU), audio de 6 s | ~54 ms |
| Latencia en iPhone 17 (GPU), audio de 8 s | ~75 ms |
| Latencia en iPhone 17 (GPU), audio de 12 s | ~101 ms |

Las latencias se midieron sobre el modelo de coreano del mismo autor, con el mismo tamano de red, segun indica la model card.

## Requisitos de hardware

- VRAM/RAM: el paquete compilado ocupa 602 MB en fp16; se desconoce el pico de memoria en ejecucion, aunque por tamano de red es del orden de 1 GB o menos en GPU.
- Hardware objetivo: iPhone con GPU compatible con Core ML (las mediciones son en iPhone 17). No se documentan requisitos para macOS ni para GPU de escritorio.
- No cabe en el Neural Engine con la precision esperada: la model card desaconseja explicitamente su uso por la perdida de fidelidad numerica en fp16.
- Despliegue: Core ML (`model.mlmodelc`), integrado en aplicaciones iOS mediante Xcode. No se proporcionan pesos en GGUF, safetensors ni receta para vLLM, llama.cpp, Ollama o TGI.
- Throughput estimado: con 12 s de audio en ~101 ms, el modelo procesa audio mas rapido que tiempo real en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-greek-phone-coreml | no disponible (red wav2vec2-large) | audio de 2 a 12 s a 16 kHz | Fonemas en griego, Core ML fp16 | apache-2.0 | Hugging Face, 0 descargas |
| mouthful/wav2vec2-large-lv60-greek-phone | no disponible (red wav2vec2-large) | audio a 16 kHz | Fonemas en griego, formato original | no disponible en la informacion | Hugging Face (modelo base) |
| wav2vec2-large-lv60 (Meta) | ~300 M (dato no confirmado aqui) | audio a 16 kHz | Representaciones de voz auto-supervisadas | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo reconoce fonemas en griego y esta orientado a un juego concreto; no es un sistema de reconocimiento de voz general ni multilingue.
- El uso del Neural Engine degrada la precision numerica (los logits cambian unas nueve veces mas); debe ejecutarse en GPU.
- La salida son logits CTC por fotograma: el integrador debe aplicar la decodificacion y el recorte de fotogramas correctos (`(len - 400) // 320 + 1`), o los resultados seran erroneos.
- La entrada exige normalizacion a media cero y varianza unitaria y una mascara de relleno correcta; un preprocesado distinto invalida la paridad con el modelo de referencia.
- Duraciones de audio limitadas a los tamanos de ventana soportados (2, 4, 6, 8 y 12 s); no se documenta manejo de audios mas largos.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de dominio; al ser un modelo fonetico, no genera texto libre.
- Licencia apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base si se redistribuye.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion por terceros ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-greek-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-greek-phone
