# BitesBytesLab/speaker-diarization-community-1-CoreML

## Resumen

`BitesBytesLab/speaker-diarization-community-1-CoreML` es una conversión a CoreML de `pyannote/speaker-diarization-community-1` (revisión `3533c8cf8e369892e6b79ff1bf80f7b0286a54ee`), el pipeline de diarización de hablantes de Pyannote Audio 4.0, orientada a ejecución completamente local en Apple Neural Engine (ANE) y `Accelerate.BNNSGraph` sobre iOS 18+ y macOS 15+. El modelo no es un transformer generativo: es un pipeline de audio compuesto por `PyanNet` (SincNet + BiLSTM de 4 capas + clasificador) para segmentación, un backbone `WeSpeakerResNet34` para extracción de embeddings de hablante y un clusterizador VBx con parámetros PLDA en FP64.

Su relevancia reside en el empaquetado: un payload desplegable de 21,30 MiB, sin pérdida de cuantización, con un runtime Swift 6 de cuatro archivos y sin dependencias externas. El autor reporta paridad numérica frente a PyTorch FP32 (ΔDER de 0,0263 % en una muestra real de 30,28 s con tres hablantes) y un presupuesto combinado de 10,88 ms por fragmento de 10 s en iPhone 17 Pro (A19 Pro).

El modelo cubre detección de actividad de voz, detección de cambio de hablante, detección de solapamiento y diarización regular y exclusiva, con etiquetado multilingüe según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: PyanNet (SincNet + BiLSTM de 4 capas + clasificador) para segmentación; WeSpeakerResNet34 (CNN) para embeddings; clusterizador VBx con PLDA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio fija de 10 s (160.000 muestras a 16 kHz mono) |
| Tipos de cuantizacion | FP32 (PyanNet y proyección seg1), FP16 (WeSpeakerResNet34), FP64 (parámetros PLDA y plegado de BatchNorm) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; el pipeline es independiente del idioma) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CoreML `.mlmodelc` precompilado (MLProgram) + binarios crudos `.bin` (FP32/FP64) + `config.json` |

Artefactos incluidos:

