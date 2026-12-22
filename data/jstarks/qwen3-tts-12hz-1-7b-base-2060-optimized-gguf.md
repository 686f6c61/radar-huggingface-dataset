# jstarks/Qwen3-TTS-12Hz-1.7B-Base-2060-Optimized-GGUF

## Resumen

`Qwen3-TTS-12Hz-1.7B-Base-2060-Optimized-GGUF` es un paquete de cuantizacion y despliegue del modelo de sintesis de voz `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, publicado por el usuario `jstarks`. Su objetivo es ofrecer una via de inferencia sin PyTorch, combinando un "talker" en formato GGUF ejecutado con `llama.cpp` y un decodificador de 12 Hz en formato ONNX ejecutado con `onnxruntime-gpu` (CUDA 12), todo optimizado para GPUs Turing de 6 GB como la RTX 2060.

El paquete incluye cuantizaciones `Q4_K_M` (815,4 MB, 4,81 bits por peso) y `Q5_K` del talker, ademas de decodificadores ONNX en `fp16` e `int8`. Segun la model card, el perfil activo `Q4_K_M` + `Q8_0` + `fp16.onnx` en CUDA ocupa unos 1.178,8 MB y genera a 5,92x tiempo real con 0,223 s de tiempo hasta el primer audio, frente a 3,66x tiempo real del baseline `F16`.

Es relevante porque demuestra que un modelo TTS de 1,7B de parametros con clonacion de voz puede ejecutarse en hardware consumer de gama media-baja (RTX 2060 de 6 GB) con un delta de VRAM inferior a 2 GB, sin dependencias de PyTorch y con soporte de diez idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con "talker" autoregresivo (GGUF, ejecutado en llama.cpp) y decodificador de 12 Hz en ONNX |
| Parametros totales | 141.570.304 (metadatos del Hub); el modelo base se denomina 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (815,4 MB, 4,81 BPW), `Q5_K`; predictor `Q8_0`; decodificador ONNX `fp16` e `int8` |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (talker y predictor) y ONNX (decodificador) |
| Tamano del repositorio | 3,3 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base es un sistema TTS de Qwen con representacion acustica a 12 Hz, dividido en tres componentes: un "talker" autoregresivo (el modelo principal, cuantizado en GGUF), un predictor de codigos acusticos (`Q8_0`) y un decodificador de 12 Hz que convierte los codigos en forma de onda (ONNX, `fp16` o `int8`). El paquete de `jstarks` no reentrena el modelo: redistribuye el modelo base en cuantizaciones y formatos de runtime optimizados para la RTX 2060.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el paquete incorpora perfiles de voz en `.json` pre-codificados (carga en 157,92 ms frente a 884,30 ms de codificacion en frio de un `.wav`, 5,6x mas rapido) y una combinacion de muestreo recomendada (`temperature=0.7`, `min_p=0.05`) que elimina los fallos de fin de secuencia (0/32 frente a 2/32 con el muestreo por defecto).

## Capacidades

- Sintesis de voz (text-to-speech) en diez idiomas: ingles, chino, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Clonacion de voz a partir de una muestra de referencia (`.wav`), con transcripcion exacta del audio de referencia.
- Perfiles de voz reutilizables en formato `.json` para reducir la latencia de carga.
- Decodificacion acustica a 12 Hz con dos opciones de precision (`fp16` e `int8`) y dos proveedores de ejecucion (CUDA y CPU).
- Ejecucion sin PyTorch: el talker corre en `llama.cpp` y el decodificador en `onnxruntime-gpu`.
- Control de muestreo para evitar derivas de fin de secuencia (EOS runaways) mediante `temperature` y `min_p`.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio de entrada o modo de razonamiento.

## Casos de uso

- Narracion de contenido en local: generar audiolibros o articulos con un perfil de voz pre-codificado en `.json`, aprovechando la carga de 157,92 ms y la generacion a 5,92x tiempo real en una RTX 2060.
- Clonacion de voz para doblaje: codificar una vez la voz del actor con `--encode-voice` y reutilizar el perfil para multiples lineas en distintos idiomas entre los diez soportados.
- Asistentes de voz embebidos: integrar el paquete en aplicaciones de escritorio o edge con GPU de 6 GB, sin dependencias de PyTorch, usando `llama.cpp` y `onnxruntime-gpu`.
- Generacion de audio para videojuegos: sintetizar dialogos de personajes con voces clonadas y perfiles `.json` versionados, con control de la latencia mediante `temperature=0.7` y `min_p=0.05`.
- Accesibilidad y lectura de texto: convertir documentos o notificaciones a voz en espanol u otros idiomas con un despliegue ligero en equipos consumer.
- Prototipado de pipelines TTS en investigacion: comparar configuraciones de cuantizacion (`Q4_K_M` frente a `Q5_K`) y precision del decodificador (`fp16` frente a `int8`) con el script `scripts/tts_fast.py` y el runtime `HaujetZhao/Qwen3-TTS-GGUF`.
- Generacion de avisos o locuciones dinamicas: producir clips de audio bajo demanda en servidores con GPU Turing, con 0,223 s de tiempo hasta el primer audio en la configuracion `Q4_K_M` + `fp16.onnx` en CUDA.

## Benchmarks y rendimiento

Los datos provienen de una matriz controlada de 6 configuraciones con 4 prompts en ingles y `seed=42`, y de una auditoria de 32 enunciados para EOS runaways. La model card advierte de que no se extrapolan a WER completo de LibriSpeech o Seed-TTS.

| Configuracion | Tamano | VRAM pico (delta) | Decodificador | Tiempo real | TTFA | Similitud de hablante (cos) |
|---|---|---|---|---|---|---|
| `F16` + `Q8_0` + `fp16.onnx` (CUDA) | 3076,0 MB | 3.919 MiB | 251,58 ms (34,2x) | 3,66x | 0,313 s | 0,9784 |
| `Q5_K` + `Q8_0` + `fp16.onnx` (CPU) | 1323,0 MB | 1.595 MiB | 2355,18 ms (3,4x) | 5,12x | 0,478 s | 0,9769 |
| `Q5_K` + `Q8_0` + `fp16.onnx` (CUDA) | 1323,0 MB | 2.135 MiB | 231,27 ms (35,0x) | 5,68x | 0,260 s | 0,9769 |
| `Q5_K` + `Q8_0` + `int8.onnx` (CUDA) | 1315,1 MB | 2.133 MiB | 4872,72 ms (1,7x) | 5,10x | 0,767 s | 0,9588 |
| `Q4_K_M` + `Q8_0` + `fp16.onnx` (CUDA) | 1178,8 MB | 1.991 MiB | 253,81 ms (49,3x) | 5,92x | 0,223 s | 0,9785 |
| `Q4_K_M` + `Q8_0` + `int8.onnx` (CUDA) | 1170,9 MB | 2.048 MiB | 7694,65 ms (1,6x) | 4,68x | 0,801 s | 0,9594 |

Auditoria de EOS runaways (32 enunciados, `EOS_16` x 2 semillas):

| Configuracion | Tamano del talker | EOS runaways (muestreo por defecto) | EOS runaways (`temp=0.7, min_p=0.05`) |
|---|---|---|---|
| `f16_ref` | 2712,6 MB | 0/16 | 0/16 |
| `solidaxel_q5k` | 959,6 MB | 1/32 | 0/32 |
| `q4km_naive` | 815,4 MB | 2/32 | 0/32 |
| `q4km_headf16` | 831,1 MB | 3/32 | no disponible |
| `q4km_eosguard` | 887,3 MB | 2/32 | no disponible |
| `q4km_attnq6` | 910,5 MB | 2/32 | 2/32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1.991 MiB de delta para la configuracion recomendada (`Q4_K_M` + `Q8_0` + `fp16.onnx` en CUDA); 2.135 MiB para `Q5_K`; 3.919 MiB para `F16`.
- GPU objetivo: RTX 2060 de 6 GB (Turing); compatible con cualquier GPU NVIDIA con CUDA 12 y al menos 6 GB de VRAM.
- Cabe en GPU consumer de gama media: si, en RTX 2060 y superiores con 6 GB o mas.
- Despliegue: `llama.cpp` (talker GGUF) y `onnxruntime-gpu==1.22.0` (decodificador ONNX); el runtime de referencia es `HaujetZhao/Qwen3-TTS-GGUF` con el script `scripts/tts_fast.py`.
- Throughput: 5,92x tiempo real en la configuracion recomendada; 5,68x con `Q5_K`; 3,66x con `F16`.
- Latencia: 0,223 s de TTFA en la configuracion recomendada; decodificador `fp16.onnx` en CUDA a 253,81 ms (49,3x tiempo real), 10,2x mas rapido que en CPU (2.355,18 ms) y 19-30x mas rapido que `int8.onnx` en CUDA.
- Carga de perfil de voz: 157,92 ms desde `.json` frente a 884,30 ms de codificacion en frio de `.wav`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `jstarks/Qwen3-TTS-12Hz-1.7B-Base-2060-Optimized-GGUF` | 141.570.304 (metadatos) | 10 | GGUF + ONNX | apache-2.0 | Optimizado para RTX 2060 de 6 GB; 5,92x tiempo real |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` | 1.7B (segun nombre) | no disponible | no disponible | no disponible | Modelo base original; requiere PyTorch |
| `Solidaxel/Qwen3-TTS-GGUF` | no disponible | no disponible | GGUF | no disponible | Cuantizacion `Q5_K` del talker (959,6 MB); 5,27x tiempo real y 0/32 EOS runaways con el muestreo corregido |

