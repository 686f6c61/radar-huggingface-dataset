# bitsbyteslab/Nemotron-3-Diarization-CoreML

## Resumen

`bitsbyteslab/Nemotron-3-Diarization-CoreML` es una conversión a CoreML del modelo `nvidia/Nemotron-3-Diarization`, orientada a la Apple Neural Engine (ANE) de dispositivos con iOS 18+ y macOS 15+ sobre Apple Silicon. El modelo base es un Transformer de 31 capas con RoPE y 99,23 M de parámetros que resuelve diarización de hablantes (speaker diarization) en audio mono de 16 kHz, con detección de hasta 8 hablantes en orden de aparición y resolución de salida de 10 ms por frame. La conversión usa un esquema Split-Graph que mantiene el frontend (log-Mel, feature stacking, cache AOSC) en CPU del host y ejecuta todo el subgrafo Transformer en ANE con residencia del 100 %.

La relevancia de esta ficha radica en que demuestra que un modelo de diarización de NVIDIA puede ejecutarse íntegramente en el Neural Engine de un iPhone o un Mac sin GPU ni CPU en la inferencia, con un rendimiento medido de 22,99 ms por chunk de 10,24 s (RTFx de 445,5×) en un iPhone 17 Pro (A19 Pro). Se distribuyen dos variantes: una cuantizada W8A16 de 102,07 MB (recomendada para producción) y una referencia FP16 sin pérdida de 188,90 MB. La licencia OpenMDW-1.1 es compatible con uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 31 capas con RoPE, Pre-LN, MHA de 8 cabezas (H=512, FFN=2048), upsampler 8× subpixel y clasificador Conv2d |
| Parámetros totales | 99,23 M (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana estática T=436 frames (preset c128: spkcache=264, fifo=40, chunk=128, rc=4); 10,24 s de audio por chunk |
| Tipos de cuantización | W8A16 per-channel simétrico en 174/187 ops linear 2D + FP16 en L00, L30, head.proj, upsampler.conv y classifier; variante FP16 pura |
| Idiomas soportados | Multilingüe (según etiqueta `multilingual` del autor) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | CoreML `.mlmodelc` (MLProgram) + sidecars binarios FP32 (`embedder_proj_t.bin`, `mel_filters.bin`, `silence_embeds.bin`) y metadatos JSON |

## Arquitectura y entrenamiento

El modelo base es un Transformer de 31 capas con atención multi-cabeza de 8 cabezas, dimensión oculta 512, FFN de 2048 y Pre-LayerNorm. El pipeline de diarización se divide en dos partes: un frontend en CPU del host que calcula log-Mel Slaney de 128 bins (preemph=0,97, n_fft=512, hop=160, win=400, guard=2^-24, sin CMVN), aplica feature stacking 8× y proyecta con `embedder_proj_t.bin` [1024, 512], y un subgrafo CoreML en ANE que ejecuta `input_ln`, las 31 capas Transformer con RoPE estático en FP64, `final_ln`, proyección 512→192, upsampler Conv2d 8× subpixel y clasificador Conv2d 1×1 con salida de logits [1, 8, 1, 3488]. La gestión de hablantes usa una Arrival-Order Speaker Cache (AOSC) y una cola FIFO que operan sobre embeddings de 512 dimensiones pre-encoder, lo que permite mantener el grafo ANE sin estado y con forma estática.

La conversión aplica varias optimizaciones numéricas para estabilidad en FP16: reescalado algebraico zero-op de residuos con `res_scale = 0,25` (reduce la varianza de `final_layer_norm` de 33.622 a 2.101, con margen de 31× frente al máximo FP16), atención explícita con `matmul(q * 0,125, k^T) + attn_mask → softmax → matmul` en lugar de `scaled_dot_product_attention` (que degrada con máscaras aditivas en ANE) y RoPE estático en FP64. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Diarización de hablantes en audio mono de 16 kHz con hasta 8 hablantes identificados en orden de aparición.
- Resolución temporal de 10 ms por frame de salida.
- Detección de actividad de voz (pipeline `voice-activity-detection`).
- Procesamiento en streaming por chunks de 10,24 s con cache AOSC y cola FIFO para mantener consistencia entre chunks.
- Compresión de la cache de hablantes mediante scoring y TopK sobre la AOSC.
- Ejecución 100 % en Apple Neural Engine (1.130/1.130 ops en ANE en la variante W8A16, 0 GPU y 0 CPU en el subgrafo).
- Salida con `outputBackings` zero-copy (30/30) en la variante W8A16.
- Soporte multilingüe según la etiqueta del autor (no se detallan idiomas concretos).
- No se mencionan capacidades de generación de texto, tool calling ni agentes: es un modelo de audio especializado.

## Casos de uso

- Transcripción de reuniones en dispositivo: el modelo segmenta hablantes en audio de 16 kHz con resolución de 10 ms y hasta 8 voces, integrándose en apps de notas de iOS/macOS que transcriben y etiquetan quién habla en cada turno sin salir del dispositivo.
- Grabación de entrevistas o podcasts en iPhone: con 22,99 ms por chunk de 10,24 s (RTFx 445,5× en A19 Pro), se puede procesar audio en tiempo real o casi real mientras se graba, etiquetando hablantes al vuelo.
- Atención al cliente y call centers: el modelo separa agente y cliente en grabaciones mono, permitiendo calcular métricas de tiempo de habla, solapamientos y turnos por participante en pipelines de análisis de calidad.
- Subtitulado y accesibilidad: al producir segmentos de 10 ms con identificador de hablante, se puede alimentar un motor de ASR posterior para generar subtítulos con etiquetas de voz en apps de accesibilidad para iOS.
- Análisis forense o de compliance en macOS: procesar grabaciones largas (el ejemplo del autor cubre 97,7 s con 7 hablantes en 240,9 ms de wall time) localmente en Apple Silicon sin enviar audio a la nube, cumpliendo requisitos de privacidad.
- Diarización embebida en dispositivos sin GPU: al ejecutarse 100 % en ANE con 142,5 MB de `phys_footprint` residente, es adecuado para apps que deben funcionar en segundo plano o en dispositivos con recursos limitados.
- Pipeline de voz para asistentes: la detección de actividad de voz y la separación de hablantes permiten decidir cuándo hay voz y de quién es antes de invocar un ASR o un sistema de diálogo.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (no del modelo base):

| Métrica | W8A16 (102,07 MB) | FP16 (188,90 MB) |
|---|---|---|
| Residencia ANE | 100,00 % (1.130/1.130) | 100,00 % (1.161/1.161) |
| Latencia por chunk de 10,24 s (iPhone 17 Pro, A19 Pro) | 22,99 ms | 24,21 ms |
| RTFx del modelo | 445,5× | 423,0× |
| Recarga en caliente | 41,0 ms | 40,3 ms |
| `outputBackings` zero-copy | 30/30 (100 %) | no disponible |
| `phys_footprint` residente | +88,9 MB (142,5 MB total) | no disponible |
| Prueba end-to-end 97,7 s, 7 hablantes (Swift, iPhone 17 Pro) | 240,9 ms wall time (405,6× wall RTFx) | 260,3 ms (375,3× wall RTFx) |
| SNR frente a PyTorch FP32 | 34,00 dB | 37,32 dB |
| Acuerdo de frames a umbral 0,5 | 99,951 % | 99,977 % |
| Hablantes detectados | 7/7 exactos | 7/7 exactos |

No se han publicado resultados de benchmarks estándar (DER, MMLU, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- Ejecución en Apple Neural Engine: requiere iOS 18+ o macOS 15+ sobre Apple Silicon; verificado en iPhone 17 Pro (A19 Pro) y en macOS Apple Silicon.
- VRAM: no aplica en el sentido de GPU dedicada; el modelo usa memoria unificada. El `phys_footprint` residente medido es de 142,5 MB en la variante W8A16.
- Tamaño en disco: 102,07 MB (W8A16) y 188,90 MB (FP16), más sidecars de ~2,13 MB.
- No cabe en GPU consumer NVIDIA porque el formato es CoreML MLProgram para ANE; no se distribuyen pesos GGUF ni safetensors en este repositorio.
- Despliegue: CoreML con compute units `.cpuAndNeuralEngine`; el frontend (log-Mel, feature stacking, AOSC) se ejecuta en CPU del host con Accelerate/vDSP y cblas_sgemm.
- Latencia y throughput: 22,99 ms por chunk de 10,24 s (W8A16) y 24,21 ms (FP16) en A19 Pro; 240,9 ms de wall time para 97,7 s de audio con 7 hablantes en la prueba end-to-end Swift.
- No se mencionan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI: el formato CoreML no es compatible con esos runtimes.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base `nvidia/Nemotron-3-Diarization` es la referencia directa, pero no se incluyen en la información disponible sus métricas ni las de alternativas de diarización (por ejemplo, modelos de pyannote o NeMo) para establecer una comparativa con datos verificables.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Diarization-CoreML (W8A16) | 99,23 M (base) | T=436 frames (10,24 s/chunk) | CoreML MLProgram | OpenMDW-1.1 | Hugging Face |
| Nemotron-3-Diarization-CoreML (FP16) | 99,23 M (base) | T=436 frames (10,24 s/chunk) | CoreML MLProgram | OpenMDW-1.1 | Hugging Face |
| nvidia/Nemotron-3-Diarization | 99,23 M | no disponible | no disponible | OpenMDW-1.1 | Hugging Face |
| Alternativas de diarización | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en diarización y detección de actividad de voz; no genera texto ni responde preguntas.
- La ventana de procesamiento es estática (T=436 frames, 10,24 s por chunk); audios más largos requieren streaming con la cache AOSC y la cola FIFO, lo que puede introducir errores acumulados en la asignación de hablantes.
- El máximo de hablantes soportado es 8; escenarios con más voces simultáneas no están cubiertos.
- La cuantización W8A16 reduce el SNR frente a PyTorch FP32 a 34,00 dB (frente a 37,32 dB en FP16) y el acuerdo de frames al 99,951 %; para aplicaciones que exijan máxima fidelidad numérica debe usarse la variante FP16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- La licencia OpenMDW-1.1 es compatible con uso comercial según el autor, pero deben revisarse sus términos completos antes de desplegar en producción.
- El modelo solo se ha verificado en iPhone 17 Pro (A19 Pro) y macOS Apple Silicon; el rendimiento en otros chips Apple (A16, A17, M1, M2, etc.) no está documentado en la información disponible.
- Riesgo de sesgo y alucinación en la asignación de hablantes no cuantificado en la información disponible; no se publican métricas de DER (Diarization Error Rate).
- No se detallan los idiomas concretos soportados más allá de la etiqueta `multilingual`.

## Enlaces

- Hugging Face: https://huggingface.co/bitsbyteslab/Nemotron-3-Diarization-CoreML
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Paper referenciado (arXiv:2611.12246): https://arxiv.org/abs/2611.12246
- Licencia OpenMDW-1.1: no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
