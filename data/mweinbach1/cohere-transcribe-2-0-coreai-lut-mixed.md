# mweinbach1/cohere-transcribe-2.0-coreai-lut-mixed

## Resumen

Cohere Transcribe 2.0 (2B) es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por CohereLabs. Esta ficha describe la conversion realizada por mweinbach1 a formato Apple Core AI (`.aimodel`), optimizada para ejecucion nativa en GPU de Apple Silicon mediante el runtime Swift 6 + Core AI + Metal del proyecto `cohere-whisper-coreai`, sin dependencia de Python ni PyTorch en tiempo de ejecucion.

El modelo base es un transformer de 2.000 millones de parametros orientado a transcripcion de audio con soporte de marcas de tiempo a nivel de palabra (10 ms) y deteccion automatica de idioma. La conversion aplica una cuantizacion mixta 4/6-bit con tablas de busqueda (LUT) k-means por canal agrupado, reduciendo el bundle a 1.183 MB, un 3,67x menos que en FP16.

La relevancia de esta variante radica en su rendimiento sobre hardware de consumo Apple: alcanza 64,9x tiempo real en un M3 Ultra (154,3 ms para 10,02 s de audio) y 511 tok/s de decodificacion, con carga en cache de 0,31 s. Esta pensada para aplicaciones de transcripcion local en macOS e iOS, sin envio de audio a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer fusionado + decoder autorregresivo con KV-cache (atencion causal GQA y cross-attention) + cabeza de alineamiento CTC/CNN |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/6-bit con LUT k-means por canal agrupado (`coreai-opt`); cabeza de alineamiento en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas, con deteccion automatica) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI): `encoder.aimodel` 1036,86 MB, `decoder.aimodel` 123,34 MB, `alignment.aimodel` 22,75 MB |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con encoder FastConformer y decoder autorregresivo. La conversion a Core AI aplica varias optimizaciones de grafo: proyecciones QKV fusionadas, `gate_up_proj` SwiGLU fusionado, `BatchNorm1d` plegado en `Conv1d` depthwise, `Conv1d(k=1)` convertido a `nn.Linear`, un unico GEMM para `cross_kv_proj` en todas las capas, y externalizacion de `coreai.rms_norm` y `coreai.rope`.

El decoder emplea una KV-cache en estado con actualizacion in situ (`coreai.slice_update` sobre `key_cache`/`value_cache`) y FlashAttention compuesto (`scaled_dot_product_attention`) tanto para self-attention causal GQA como para cross-attention, con LM head que solo procesa el ultimo token (`[1, 1, 16384]`). La cabeza de alineamiento combina un cabezal CTC de marcas de tiempo a 80 ms con una CNN de fronteras de palabra a 10 ms en float32. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas con deteccion automatica de idioma.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms (cabezal de alineamiento independiente).
- Dos modos de salida: `verbatim` (transcripcion literal) y `clean` (texto normalizado).
- Alineamiento forzado independiente sobre transcripciones existentes.
- Streaming de tokens en tiempo real durante la decodificacion.
- Ejecucion nativa en Apple Silicon (Swift 6 + Core AI + Metal), sin Python ni PyTorch en runtime.
- Integracion como paquete Swift Package Manager (`CohereTranscribeCoreAI`).
- No se documenta soporte de tool calling, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion local de reuniones en macOS: el modelo procesa audio en tiempo real (64,9x RT en M3 Ultra) y genera actas con marcas de tiempo de 10 ms, sin enviar datos a la nube.
- Subtitulado automatico de video: el modo `verbatim` con marcas de tiempo a nivel de palabra permite generar ficheros SRT/VTT con sincronizacion precisa (80 ms CTC + 10 ms CNN).
- Dictado por voz en aplicaciones iOS/macOS: el streaming de tokens y la carga en 0,31 s desde cache permiten retroalimentacion casi instantanea al usuario.
- Alineamiento forzado de transcripciones existentes: el `alignment.aimodel` independiente permite sincronizar guiones o subtitulos ya redactados con el audio original.
- Analisis de llamadas de atencion al cliente: la deteccion automatica de idioma y el soporte de 14 lenguas permiten transcribir conversaciones multilingues en local para su posterior analisis.
- Investigacion en ASR multilingue: la licencia Apache-2.0 y el formato `.aimodel` permiten reproducir y comparar resultados con el modelo base en hardware Apple.
- Procesamiento por lotes de archivos de audio en un Mac: el throughput de 511 tok/s y la ejecucion en Metal permiten transcribir volumenes moderados sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad en M3 Ultra (Swift + Metal) | 64,9x tiempo real (154,3 ms sobre 10,02 s de audio) |
| Velocidad con marcas de tiempo de 10 ms | 63,1x tiempo real (158,7 ms) |
| Throughput de decodificacion | 511 tok/s |
| Tiempo de carga (desde cache) | 0,31 s |
| Tamano total del bundle | 1.183 MB (3,67x menor que FP16) |

No se han publicado resultados de benchmarks de precision (WER, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: aproximadamente 1,2 GB de memoria unificada para el bundle cuantizado 4/6-bit.
- Hardware objetivo: Apple Silicon (M-series) con macOS 27+ o iOS 27+ y Apple Core AI; el rendimiento medido corresponde a un M3 Ultra.
- No esta pensado para GPU NVIDIA/AMD ni para hardware x86; el runtime es Swift + Metal.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos de gama de entrada, aunque el rendimiento escalara con el numero de nucleos GPU.
- Despliegue: CLI nativo `cohere-transcribe` o paquete Swift Package Manager `cohere-whisper-coreai` (v0.1.0 o superior).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un formato propietario de Apple Core AI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core AI (esta ficha) | 2B | no disponible | 14 | Apache-2.0 | `.aimodel`, Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (base) | 2B | no disponible | 14 | Apache-2.0 | Pesos originales (no disponible el detalle) |
| Whisper large-v3 (OpenAI) | 1550M | 30 s de audio | ~99 | MIT | safetensors, multiplataforma |

No se dispone de datos de benchmarks comparativos de precision en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad de plataforma.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 27+ / iOS 27+; no es portable a otras plataformas sin reconversion.
- La cuantizacion mixta 4/6-bit puede degradar la precision de transcripcion respecto al modelo base FP16; no se han publicado metricas de WER para cuantificar la perdida.
- El modelo base puede presentar sesgos linguisticos y de acento no documentados en la informacion disponible.
- Riesgo de alucinacion en audio con ruido, silencios largos o solapamiento de hablantes, comun en sistemas ASR.
- La deteccion automatica de idioma puede fallar en fragmentos cortos o con cambio de idioma intra-frase.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y las dependencias del runtime Swift.
- El repositorio tiene 0 descargas y 0 likes; es una conversion reciente sin validacion comunitaria amplia.
- El bundle no incluye pesos en otros formatos (safetensors, GGUF); la conversion a otros runtimes requeriria trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/mweinbach1/cohere-transcribe-2.0-coreai-lut-mixed
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio del runtime: https://github.com/mweinbach/cohere-whisper-coreai