No se dispone de datos sobre otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks provienen de 4 prompts en ingles y una auditoria de 32 enunciados; no hay evaluacion de WER en conjuntos estandar como LibriSpeech o Seed-TTS.
- Con el muestreo por defecto (`temp=0.8, min_p=0.0`) se observaron derivas de fin de secuencia en prompts con acronimos o metricas (`p2_tech`, `p7_metrics`), con hasta 2/32 en `Q4_K_M`; es necesario fijar `temperature=0.7` y `min_p=0.05`.
- El decodificador `int8.onnx` en CUDA es entre 19 y 30 veces mas lento que `fp16.onnx` y reduce la similitud de hablante (0,9588-0,9594 frente a 0,9785), por lo que no se recomienda en produccion.
- La clonacion de voz exige una transcripcion exacta del audio de referencia; errores en la transcripcion pueden degradar el resultado.
- El paquete esta optimizado para GPUs Turing de 6 GB; en otras arquitecturas el rendimiento puede variar.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los componentes de terceros (`Solidaxel/Qwen3-TTS-GGUF`, `HaujetZhao/Qwen3-TTS-GGUF`) deben verificarse por separado.
- No se dispone de informacion sobre sesgos, alucinaciones o limitaciones de contexto del modelo base.
- El repositorio tiene solo 20 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/Qwen3-TTS-12Hz-1.7B-Base-2060-Optimized-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Cuantizacion GGUF de referencia: https://huggingface.co/Solidaxel/Qwen3-TTS-GGUF
- Runtime de inferencia: https://github.com/HaujetZhao/Qwen3-TTS-GGUF
