# mammadsh/cohere-transcribe-2.0-nano-az-ONNX

## Resumen

`mammadsh/cohere-transcribe-2.0-nano-az-ONNX` es la conversion a ONNX de un modelo de reconocimiento automatico del habla (ASR) para azerbaiyano, derivado de `CohereLabs/cohere-transcribe-2.0-nano` y ajustado por el usuario `mammadsh` (checkpoint BF16 `mammadsh/cohere-transcribe-2.0-nano-az`, v3, 456 M de parametros). El objetivo es ejecutar transcripcion de voz en azerbaiyano integramente en el navegador (WebGPU o WebAssembly), en Node.js o en Python con ONNX Runtime, sin enviar audio a ningun servidor.

La relevancia practica esta en el formato: se publica bajo el esquema `cohere_asr_v2` de Transformers.js, con pesos cuantizados a 4 bits simetricos (`MatMulNBits`, `block_size=32`) y sin nodos de control de flujo ONNX, lo que permite despliegue offline en cliente con 399-544 MB de descarga segun variante. El modelo base emplea arquitectura FastConformer con atencion cruzada cacheada y decodificador autorregresivo con marcas de tiempo a nivel de palabra.

El repositorio tiene 1.9 GB, licencia Apache 2.0 y 71 descargas en el momento de la consulta. No hay resultados de benchmarks para las variantes ONNX cuantizadas: las metricas publicadas corresponden al checkpoint fuente en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decoder autorregresivo con atencion cruzada cacheada (`cohere_asr_v2`) |
| Parametros totales | 456 M (checkpoint fuente v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; `max_new_tokens=512` por defecto en la configuracion de ejemplo |
| Tipos de cuantizacion | 4-bit simetrico `MatMulNBits` con `block_size=32`; variantes `q4` (activaciones FP32) y `q4f16` (activaciones FP16, RMSNorm/Softmax en FP32) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder y decoder fusionado), con ficheros `_data` externos; existen tambien BF16 PyTorch y MLX 8-bit en repos separados |

## Arquitectura y entrenamiento

El modelo fuente es `CohereLabs/cohere-transcribe-2.0-nano`, de arquitectura FastConformer, con un encoder convolucional-self-attention que produce `last_hidden_state` de dimension 1024, junto con salidas auxiliares `word_timestamp_logits` y `word_boundary_logits` para marcas de tiempo a nivel de palabra. El decodificador autorregresivo consume un prompt de seis tokens (`[13764, 7, 4, 5, 222, 35]`, donde `35` es el token de idioma `az` y `21` el de idioma desconocido) y aplica atencion cruzada cacheada mediante nodos dinamicos `Slice` + `Concat` sin FLOPs adicionales, mas recorte del LM-head al ultimo token.

El ajuste a azerbaiyano (v3) se realizo por `mammadsh` a partir del checkpoint base de Cohere y de un checkpoint turco (`ekremcet/cohere-transcribe-2.0-nano-tr`), segun los modelos base declarados. Los datasets listados en la model card incluyen `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, seis particiones `tahmaz/azerbaijani_asr_th_clean1..6`, `tahmaz/azerbaijani-asr-news1`, `tahmaz/azerbaijani-asr-zenfira`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, varios conjuntos TTS de `Vaqif0000` y `ughurabbasov`, y `fsicoli/common_voice_22_0`. No se detalla el numero de tokens de audio, la composicion exacta de las mezclas ni si hubo RLHF/DPO; esos datos figuran como no disponibles.

La conversion ONNX anade preprocesado de 128 bins log-mel a 16 kHz (`n_fft=512`, `win_length=400`, `hop_length=160`, `preemphasis=0.97`), una puerta conservadora de silencio por RMS (`peak < 0.01 && rms < 0.002`), un tope de tokens escalado con la duracion (`min(512, max(40, round(dur_s * 30) + 28))`) y un guardia de bucles por ciclos consecutivos.

## Capacidades

- Transcripcion de voz a texto en azerbaiyano con salida limpia (`transcript_mode: clean`).
- Seleccion explicita de idioma (`language: az`) o modo automatico (`auto`).
- Marcas de tiempo a nivel de palabra mediante `word_timestamp_logits` y `word_boundary_logits`.
- Ejecucion 100% offline en navegador con WebGPU (requiere `shader-f16` para `q4f16`) o WebAssembly/CPU con `q4`.
- Ejecucion en Node.js y en Python con ONNX Runtime.
- Decodificacion greedy y beam search (beam=4 evaluado en el checkpoint BF16).
- Manejo de audio de distinta duracion, desde clips de 0,35 s hasta emisiones de difusion, con tope de tokens adaptado a la duracion.
- No soporta vision, audio de entrada distinto del habla, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion en el navegador de notas de voz: el usuario graba audio en una aplicacion web y la transcripcion se ejecuta en WebGPU con la variante `q4f16` (399 MB de descarga), sin que el audio salga del dispositivo.
- Subtitulado de videos locales en azerbaiyano: procesamiento por lotes con ONNX Runtime en Python sobre ficheros de audio extraidos con PreprocessedMel de 16 kHz, generando marcas de tiempo por palabra.
- Atencion al cliente en centros de llamadas: transcripcion de llamadas grabadas para analitica y control de calidad, con la puerta de silencio y el tope de tokens por duracion que reducen bucles en audio con pausas largas.
- Archivo de emisiones de radio y television: el modelo obtiene 7,46 % WER en clips de noticias del conjunto RealWorld Bench, lo que lo hace apto para indexacion de contenido informativo en azerbaiyano.
- Accesibilidad en aplicaciones web offline: integracion via `@huggingface/transformers` con `pipeline('automatic-speech-recognition', ...)` para mostrar texto en directo a usuarios sordos en entornos sin conectividad.
- Extraccion de texto de audiolibros: los datasets de audiolibros (`asmarhajizada/azerbaijani-audiobooks`) forman parte del entrenamiento; el modelo puede alinearse con marcas de palabra para sincronizacion de lectura.
- Prototipado de pipelines ASR en Node.js: uso del decoder fusionado y del prompt de idioma fijo (`az`) para integrar transcripcion en servidores ligeros sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el checkpoint fuente BF16 (`max_new_tokens=512`); las variantes ONNX cuantizadas no tienen metricas publicadas.

| Benchmark | Greedy (`az`/clean) | Greedy (`auto`/clean) | Beam=4 (`az`/clean) |
|---|---:|---:|---:|
| FLEURS-az test (921 clips) | 12,57 % WER; 3,91 % CER | 12,54 % WER; 3,91 % CER | 11,78 % WER; 3,53 % CER |
| WorldSpeech-az dev (524 clips de difusion) | 11,27 % WER; 5,28 % CER | no disponible | 11,11 % WER; 5,27 % CER |
| RealWorld Bench global (360 clips) | 20,24 % WER; 9,42 % CER | no disponible | no disponible |
| RealWorld Bench: `noisy_reverb_fast` (100 clips) | 38,11 % WER; 17,56 % CER | no disponible | no disponible |
| RealWorld Bench: `news_broadcast` (60 clips) | 7,46 % WER; 4,28 % CER | no disponible | no disponible |
| RealWorld Bench: `conv_short` (0,35-2,0 s, 80 clips) | 43,56 % WER; 28,91 % CER | no disponible | no disponible |
| RealWorld Bench: `conv_spontaneous` (120 clips) | 13,46 % WER; 4,81 % CER | no disponible | no disponible |

No se han publicado comparaciones con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- Descarga del modelo: 544 MB para `q4` y 399 MB para `q4f16`.
- VRAM estimada en inferencia: no disponible de forma explicita; con 456 M de parametros y pesos en 4 bits, el peso ocupa aproximadamente 0,4-0,55 GB y el pico lo marca la cache de atencion y las activaciones del encoder (FP32 en `q4`, FP16 en `q4f16`).
- GPU de escritorio: cualquiera con WebGPU y soporte de `shader-f16` para `q4f16`; no se proporcionan cifras de throughput por GPU.
- GPU de servidor (A100, H100): no aplica de forma directa al objetivo del repo, pero ONNX Runtime con CUDA es una via plausible; no hay datos publicados.
- Consumer GPU: si, el modelo cabe en GPUs de gama media y en navegadores de equipos de escritorio; no se especifican modelos concretos como RTX 4090.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con `dtype: 'q4'` y `device: 'webgpu'` o `'wasm'`; `onnxruntime-web` directo; ONNX Runtime en Python; variantes alternativas en PyTorch BF16 y MLX 8-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en azerbaiyano | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `mammadsh/cohere-transcribe-2.0-nano-az-ONNX` | 456 M | no disponible; `max_new_tokens=512` | 12,57 % WER greedy en FLEURS-az | Apache 2.0 | ONNX en HF, uso en navegador/Node/Python |
| `mammadsh/cohere-transcribe-2.0-nano-az` | 456 M | no disponible | no disponible de forma separada | Apache 2.0 | PyTorch BF16 (927 MB) en HF |
| `mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit` | 456 M | no disponible | no disponible | Apache 2.0 | MLX 8-bit (539 MB) en HF, orientado a Apple Silicon |
| `CohereLabs/cohere-transcribe-2.0-nano` | 456 M | no disponible | no disponible para azerbaiyano | no especificada en la informacion disponible | Modelo base en HF |
| `ekremcet/cohere-transcribe-2.0-nano-tr` | no disponible | no disponible | no disponible | no disponible | Checkpoint turco usado como base |

No se dispone de datos de WER de los modelos alternativos en az para establecer una comparacion numerica de rendimiento; la comparativa se limita a formato, tamano y disponibilidad.

## Limitaciones y advertencias

- Las metricas publicadas corresponden al checkpoint BF16; no hay datos verificados de WER del modelo tras la cuantizacion a 4 bits, por lo que puede haber degradacion no medida.
- El rendimiento cae notablemente en audio ruidoso o con reverberacion (38,11 % WER en `noisy_reverb_fast`) y en clips muy cortos de 0,35-2,0 s (43,56 % WER en `conv_short`).
- El modelo solo cubre azerbaiyano; el prompt de idioma esta fijado a `az` y el modo `auto` no aporta mejoras sustanciales (12,54 frente a 12,57 % WER en FLEURS).
- La variante `q4f16` requiere support de `shader-f16` en WebGPU; sin el, debe usarse `q4` con WebAssembly y activaciones FP32.
- El decodificador autorregresivo puede entrar en bucles de repeticion; el repo incluye un guardia de ciclos y una puerta de silencio, pero son heuristica del autor, no del modelo base.
- La model card esta truncada en la documentacion del uso en Python, por lo que el ejemplo con `onnxruntime` no puede reproducirse completo a partir de la informacion disponible.
- El repositorio ocupa 1.9 GB aunque cada variante descargada sea de 399-544 MB, ya que incluye todas las variantes; el despliegue debe seleccionar explicitamente el `dtype`.
- Los resultados de benchmarks declarados llevan `verified: false` en el model-index.
- Licencia Apache 2.0 permite uso comercial, pero no se documenta el origen de la licencia del checkpoint base de Cohere; conviene revisarla antes de produccion.
- Sesgos y alucinaciones concretas no documentados en la informacion disponible.

## Enlaces

- Repositorio ONNX: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
- Checkpoint fuente BF16: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Variante MLX 8-bit: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Modelo base de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Checkpoint turco usado como base: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Dataset FLEURS azerbaiyano: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr
- Dataset WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
- Dataset azerbaiyano ASR: https://huggingface.co/datasets/LocalDoc/azerbaijani_asr
- Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Audiolibros en azerbaiyano: https://huggingface.co/datasets/asmarhajizada/azerbaijani-audiobooks
- Libreria Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
