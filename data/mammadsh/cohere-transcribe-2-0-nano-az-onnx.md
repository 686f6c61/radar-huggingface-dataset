# mammadsh/cohere-transcribe-2.0-nano-az-ONNX

## Resumen

`mammadsh/cohere-transcribe-2.0-nano-az-ONNX` es una conversion a ONNX del modelo de reconocimiento automatico del habla (ASR) `cohere-transcribe-2.0-nano-az`, un ajuste fino en azerbaiyano de `CohereLabs/cohere-transcribe-2.0-nano`. El modelo original tiene 456 millones de parametros y emplea una arquitectura FastConformer con encoder y decoder de tipo transformer, orientada a transcripcion de voz en un unico idioma: azerbaiyano (`az`).

La relevancia de esta version concreta es su formato: pesos ONNX cuantizados en 4 bits con `MatMulNBits` (`block_size=32`), disenados para ejecutarse integramente en el navegador mediante Transformers.js sobre WebGPU o WebAssembly, o en Node.js y Python con ONNX Runtime. El resultado es un pipeline ASR offline de 399-544 MB de descarga que no envia audio fuera del dispositivo del usuario.

El repositorio, de 0,9 GB, incluye dos variantes (`q4` y `q4f16`) y declara resultados de WER y CER sobre FLEURS azerbaiyano, con degradacion nula respecto al modelo FP32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decoder transformer, familia `cohere_asr_v2` |
| Parametros totales | 456 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; `max_new_tokens=512` en los benchmarks) |
| Tipos de cuantizacion | 4-bit simetrica `MatMulNBits` (`block_size=32`); variantes `q4` (activaciones FP32) y `q4f16` (activaciones FP16, RMSNorm/Softmax en FP32) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_q4.onnx`, `decoder_model_merged_q4.onnx` y equivalentes `q4f16`) con ficheros `_data` externos; el modelo base esta en PyTorch BF16 y existe una variante MLX 8-bit |

## Arquitectura y entrenamiento

El modelo sigue la familia `cohere_asr_v2` de Cohere Labs, con un encoder FastConformer y un decoder autorregresivo de tipo transformer. La conversion a ONNX elimina por completo los nodos de control de flujo `If` (compatibilidad total con WebGPU) y aplica una atencion cruzada cacheada de coste cero mediante `Slice` + `Concat` dinamicos, ademas de recorte del LM-head al ultimo token. El preprocesado espera caracteristicas log-mel de 128 bins a 16 kHz (`n_fft=512`, `win_length=400`, `hop_length=160`, `preemphasis=0.97`).

El ajuste fino en azerbaiyano se realizo sobre una mezcla de datasets declarados en la model card: `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, `espnet/yodas2`, `fsicoli/common_voice_22_0` y varios corpus TTS de `ughurabbasov` y `Vaqif0000`. No se especifican en la informacion disponible el numero de tokens, las horas de audio efectivas ni si hubo etapas de RLHF o DPO. El modelo deriva de `CohereLabs/cohere-transcribe-2.0-nano` y comparte linaje con `ekremcet/cohere-transcribe-2.0-nano-tr` (variante turca).

## Capacidades

- Reconocimiento automatico del habla en azerbaiyano con salida de texto (`transcript_mode: 'clean'`).
- Deteccion automatica de idioma opcional: los modos `language: 'az'` y `auto` producen resultados practicamente identicos (~13,2 % WER).
- Decodificacion greedy y beam search (beam=4 documentado).
- Ejecucion 100 % offline en navegador (WebGPU con `shader-f16` o WebAssembly/CPU), Node.js y Python ONNX Runtime.
- Integracion con la libreria Transformers.js (`@huggingface/transformers`) mediante el pipeline `automatic-speech-recognition`, con cache en la Cache API del navegador.
- Uso directo con `onnxruntime-web` sin dependencias de framework.
- No soporta tool calling, agentes, vision, audio de salida ni razonamiento multi-paso: es un modelo ASR puro.

## Casos de uso

