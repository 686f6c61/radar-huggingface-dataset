# Aitherium/AitherCore-3B-Hadamard-PTQ2_A32

## Resumen

AitherCore-3B-Hadamard-PTQ2_A32 es una cuantizacion de 2 bits en formato GGUF del modelo base `mistralai/Ministral-3-3B-Instruct-2512-BF16`, publicada por Aitherium. El modelo emplea una rotacion Hadamard combinada con cuantizacion post-entrenamiento de precision mixta (`PTQ2_A32`) para reducir un modelo de 3.429 millones de parametros a ficheros de 1,20 GiB y 1,77 GiB, manteniendo una ventana de contexto de 8.192 tokens en el despliegue de referencia. El repositorio incluye dos variantes: una pure Hadamard de 2,5 bits y una mixta con atencion en `Q8_0` y FFN en `PTQ2_A32`.

La relevancia del modelo reside en su orientacion a edge AI: segun la model card, consigue 1.874 tok/s de prefill y 117,4 tok/s de decodificacion en un RTX 5070 Laptop de 12 GiB, con un consumo de VRAM de 2,00 GiB en la variante pura. Ademas, el ecosistema `awzeal-core v1.6.0` permite añadir proyeccion de vision Pixtral, audio Whisper-Base y una LoRA Omni, ampliando las capacidades del modelo base a multimodalidad con un total aproximado de 3,4 GiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 denso (modelo base `Ministral-3-3B-Instruct-2512-BF16`); cuantizacion Hadamard con precision mixta |
| Parametros totales | 3.429.006.336 (3.429 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia (`--max-ctx 8192`) |
| Tipos de cuantizacion | `PTQ2_A32` (2,5 bpw Hadamard), mixta `Q8_0` atencion + `PTQ2_A32` FFN, `Q8_0` para el proyector de vision |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `orrl-1.0` (licencia de tipo "other", con fichero `LICENSE` en el repositorio) |
| Formato de pesos | GGUF (libreria `gguf`) |

Otros datos tecnicos: el modelo usa embeddings de salida atados (236 tensores, sin `output.weight` duplicado), el modelo base tiene `hidden=3072` y `ff=9216`, y el repositorio ocupa 3,7 GB.

## Arquitectura y entrenamiento

El modelo parte del checkpoint BF16 puro de Ministral-3-3B-Instruct-2512. Aitherium aplica una cuantizacion post-entrenamiento en dos modalidades: la variante pura usa rotacion Hadamard a 2,5 bpw (`PTQ2_A32`) en todas las capas lineales; la variante mixta mantiene las capas de atencion (`Q/K/V/O`) en `Q8_0` sin rotar y pliega las capas FFN (`gate/up/down`) con Hadamard de dimension 128 y `PTQ2_A32`. Segun la model card, no se emplea QAT (quantization-aware training) en ninguna de las dos variantes y el checkpoint se deriva directamente del BF16, no de FP8.

La model card reconoce explicitamente que, a 3B con `hidden=3072` y `ff=9216`, la cuantizacion de 2,50 bpw sin QAT alcanza el limite de densidad factual para un FFN estrecho: la gramatica es fluida y la decodificacion rapida (117 tok/s), pero aparecen errores aritmeticos y factuales sin LoRA o QAT. La variante mixta corrige el enrutamiento de la atencion y elimina bucles de repeticion mediante el sistema de auto-plegado Hadamard por tensor de `awzeal-core` (`awzeal.quant.policy = dense-v3-q8attn-ptq2ffn`). Para precision de dominio en la variante de 1,20 GiB, la model card recomienda emparejar `PTQ2_A32` con una LoRA FP16 Pre-Hadamard entrenada en BF16.

## Capacidades

- Generacion de texto y conversacion multirronte en ingles.
- Razonamiento y codigo (heredados del modelo base Ministral-3-3B-Instruct).
- Vision nativa mediante el proyector Pixtral `AitherCore-3B-Pixtral-mmproj-Q8_0.gguf` (ViT, paridad CUDA vs HF con `cos=0.999998`), con capacidad de parseo de GUI a JSON valido.
- Audio mediante el proyector Whisper-Base `AitherCore-3B-WhisperBase-AudioProj.audioproj.gguf` (12,5 Hz, `stack_swiglu`), con 4/5 transcripciones exactas en la prueba de 5 clips a 16 kHz.
- Capacidades omni combinadas (vision, audio y GUI) mediante la LoRA `AitherCore-3B-Omni-AudioVisionGUI-LoRA.gguf` (182 tensores `mistral3`, escala 1,0).
- Despliegue edge con cuantizacion de muy bajo peso y latencia reducida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de borde por debajo de 3 GiB: la variante pura cabe en 2,00 GiB de VRAM con contexto de 4.096 tokens, lo que permite ejecutar generacion de texto en portatiles y equipos de borde con GPUs consumer de gama media-baja.
- Borrador especulativo para modelos mayores: segun la model card, la variante de 1,20 GiB esta pensada como speculative drafting para los modelos AitherCore de 8B y 14B, aprovechando su 117,4 tok/s de decodificacion batch=1.
- Asistencia multimodal en escritorio: combinada con el proyector Pixtral y el proyector Whisper-Base, el modelo procesa capturas de pantalla e instrucciones de voz en un entorno local con 3,4 GiB de VRAM, lo que permite automatizar tareas de interfaz (parseo de GUI a JSON valido en 1.479 ms).
- Transcripcion y comprension de audio de baja latencia: el proyector Whisper-Base permite transcribir clips de 16 kHz con latencias de 438-964 ms por clip en GPU consumer, adecuado para dictado local o comandos de voz.
- Prototipado rapido de aplicaciones de chat local: la variante mixta de 1,77 GiB mantiene la atencion en `Q8_0`, lo que evita los bucles de repeticion y permite usar el modelo como base de asistentes conversacionales en ingles sin depender de servicios en la nube.
- Evaluacion e investigacion de cuantizacion extrema: el repositorio publica cifras honestas de la densidad factual a 2,50 bpw sin QAT, lo que lo convierte en un caso de estudio util para medir el limite de precision de modelos densos de 3B con rotacion Hadamard.
- Especializacion de dominio con LoRA: la model card sugiere entrenar una LoRA FP16 Pre-Hadamard sobre BF16 para recuperar precision de dominio en la variante de 1,20 GiB, aplicable a tareas factuales o aritmeticas especificas.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento en un RTX 5070 Laptop de 12 GiB, no benchmarks academicos estandar:

| Variante | Tamano | VRAM (ctx=4096) | TTFT | pp256 | pp512 | pp2048 | Decode batch=1 / tg128 |
|---|---|---|---|---|---|---|---|
| Pure Hadamard 2.5-bit | 1,20 GiB | 2,00 GiB | 54,11 ms | 1.874,07 tok/s | 1.690,85 tok/s | 1.191,15 tok/s | 117,40 / 96,60 tok/s |
| Mixed Q8_0 attn + PTQ2_A32 FFN | 1,77 GiB | 2,57 GiB | 52,17 ms | 1.794,73 tok/s | 1.645,12 tok/s | 1.214,57 tok/s | 87,47 / 82,69 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las pruebas Omni reportadas en la model card incluyen: Pixtral GUI 2/2 JSON valido con esquema (grounder en 1.479,0 ms) y transcripcion de audio 4/5 exacta en 5 clips.

## Requisitos de hardware

- VRAM estimada: 2,00 GiB para la variante pura a ctx=4096 y 2,57 GiB para la variante mixta; aproximadamente 3,4 GiB en total si se añaden proyector Pixtral, proyector Whisper-Base y LoRA Omni.
- GPU recomendadas: RTX 5070 Laptop (12 GiB) es la plataforma de referencia; cualquier GPU consumer con 4 GiB o mas de VRAM puede ejecutar la variante de texto.
- Cabe en GPU consumer: si, tanto en la variante de 1,20 GiB como en la mixta de 1,77 GiB.
- Opciones de despliegue: `awzeal-d v1.6.0` (runtime propio de Aitherium, con soporte para `--gguf`, `--mmproj`, `--audio-proj`, `--whisper-gguf`, `--lora`, `--max-ctx`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de 52-54 ms, prefill de hasta 1.874 tok/s y decodificacion batch=1 de 87-117 tok/s segun variante, medidos en RTX 5070 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|---|
| AitherCore-3B-Hadamard-PTQ2_A32 (pura) | 3.429 M | GGUF, 1,20 GiB | 8.192 (ref.) | orrl-1.0 | 1.874 tok/s pp256; 117 tok/s decode |
| AitherCore-3B-Hadamard-Mixed | 3.429 M | GGUF, 1,77 GiB | 8.192 (ref.) | orrl-1.0 | 1.795 tok/s pp256; 87 tok/s decode |
| Ministral-3-3B-Instruct-2512-BF16 (base) | 3.429 M | BF16 | no disponible | no disponible | no disponible |
| AitherCore Anima 8B | no disponible | GGUF, 2,99 GiB segun model card | no disponible | no disponible | no disponible |
| AitherCore Anima 14B | no disponible | GGUF, 4,57 GiB segun model card | no disponible | no disponible | no disponible |

La model card indica que, en la escalera Mistral 3 de Aitherium, los modelos de 8B (2,99 GiB) y 14B (4,57 GiB) mantienen buena calidad sin QAT a 2,50 bpw, mientras que el de 3B alcanza el limite de densidad factual. No se dispone de datos de benchmarks para una comparacion de calidad frente a esos modelos ni frente al base BF16.

## Limitaciones y advertencias

- Riesgo de errores aritmeticos y factuales en la variante pura de 2,50 bpw sin QAT: la model card reconoce explicitamente que la gramatica es fluida pero la precision factual y aritmetica se degrada por la densidad del FFN estrecho.
- Bucles de repeticion en la variante pura: la model card indica que la variante mixta elimina los bucles de repeticion de forma nativa; la pura no lo garantiza.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Idioma: solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta documentado.
- Contexto: la configuracion de referencia usa `--max-ctx 8192`; el contexto nativo del modelo base no se detalla en la informacion disponible.
- Licencia: `orrl-1.0` es una licencia de tipo "other" con fichero `LICENSE` en el repositorio; las condiciones comerciales no estan detalladas en la informacion proporcionada y deben consultarse antes de uso en produccion.
- Dependencia del runtime: las capacidades multimodales y el auto-plegado Hadamard requieren `awzeal-core v1.6.0` o superior; no se documenta compatibilidad con otros runtimes GGUF.
- Para precision de dominio, la model card recomienda LoRA FP16 Pre-Hadamard o QAT, lo que implica un paso adicional de entrenamiento.
- Las cifras de rendimiento proceden de una unica plataforma (RTX 5070 Laptop) y no deben extrapolarse sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Runtime `awzeal-core v1.6.0`: https://github.com/Aitherium/awzeal-core/releases/tag/v1.6.0
- Receipts Omni: https://omni.a30.run/
- Blog de Aitherium (Anima): https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- AitherCore Anima 8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherBits-4B-v3-Omni (origen de `whisper-base-q8_0.gguf`): https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
