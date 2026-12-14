# anusoft/konjac-nano-both-4-coreml

## Resumen

Konjac Nano both-4 es una conversión a Core ML del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario anusoft. El paquete está pensado para ejecutarse en dispositivos Apple mediante el framework Core ML, con pesos cuantizados de forma mixta: codificador denso en INT4, convoluciones en INT8 y decodificador en INT4. El repositorio ocupa 0,3 GB y no incluye entrenamiento adicional, sino únicamente la conversión y cuantización del modelo base.

El modelo resuelve la transcripción de voz a texto para inglés y chino mandarín sobre hardware Apple, empaquetando el frontend mel, el decodificador greedy con caché y el vocabulario en ficheros auxiliares (routing.json y vocab.json). Su relevancia radica en que permite inferencia local de ASR en Mac, iPhone y iPad sin depender de servicios en la nube, con un factor de tiempo real (RTF) inferior a 0,1 en las pruebas del autor.

La información disponible es escasa: no se detallan los datos de entrenamiento del modelo base, no hay benchmarks comparativos con otros sistemas ASR y las mediciones de latencia solo cubren Mac, quedando iPhone e iPad sin medir. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para ASR (modelo base Cohere transcribe 2.0 nano), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de audio completos; 13110 tokens de vocabulario) |
| Tipos de cuantizacion | Mixta: codificador denso INT4, convoluciones INT8, decodificador INT4 |
| Idiomas soportados | Ingles (en), chino mandarin (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage), compilado en el dispositivo Apple de destino |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0-nano, un sistema de reconocimiento automático de voz de tipo transformer. La variante Konjac Nano both-4 no introduce entrenamiento adicional: se limita a convertir y cuantizar el modelo base, partiendo de la version Q8 publicada por FluidInference. La cuantizacion es mixta, con el codificador denso en INT4, las convoluciones en INT8 y el decodificador en INT4, lo que reduce el tamano del paquete a 0,3 GB.

El pipeline incluye un frontend mel de 16 kHz mono, un decodificador greedy con caché y un vocabulario de 13110 tokens que se conserva completo en esta variante "both" (frente a otras variantes especializadas por escritura). Los metadatos de enrutamiento (ancho de logits, prompt local e IDs de token) se distribuyen en routing.json y vocab.json, y el autor advierte de que no deben mezclarse paquetes distintos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Transcripcion de voz a texto en ingles y chino mandarin.
- Procesamiento de audio mono a 16 kHz mediante frontend mel.
- Decodificacion greedy con caché para reducir latencia en clips completos.
- Ejecucion local en dispositivos Apple a traves de Core ML.
- Variante "both" que conserva el vocabulario original completo, con capacidad de emitir otros idiomas aunque especializada en en y zh.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa clips de audio completos en un Mac con un RTF de 0,0662 en ingles, lo que permite transcribir grabaciones sin enviar datos a la nube.
- Subtitulado de contenido en ingles y chino: la ventana de procesamiento por clip y el decodificador con caché facilitan generar subtitulos de videos de forma automatizada.
- Dictado en aplicaciones macOS: al ejecutarse como paquete Core ML, puede integrarse en apps nativas para convertir voz en texto en tiempo casi real.
- Asistentes de voz en iPhone e iPad: aunque el autor no ha medido el rendimiento en estos dispositivos, el tamano de 0,3 GB y la cuantizacion INT4 lo hacen candidato para inferencia en el dispositivo.
- Archivado y busqueda de audio: transcripcion por lotes de grabaciones para indexar y buscar contenido hablado en ingles o mandarin.
- Accesibilidad: conversion de voz a texto para personas con dificultades auditivas en entornos Apple, con procesamiento local que preserva la privacidad.
- Investigacion en ASR multilingue: punto de partida para experimentar con cuantizacion mixta y despliegue Core ML en el ecosistema Apple.

## Benchmarks y rendimiento

El autor publica mediciones sobre el split de prueba Konjac Mac (40 enunciados por idioma, 14 de diciembre de 2026). Solo se miden tiempos de transcripcion de clips completos en Mac; iPhone e iPad quedan sin medir.

| Metrica | Error | Mediana (ms) | p95 (ms) | RTF | Huella pico (bytes) |
|---|---:|---:|---:|---:|---:|
| WER ingles | 4,79% | 592,9 | 1170,3 | 0,0662 | 740231808 |
| CER mandarin | 8,8% | 826,3 | 2111,4 | 0,0814 | 740231808 |

No se han publicado comparaciones con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: la huella pico reportada es de 740.231.808 bytes (aproximadamente 706 MB) durante la inferencia en Mac.
- GPU recomendadas: no disponible; el modelo esta disenado para Apple Silicon mediante Core ML, no para GPU NVIDIA.
- Cabe en hardware consumer Apple: si, al estar empaquetado para Mac, iPhone e iPad, aunque el rendimiento solo se ha medido en Mac.
- Opciones de despliegue: Core ML exclusivamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 592,9 ms y p95 de 1170,3 ms para ingles; mediana de 826,3 ms y p95 de 2111,4 ms para mandarin, con RTF de 0,0662 y 0,0814 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Konjac Nano both-4 (este) | no disponible | no disponible | en, zh | Apache 2.0 | Core ML |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| FluidInference/cohere-transcribe-2.0-nano-coreml (Q8) | no disponible | no disponible | no disponible | no disponible | Core ML |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo se han publicado mediciones en Mac; el rendimiento en iPhone e iPad no esta medido.
- El modelo esta especializado en ingles y chino mandarin; aunque puede emitir otros idiomas, no hay datos de calidad para ellos.
- El CER en mandarin (8,8%) es notablemente superior al WER en ingles (4,79%), lo que indica mayor tasa de error en chino.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse NOTICE.txt y LICENSE.txt incluidos en el repositorio.
- El autor advierte de que no deben mezclarse paquetes distintos y de que la compilacion debe realizarse en el dispositivo Apple de destino.
- No se dispone de informacion sobre el entrenamiento del modelo base, lo que limita la evaluacion de sesgos y robustez.

## Enlaces

- Hugging Face: https://huggingface.co/anusoft/konjac-nano-both-4-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Variante Q8 de FluidInference: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/tree/79acae34e5ca9a7f6c21615788db8fd67305423e/q8
