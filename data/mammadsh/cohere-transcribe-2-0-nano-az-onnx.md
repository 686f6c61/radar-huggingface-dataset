# mammadsh/cohere-transcribe-2.0-nano-az-ONNX

## Resumen

`mammadsh/cohere-transcribe-2.0-nano-az-ONNX` es la conversion a ONNX del modelo de reconocimiento automatico del habla (ASR) `cohere-transcribe-2.0-nano-az`, una adaptacion al azerbaiyano del modelo base `CohereLabs/cohere-transcribe-2.0-nano`. El modelo original, de 456 millones de parametros y arquitectura FastConformer con decodificador de atencion cruzada, ha sido cuantizado a 4 bits (`MatMulNBits`, `block_size=32`) y exportado para ejecutarse integramente en el navegador mediante Transformers.js, WebGPU o WebAssembly, sin que el audio salga del dispositivo del usuario.

La relevancia de esta ficha radica en que combina dos aspectos poco frecuentes: un modelo ASR afinado especificamente para azerbaiyano (idioma de bajos recursos) y un formato de despliegue orientado a inferencia 100 % offline en cliente. El repositorio ocupa 0,9 GB e incluye dos variantes cuantizadas (`q4` de 544 MB y `q4f16` de 399 MB) que, segun el autor, no presentan degradacion medible frente a la exportacion FP32 de referencia.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para desarrolladores que necesiten transcripcion de voz en azerbaiyano en aplicaciones web, Node.js o Python con ONNX Runtime, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decodificador con atencion cruzada cacheada (`cohere_asr_v2`) |
| Parametros totales | 456 M (modelo base `cohere-transcribe-2.0-nano`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit simetrica `MatMulNBits` (`block_size=32`); variantes `q4` (activaciones FP32) y `q4f16` (activaciones FP16, RMSNorm/Softmax en FP32) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model_q4.onnx`, `decoder_model_merged_q4.onnx` y equivalentes `q4f16`), con ficheros `_data` externos |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `cohere_asr_v2` del modelo base de Cohere Labs: un encoder FastConformer que procesa caracteristicas log-mel de 128 bins a 16 kHz (`n_fft=512`) y un decodificador autorregresivo con atencion cruzada cacheada. La exportacion ONNX elimina los nodos de control de flujo `If` (compatibilidad total con WebGPU) e implementa la atencion cruzada cacheada mediante `Slice` y `Concat` dinamicos, ademas de recortar el LM-head al ultimo token para reducir calculo.

El afinamiento al azerbaiyano se realizo sobre una mezcla de datasets publicos, entre ellos `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, `espnet/yodas2`, `fsicoli/common_voice_22_0` y varios corpus TTS de `ughurabbasov` y `Vaqif0000`. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La cuantizacion 4-bit se verifico contra la exportacion FP32 con resultados equivalentes hasta el segundo decimal.

## Capacidades

- Reconocimiento automatico del habla en azerbaiyano (`az`), con modo de idioma explicito (`language: 'az'`) o automatico (`auto`), ambos con WER practicamente identico.
- Transcripcion con modo `transcript_mode: 'clean'` y limite configurable de tokens generados (`max_new_tokens`, por defecto 512 en los benchmarks).
- Decodificacion greedy y beam search (beam=4 evaluado).
- Ejecucion 100 % offline en navegador via Transformers.js (`@huggingface/transformers`) con backend WebGPU o WebAssembly, y en Node.js o Python mediante ONNX Runtime.
- Cacheado del modelo en la Cache API del navegador para uso posterior sin red.
- No soporta tool calling, agentes, vision, audio de entrada distinto a ASR ni razonamiento multi-paso: es un modelo especializado exclusivamente en transcripcion.

## Casos de uso

- Transcripcion offline en aplicaciones web: integrar el pipeline de Transformers.js con `dtype: 'q4'` y `device: 'wasm'` para ofrecer dictado o subtitulado en azerbaiyano sin enviar audio a servidores, con 544 MB de descarga inicial cacheada.
- Procesamiento de audio confidencial en el cliente: al ejecutarse integramente en el navegador, es adecuado para entornos sanitarios, legales o administrativos donde el audio no puede salir del dispositivo.
- Subtitulado de contenido audiovisual en azerbaiyano: el modelo procesa clips de audio a 16 kHz y genera transcripciones con WER de ~13 % en FLEURS, suficiente para subtitulos con revision humana posterior.
- Transcripcion de emisiones de radio o television: los resultados en `WorldSpeech-az dev` (11,34 % WER greedy, 11,02 % beam=4) indican buen comportamiento en audio de difusion.
- Aplicaciones de accesibilidad: dictado por voz en navegador para usuarios azerbaiyanos, con la variante `q4f16` (399 MB) para minimizar la descarga en dispositivos WebGPU con `shader-f16`.
- Pipeline de datos para entrenamiento de modelos: transcripcion masiva de corpus de audio en azerbaiyano usando ONNX Runtime en Python sobre CPU, con velocidades del orden de 18-19x tiempo real en Apple Silicon.
- Integracion en extensiones o PWA: al no depender de framework mas alla de `onnxruntime-web`, puede embeberse en extensiones de navegador o aplicaciones de escritorio basadas en Electron.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el editor):

