# BuilderHelm/Cadence-Masubi-Multilingual-CoreML

## Resumen

Cadence Masubi Multilingual es un modelo de reconocimiento automatico del habla (ASR) para dictado sin conexion, desarrollado por BuilderHelm. Se trata de un ajuste fino (fine-tune) del modelo NVIDIA Parakeet TDT 0.6B v3, del que conserva las 25 lenguas originales y el tokenizador. El modelo se distribuye en dos builds: uno en Core ML (FP16, 1,27 GB) para ejecucion nativa en Apple Silicon mediante la libreria BuilderHelmAudio, y otro en GGUF (Q8_0, 941 MB) para parakeet.cpp con aceleracion Metal.

La propuesta de valor es el dictado multilingue en local sobre hardware de consumo, sin dependencia de la nube. El checkpoint publicado procede de una continuacion de entrenamiento de 500 actualizaciones sobre el modelo base, en la que se ajustaron las cuatro capas superiores del encoder y las redes predictor y joint del decodificador TDT. Ambos builds se evaluaron sobre el mismo conjunto de 2.500 clips de FLEURS (100 por lengua) en un Apple M5, con un WER global de 14,24 % en Core ML FP16 y 14,19 % en GGUF Q8_0.

Es relevante ahora porque demuestra que un modelo ASR de 0,6 mil millones de parametros puede ofrecer cobertura de 25 lenguas europeas con latencia de dispositivo y licencia CC BY 4.0, lo que facilita su integracion en aplicaciones de escritorio y moviles sin costes de inferencia por uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), encoder Transformer con etapas secuenciales |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventanas de audio de 15 y 30 segundos en el encoder |
| Tipos de cuantizacion | FP16 (Core ML) y Q8_0 (GGUF) |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (.mlpackage) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Parakeet TDT v3 de NVIDIA: un encoder Transformer que procesa caracteristicas log-mel normalizadas por ventana y un decodificador de tipo transducer con prediccion conjunta de tokens y duraciones (TDT). En el build Core ML, el encoder se divide en dos etapas secuenciales (`Encoder.mlpackage` y `EncoderTail.mlpackage`) con funciones de 15 y 30 segundos, acompanadas de los modulos `Preprocessor`, `Predictor` y `Joint`, mas el vocabulario original de Parakeet.

El ajuste fino consistio en 500 actualizaciones sobre una NVIDIA L4, entrenando las cuatro capas superiores del encoder y las redes predictor y joint, con un presupuesto de lote de 40 segundos de audio, 50 pasos de calentamiento y validacion cada 100 actualizaciones. Se realizaron dos experimentos posteriores de 500 actualizaciones con mezclas de datos distintas (original y prioritaria por lenguas), pero la seleccion final se hizo por WER de desarrollo con lenguas equiponderadas, lo que llevo a publicar el modelo original del paso 500.

## Capacidades

- Transcripcion de voz a texto multilingue en 25 lenguas europeas, con deteccion automatica del idioma a partir del audio.
- Funcionamiento completamente offline, sin llamadas a servicios externos.
- Inferencia en dispositivo sobre Apple Silicon (Core ML) y sobre Mac con Metal (GGUF).
- Procesamiento de audio en ventanas de 15 y 30 segundos mediante el encoder dividido.
- Salida de transcripcion con normalizacion Unicode, plegado de mayusculas y manejo de puntuacion consistente entre builds.
- Integracion programatica mediante Swift (`SpeechRecognizer` de BuilderHelmAudio) y CLI (`parakeet-cli`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio para macOS: el build Core ML se integra con BuilderHelmAudio y permite transcribir audio localmente en un Mac con Apple Silicon, sin enviar datos a la nube y con compilacion de los paquetes una sola vez por dispositivo.
- Subtitulado y transcripcion de reuniones multilingues: con 25 lenguas y deteccion automatica del idioma, el modelo puede procesar grabaciones de equipos distribuidos y generar transcripciones en el idioma original de cada intervencion.
- Asistentes de voz para aplicaciones moviles o de escritorio: al ejecutarse en dispositivo con 941 MB en Q8_0, encaja en flujos donde la privacidad del audio es requisito y no se puede depender de conectividad.
- Herramientas de accesibilidad: conversion de voz a texto para usuarios con movilidad reducida, con latencia local y sin coste por minuto de audio procesado.
- Pipeline de postproduccion de audio y video: transcripcion por lotes mediante `parakeet-cli` con el GGUF y Metal, generando archivos de texto sincronizables con editores.
- Investigacion en ASR multilingue: el modelo sirve como punto de partida para fine-tunes en lenguas concretas o para comparar el rendimiento de Core ML frente a GGUF sobre el mismo checkpoint.
- Prototipado de interfaces conversacionales: integracion del reconocedor en apps Swift para convertir comandos de voz en texto antes de pasarlos a un LLM local.

## Benchmarks y rendimiento

Evaluacion sobre 2.500 clips de FLEURS retenidos (100 por lengua), en un Apple M5, con WER ponderado equitativamente por lengua:

| Lengua | Core ML FP16 WER | GGUF Q8_0 WER |
|---|---:|---:|
| Bulgaro | 13,15 % | 13,39 % |
| Croata | 14,15 % | 13,73 % |
| Checo | 12,25 % | 12,30 % |
| Danes | 19,92 % | 19,68 % |
| Neerlandes | 9,15 % | 9,10 % |
| Ingles | 6,83 % | 6,78 % |
| Estonio | 16,14 % | 16,14 % |
| Finés | 14,51 % | 14,57 % |
| Frances | 6,23 % | 6,27 % |
| Aleman | 6,26 % | 6,08 % |
| Griego | 37,49 % | no disponible (dato truncado en la model card) |
| Global (25 lenguas) | 14,24 % | 14,19 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. El resto de lenguas individuales no figura en el extracto disponible.

## Requisitos de hardware

- VRAM/espacio en disco: 1,27 GB para el build Core ML FP16 y 941 MB para el GGUF Q8_0.
- Hardware objetivo: Apple Silicon (M1 en adelante); las pruebas se realizaron en un Apple M5.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el foco es la inferencia en dispositivo Apple.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Despliegue: BuilderHelmAudio (Core ML) en Swift y parakeet.cpp con Metal (GGUF) mediante `parakeet-cli`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Cadence Masubi Multilingual | 0,6 B | 25 | Core ML, GGUF | CC BY 4.0 | Fine-tune de Parakeet TDT v3, WER global 14,24 % en FLEURS |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | 25 | NeMo/safetensors | no disponible en la informacion | Modelo base; mismo tokenizador y cobertura linguistica |
| Cadence Sae EN | no disponible | 1 (ingles) | no disponible | no disponible | Modelo de la misma familia centrado en ingles |
| Whisper large-v3 | 1,55 B | ~99 | safetensors, GGUF | MIT | Referencia ASR multilingue; no se dispone de comparacion directa en la informacion |

No se dispone de datos de WER comparativos entre Cadence Masubi y Whisper u otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El WER es muy desigual entre lenguas: griego alcanza 37,49 % y danes 19,92 %, frente a 6,23 % en frances o 6,26 % en aleman. Para produccion en griego o lenguas balticas conviene validar con datos propios.
- El modelo esta limitado a Apple Silicon para el build Core ML; el GGUF requiere parakeet.cpp con soporte TDT v3 y Metal, por lo que no es portable a otras plataformas sin trabajo adicional.
- Al ser un modelo ASR, no genera texto libre ni razona: no debe usarse como sustituto de un LLM.
- Riesgo de errores en audio con ruido, acentos no representados en FLEURS o vocabulario tecnico especifico; no hay datos de robustez fuera de FLEURS.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base NVIDIA Parakeet TDT 0.6B v3 antes de redistribuir.
- El checkpoint publicado corresponde al paso 500 de un entrenamiento corto; los experimentos posteriores no se publicaron, lo que sugiere margen de mejora no explotado.
- No se documentan sesgos demograficos ni evaluaciones de equidad; la cobertura de 25 lenguas no implica calidad homogenea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-CoreML
- Build GGUF: https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-GGUF
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo de la familia centrado en ingles: https://huggingface.co/BuilderHelm/Cadence-Sae-EN
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- parakeet.cpp: https://github.com/mudler/parakeet.cpp
- Web de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Perfil del autor: https://huggingface.co/BuilderHelm
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
