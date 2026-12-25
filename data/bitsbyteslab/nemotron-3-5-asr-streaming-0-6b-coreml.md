# bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML

## Resumen

`bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML` es una conversión optimizada a CoreML del modelo de reconocimiento automático del habla `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicada por el usuario bitsbyteslab. Se trata de un sistema ASR en streaming con arquitectura Cache-Aware FastConformer-RNNT de 24 capas y 638 millones de parámetros en FP32, diseñado para ejecutarse íntegramente en el Apple Neural Engine (ANE) de dispositivos con iOS 18 o macOS 15 en adelante.

El problema que resuelve es la transcripción de voz en tiempo real completamente offline en hardware Apple Silicon, sin depender de servidores externos ni de GPU dedicadas. El paquete pesa 654,14 MB (un 73 % menos que los 2,4 GiB del `model.safetensors` original en FP32) y está diseñado para una latencia de streaming de 560 ms con un lookahead de 6 frames.

Su relevancia radica en el nivel de optimización: el 100 % de las operaciones del encoder (2.275 de 2.275) residen en ANE, con un rendimiento de 34,1–35,7× RTFx sobre audio en streaming y paridad exacta token a token con la implementación de referencia en PyTorch FP32. Soporta 36 idiomas, entre ellos español, inglés, alemán, francés, árabe, japonés, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-Aware FastConformer-RNNT (24 capas, encoder FastConformer + decoder LSTM 2 capas + joint) |
| Parametros totales | 638,00 M (FP32 en el modelo original; encoder de 604,55 M en el paquete CoreML) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Cache KV estática de C=56 frames + cache convolucional de 8 frames; latencia de streaming de 560 ms (lookahead = 6, 7 frames de encoder por chunk) |
| Tipos de cuantizacion | W8A16 (per-channel simétrica) en capas del encoder, W8A32 en el RNNT, FP16 en capas L00, L23, proyectores y subsampling |
| Idiomas soportados | 36 idiomas: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | CoreML MLProgram (`.mlmodelc`) + binarios crudos FP16/FP32 para sidecars |

## Arquitectura y entrenamiento

El modelo base es un Cache-Aware FastConformer-RNNT de NVIDIA con 24 capas de encoder, subsampling convolucional causal de 3 etapas (Conv2d depthwise-separable 8×) y un decoder RNN-T formado por una LSTM de 2 capas (640 dimensiones) más una cabeza conjunta que proyecta a 13.088 tokens. El vocabulario es SentencePiece BPE con `vocab_size = 13088` y `blank_token_id = 13087`. La entrada es audio mono PCM a 16 kHz, procesado mediante un banco de filtros Mel Slaney de 128 bins.

La conversión a CoreML se estructura en un pipeline dividido entre host CPU, ANE y `Accelerate.BNNSGraph`: la extracción Mel corre en host con vDSP, el encoder completo (subsampling + 3 chunks de capas) se ejecuta al 100 % en ANE con `outputBackings` zero-copy, y el bucle de decodificación greedy RNN-T corre en `BNNSGraph` con cuantización W8A32 y argmax integrado en el grafo. El modelo usa condicionamiento por prompt de 128 identificadores de idioma precalculados (`default_prompt_id = 101` para modo `auto`) en una tabla de sesgos `[128, 2048]`.

Los datos de entrenamiento originales del modelo base no están detallados en la información disponible de esta conversión; la model card describe únicamente el proceso de conversión y validación. La validación incluyó 7 casos de auditoría en bucle cerrado comparando PyTorch FP32, CoreML GPU y CoreML ANE, con silencio, habla a -40 dBFS y audio recortado 6×.

## Capacidades

- Reconocimiento automático del habla (ASR) en streaming con latencia de 560 ms y lookahead de 6 frames.
- Transcripción multilingüe en 36 idiomas con detección automática de idioma mediante prompt conditioning.
- Funcionamiento completamente offline en dispositivo, sin llamadas a red.
- Ejecución 100 % en Apple Neural Engine, sin uso de GPU ni CPU para el encoder.
- Decodificación RNN-T greedy en tiempo real con 0,995 ms por paso de decodificación.
- Procesamiento de audio con preénfasis 0,97, FFT de 512, ventana de 400 muestras y hop de 160.
- Robustez frente a silencio, audio de baja amplitud y saturación (verificado en auditorías).
- Soporte de inicialización en frío (primer chunk con center=True, 49 frames Mel) y chunks posteriores (56 frames Mel, center=False).

## Casos de uso

- Transcripción en directo en apps iOS/macOS: integración del bundle CoreML en una app nativa para dictado por voz o subtitulado en tiempo real, aprovechando la residencia total en ANE y los 560 ms de latencia para una experiencia conversacional.
- Asistentes de voz offline: sustitución de servicios ASR en la nube en asistentes personales o domésticos que deben funcionar sin conectividad, con detección automática de idioma para usuarios multilingües.
- Reuniones y notas en macOS: captura en streaming de audio de videollamadas y generación de transcripciones locales sin enviar datos sensibles a terceros, con soporte de los 36 idiomas para equipos internacionales.
- Accesibilidad: subtitulado en directo para personas con discapacidad auditiva en apps de iOS, sin coste de servidor y con privacidad garantizada al no salir el audio del dispositivo.
- Procesamiento por lotes en Mac: transcripción masiva de grabaciones (entrevistas, podcasts, clases) usando el modo step con `center=False` y mayor throughput en Apple Silicon.
- Integración en pipelines de edición de vídeo: generación automática de pistas de subtítulos en Final Cut o DaVinci Resolve en macOS mediante un plugin que consuma el bundle CoreML.
- Sistemas de voz para automoción o entornos sin red: transcripción de comandos o notas en vehículos compatibles con CarPlay y chips Apple, donde la latencia de 560 ms y la ausencia de conexión son requisitos.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (no son benchmarks de precisión WER estándar, sino métricas de ejecución y paridad):

| Metrica | Valor |
|---|---|
| Residencia ANE | 2.275 / 2.275 operaciones (100 %), 0 GPU / 0 CPU |
| Throughput encoder (ANE) | 15,66–16,41 ms por chunk de 560 ms (34,1–35,7× RTFx) |
| `outputBackings` zero-copy | 390 / 390 (100 %) |
| Paso de decodificación RNN-T | 0,995 ms (`decoder(1T)` 0,547 ms + `joint(MT)` 0,448 ms) |
| Paridad token a token con PyTorch FP32 | 7 / 7 casos (100 %) en GPU y ANE |
| Diferencia PT↔ANE | 30,38–32,66 dB, coseno 0,99954–0,99973 |
| Diferencia GPU↔ANE | 37,86–46,32 dB |
| Errores numéricos | 0 NaN / 0 Inf |
| Filtro Mel vs Hugging Face | 130,75 dB de diferencia |

No se han publicado resultados de benchmarks de precisión (WER por idioma) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: dispositivos Apple con Neural Engine, es decir, iPhone y iPad con iOS 18 o superior y Mac con macOS 15 o superior (Apple Silicon).
- VRAM/unificada estimada: el bundle pesa 654,14 MB en disco; en ejecución se añaden los buffers de activación del encoder (7 frames × 640 dimensiones) y las caches KV (C=56) y convolucional (8 frames), lo que en la práctica cabe holgadamente en los 8 GB de memoria unificada de un iPhone/Mac base.
- GPU recomendadas: no aplica; la inferencia está diseñada para ejecutarse en ANE. GPU discreta no disponible ni necesaria.
- Cabe en hardware de consumo: sí, en cualquier dispositivo Apple Silicon con iOS 18+/macOS 15+, incluidos iPhone de gama media reciente y Mac con chip M.
- Opciones de despliegue: CoreML MLProgram nativo (CoreML framework en Swift/Objective-C), `Accelerate.BNNSGraph` para el décoder; no compatible con vLLM, llama.cpp ni Ollama por ser un modelo ASR y no un LLM.
- Latencia y throughput: 560 ms de latencia de streaming, 15,66–16,41 ms por chunk de 560 ms en ANE, 0,995 ms por paso de decodificación en BNNSGraph.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Licencia | Plataforma |
|---|---|---|---|---|
| bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML | 638 M (encoder CoreML 604,55 M) | Cache KV C=56, latencia 560 ms, 36 idiomas | OpenMDW-1.1 | Apple ANE (iOS 18+/macOS 15+) |
| nvidia/nemotron-3.5-asr-streaming-0.6b (original FP32) | 638 M | Mismo modelo base, FastConformer-RNNT con 40 prompts de idioma | OpenMDW-1.1 | PyTorch GPU/CPU (CUDA, MPS) |
| Whisper (large-v3) | 1.550 M | Ventana fija de 30 s, no streaming nativo | MIT | Multiplataforma |
| Conformer-RNNT streaming (linea NVIDIA NeMo) | variable | Streaming por chunks, sin cuantización CoreML | dependiente del modelo base | NVIDIA NeMo / CUDA |

Nota: las comparaciones con Whisper y con otros modelos NeMo son meramente estructurales; no se han publicado resultados de WER comparativos en la información disponible.

## Limitaciones y advertencias

- No se han publicado resultados de WER por idioma en la información disponible, por lo que se desconoce la precisión real en cada uno de los 36 idiomas, especialmente en los de menor recursos (mt, sl, hr, lv, etc.).
- El modelo está restringido a ecosistema Apple (CoreML + ANE + BNNSGraph); no se puede ejecutar en Linux, Windows, Android ni en GPU NVIDIA/AMD.
- La cuantización W8A16/W8A32 introduce pérdida numérica; aunque la paridad token a token es del 100 % en los 7 casos auditados, no se garantiza en todos los registros de audio, acentos o condiciones de ruido.
- El condicionamiento por prompt de idioma (128 IDs) puede tener sesgos hacia idiomas con más datos de entrenamiento; la detección automática (`default_prompt_id = 101`) puede fallar en fragmentos muy cortos o con cambio de idioma dentro del mismo audio.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial, aunque está descrita como commercial-friendly.
- La ventana de contexto en streaming es fija (C=56 frames) y no permite adaptarse a audios extremadamente largos sin segmentación externa.
- El paquete requiere iOS 18+/macOS 15+; dispositivos o sistemas anteriores no son compatibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión recién publicada sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bitsbyteslab/nemotron-3.5-asr-streaming-0.6b-CoreML
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- No se han encontrado papers, blogs, repositorios adicionales o demos en la información disponible.