| Benchmark | Greedy (`az`/clean) | Greedy (`auto`/clean) | Beam=4 (`az`/clean) | `hasan0v/whisper-turbo-az` (809 M, beam=5) |
|---|---:|---:|---:|---:|
| FLEURS-az test (921 clips) | 13,21 % WER / 4,07 % CER | 13,24 % WER / 4,09 % CER | 12,68 % WER / 3,84 % CER | 10,45 % WER / 2,80 % CER |
| WorldSpeech-az dev (524 clips de difusion) | 11,34 % WER / 5,26 % CER | no disponible | 11,02 % WER / 5,12 % CER | 14,72 % WER / 6,56 % CER |

Verificacion de paridad de cuantizacion (FLEURS-az dev[0:50], 647 s de audio, CPU Apple Silicon, greedy `az/clean`):

| Precision ONNX | Tamano total | WER | CER | Velocidad CPU |
|---|---:|---:|---:|---:|
| FP32 (referencia) | 1.892 MB | 14,94 % | 4,65 % | 18,4x tiempo real |
| `q4` (`MatMulNBits`, block 32) | 544 MB | 14,83 % | 4,61 % | 18,9x tiempo real |
| `q4f16` (`MatMulNBits` + FP16) | 399 MB | 14,83 % | 4,61 % | 17,9x tiempo real (CPU) |

## Requisitos de hardware

- VRAM/RAM para inferencia: la variante `q4` ocupa 544 MB en disco y la `q4f16` 399 MB; con activaciones FP32 o FP16 el consumo en memoria es del orden de 0,5-0,8 GB, apto para cualquier portatil moderno.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU (WASM) a ~18-19x tiempo real en Apple Silicon. En WebGPU se recomienda `shader-f16` para usar la variante `q4f16`.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, iGPU con WebGPU) e incluso en navegadores sin GPU mediante WebAssembly.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers` con soporte `cohere_asr_v2`), `onnxruntime-web` directo, ONNX Runtime en Node.js y Python. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo ASR ONNX).
- Latencia y throughput: ~18,9x tiempo real en CPU Apple Silicon con `q4` y greedy; el autor reporta 80x tiempo real en Apple Silicon con la variante MLX 8-bit del modelo fuente (539 MB), no incluida en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS-az | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cohere-transcribe-2.0-nano-az-ONNX` (este) | 456 M | no disponible | 13,21 % (greedy) / 12,68 % (beam=4) | Apache 2.0 | ONNX, Transformers.js, navegador offline |
| `hasan0v/whisper-turbo-az` | 809 M | no disponible | 10,45 % (beam=5) | no disponible | no disponible en la informacion |
| `mammadsh/cohere-transcribe-2.0-nano-az` (BF16) | 456 M | no disponible | mismos resultados (modelo fuente) | Apache 2.0 | PyTorch/Transformers, 927 MB |
| `mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit` | 456 M | no disponible | no disponible | Apache 2.0 | MLX, Apple Silicon, 539 MB |

## Limitaciones y advertencias

- Especializado exclusivamente en azerbaiyano (`az`); no se garantiza transcripcion correcta de otros idiomas.
- WER de ~13 % en FLEURS-az: inferior al de `whisper-turbo-az` (10,45 %) en ese benchmark, aunque mejor en WorldSpeech-az (11,02 % frente a 14,72 %). Requiere revision humana en aplicaciones sensibles.
- Riesgo de alucinacion en segmentos de silencio, ruido o audio fuera de dominio, comun en modelos ASR autorregresivos; no se han publicado tasas de insercion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- Requiere una version de `@huggingface/transformers` con soporte `cohere_asr_v2` (PR #1995); versiones anteriores no cargaran el modelo.
- La variante `q4f16` necesita WebGPU con `shader-f16`; en dispositivos sin esa extension debe usarse `q4` con WASM.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las licencias de los datasets de entrenamiento (algunos, como Common Voice, tienen terminos propios).
- No dispone de puntuacion de confianza por token ni de marcas de tiempo a nivel de palabra documentadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
- Modelo fuente BF16: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Modelo base de Cohere Labs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion ONNX de referencia: https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX
- Variante MLX 8-bit: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- PR de soporte `cohere_asr_v2` en Transformers.js: https://github.com/huggingface/transformers.js/pull/1995
- Dataset FLEURS azerbaiyano: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr
- Dataset WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
