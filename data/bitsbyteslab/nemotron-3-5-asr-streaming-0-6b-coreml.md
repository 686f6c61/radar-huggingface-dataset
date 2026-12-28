# bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML

## Resumen

`bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML` es la conversion a CoreML del modelo de reconocimiento automatico del habla (ASR) en streaming de NVIDIA `nvidia/nemotron-3.5-asr-streaming-0.6b`, con 638 millones de parametros y arquitectura Cache-Aware FastConformer-RNNT. El paquete, publicado por bitsbyteslab, esta pensado para ejecucion local en dispositivos Apple: iPhone, iPad y Mac con Apple Silicon, sobre iOS 18+ y macOS 15+.

La relevancia de esta conversion radica en que consolida toda la inferencia en hardware Apple: el encoder corre integramente en la Neural Engine (ANE, 2.275 de 2.275 operaciones) y la decodificacion RNN-T greedy se ejecuta en CPU con `Accelerate.BNNSGraph` sin asignaciones en heap, lo que permite transcripcion multilingue en tiempo real sin conexion a la nube. El bundle ocupa 654,14 MB, un 73 % menos que los 2,4 GiB de los pesos FP32 en safetensors, y soporta 40 variantes de idioma mas deteccion automatica.

Se entrega como cinco bundles `.mlmodelc` precompilados (submuestreo, tres chunks de encoder y RNN-T unificado) acompanados de sidecars binarios (embeddings, sesgos de prompt de idioma, filtro Mel) y ficheros de configuracion del tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-Aware FastConformer-RNNT (encoder convolucional con atencion relativa + predictor LSTM de 2 capas + joint) |
| Parametros totales | 638 M (encoder dividido en 24 capas con proyecciones QKV fusionadas; 25,17 M en `relative_k_proj`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Caches KV estaticas de `C = 56` frames de encoder y caches convolucionales causales de 8 frames; ventana de lookahead de 6 frames (tier de 560 ms) |
| Tipos de cuantizacion | W8A16 (encoder y submuestreo), W8A32 (RNN-T en BNNSGraph), FP16 (L00, L23, head, submuestreo y embeddings) |
| Idiomas soportados | 40 variantes de idioma-locale, incluyendo en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl, mas modo `auto` |
| Licencia | OpenMDW-1.1 (`other`) |
| Formato de pesos | CoreML `.mlmodelc` precompilado (submuestreo, encoder en 3 chunks, RNN-T unificado) + sidecars binarios FP16/FP32 (`decoder_embedding_fp16.bin`, `prompt_biases.bin`, `mel_filters.bin`) y tokenizador SentencePiece BPE de 13.088 tokens |

## Arquitectura y entrenamiento

El modelo base de NVIDIA es un ASR streaming Cache-Aware FastConformer-RNNT de 638 M de parametros. El encoder consta de 24 capas FastConformer con proyecciones QKV fusionadas (`[3072, 1024]`), atencion relativa con `relative_k_proj` horneada estaticamente en FP64 para `P = 62` offsets y caches KV de tamano fijo `C = 56`. El submuestreo es un Conv2d causal de 3 etapas que aplica un factor 8x (1 frame de encoder equivale a 80 ms). El decodificador RNN-T combina un predictor LSTM de 2 capas con un joint con `argmax` dentro del grafo.

La ingenieria de la conversion, documentada en la model card, incluye varias decisiones destacables: reescalado estatico en potencias de dos (`L00 = 1/64`, `L01..23 = 1/8`, `conv = 1/4`) plegado algebraicamente en los pesos para evitar desbordamientos FP16 sin coste en runtime; particionado del encoder en tres chunks equilibrados (L00..L07, L08..L15, L16..L23+head) con `outputBackings` de copia cero; reincorporacion de las claves posicionales seno/coseno en FP64 y condicionamiento de idioma mediante un simple lookup de fila en `prompt_biases.bin` (`auto = 101`). No se detalla en la informacion disponible el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF/DPO).

## Capacidades

- Reconocimiento automatico del habla en streaming con latencia objetivo de 560 ms por chunk (`lookahead = 6`, 7 frames de encoder por chunk).
- Multilingue: 40 variantes de idioma-locale mas deteccion automatica de idioma mediante biases de prompt precalculados.
- Inferencia completamente local en dispositivo Apple (iPhone/iPad con iOS 18+, Mac con macOS 15+), con el encoder al 100 % en la Neural Engine (2.275 de 2.275 operaciones) y decodificacion RNN-T en CPU con `Accelerate.BNNSGraph`.
- Greedy decoding con hasta 10 simbolos por frame y `argmax` dentro del grafo del joint, sin asignaciones en heap.
- Entrada de audio a 16 kHz mono Float32; preprocesado Log-Mel de 128 bins (Slaney) en CPU del host.
- No dispone de tool calling, agentes, vision, audio (entrada distinta de ASR) ni modo thinking, por ser un modelo exclusivamente de reconocimiento del habla.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones iOS: integrar los cinco bundles `.mlmodelc` en una app con `AVAudioEngine` para transcribir llamadas, reuniones o notas de voz sin enviar audio a la nube; encaja por su ejecucion 100 % en dispositivo y su tier de 560 ms.
- Dictado multilingue offline: el modelo selecciona sincronizacion de idioma via `prompt_biases.bin`, adecuado para teclados o asistentes de dictado que cambian entre los 40 idiomas soportados sin reconexion.
- Subtitulado en vivo en Mac: usando el encoder a 34-36x RTFx sobre chunks de 560 ms, es viable generar subtitulos sincronizados para video o presentaciones locales.
- Asistentes de voz on-device que requieren privacidad: transcripcion de comandos de voz o llamadas confidenciales en entornos donde no se permite salida de audio a servicios externos.
- Accesibilidad: transcripcion en directo de conversaciones para personas con discapacidad auditiva en iPhone/iPad, gracias a la ejecucion local sin dependencia de red.
- Pistas de reuniones grabadas en batch: procesar ficheros WAV mediante el pipeline host (Log-Mel) y los bundles ANE, util en Mac para actas multipartito en varios idiomas.

## Benchmarks y rendimiento

La model card aporta metricas de rendimiento y paridad numerica medidas en dispositivo, no benchmarks academicos (por ejemplo WER) del modelo base:

| Metrica | Resultado medido |
|---|---|
| Tamano del bundle | 654,14 MB (-73 % frente a 2,4 GiB en FP32 safetensors) |
| Residencia en ANE | 100,00 % (2.275 de 2.275 ops; 0 GPU, 0 CPU via `MLComputePlan`) |
| Velocidad del encoder | 15,66-16,41 ms por chunk de 560 ms (34-36x RTFx, 100 % `outputBackings`) |
| Decodificacion RNN-T | 0,995 ms por token (0,547 ms decoder 1T + 0,448 ms joint MT via `BNNSGraph`) |
| Paridad numerica | 7/7 tokens identicos exactos (SNR de 30,4-32,7 dB, cos >= 0,9995, 0 NaN) |
| Filtro Mel | 129 KB, `mel_filters.bin` Float32 [257, 128], exacto Slaney, 130,75 dB vs HF |

No se han publicado resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K en la informacion disponible para este modelo (ni aplicarian, al ser un modelo de ASR).

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (ANE integrada) con iOS 18+ o macOS 15+; el encoder requiere Neural Engine y no esta pensado para GPU Apple ni CPU pura.
- Tamano en disco: 654,14 MB para el bundle de modelos; el repo completo ocupa 0,7 GB.
- Memoria: caches KV estaticas de 56 frames y caches convolucionales de 8 frames; no se especifica RAM exacta en la informacion disponible.
- No cabe ni esta previsto en GPU NVIDIA ni AMD: es un formato CoreML especifico de Apple.
- Opciones de despliegue: `MLModel` y `BNNSGraphCompileFromFile` en apps nativas; descarga del bundle con `hf download bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML --local-dir ./nemotron-3.5-asr-coreml`. No es compatible con vLLM, llama.cpp u Ollama, al ser ASR, no LLM.
- Latencia y throughput: encoder 15,66-16,41 ms por chunk de 560 ms (34-36x RTFx); decoder 0,547 ms/token; joint 0,448 ms/token; decodificacion total 0,995 ms/token.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / plataforma | Contexto streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML` | 638 M | CoreML `.mlmodelc` / ANE + BNNSGraph, iOS 18+, macOS 15+ | Caches C=56, lookahead 6 (560 ms) | OpenMDW-1.1 | Hugging Face (51 descargas) |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (modelo base) | 638 M | Safetensors FP32 (2,4 GiB) / GPU NVIDIA | Cache-Aware FastConformer-RNNT en streaming | OpenMDW-1.1 | Hugging Face / NVIDIA |
| Whisper-large-v3 (referencia de ASR multilingue) | 1.550 M | PyTorch / ONNX / CoreML comunitario | No nativo en streaming (requiere chunking) | MIT | Amplia |
| Alternativas streaming on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: las cifras de Whisper corresponden a conocimiento general del modelo, no a informacion proporcionada en la ficha; no hay datos de WER comparativos en la informacion disponible.

## Limitaciones y advertencias

- Solo ejecucion en Apple: la conversion CoreML `.mlmodelc` no es portable a otros sistemas; el proyecto no ofrece pesos GGUF ni safetensors.
- Licencia OpenMDW-1.1: es una licencia `other`; hay que revisar sus terminos (`https://openmdw.ai/license/1-1/`) antes de uso comercial.
- Dependencia del modelo base: las prestaciones y posibles sesgos derivan de NVIDIA; no se documentan sesgos, WER por idioma ni calidad en el modelo card suministrado.
- Latencia acotada: el tier de 560 ms puede ser insuficiente para aplicaciones de interaccion muy rapida; no se documentan otros tiers con esta conversion.
- Riesgo de alucinacion de transcripcion: no se reportan medidas de robustez frente a ruido, acentos o audio fuera de dominio; sin WER no es posible cuantificarlo.
- Sin soporte en la informacion disponible para tool calling, agentes ni capacidades de LLM; si se necesita un LLM, no es el modelo adecuado.
- Requiere ficheros sidecar (`decoder_embedding_fp16.bin`, `prompt_biases.bin`, `mel_filters.bin`, tokenizer y configs) junto a los `.mlmodelc`; un empaquetado incompleto rompe la inferencia.
- La decodificacion es greedy (sin beam search), lo que puede limitar la precision frente a decodificadores con busqueda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Descarga CLI: `hf download bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML --local-dir ./nemotron-3.5-asr-coreml`