- Transcripcion offline en aplicaciones web: integrar el pipeline de Transformers.js en una SPA para transcribir dictado o notas de voz directamente en el navegador, sin enviar el audio a ningun servidor, gracias a los 399-544 MB de descarga y a la ejecucion en WebGPU o WASM.
- Herramientas de accesibilidad en azerbaiyano: subtitulado en tiempo real de reuniones o videos en el propio dispositivo, usando el modo `q4f16` sobre WebGPU para minimizar latencia.
- Procesamiento de audio sensible en entornos regulados: transcripcion de grabaciones medicas, legales o periodisticas donde el audio no puede salir del equipo del usuario; el modelo se ejecuta en Node.js o Python con ONNX Runtime.
- Extension de navegador para toma de notas: captura de voz a texto en campos de formulario o editores, con arranque en frio corto y cache local persistente.
- Pipeline de transcripcion por lotes en servidor: procesar archivos de audio en azerbaiyano con ONNX Runtime en CPU, aprovechando la paridad de cuantizacion (WER 14,83 % frente a 14,94 % en FP32 sobre FLEURS-az dev).
- Transcripcion de emisiones de radio o television en azerbaiyano: el modelo reporta 11,34 % WER en `WorldSpeech-az dev` (524 clips de difusion), adecuado para monitorizacion de medios.
- Prototipado rapido de ASR de bajo coste: usar el modelo como baseline en investigacion sobre azerbaiyano sin necesidad de GPU dedicada, dado que corre a 18,9x tiempo real en CPU de Apple Silicon.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Modo | WER | CER |
|---|---|---|---|
| FLEURS-az test (921 clips, BF16) | Greedy (`az`/`clean`) | 13,21 % | 4,07 % |
| FLEURS-az test (921 clips, BF16) | Greedy (`auto`/`clean`) | 13,24 % | 4,09 % |
| FLEURS-az test (921 clips, BF16) | Beam=4 (`az`/`clean`) | 12,68 % | 3,84 % |
| WorldSpeech-az dev (524 clips, BF16) | Greedy (`az`/`clean`) | 11,34 % | 5,26 % |
| WorldSpeech-az dev (524 clips, BF16) | Beam=4 (`az`/`clean`) | 11,02 % | 5,12 % |

Comprobacion de paridad de cuantizacion ONNX sobre FLEURS-az dev[0:50] (647 s de audio, CPU de Apple Silicon, greedy `az/clean`):

| Precision ONNX | Tamano total | WER | CER | Velocidad CPU |
|---|---:|---:|---:|---:|
| FP32 (referencia) | 1.892 MB | 14,94 % | 4,65 % | 18,4x RT |
| `q4` (`MatMulNBits`, block 32) | 544 MB | 14,83 % | 4,61 % | 18,9x RT |
| `q4f16` (`MatMulNBits` + FP16) | 399 MB | 14,83 % | 4,61 % | 17,9x RT |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 400 y 550 MB para los pesos (`q4f16` y `q4` respectivamente) mas activaciones y cache KV; el repo completo ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU con WebGPU y soporte de `shader-f16` (para `q4f16`); el modo `q4` funciona en CPU/WASM sin requisitos especiales. En servidor, el modelo base BF16 se evaluo en A100.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con WebGPU; en CPU funciona a 18-19x tiempo real sobre Apple Silicon.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers` con soporte `cohere_asr_v2`, ver PR #1995), `onnxruntime-web` directo, ONNX Runtime en Node.js y Python; el modelo base en PyTorch/Transformers y variante MLX 8-bit para Apple Silicon (80x tiempo real en Mac).
- Latencia y throughput: 18,9x RT en CPU de Apple Silicon con `q4`; 17,9x RT con `q4f16`; no hay datos de latencia en WebGPU publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `mammadsh/cohere-transcribe-2.0-nano-az-ONNX` | 456 M | `az` | ONNX 4-bit | Apache-2.0 | Ejecucion en navegador, offline |
| `mammadsh/cohere-transcribe-2.0-nano-az` | 456 M | `az` | PyTorch BF16 (927 MB) | Apache-2.0 | Mismo modelo, sin cuantizar |
| `mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit` | 456 M | `az` | MLX 8-bit (539 MB) | Apache-2.0 | Optimizado para Apple Silicon |
| `CohereLabs/cohere-transcribe-2.0-nano` | 456 M | multilingue (no detallado) | PyTorch | no disponible | Modelo base de Cohere Labs |
| `ekremcet/cohere-transcribe-2.0-nano-tr` | 456 M | `tr` | PyTorch | no disponible | Variante en turco del mismo base |

No se dispone de datos comparativos de WER frente a otros sistemas ASR en azerbaiyano en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monoidioma: solo transcribe azerbaiyano (`az`); no hay garantia de comportamiento en otros idiomas.
- Riesgo de alucinacion en audio ruidoso, con musica o con voces superpuestas, comun en modelos ASR autorregresivos; no se documentan filtros de alucinacion.
- Los benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- La cuantizacion 4-bit se valido sobre 50 clips de FLEURS-az dev; el comportamiento en dominios muy distintos (acentos, jerga, audio telefonico) no esta medido.
- El soporte de `cohere_asr_v2` en Transformers.js depende de una version concreta de la libreria (PR #1995); versiones anteriores no cargaran el modelo.
- Limitacion practica de despliegue: el modo `q4f16` requiere WebGPU con `shader-f16`; en dispositivos sin esa extension hay que usar `q4` sobre WASM con mayor tamano de descarga.
- No se especifican limitaciones de longitud de audio maxima; los benchmarks usan `max_new_tokens=512`.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base de Cohere Labs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
- Modelo base en PyTorch BF16: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Variante MLX 8-bit: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Modelo base de Cohere Labs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Variante turca: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Conversion ONNX de referencia: https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX
- PR de Transformers.js con soporte `cohere_asr_v2`: https://github.com/huggingface/transformers.js/pull/1995
- Dataset de evaluacion FLEURS azerbaiyano: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr
