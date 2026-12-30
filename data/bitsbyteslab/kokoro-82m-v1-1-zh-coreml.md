# bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML

## Resumen

Kokoro-82M-v1.1-zh-CoreML es una conversion a CoreML del modelo de sintesis de voz (text-to-speech) hexgrad/Kokoro-82M-v1.1-zh, publicada por bitsbyteslab. El modelo original es un TTS de 81,81 millones de parametros que genera audio a 24 kHz en mandarin y en ingles con 103 voces oficiales. La version CoreML esta disenada para ejecutarse de forma nativa en el Apple Neural Engine (ANE) de dispositivos con iOS 18+ y macOS 15+.

El problema que resuelve es la inferencia TTS en local sin nube y sin GPU dedicada: el paquete pesa 142,96 MiB (168,63 MiB incluyendo los 103 paquetes de voz en float16_le) y ha sido verificado en un iPhone 17 Pro (A19 Pro, iOS 27.2.1) con latencias de 51,2 ms en enunciados cortos, velocidades de 28-34x tiempo real en ANE (hasta 58x con GPU) y un consumo de RAM de 204 MB por bucket.

Es relevante porque demuestra que un TTS neuronal completo, con encoder fonetico, predictor de duracion, prosodia y vocoder ISTFTNet, cabe en el Neural Engine de un movil con precision FP16 en las etapas de decodificacion y W8A32 en los componentes recurrentes, manteniendo una relacion senal-ruido (SNR) de 38,0-42,0 dB frente a la referencia PyTorch en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS (encoder ALBERT + TextEncoder conv + BiLSTM de duracion/prosodia + decoder AdaIN ResBlk + vocoder ISTFTNet 2D time-folded) |
| Parametros totales | 81,81 millones (modelo base Kokoro-82M) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo TTS); buckets de longitud de fonemas `t144`/`t256`/`t504` y de frames `f80`/`f160`/`f240`/`f400`/`f720` |
| Tipos de cuantizacion | FP16 en encoder, decoder y vocoder; W8A32 (pesos INT8, computo FP32) en DurationRNN y Prosody; voces en `float16_le` |
| Idiomas soportados | zh (mandarin) y en (ingles; incluye codigo mezclado zh+en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `MLProgram` precompilado (`.mlmodelc`), con MultiFunction weight sharing |

## Arquitectura y entrenamiento

La conversion mantiene la estructura de Kokoro-82M v1.1-zh descompuesta en cinco artefactos CoreML: `KokoroAlbert.mlmodelc` (19,79 MiB, FP16, encoder ALBERT + `bert_encoder` + TextEncoder conv con embeddings `index_select`, residente al 98,19% en ANE), `KokoroDurationRNN.mlmodelc` (9,08 MiB, W8A32 en CPU, BiLSTM del DurationEncoder y predictor de duracion, intervalo dinamico 1-512), `KokoroProsody.mlmodelc` (8,22 MiB, W8A32 en CPU, BiLSTM compartido con predictores de F0 y energia, intervalo dinamico 1-1024), `KokoroDecoderPre.mlmodelc` (64,56 MiB, FP16, encoder acustico y decoder ResBlk AdaIN de 4 etapas con AdaIN calibrado por varianza, 100% en ANE) y `KokoroGeneratorFold.mlmodelc` (41,31 MiB, FP16, vocoder ISTFTNet con plegado temporal 2D `W0=16 -> W1=160 -> W2=960` y `ane_sin2` de grado 5 sin DC, 100% en ANE).

El vocabulario fonetico oficial de v1.1-zh contiene 178 simbolos (`config.json`). La estrategia de precision divide las operaciones de convolucion y atencion en FP16 sobre ANE y las BiLSTM en W8A32 sobre CPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni procesos de RLHF o DPO; esos datos corresponden al modelo base hexgrad/Kokoro-82M-v1.1-zh del que este repositorio es una conversion cuantizada (`base_model_relation: quantized`). La innovacion tecnica destacable es la residencia en el Neural Engine: el autor reporta 98,19% de operaciones ANE en el encoder y 100% en decoder y vocoder, con 0 NaN/Inf y un SNR de 38,0-42,0 dB frente a la referencia PyTorch FP32.

## Capacidades

- Sintesis de voz (TTS) de texto a audio a 24 kHz mono PCM 16 bits WAV.
- Soporte de mandarin (zh) e ingles (en), incluyendo enunciados mixos zh+en.
- 103 voces oficiales empaquetadas como paquetes de voz `float16_le` (por ejemplo `zf_001`, `zm_010`, `af_maple`, `af_sol`, `bf_vale`).
- Generacion de prosodia con predictores de F0 (tono) y N (energia) y de duracion de fonemas.
- Inferencia completamente local en dispositivo, sin conexion a red.
- Ejecucion en Apple Neural Engine (ANE) en iOS 18+ y macOS 15+; opcionalmente puede ejecutarse en GPU con mayor velocidad.
- Soporte de texto largo mediante fragmentacion en chunks (la demo de ingles largo usa 4 chunks para 43,91 s de audio).
- No se indica soporte de tool calling, razonamiento, codigo ni vision: el modelo es exclusivamente TTS.

## Casos de uso

- Narracion y lectura de contenido en mandarin e ingles en aplicaciones iOS: la conversion permite reproducir articulos, noticias o libros en el dispositivo con latencia de 51,2 ms en enunciados cortos y 28-34x tiempo real, sin enviar texto a servidores externos.
- Asistentes de voz embebidos sin conexion: el paquete de 142,96 MiB y 204 MB de RAM por bucket hace viable integrar el TTS en asistentes de movil o macOS que deben funcionar en modo avion, con sintesis multilingue zh/en.
- Accesibilidad (lectores de pantalla) en dispositivos Apple: el modelo puede leer en voz alta interfaz, notificaciones o documentos largos con la demos de 47 s y 46 s en mandarin y 43,91 s en ingles, usando 103 voces para personalizar el timbre.
- Aprendizaje de idiomas con codigo mezclado zh+en: la demo `03_zh_en_mixed_zf_002` de 12,43 s muestra la generacion de frases que alternan mandarin e ingles, util para aplicaciones de practica de pronunciacion y dictado.
- Prototipado de audiolibros o podcasts en macOS: el TTS local permite generar guiones narrados y previsualizar voces sin coste de API, con la opcion de burst en GPU a 58x tiempo real para procesar lotes de texto.
- Sistema de anuncios o notificaciones personalizados en apps iOS: el modelo permite notificar eventos con la voz y el idioma seleccionados por el usuario, manteniendo privacidad y bajo consumo de memoria (204 MB).
- Testing de pipelines de audio en CI sobre runners macOS: el modelo y las demos verificadas en iPhone 17 Pro permiten validar la salida TTS (SNR 38-42 dB) contra la referencia PyTorch FP32 en integracion continua.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MOS, CMOS ni WER). En la informacion disponible figuran estas metricas tecnicas del despliegue en dispositivo:

| Metrica | Valor reportado |
|---|---|
| Latencia de enunciado corto (`f80`) en iPhone 17 Pro (A19 Pro, iOS 27.2.1) | 51,2 ms |
| Velocidad en ANE | 28-34x tiempo real |
| Velocidad en GPU (opcional) | 58x tiempo real |
| RAM por bucket | 204 MB |
| SNR frente a PyTorch FP32 (mandarin) | 38,0-42,0 dB |
| SNR en captura en dispositivo (t504/f720, 16,20 s) | 40,95 dB |
| SNR en captura en dispositivo (t144/f160, 2,83 s) | 41,67 dB |
| Estabilidad numerica | 0 NaN/Inf |
| Residencia en ANE (encoder ALBERT) | 98,19% (488/497 nodos, GPU=0) |
| Residencia en ANE (decoder y vocoder) | 100,00% (297/297 y 2368-2429 nodos, CPU=0) |
| Tiempo en CPU para DurationRNN | 1,6-15,2 ms |
| Tiempo en CPU para Prosody | 2,1-18,4 ms |

No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible (no aplican a un modelo TTS).

## Requisitos de hardware

- Paquete del modelo: 142,96 MiB de huella (`gold_v2`), 168,63 MiB con los 103 paquetes de voz en `float16_le`; repositorio de 0,4 GB en Hugging Face.
- Memoria: 204 MB de RAM en un solo bucket; no se dispone de cifras de VRAM para GPU dedicada.
- Hardware objetivo: Apple Silicon con Neural Engine (iOS 18+ / macOS 15+), verificado en iPhone 17 Pro (A19 Pro, iOS 27.2.1). No se apunta a GPU NVIDIA ni a entornos CUDA.
- Cabe en dispositivos consumer Apple: iPhone 17 Pro confirmado por el autor; no se verifican otros modelos de iPhone, iPad ni Mac en la informacion disponible.
- Despliegue: artefactos CoreML `.mlmodelc` precompilados (`MLProgram`), con unidades de computo `.cpuAndNeuralEngine` para encoder, decoder y vocoder, y `.cpuOnly` para DurationRNN y Prosody. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a CoreML).
- Latencia y rendimiento: 51,2 ms en enunciados cortos, 28-34x tiempo real en ANE, 58x en GPU, con 1,6-18,4 ms adicionales en CPU para las etapas recurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / plataforma | Licencia | Rendimiento |
|---|---|---|---|---|---|
| bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML | 81,81 M | zh, en | CoreML (ANE/GPU/CPU), iOS 18+/macOS 15+ | Apache 2.0 | 51,2 ms; 28-34x RT; SNR 38-42 dB |
| hexgrad/Kokoro-82M-v1.1-zh (base) | 81,81 M | zh, en | PyTorch (referencia FP32) | Apache 2.0 | no disponible |
| Kokoro-82M original (ingles) | 82 M | en | PyTorch, GGUF/ONNX por la comunidad | Apache 2.0 | no disponible en la informacion |
| Otros TTS neuronales ligeros de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversion cuantizada de un modelo base: las etapas DurationRNN y Prosody usan W8A32 (pesos INT8), lo que introduce una diferencia measurable frente a FP32 (SNR de 38-42 dB, no identidad bit a bit).
- Restriccion de plataforma: los artefactos CoreML estan pensados para iOS 18+ y macOS 15+ con Apple Neural Engine; no se pueden ejecutar en Linux, Windows ni GPU NVIDIA sin reconvertir el modelo.
- Cobertura linguistica limitada a zh y en; no se declara soporte de otras lenguas ni de variantes mas alla de las voces oficiales (en-us, en-gb).
- No se publican evaluaciones subjetivas (MOS) ni errores de pronunciacion en la informacion disponible, solo SNR frente a la referencia.
- Ligeran de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base hexgrad/Kokoro-82M-v1.1-zh y de las voces incluidas antes de distribuir en produccion.
- El autor indica que la verificacion se hizo en un iPhone 17 Pro con iOS 27.2.1; el comportamiento en dispositivos con menor capacidad de Neural Engine no esta documentado.
- El texto largo requiere fragmentacion en chunks; la calidad en fronteras de chunk (prosodia y continuidad) no esta evaluada en la informacion disponible.
- El repositorio tiene 89 descargas y 0 me gusta en el momento de la consulta; se trata de una conversion reciente (creada el 2026-12-11) con validacion comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Demos de audio en mandarin, ingles y codigo mezclado: https://huggingface.co/bitsbyteslab/Kokoro-82M-v1.1-zh-CoreML/tree/main/demos
- Documentacion de CoreML: no disponible en la informacion proporcionada
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada
