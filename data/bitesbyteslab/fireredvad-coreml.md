# BitesBytesLab/FireRedVAD-CoreML

## Resumen

FireRedVAD-CoreML es una conversión precompilada a CoreML (formato `.mlmodelc`, ML Program para iOS 18+ y macOS 15+) del modelo FireRedTeam/FireRedVAD, desarrollada por BitesBytesLab. Incluye tres variantes: un detector de actividad de voz (VAD) en streaming causal, un VAD offline y un detector de eventos de audio (AED) de tres clases (voz, canto y música). El objetivo es ofrecer inferencia local en Apple Silicon sin dependencias externas, mediante un runtime en Swift 6 (`FireRedVADKit`) que solo usa `Accelerate` y `Foundation`.

El modelo subyacente es una red DFSMN (Deep Feedforward Sequential Memory Network) de 8 capas con unos 568K–589K parámetros por variante, lo que permite que cada grafo ocupe entre 2,21 y 2,29 MiB en FP32 y quepa íntegramente en la caché L2 de los núcleos de rendimiento de Apple Silicon. La conversión aplica fusiones algebraicas exactas (plegado estático de CMVN en FP64, fusión de las operaciones FSMN en convoluciones depthwise únicas y chunking con solapamiento de 160 frames), verificadas frente a PyTorch con SNR de 114–143 dB y cero cambios de decisión en las pruebas publicadas.

Su relevancia radica en que demuestra que un VAD/AED de calidad puede ejecutarse en tiempo real en un iPhone con un consumo de cómputo mínimo (31,2 µs por frame en un A19 Pro, un 0,31 % del presupuesto de 10 ms por frame) y sin cuantización, lo que lo hace adecuado para aplicaciones de voz en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFSMN (Deep Feedforward Sequential Memory Network), 8 capas, convertida a grafo CoreML con `Accelerate.BNNSGraph` |
| Parametros totales | 568K–589K por variante (aproximadamente 2,2–2,3 MiB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio); ventana offline dinámica T en [1, 30000] frames; streaming con T=1 y caché de 1024×19 |
| Tipos de cuantizacion | No se usa cuantización; solo FP32 (el autor indica que no es necesaria ni recomendada a 2,2 MiB) |
| Idiomas soportados | No disponible (el modelo procesa audio; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` (ML Program, FP32) |

## Arquitectura y entrenamiento

La arquitectura es una DFSMN de 8 capas con proyecciones lineales convertidas a `Conv1d(K=1)` en layout channels-first `[1, C, T]`. En las variantes offline (VAD y AED), cada capa combina residual, lookback (K=20, pad=19) y lookahead (K=20, pad=19), y el conjunto se colapsa en una única convolución depthwise simétrica `Conv1d(K=41, pad=20, groups=128)` con el término +1.0 plegado en el tap central en FP64. El resultado son 44 operaciones de cómputo totales (26 convoluciones, 10 ReLU, 7 sumas y 1 sigmoide). En la variante streaming, la fusión produce una `Conv1d(K=20, pad=0, groups=128)` con caché Ping-Pong de 76 KiB en `[1, 1024, 19]`.

La conversión incorpora además el plegado estático de las estadísticas CMVN de Kaldi (`cmvn.ark`) en la primera proyección `fc1` en FP64, de modo que los modelos aceptan directamente Fbank log-Mel de 80 dimensiones con PCM escalado a int16 (× 32768.0), sin fichero auxiliar. Para audio largo se aplica Overlap-Discard con solapamiento de 160 frames, que corresponde al campo receptivo exacto de la red (152 frames pasados y 160 futuros); esto reduce el error en las costuras de 0,515 a 1,19e-7 (151–155 dB) y elimina los 134 frames AED mal clasificados que aparecían con un troceado ingenuo. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, ya que la model card se centra en la conversión a CoreML.

## Capacidades

- Detección de actividad de voz (VAD) causal en streaming, con estado recurrente y caché interna de 76 KiB.
- VAD offline sobre grabaciones de hasta 30000 frames (unos 300 s a 100 frames/s), con chunking automático por encima de ese límite.
- Detección de eventos de audio (AED) de tres clases: `speech`, `singing` y `music`.
- Extracción de características Kaldi Fbank de 80 dimensiones en Swift nativo con `Accelerate/vDSP`, con SNR de 126–128 dB frente a `kaldi_native_fbank`.
- Postprocesado de probabilidades incluido en `VADPostprocessor` (umbrales por defecto en `config.json`).
- Ejecución en CPU con `BNNSGraph` y `TargetSingleThread = true`, sin asignaciones de heap durante el streaming en tiempo real.
- No incluye tool calling, agentes, razonamiento multilingüe ni capacidades de visión o texto; es un modelo exclusivamente de audio.

## Casos de uso

- Detección de voz en asistentes y apps de voz en iOS/macOS: el modelo streaming procesa frames de 10 ms en 31,2 µs (p99 de 39,0 µs), lo que deja más del 99 % del presupuesto de frame libre para el reconocedor de voz posterior y permite activar el ASR solo cuando hay voz.
- Segmentación de grabaciones largas antes de transcribir: el VAD offline con Overlap-Discard de 160 frames procesa audio de 22 s en 1,549 ms (14 213× RTFx) con 0 cambios de decisión frente a PyTorch, ideal para trocear reuniones o podcasts en un servidor Mac o en el propio dispositivo.
- Clasificación de contenido musical y vocal: el AED de tres clases etiqueta tramos de voz, canto y música en apps de edición de audio o plataformas de contenido, con salida por frame `probs[1, 3, T]`.
- Control de ruido y supresión en llamadas: el VAD en streaming alimenta un pipeline de cancelación de ruido que solo procesa los tramos con voz, reduciendo el consumo energético en dispositivos móviles.
- Indexación y búsqueda de archivos de audio: el VAD offline permite generar marcas temporales de voz para indexar bibliotecas de grabaciones sin enviar el audio a la nube.
- Integración en pipelines de accesibilidad: detección de voz y música en tiempo real para subtitulado automático o avisos de eventos sonoros en apps de iOS con requisitos de privacidad estrictos (todo en el dispositivo).
- Sistemas de vigilancia de audio en el borde: el AED puede ejecutarse de forma continua en un Mac o iPhone con un workspace de 97 KiB y compilación de 11,86 ms, sin dependencias de red.

## Benchmarks y rendimiento

Los datos publicados corresponden a la conversión CoreML frente a la implementación original en PyTorch con `kaldi_native_fbank`, sobre el fichero oficial `event.wav` (22,02 s, 2200 frames), y a mediciones en un iPhone 17 Pro (A19 Pro) con iOS 26.2.

| Modelo | SNR por capa | SNR de salida `probs` | max abs Δp | Cambios de decisión |
|---|---|---|---|---|
| VAD | 118,20–131,57 dB | 143,29 dB | 4,77e-7 | 0 / 2200 |
| AED | 114,89–127,55 dB | 128,38 dB | 2,15e-6 | 0 / 6600 |
| Stream-VAD (2200 pasos) | 117,45–128,67 dB | 137,94 dB | 8,34e-7 | 0 / 2200 |

Auditoría de costuras en audio de 70,5 s (T=7052, chunk=2000, overlap=160): VAD 155,25 dB (0 cambios), AED 151,31 dB (0 cambios), frente a 26,97 dB y 134 cambios con troceado duro.

Frontend Fbank en Swift nativo (iPhone 17 Pro):

| Audio | Latencia offline / velocidad | SNR vs `kaldi_native_fbank` | Streaming (chunks de 160 muestras) | SNR stream vs offline |
|---|---|---|---|---|
| `hello_en.wav` (2,24 s) | 0,129 ms (17 366× RTFx) | 126,28 dB | 0,237 ms | 155,78 dB |
| `hello_zh.wav` (2,32 s) | 0,365 ms (6 356× RTFx) | 126,22 dB | 0,591 ms | 155,62 dB |
| `event.wav` (22,02 s) | 1,549 ms (14 213× RTFx) | 128,16 dB | 3,348 ms (1,52 µs/frame) | 157,78 dB |

Stream-VAD en tiempo real: compilación 11,86 ms, workspace 97,0 KiB, caché 76 KiB × 2 Ping-Pong; 31,2 µs/frame de media (p50 31,0 µs, p99 39,0 µs, 319× RTFx, 0,31 % del presupuesto de 10 ms), 122,97 dB frente a PyTorch (max abs Δp = 4,53e-6, 0 cambios). En `hello_en` y `hello_zh`: 32,2 y 29,9 µs/frame, 128,25 y 126,21 dB, 0 cambios. Como referencia en el mismo dispositivo, `MLModel(.cpuOnly)` estándar tarda 24,77 ms en cargar y 59,8 µs/frame (167× RTF).

## Requisitos de hardware

- VRAM/memoria: cada variante ocupa 2,21–2,29 MiB en FP32 (6,78 MiB las tres juntas); el workspace de streaming es de 97,0 KiB y la caché de 76 KiB × 2.
- GPU recomendadas: no requiere GPU; el autor indica que `BNNSGraph` en CPU/AMX evita el overhead de ANE/IOSurface y la deriva de FP16.
- Compatibilidad: Apple Silicon (verificado en iPhone 17 Pro con A19 Pro); requiere iOS 18+ o macOS 15+ para ML Program.
- Cabe en cualquier dispositivo Apple Silicon, incluidos iPhone y Mac de gama de entrada, por el tamaño reducido del grafo.
- Despliegue: CoreML con `Accelerate.BNNSGraph` y el paquete Swift 6 `FireRedVADKit` (tres ficheros: `KaldiFbank`, `FireRedVADEngine`, `VADPostprocessor`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 31,2 µs/frame en streaming (319× RTFx) y 1,549 ms para 22,02 s en offline (14 213× RTFx); compilación del grafo en 5,8–11,9 ms.
- El autor indica que no se necesita ni se recomienda cuantización a 2,2 MiB.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos VAD/AED. Como referencia interna, la propia model card compara la ejecución vía `BNNSGraph` con `MLModel(.cpuOnly)` estándar en el mismo dispositivo: 11,86 ms de compilación y 31,2 µs/frame frente a 24,77 ms de carga y 59,8 µs/frame, respectivamente.

## Limitaciones y advertencias

- La model card no documenta sesgos, composición del dataset de entrenamiento ni tasas de alucinación o falsos positivos/negativos del VAD/AED original.
- El modelo está especializado en audio (voz, canto y música); no realiza transcripción ni comprensión semántica del contenido.
- La ventana offline está limitada a T en [1, 30000] frames; para grabaciones más largas es obligatorio usar el chunking con solapamiento de 160 frames para evitar errores en las costuras.
- La variante streaming es causal (N1=20, N2=0) y puede comportarse de forma distinta a la offline (N1=20, N2=20) en los bordes de los segmentos.
- Requiere iOS 18+ o macOS 15+ y hardware Apple Silicon; no es portable a otras plataformas sin reconvertir el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es FireRedTeam/FireRedVAD y conviene verificar los términos de ese repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados publicados.
- El autor recomienda no cuantizar; aplicar FP16 o cuantización podría degradar la precisión (la model card cita una SNR de ~50 dB en FP16 frente a 117–147 dB en FP32).

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/FireRedVAD-CoreML
- Modelo base: https://huggingface.co/FireRedTeam/FireRedVAD
- Paper referenciado en los tags: arxiv:2603.10420 (no se dispone de URL verificada en la información proporcionada)
- Referencia técnica citada: WWDC24 sesión 10211 (Accelerate.BNNSGraph)