| Artefacto | Tamano | Precision y layout | Backend recomendado | Rol |
|---|---:|---|---|---|
| `pyannet_seg_fp32.mlmodelc` | 5,71 MiB | FP32, estático `[1, 1, 160000] → [1, 589, 7]` | `Accelerate.BNNSGraph` o CoreML `.cpuOnly` | Segmentación PyanNet |
| `wespeaker_resnet34_fp16.mlmodelc` | 10,21 MiB | FP16, estático `[1, 1, 80, 998] → [1, 256, 10, 125]` | CoreML `.cpuAndNeuralEngine` | Backbone convolucional WeSpeakerResNet34 |
| `seg1_fp32.bin` | 5,00 MiB | FP32 crudo (`weight [256, 5120]` + `bias [256]`) | CPU host (`cblas_sgemm`) | Proyección 5120 → 256 tras `StatsPool` |
| `plda_fp64.bin` | 389 KiB | FP64 crudo (`mean1`, `lda`, `mean2`, `mu`, `tr`, `psi`) | CPU host (`cblas_dgemm`) | Transformación xvec y parámetros PLDA para VBx |
| `config.json` | 4 KiB | JSON | CPU host | Formas, offsets, hashes SHA-256, tabla powerset, hiperparámetros Fbank y VBx |
| `PyannoteDiarizationKit/` | 28 KiB | Swift 6.0 (iOS 18+ / macOS 15+) | Swift + Accelerate + CoreML | Runtime de 4 archivos (`KaldiFbank`, `DiarizationModels`, `VBxClusterer`, `DiarizationPipeline`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre el entrenamiento en la model card: no constan número de tokens, composición del dataset ni si hubo RLHF o DPO. El modelo es una conversión de inferencia del checkpoint `pyannote/speaker-diarization-community-1`, por lo que hereda las características de entrenamiento del modelo base, que no se detallan aquí.

La innovación técnica de esta conversión es el reparto heterogéneo de motores. `PyanNet` se mantiene en FP32 sobre `BNNSGraph` porque su entrada de 160.000 muestras supera el límite de 16.384 por eje del ANE y su `InstanceNorm1d(1)` sobre 160.000 muestras es vulnerable a desbordamiento o subdesbordamiento de varianza en FP16; además, el BiLSTM de 4 capas presenta riesgo de `SIGABRT` en `GPURNNOps` de Metal. La `ParamSincFB` se hornea en FP64 como una `Conv1d(1, 80, 251, stride=10)` estática, eliminando operaciones `sin`/`cos` del grafo MIL. El relleno por la cola es estático a 10 s para replicar el comportamiento de `InstanceNorm1d` del upstream.

`WeSpeakerResNet34` se ejecuta una sola vez por fragmento de 10 s en ANE (el upstream lo ejecuta tres veces, una por máscara de hablante local), con `StatsPool` ponderado y `seg_1` en CPU host, lo que elimina dos tercios del cómputo del ResNet34. Los 36 pares `Conv+BN` se pliegan en FP64 y se anulan 11 canales muertos en `resnet.bn1` cuyo `running_var` llega a `2.412e-25`, por debajo del mínimo normal FP16 (`6.10e-5`). El Fbank de Kaldi se calcula en una sola pasada sobre la grabación completa con ventana Hamming, `preemphasis=0.97`, FFT de 512 puntos y 80 bins Mel entre 20 y 8000 Hz, reutilizando el FFT diez veces.

## Capacidades

- Diarización de hablantes regular y exclusiva sobre audio mono a 16 kHz.
- Detección de actividad de voz (VAD).
- Detección de cambio de hablante.
- Detección de solapamiento de voz.
- Extracción de embeddings de hablante de 256 dimensiones mediante WeSpeakerResNet34.
- Clusterización VBx con transformación xvec y PLDA en FP64.
- Procesamiento local en dispositivo con Apple Neural Engine y `BNNSGraph`.
- Soporte multilingüe (independiente del idioma del audio).
- No dispone de tool calling, función de agente ni razonamiento multi-paso: es un pipeline de audio, no un modelo de lenguaje.

## Casos de uso

- Transcripción de reuniones en iOS y macOS: el pipeline segmenta quién habla y cuándo sobre fragmentos de 10 s, de modo que una app de notas puede etiquetar hablantes antes de pasar el audio a un motor ASR. El presupuesto de 10,88 ms por fragmento permite procesar una grabación de 10 minutos en unos 6,5 s en iPhone 17 Pro.
- Actas y resúmenes de entrevistas en local: al ejecutarse íntegramente en el dispositivo, el audio sensible no sale del terminal, lo que encaja con requisitos de privacidad en entornos sanitarios o jurídicos.
- Análisis de llamadas de atención al cliente: la detección de solapamiento y de cambio de hablante permite medir tiempos de habla por agente y cliente, útil para métricas de calidad.
- Subtitulado y locución en apps de accesibilidad: la diarización exclusiva asigna cada tramo a un único hablante, lo que simplifica la presentación de subtítulos con etiquetas de interlocutor.
- Investigación en procesamiento de voz: el paquete permite reproducir el pipeline de Pyannote Audio 4.0 en Apple Silicon sin GPU NVIDIA, con paridad numérica verificada frente a PyTorch FP32 (ΔDER de 0,0263 % en la muestra de prueba).
- Archivado y búsqueda de grabaciones: la salida de segmentos con hablante permite indexar un archivo de audio por interlocutor y recuperar fragmentos por hablante.
- Sistemas de reunión en tiempo real: con `step=1.0s` y ~92× RTFx, el pipeline puede alimentar una interfaz que muestre el hablante activo con latencia de segundos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de ingeniería del autor, no benchmarks académicos estándar:

| Metrica | Valor | Entorno |
|---|---|---|
| Residencia en ANE de WeSpeakerResNet34 (FP16) | 100,00 % (85/85, 0 GPU / 0 CPU) | iPhone 17 Pro (A19 Pro) |
| Latencia WeSpeakerResNet34 | 3,44 ms por fragmento de 10 s (2.906× RTFx) | iPhone 17 Pro |
| Aceleración vs GPU / CPU (WeSpeaker) | 2,74× / 3,68× | iPhone 17 Pro |
| Similitud coseno ANE ↔ FP32 (embedding 256-d) | min_cos 0,999988–0,999995 (46,3–49,8 dB), 0 NaN/Inf | iPhone 17 Pro |
| Latencia PyanNet (BNNSGraph FP32) | 7,44 ms por fragmento de 10 s (1.343× RTFx) | iPhone 17 Pro |
| Paridad PyanNet vs PyTorch FP32 | 120,8–126,1 dB; 100,00 % de coincidencia en `argmax` powerset | iPhone 17 Pro |
| Presupuesto combinado | 10,88 ms por fragmento de 10 s secuencial (~92× RTFx con `step=1.0s`) | iPhone 17 Pro |
| Memoria (`phys_footprint`) | 60,5 MiB (+51,8 MiB sobre la línea base) | iPhone 17 Pro |
| Paridad extremo a extremo Swift 6 | regular = 99,992 %; ΔDER = 0,0263 % | Muestra de 30,28 s, 3 hablantes, con solapamiento, silencio, −40 dBFS y clipping |
| Tiempo de re-clusterización `cluster()` | 2,52 ms | iPhone 17 Pro |
| Paridad de Fbank de Kaldi en una pasada | 118,24 dB frente a Fbank por fragmento | Host |

No se han publicado resultados de benchmarks estándar (DER sobre AMI, VoxConverse, DIHARD u otros) en la información disponible.

## Requisitos de hardware

- Plataformas soportadas: iOS 18+ y macOS 15+ con Apple Silicon; el paquete `.mlmodelc` está precompilado para MLProgram.
- Memoria: 60,5 MiB de `phys_footprint` medidos en iPhone 17 Pro, con 51,8 MiB adicionales sobre la línea base de la app.
- Almacenamiento: 21,30 MiB de payload desplegable.
- Aceleradores: Apple Neural Engine para WeSpeakerResNet34; `Accelerate.BNNSGraph` o CoreML `.cpuOnly` para PyanNet; CPU host para `seg1` y PLDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el paquete es exclusivo de CoreML y no incluye pesos en safetensors ni GGUF.
- Despliegue: Swift Package Manager con `PyannoteDiarizationKit` (4 archivos, sin dependencias); no se ofrece integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,88 ms por fragmento de 10 s en iPhone 17 Pro, equivalente a ~92× RTFx con `step=1.0s`; no hay mediciones publicadas para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BitesBytesLab/speaker-diarization-community-1-CoreML` | no disponible | Fragmentos de 10 s (160.000 muestras) | Paridad ΔDER 0,0263 % frente a PyTorch FP32; 10,88 ms por fragmento en iPhone 17 Pro | CC-BY-4.0 | CoreML para iOS 18+ / macOS 15+ |
| `pyannote/speaker-diarization-community-1` (modelo base) | no disponible | Fragmentos de 10 s | Referencia de la conversión; el autor reporta paridad numérica | no disponible en la información proporcionada | PyTorch, ecosistema `pyannote.audio` |
| Otras conversiones CoreML de diarización | no disponible | no disponible | no disponible | no disponible | no disponible |

Los campos marcados como no disponibles no constan en la información proporcionada; no se han encontrado alternativas comparables documentadas en la búsqueda.

## Limitaciones y advertencias

- El modelo es una conversión de inferencia: no se documentan datos de entrenamiento, sesgos ni evaluación sobre corpus estándar como AMI, VoxConverse o DIHARD.
- El autor no publica tasas de error de diarización (DER) sobre benchmarks públicos; las cifras de paridad son frente al propio PyTorch FP32, no frente a verdad de referencia humana.
- Requiere audio mono a 16 kHz; cualquier otra frecuencia o número de canales debe remuestrearse y mezclarse previamente.
- La entrada de PyanNet es estática a 10 s (160.000 muestras) con relleno por la cola; no admite entradas de longitud variable.
- La etiqueta `multilingual` indica independencia del idioma, pero no se documentan evaluaciones por idioma.
- La licencia CC-BY-4.0 exige atribución; no se especifican restricciones adicionales para uso comercial en la información disponible.
- La licencia del modelo base `pyannote/speaker-diarization-community-1` no se detalla en la model card; conviene verificarla antes de uso comercial.
- El paquete está restringido a iOS 18+ y macOS 15+ con Apple Silicon; no hay soporte para Linux, Windows ni GPU NVIDIA.
- El modelo tiene 5 descargas y 0 likes en el momento de la ficha: es un artefacto reciente y poco validado por la comunidad.
- Las mediciones de latencia proceden de un único dispositivo (iPhone 17 Pro, A19 Pro) y no se han replicado en otros modelos de Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BitesBytesLab/speaker-diarization-community-1-CoreML
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- Revisión del modelo base citada: `3533c8cf8e369892e6b79ff1bf80f7b0286a54ee`
- Repositorio de Pyannote Audio: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
