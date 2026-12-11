# BuilderHelm/Parakeet-TDT-CTC-110M-CoreML

## Resumen

Parakeet-TDT-CTC-110M-CoreML es una conversión a CoreML del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt_ctc-110m`, realizada por BuilderHelm AI. El modelo original de NVIDIA es un sistema híbrido con un encoder FastConformer compartido y dos cabezas de decodificación: una TDT (Token-and-Duration Transducer) orientada a transcripción de alta calidad con marcas temporales por token, y una CTC que emite log-probabilidades cada 80 ms para tareas de alineamiento y detección de palabras clave.

La conversión está optimizada para ejecución local en Apple Silicon, aprovechando la Neural Engine para el encoder (cuantizado a int8) y la CPU con Swift/Accelerate para el decodificador TDT (float32). El paquete completo ocupa 138 MB y está pensado para despliegue on-device en macOS 15+ e iOS 18+ a través de la librería BuilderHelmAudio.

Su relevancia radica en que ofrece transcripción en tiempo real (hasta 860× tiempo real en clips cortos) con un WER de 2,46 % en LibriSpeech clean, en un formato ligero que cabe en cualquier Mac con Apple Silicon, sin depender de servicios en la nube ni de GPUs dedicadas. El modelo solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder compartido) + TDT (Token-and-Duration Transducer) + CTC |
| Parámetros totales | 110 M (modelo base NVIDIA) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (soporta audio largo mediante política de ventanas configurable) |
| Tipos de cuantización | Encoder int8 (Neural Engine); TDT decoder float32 (CPU); preprocesador float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CoreML (.mlpackage / .bin), vocab.json, config.json |
| Tamaño del paquete | 138 MB (preprocesador 5,7 MB; encoder 112,7 MB; TDT decoder 19,1 MB; vocab 9 KB) |
| Vocabulario | 1.024 tokens |
| Plataformas | macOS 15+, iOS 18+ (Apple Silicon, Neural Engine) |
| Modelo base | nvidia/parakeet-tdt_ctc-110m |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `nvidia/parakeet-tdt_ctc-110m`, un sistema ASR híbrido que comparte un encoder FastConformer entre dos cabezas de decodificación. El encoder procesa el espectrograma log-mel de entrada y produce representaciones que alimentan simultáneamente la cabeza CTC (que emite log-probabilidades cada 80 ms) y la proyección del decodificador TDT, compuesto por una red de predicción LSTM y una red conjunta. Una sola pasada del encoder genera ambas salidas, lo que permite obtener transcripción de alta calidad con marcas temporales por token (TDT) y alineamiento denso (CTC) de forma conjunta.

El entrenamiento se realizó sobre un corpus multilingüe de ASR que incluye LibriSpeech, Fisher Corpus, Common Voice 8.0, National Singapore Corpus Part 1, VCTK, VoxPopuli, Europarl y Multilingual LibriSpeech, según los datasets declarados en la model card. No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicable habitualmente en ASR). La innovación principal de esta conversión es la separación de cómputo por hardware: el encoder int8 se ejecuta en la Neural Engine y el decodificador TDT en la CPU con Swift/Accelerate, más una política de ventanas para audio largo definida en `config.json`.

## Capacidades

- Transcripción de voz a texto en inglés con dos salidas simultáneas: TDT (mayor precisión, con tiempos por token) y CTC (log-probabilidades cada 80 ms).
- Detección de palabras clave (keyword spotting) aprovechando las log-probabilidades CTC y el alineamiento denso.
- Alineamiento temporal de transcripción con audio, útil para subtitulado y diarización posterior.
- Procesamiento de audio largo mediante política de ventanas configurable (evaluado con 20 archivos de 79 minutos en total).
- Ejecución on-device en Apple Silicon (Neural Engine + CPU), sin llamadas a red.
- Salida dual en una sola pasada del encoder, evitando duplicar cómputo entre TDT y CTC.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz en macOS: el modelo procesa audio largo (evaluado con archivos de 79 minutos) con un WER del 2,22 % en audio largo, adecuado para generar actas automáticas en local sin enviar datos a la nube.
- Subtitulado automático de vídeo: la salida TDT incluye marcas temporales por token, lo que permite generar subtítulos SRT alineados con precisión sobre el audio original.
- Detección de palabras clave en llamadas o podcasts: las log-probabilidades CTC cada 80 ms y una recall del 89,8 % en Earnings22 con una falsa alarma por clip lo hacen apto para monitorización de términos concretos en flujos de audio.
- Dictado por voz en aplicaciones iOS/macOS: con 138 MB de paquete y latencia mediana de 13,1 ms por clip corto, se puede integrar como motor de dictado en apps nativas mediante BuilderHelmAudio.
- Indexación y búsqueda de archivos de audio: la transcripción on-device permite construir índices de texto buscables sobre grabaciones locales sin depender de servicios externos.
- Transcripción de dominio financiero con vocabulario específico: aunque el WER en Earnings22 es del 16,18 %, sigue siendo utilizable para resúmenes aproximados y búsqueda de términos, y la cabeza CTC permite afinar con vocabulario contextual.
- Procesamiento por lotes en un Mac: con 860× tiempo real en clips cortos y 791× en audio largo, un solo equipo puede transcribir horas de audio en minutos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en Apple M5 con macOS 27.2, mediana de 3 ejecuciones:

| Dataset / métrica | TDT | CTC |
|---|---|---|
| LibriSpeech clean, WER | 2,46 % | 2,97 % |
| LibriSpeech other, WER | 5,27 % | 5,88 % |
| Earnings22 (772 clips), WER | 16,18 % | 17,62 % |
| Common Voice / audio largo, WER | 7,59 % / 2,22 % | No disponible |
| Keyword recall (Earnings22, 1 falsa alarma/clip) | 89,8 % | — |
| RTFx clips cortos / audio largo | 860× / 791× tiempo real | — |
| Latencia por clip corto (mediana / p95) | 13,1 / 32,1 ms | — |
| Memoria pico clips cortos / audio largo | 210 / 120 MB | — |

Comparativa con FluidInference/parakeet-tdt-ctc-110m-coreml en el mismo Mac y audio:

| Carga de trabajo | Este modelo | FluidInference TDT |
|---|---|---|
| Clips cortos (262 Common Voice) | 860× · 7,59 % | 437× · 8,21 % |
| Latencia mediana / p95 | 13,1 / 32,1 ms | 19,8 / 81,8 ms |
| Audio largo (20 archivos, 79 min) | 791× · 2,22 % | 1.120× · 2,39 % |

Según la model card, el modelo de FluidInference en modo CTC alcanza un 94,86 % de WER en Common Voice en el mismo equipo, frente al 8,29 % de esta conversión.

## Requisitos de hardware

- Plataforma: Apple Silicon obligatorio (Neural Engine para el encoder int8). macOS 15+ o iOS 18+ mediante BuilderHelmAudio.
- VRAM/RAM: memoria pico de 210 MB en clips cortos y 120 MB en audio largo.
- Cabe en cualquier Mac con Apple Silicon (M1 en adelante); no requiere GPU dedicada ni CUDA.
- Despliegue: CoreML + BuilderHelmAudio (Swift). No compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR convertido a CoreML.
- Throughput: 860× tiempo real en clips cortos y 791× en audio largo; latencia mediana de 13,1 ms por clip corto y p95 de 32,1 ms.
- No hay soporte para GPUs NVIDIA, AMD ni CPU x86 en esta conversión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / formato | WER LibriSpeech clean | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (Parakeet-TDT-CTC-110M-CoreML) | 110 M | Ventanas configurables, CoreML | 2,46 % (TDT) | CC BY 4.0 | Apple Silicon |
| FluidInference/parakeet-tdt-ctc-110m-coreml | 110 M | CoreML | No disponible (7,59 % en Common Voice) | No disponible | Apple Silicon |
| nvidia/parakeet-tdt_ctc-110m (original) | 110 M | NeMo, hasta audio largo | No disponible en la información | CC BY 4.0 | GPU NVIDIA / CUDA |
| BuilderHelm/Parakeet-CTC-110M-CoreML | 110 M | CoreML, solo CTC | No disponible | CC BY 4.0 | Apple Silicon |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües en esta conversión.
- El WER en dominios especializados (Earnings22, 16,18 %) es notablemente superior al de dominios limpios, lo que limita su uso directo en transcripción financiera o técnica sin postproceso.
- Los benchmarks están declarados por el autor y no verificados (`verified: false` en el model-index); deben tomarse como orientativos.
- Dependencia exclusiva de Apple Silicon y macOS 15+/iOS 18+; no es desplegable en Linux, Windows ni GPUs NVIDIA.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base de NVIDIA y de los datasets de entrenamiento (algunos con restricciones propias).
- Riesgo de alucinación en audio con ruido, solapamiento de hablantes o acentos no representados en el corpus de entrenamiento; no se documentan sesgos específicos.
- La política de ventanas para audio largo está definida en `config.json`; cambios en ella pueden afectar al WER y a la latencia.
- No dispone de tool calling, agentes ni razonamiento; es exclusivamente un motor ASR.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-TDT-CTC-110M-CoreML
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Variante solo CTC: https://huggingface.co/BuilderHelm/Parakeet-CTC-110M-CoreML
- Comparativa FluidInference: https://huggingface.co/FluidInference/parakeet-tdt-ctc-110m-coreml
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor: https://huggingface.co/BuilderHelm
- Documentación de evaluación: `evaluation/THREE-WAY-COMPARISON.md` y `evaluation/ALL-BENCHMARKS.md` (referenciados en la model card, no enlazados externamente)
- Producto ZenVoice: https://getzenvoice.com
