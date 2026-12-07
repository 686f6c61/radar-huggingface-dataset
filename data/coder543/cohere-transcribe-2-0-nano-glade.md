# coder543/cohere-transcribe-2.0-nano-glade

## Resumen

Cohere Transcribe 2.0 Nano para Glade es una conversión cuantizada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano de CohereLabs, empaquetada por el usuario coder543 para el runtime Glade sobre Core AI de Apple. El objetivo es ejecutar transcripción de voz directamente en dispositivos con Apple Silicon, sin depender de servicios en la nube, manteniendo las capacidades del modelo original: modos de transcripción verbatim y clean, pistas de idioma o detección automática, y marcas de tiempo a nivel de palabra.

El modelo emplea una arquitectura Conformer con un codificador de 24 capas y un decodificador autorregresivo de cuatro capas, y acepta audio mono a 16 kHz procesado en fragmentos de hasta 35 segundos. El bundle incluye grafos W8A16 para codificador y decodificador, cabezas de temporización en FP16 y los tokenizadores originales, con un tamaño de repositorio de 0,5 GB.

La relevancia de esta ficha radica en que demuestra la viabilidad de ASR local de baja latencia y alta precisión en hardware de consumo Apple, con una tasa de error de palabra del 2,12% y un rendimiento de 106,4 veces tiempo real en un MacBook Pro con M5 Max. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (codificador de 24 capas) con decodificador autorregresivo de 4 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos de audio de hasta 35 segundos por chunk; hasta 4 chunks en batch |
| Tipos de cuantizacion | W8A16 (int8 en pesos, activaciones FP16) para codificador y decodificador; cabezas de temporización en FP16 |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | grafos Core AI (Core ML / Core AI bundle), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer: un codificador convolucional con atención de 24 capas que extrae representaciones acústicas, acoplado a un decodificador autorregresivo de cuatro capas que genera la secuencia de tokens de texto. La salida de marcas de tiempo a nivel de palabra se obtiene combinando una cabeza CTC de timestamps con una cabeza de refinamiento de 10 ms. El runtime en dispositivo utiliza decodificación greedy y permite procesar hasta cuatro fragmentos en paralelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Esta ficha describe la conversión cuantizada, no el entrenamiento del modelo base. La innovación principal de este bundle es la cuantización W8A16 de los grafos para Core AI, que permite ejecución en dispositivo con aceleración por hardware en Apple Silicon manteniendo las cabezas de temporización en FP16 para preservar la precisión de las marcas de palabra.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio mono a 16 kHz.
- Dos modos de transcripción: verbatim (transcripción literal) y clean (texto normalizado).
- Detección automática de idioma o uso de pistas de idioma explícitas.
- Marcas de tiempo nativas a nivel de palabra mediante cabeza CTC y refinamiento de 10 ms.
- Soporte de 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Procesamiento por fragmentos de hasta 35 segundos con batching de hasta cuatro chunks.
- Ejecución en dispositivo (on-device) en Apple Silicon sin conexión a red.
- Decodificación greedy de baja latencia.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio de 16 kHz en fragmentos de 35 segundos y genera marcas de tiempo por palabra, lo que permite alinear la transcripción con la grabación sin enviar datos a la nube.
- Subtitulado automático de vídeo: las marcas de tiempo nativas a nivel de palabra facilitan la generación de subtítulos SRT sincronizados, y el modo clean produce texto legible para audiencias.
- Dictado por voz en aplicaciones de escritorio macOS: al ejecutarse sobre Core AI en Apple Silicon, puede integrarse en apps nativas con latencia baja y sin coste de API.
- Atención al cliente con transcripción de llamadas: el soporte de 14 idiomas y la detección automática permiten transcribir conversaciones multilingües para su análisis posterior.
- Archivado y búsqueda de audio: la transcripción verbatim con timestamps permite indexar grabaciones largas divididas en chunks y habilitar búsqueda por palabra.
- Investigación en privacidad de datos: al ser on-device y Apache 2.0, es adecuado para proyectos que requieren procesar audio sensible sin salir del dispositivo.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en entornos sin conectividad.

## Benchmarks y rendimiento

| Dispositivo | Throughput | Tasa de error de palabra (WER) | Primera preparación |
|---|---:|---:|---:|
| MacBook Pro · M5 Max | 106,4× tiempo real | 2,12% | 51 s |

Datos de la mediana de tres ejecuciones en caliente sobre el discurso JFK Rice de 18 minutos, en macOS 27.2.1, incluyendo frontend acústico, decodificación y marcas de tiempo nativas. La WER usa la transcripción de referencia publicada y la normalización de inglés de Whisper. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el bundle ocupa 0,5 GB en disco y está diseñado para ejecución en dispositivo, no para GPU dedicada.
- Hardware objetivo: Apple Silicon (el benchmark se realizó en un MacBook Pro con M5 Max).
- No está pensado para GPU NVIDIA (A100, H100, RTX 4090); el formato de pesos es específico de Core AI.
- Cabe en hardware de consumo Apple; se desconoce el requisito mínimo de chip.
- Opciones de despliegue: runtime Glade sobre Core AI en macOS; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 106,4× tiempo real en M5 Max; primera preparación del modelo de 51 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Glade) | no disponible | chunks de 35 s | 14 | Apache 2.0 | Core AI |
| Cohere Transcribe 2.0 (Glade, full-size) | no disponible | no disponible | no disponible | Apache 2.0 | Core AI |
| Whisper (referencia de normalización) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Solo acepta audio mono a 16 kHz; no se documenta soporte de otros formatos o frecuencias de muestreo.
- Procesa audio en fragmentos de hasta 35 segundos, lo que puede introducir cortes en grabaciones largas si no se planifica bien el chunking.
- La decodificación es greedy, sin búsqueda por haz, lo que puede reducir la precisión frente a configuraciones más costosas.
- El benchmark de WER se limita a inglés; no hay datos de precisión para los otros 13 idiomas más allá de la coincidencia con la transcripción de referencia en un fixture por idioma.
- El modo clean solo se verificó en arabe, inglés y frances; la detección automática solo en japones.
- Formato de pesos específico de Core AI: no es portable a otros runtimes sin reconversión.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta ficha.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/coder543/cohere-transcribe-2.0-nano-glade
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Bundle full-size: https://huggingface.co/coder543/cohere-transcribe-2.0-glade
- Repositorio de benchmarks: https://github.com/coder543/stt-bench-matrix
- Muestra de audio JFK Rice: https://github.com/coder543/stt-bench-matrix/blob/main/samples/jfk_rice_16k.wav
