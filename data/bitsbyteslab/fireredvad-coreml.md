# bitsbyteslab/FireRedVAD-CoreML

## Resumen

FireRedVAD-CoreML es la conversión precompilada a CoreML (formato `.mlmodelc`, ML Program para iOS 18+ y macOS 15+) del modelo FireRedTeam/FireRedVAD, publicada por el usuario bitsbyteslab. Incluye tres variantes: un detector de actividad de voz en streaming causal (`Stream-VAD`), un VAD offline y un detector de eventos de audio (AED) de tres clases (voz, canto y música). El modelo original emplea una arquitectura DFSMN (Deep Feedforward Sequential Memory Network) de 8 capas con unos 568K-589K parámetros, lo que lo hace extremadamente ligero.

La relevancia de esta conversión radica en que está optimizada específicamente para Apple Silicon mediante `Accelerate.BNNSGraph` en FP32 puro, con fusión algebraica de las capas FSMN en convoluciones depthwise y sin cuantización. Según la model card, se ha verificado extremo a extremo en un iPhone 17 Pro físico con un runtime Swift 6 sin dependencias externas (`FireRedVADKit`), alcanzando latencias de 31 µs por frame en streaming y ratios de tiempo real superiores a 300×.

El paquete completo de los tres modelos ocupa solo 6,78 MiB, lo que permite integrar detección de voz y eventos de audio en aplicaciones iOS/macOS con huella mínima y sin dependencias de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFSMN (Deep Feedforward Sequential Memory Network), 8 capas |
| Parametros totales | 568K-589K por modelo (según variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio; ventana dinámica T ∈ [1, 30000] frames en offline, T=1 en streaming) |
| Tipos de cuantizacion | FP32 puro (sin cuantización; el autor indica que no se recomienda a 2,2 MiB) |
| Idiomas soportados | No disponible (independiente del idioma; procesa características acústicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` (ML Program, iOS 18+ / macOS 15+) |

## Arquitectura y entrenamiento

El modelo base FireRedVAD utiliza una red DFSMN de 8 capas con proyecciones lineales y memoria secuencial FSMN. La conversión a CoreML aplica varias transformaciones: las 18 capas `Linear` se convierten a `Conv1d(K=1)` en layout channels-first `[1, C, T]`; las operaciones FSMN (residual + lookback + lookahead) se fusionan algebraicamente en una única convolución depthwise simétrica `Conv1d(K=41, pad=20, groups=128)` en los modelos offline, y en `Conv1d(K=20, pad=0, groups=128)` en el streaming. Las estadísticas CMVN de Kaldi se pliegan estáticamente en FP64 en la primera proyección `fc1`, de modo que los modelos aceptan directamente Fbank log-Mel de 80 dimensiones sin fichero `cmvn.ark` externo.

El modelo consume características Kaldi Fbank de 80 dimensiones (PCM int16 escalado ×32768,0). En offline, el campo receptivo exacto es de 152 frames pasados y 160 futuros, y el motor aplica Overlap-Discard de 160 frames para audios largos. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si se empleó RLHF/DPO en el modelo original.

## Capacidades

- Detección de actividad de voz (VAD) en modo streaming causal, frame a frame.
- Detección de actividad de voz offline sobre ficheros completos.
- Detección de eventos de audio (AED) con tres clases: voz, canto y música.
- Procesamiento de audio de duración arbitraria mediante chunking con Overlap-Discard (hasta 30.000 frames por chunk en offline).
- Extracción de características Kaldi Fbank 80-dim nativa en Swift mediante `Accelerate/vDSP`.
- Runtime Swift 6 sin dependencias (`FireRedVADKit`) con tres ficheros: `KaldiFbank`, `FireRedVADEngine` y `VADPostprocessor`.
- Ejecución en CPU/AMX con `BNNSGraph` y `TargetSingleThread = true`, sin asignación de heap durante el streaming.

## Casos de uso

- Detección de voz en aplicaciones iOS/macOS: integración directa del `.mlmodelc` en apps nativas para activar o desactivar la captura de micrófono, con latencia de 31 µs por frame y 0,31 % del presupuesto de 10 ms por frame.
- Asistentes de voz en dispositivo: el VAD en streaming permite segmentar turnos de habla antes de invocar reconocimiento de voz, reduciendo el consumo energético al no procesar silencio.
- Transcripción offline por lotes: el VAD offline procesa grabaciones largas con chunking Overlap-Discard (160 frames) y sin errores de costura (SNR 155 dB en el seam), adecuado para pipelines de transcripción en macOS.
- Clasificación de contenido musical: el modelo AED de tres clases permite etiquetar segmentos de voz, canto y música en bibliotecas de audio, con 2,29 MiB de huella.
- Filtrado de audio para reuniones: detección de voz y música para decidir qué segmentos transcribir o archivar en aplicaciones de notas de voz.
- Sistemas de subtitulado en tiempo real: el Stream-VAD causal con caché de 76 KiB y 0 malloc es adecuado para dispositivos con memoria restringida y captura continua.
- Análisis de llamadas o grabaciones de atención al cliente: segmentación automática de voz y música para métricas de calidad y detección de silencios prolongados.

## Benchmarks y rendimiento

Según la model card, verificados en Mac (auditoría de 13 etapas frente a PyTorch + `kaldi_native_fbank`, `event.wav` de 22,02 s / 2.200 frames) y en iPhone 17 Pro físico (A19 Pro, iOS 26.2):

| Modelo | SNR capa a capa (dB) | SNR salida `probs` (dB) | max \|Δp\| | Flips de decisión |
|---|---|---|---|---|
| VAD | 118,20 – 131,57 | 143,29 | 4,77e-7 | 0 / 2.200 |
| AED | 114,89 – 127,55 | 128,38 | 2,15e-6 | 0 / 6.600 |
| Stream-VAD (2.200 pasos) | 117,45 – 128,67 | 137,94 | 8,34e-7 | 0 / 2.200 |

Auditoría de costura en audio largo (70,5 s, T=7052, chunk=2000, overlap=160): VAD 155,25 dB (0 flips), AED 151,31 dB (0 flips), frente a 26,97 dB y 134 flips en partición dura ingenua.

Rendimiento en iPhone 17 Pro:

| Componente | Métrica | Valor |
|---|---|---|
| Fbank offline (`event.wav`, 22,02 s) | Latencia / RTFx | 1,549 ms / 14.213× RTFx |
| Fbank offline vs `kaldi_native_fbank` | SNR | 128,16 dB |
| Stream-VAD compile | Tiempo | 11,86 ms |
| Stream-VAD workspace | Memoria | 97,0 KiB |
| Stream-VAD (`event.wav`) | Latencia media / p99 | 31,2 µs/frame / 39,0 µs |
| Stream-VAD | RTFx | 319× |
| Stream-VAD vs PyTorch | SNR / flips | 122,97 dB / 0 |

## Requisitos de hardware

- VRAM/memoria: 2,21-2,29 MiB por modelo (6,78 MiB los tres); workspace de 97 KiB y caché de 76 KiB × 2 en streaming.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU/AMX mediante `Accelerate.BNNSGraph` en Apple Silicon.
- Cabe en cualquier dispositivo Apple Silicon, incluidos iPhone y Mac con chip de la serie A/M; verificado en iPhone 17 Pro (A19 Pro).
- Opciones de despliegue: CoreML `.mlmodelc` en iOS 18+/macOS 15+; runtime Swift 6 `FireRedVADKit` (SPM, 3 ficheros, solo `Accelerate` + `Foundation`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 31,2 µs/frame en streaming (p99 39,0 µs, 319× RTFx); compilación de 5,8-11,9 ms con `BNNSGraph` frente a ~500 ms en compilación en frío ANE.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos VAD comparables en la información proporcionada. La model card sí compara internamente el despliegue con `BNNSGraph` frente a `MLModel(.cpuOnly)` en el mismo dispositivo: 24,77 ms de carga y 59,8 µs/frame frente a 11,86 ms de compilación y 31,2 µs/frame.

| Alternativa | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FireRedVAD-CoreML (este) | 568K-589K | Ventana dinámica (offline) / T=1 (streaming) | Apache 2.0 | CoreML, iOS 18+/macOS 15+ |
| FireRedTeam/FireRedVAD (original) | No disponible | No disponible | No disponible | Hugging Face (PyTorch) |
| Otras alternativas VAD/AED | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se ejecuta en plataformas Apple con CoreML ML Program (iOS 18+ / macOS 15+); no es portable a Linux, Windows ni Android sin reconversión.
- El modelo está entrenado para detección de voz y tres clases de eventos de audio; no realiza transcripción ni reconocimiento de hablante.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre su composición demográfica o lingüística.
- Riesgo de alucinación no aplica en el sentido habitual (es un clasificador), pero sí existe riesgo de falsos positivos y negativos en condiciones de ruido extremo; los umbrales por defecto están en `config.json`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base FireRedTeam/FireRedVAD no tiene licencia indicada en la información disponible; conviene verificar la licencia del modelo original antes de uso comercial.
- El autor indica que no se recomienda cuantizar a 2,2 MiB por la pérdida de precisión (FP16 cae a ~50 dB frente a 117-147 dB en FP32).
- La verificación se ha realizado con un único dispositivo (iPhone 17 Pro) y un conjunto limitado de audios de prueba; el rendimiento en otros chips puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/bitsbyteslab/FireRedVAD-CoreML
- Modelo base: https://huggingface.co/FireRedTeam/FireRedVAD
- Paper referenciado en tags: arxiv:2603.10420
