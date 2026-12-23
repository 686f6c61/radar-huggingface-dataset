# bitsbyteslab/speaker-diarization-community-1-CoreML

## Resumen

`bitsbyteslab/speaker-diarization-community-1-CoreML` es una conversión a CoreML del modelo `pyannote/speaker-diarization-community-1` de pyannote, optimizada para ejecutarse en el Apple Neural Engine (ANE) y en `Accelerate.BNNSGraph` en dispositivos con iOS 18+ y macOS 15+. El modelo original realiza diarización de hablantes (identificar quién habla y cuándo) sobre audio mono de 16 kHz, incluyendo detección de cambios de hablante y solapamiento de voz. Esta versión empaqueta el pipeline completo (segmentación PyanNet, embeddings WeSpeaker ResNet34, proyección y clustering VBx) en un payload desplegable de 21,30 MiB con un runtime Swift 6 sin dependencias externas.

La relevancia de esta conversión radica en que permite diarización de hablantes totalmente en dispositivo (on-device) en iPhone y Mac con Apple Silicon, sin enviar audio a la nube y con latencias muy bajas: 10,88 ms por fragmento de 10 segundos en un iPhone 17 Pro (A19 Pro), lo que equivale a un factor de tiempo real de aproximadamente 92×. El modelo mantiene una paridad numérica muy alta frente a la implementación PyTorch FP32 original (ΔDER de 0,0263 % en una prueba de 30,28 s con tres hablantes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: PyanNet (SincNet + BiLSTM de 4 capas + clasificador) para segmentación; WeSpeaker ResNet34 para embeddings de hablante; proyección lineal 5120→256; clustering VBx con PLDA |
| Parametros totales | No disponible (el payload desplegable es de 21,30 MiB; los checkpoints PyTorch originales ocupan 32,8 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de audio; procesa fragmentos estáticos de 10 s = 160 000 muestras a 16 kHz) |
| Tipos de cuantizacion | FP32 (PyanNet y proyección), FP16 (WeSpeaker ResNet34), FP64 (parámetros PLDA y plegado de BatchNorm) |
| Idiomas soportados | Multilingüe (el modelo base está etiquetado como multilingual) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CoreML (`MLProgram`, `.mlmodelc` precompilado), binarios crudos FP32/FP64 (`seg1_fp32.bin`, `plda_fp64.bin`) y `config.json` |

## Arquitectura y entrenamiento

El pipeline replica la arquitectura de `pyannote/speaker-diarization-community-1` (revisión `3533c8cf8e369892e6b79ff1bf80f7b0286a54ee`) con una división heterogénea de motores de ejecución. La segmentación PyanNet se ejecuta en FP32 sobre `Accelerate.BNNSGraph` (o CoreML `.cpuOnly`): incluye una SincNet con `ParamSincFB` plegado en FP64 a una `Conv1d(1, 80, 251, stride=10)`, una BiLSTM de 4 capas y un clasificador que produce una salida powerset de `[1, 589, 7]`. El backbone WeSpeaker ResNet34 (capas `conv1..layer4`) se ejecuta en FP16 sobre el ANE con un 100 % de residencia (85/85 operaciones, 0 en GPU y 0 en CPU). La proyección posterior a `StatsPool` (5120→256) y el clustering VBx con parámetros PLDA en FP64 se ejecutan en la CPU del host mediante `Accelerate`.

Las innovaciones técnicas destacables incluyen: plegado estático en FP64 de las 36 capas `BatchNorm2d` y anulación de 11 canales muertos en `resnet.bn1` (con `running_var` de hasta `2,412e-25`, por debajo del mínimo normal FP16), reutilización de FFT en un único pase de Kaldi Fbank (ventana Hamming, `preemphasis=0,97`, 80 bins Mel de 20 a 8000 Hz), y ejecución del ResNet34 una sola vez por fragmento de 10 s en lugar de tres veces como hace la implementación original, lo que elimina dos tercios del cómputo del backbone. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Diarización de hablantes regular y exclusiva sobre audio mono de 16 kHz.
- Detección de cambios de hablante (speaker-change detection).
- Detección de voz solapada (overlapped-speech detection).
- Detección de actividad de voz (voice-activity detection).
- Extracción de embeddings de hablante de 256 dimensiones mediante WeSpeaker ResNet34.
- Clustering VBx con transformación xvec y PLDA para asignar segmentos a hablantes.
- Procesamiento multilingüe (etiqueta `multilingual` en el modelo base).
- Ejecución totalmente en dispositivo en iOS 18+ y macOS 15+ con Swift 6, sin dependencias externas.
- No se mencionan capacidades de generación de texto, tool calling, agentes ni visión (es un modelo de audio).

## Casos de uso

- Transcripción de reuniones en dispositivo: el pipeline identifica qué hablante interviene en cada segmento de una grabación de 10 minutos en aproximadamente 6,5 s en un iPhone 17 Pro, lo que permite etiquetar hablantes en apps de notas sin enviar audio a servidores.
- Aplicaciones de accesibilidad en iOS y macOS: subtitulado en tiempo real con identificación de hablantes para personas con discapacidad auditiva, aprovechando la residencia del 100 % en ANE y el bajo consumo energético.
- Análisis forense o periodístico de grabaciones: separar y contar hablantes en entrevistas o audios con solapamiento de voz, con un ΔDER de 0,0263 % frente a PyTorch FP32, lo que garantiza fidelidad en entornos donde la precisión es crítica.
- Sistemas de reuniones y actas automáticas: integración en apps de productividad que necesitan segmentar intervenciones por hablante antes de pasar el texto a un modelo de lenguaje, con un presupuesto de memoria de 60,5 MiB `phys_footprint`.
- Investigación en procesamiento de audio: uso como referencia on-device para comparar algoritmos de diarización en dispositivos Apple, gracias a la paridad verificada con la implementación PyTorch original.
- Atención al cliente y call centers con requisitos de privacidad: diarización local en Mac con Apple Silicon para analizar llamadas sin salida de datos, con 7,44 ms por fragmento de 10 s en segmentación y 3,44 ms en embeddings.
- Detección de actividad de voz en pipelines de grabación: el modelo puede actuar como filtro previo para activar la grabación solo cuando hay voz, reduciendo el almacenamiento y el consumo en dispositivos móviles.

## Benchmarks y rendimiento

Los datos de rendimiento proporcionados por el autor se refieren a latencia, residencia en ANE y paridad numérica, no a benchmarks estándar de diarización (como DER sobre AMI o VoxConverse). Se presentan a continuación:

| Metrica | Valor | Contexto |
|---|---|---|
| Residencia en ANE (WeSpeaker ResNet34) | 100,00 % (85/85 ops, 0 GPU / 0 CPU) | iPhone 17 Pro (A19 Pro) |
| Latencia WeSpeaker ResNet34 | 3,44 ms por fragmento de 10 s (2 906× RTFx) | iPhone 17 Pro; 2,74× más rápido que GPU, 3,68× más rápido que CPU |
| Latencia PyanNet Segmentation | 7,44 ms por fragmento de 10 s (1 343× RTFx) | iPhone 17 Pro, vía `Accelerate.BNNSGraph` |
| Presupuesto combinado | 10,88 ms por fragmento de 10 s (~92× RTFx con `step=1,0 s`) | iPhone 17 Pro; ~6,5 s para una grabación de 10 minutos |
| Memoria (`phys_footprint`) | 60,5 MiB (+51,8 MiB sobre la línea base) | iPhone 17 Pro |
| Paridad de embedding ANE ↔ FP32 | `min_cos = 0,999988–0,999995` (46,3–49,8 dB), 0 NaN/Inf | Frente a PyTorch FP32 sin plegar |
| Paridad PyanNet | 120,8–126,1 dB; 100,00 % de paridad en `argmax` powerset | Frente a PyTorch FP32 |
| Paridad end-to-end (30,28 s, 3 hablantes con solapamiento, silencio, -40 dBFS, clipping) | `regular = 99,992 %`, ΔDER = 0,0263 % | Frente a PyTorch FP32; re-clustering en 2,52 ms |
| Paridad de Fbank | 118,24 dB | Un solo pase frente a Fbank por fragmento |

No se han publicado resultados de benchmarks estándar de diarización (DER, JER) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el payload desplegable ocupa 21,30 MiB; el uso de memoria en ejecución medido en iPhone 17 Pro es de 60,5 MiB `phys_footprint` (+51,8 MiB sobre la línea base).
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para el Apple Neural Engine (ANE) y `Accelerate.BNNSGraph`. Verificado en iPhone 17 Pro (A19 Pro) y en macOS con Apple Silicon.
- Compatibilidad con GPU de consumo: no aplica para GPU NVIDIA o AMD; requiere Apple Silicon o dispositivos iOS 18+ / macOS 15+.
- Opciones de despliegue: CoreML (`MLProgram`, `.mlmodelc` precompilado) con el runtime Swift 6 `PyannoteDiarizationKit/` (paquete de 4 archivos: `KaldiFbank`, `DiarizationModels`, `VBxClusterer`, `DiarizationPipeline`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 10,88 ms por fragmento de 10 s en iPhone 17 Pro (~92× RTFx con paso de 1,0 s); 3,44 ms para el backbone y 7,44 ms para la segmentación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bitsbyteslab/speaker-diarization-community-1-CoreML` | Pipeline de diarización CoreML (ANE + BNNSGraph) | Payload 21,30 MiB; checkpoints originales 32,8 MB | Audio mono 16 kHz, fragmentos estáticos de 10 s | CC-BY-4.0 | Hugging Face (5 descargas) |
| `pyannote/speaker-diarization-community-1` | Pipeline de diarización PyTorch | 32,8 MB (checkpoints) | Audio mono 16 kHz; procesamiento por fragmentos | No disponible en la información proporcionada | Hugging Face (modelo base) |
| Otras alternativas de diarización (p. ej., WeSpeaker, NeMo) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de diarización no está disponible en la información proporcionada. El modelo es una conversión del pipeline de pyannote y mantiene paridad numérica con él, por lo que su principal diferencia es el runtime (CoreML/ANE frente a PyTorch) y el tamaño del payload.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para audio mono de 16 kHz; no se menciona soporte para audio estéreo ni para otras frecuencias de muestreo sin remuestreo previo.
- Requiere iOS 18+ o macOS 15+ y Apple Silicon; no es ejecutable en GPU NVIDIA, AMD ni en CPU de servidores convencionales sin conversión adicional.
- La ventana de entrada es estática de 10 s (160 000 muestras) con relleno de ceros en la cola; no se usa `RangeDim` en PyanNet porque `InstanceNorm1d` normaliza sobre todo el fragmento.
- El clustering VBx depende de parámetros PLDA en FP64 y de la proyección 5120→256 sin normalizar antes de PLDA; alterar estos pasos puede degradar la paridad.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la diarización puede asignar incorrectamente hablantes en condiciones de solapamiento severo, ruido o canales de audio deficientes; no se proporcionan métricas de DER en condiciones adversas.
- Sesgos conocidos: no se dispone de información sobre sesgos por idioma, acento, género o edad en la documentación proporcionada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y mantener la licencia en redistribuciones.
- El modelo base es `pyannote/speaker-diarization-community-1`; cualquier restricción adicional de la licencia del modelo base debe verificarse antes de uso comercial.
- El repositorio tiene 5 descargas y 0 likes en el momento de la consulta; se trata de una conversión reciente (creada el 22 de diciembre de 2026) sin validación comunitaria extensa.
- La información sobre el entrenamiento del modelo base (datos, número de tokens, técnicas de ajuste) no está disponible en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/bitsbyteslab/speaker-diarization-community-1-CoreML
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- Repositorio de pyannote: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
