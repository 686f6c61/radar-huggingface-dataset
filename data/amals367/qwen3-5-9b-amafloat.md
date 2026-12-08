# AmaLS367/Qwen3.5-9B-AmaFloat

## Resumen

Qwen3.5-9B-AmaFloat es un reempaquetado sin perdida (lossless) de los pesos del modelo Qwen/Qwen3.5-9B, publicado por el usuario AmaLS367 bajo el paraguas del proyecto AmaFloat. No es un ajuste fino ni una cuantizacion: los pesos son identicos bit a bit al checkpoint original (775 de 775 tensores verificados), pero se almacenan en un formato propietario `.amaf` que comprime el byte alto de cada valor BF16 mediante codificacion Huffman canonica con longitud limitada, dejando el byte bajo en crudo. El resultado ocupa 12.938 GB en disco (67,0 % del BF16 original de 19.306 GB) y permite ejecutar el modelo completo en una GPU de 16 GB, algo imposible con los pesos BF16.

El modelo base, Qwen3.5-9B, es un transformer de 9.000 millones de parametros de la familia Qwen3.5, con capas DeltaNet (atencion lineal hibrida) segun se deduce de las notas del autor sobre cabeceras agrupadas, torre de vision incluida en el checkpoint y decodificador de texto. La relevancia de este repositorio es fundamentalmente de infraestructura: demuestra que la compresion sin perdida de pesos BF16 puede reducir el uso de VRAM lo suficiente como para habilitar inferencia en hardware consumer de gama alta, manteniendo logits identicos a los del modelo original.

La licencia es Apache 2.0, heredada del modelo base. El runtime necesario es propio (Rust, CUDA sm_75+), y ni transformers ni vLLM pueden leer el formato `.amaf` directamente; para usar el modelo en esos frameworks hay que descomprimirlo a safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (atencion lineal hibrida), pesos BF16 reempaquetados en formato `.amaf` |
| Parametros totales | 9.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repositorio es una compresion sin perdida, no una cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (formato propietario del runtime AmaFloat); safetensors tras descompresion |
| Tamano en disco | 12.938 GB (67,0 % del BF16 original de 19.306 GB) |
| Tamano del repo | 13,0 GB |
| Biblioteca | `amafloat` (Rust + CUDA) |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: es un contenedor comprimido de los pesos de Qwen3.5-9B. La arquitectura subyacente es un transformer con capas DeltaNet, que segun las notas del autor usan cabeceras agrupadas (32 cabeceras de valor sobre 16 cabeceras de clave). El checkpoint incluye la torre de vision completa, aunque el megakernel del runtime solo carga el decodificador de texto. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica esta en el codec. Un valor BF16 se descompone en dos bytes: el alto (signo, exponente y bit superior de mantisa) tiene una entropia de aproximadamente 2,6 bits en redes entrenadas y se codifica con Huffman canonico con longitud limitada y decodificacion por tabla; el bajo (cola de mantisa) es casi uniforme y se almacena en crudo. La decodificacion se hace en registros dentro del GEMV, con el mismo orden de evaluacion FMA que el kernel BF16 estandar, lo que garantiza resultados identicos. El modo `--hz` mantiene los pesos codificados en VRAM y ejecuta el paso de decodificacion completo en un unico kernel CUDA persistente. No hay datos de calibracion ni error de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-9B.
- Razonamiento y matematicas: capacidades propias del modelo base, no documentadas en este repositorio.
- Generacion de codigo: capacidad del modelo base, no verificada en este repositorio.
- Vision: el checkpoint `.amaf` contiene la torre de vision completa; para usarla hay que descomprimir a safetensors y cargar en un runtime multimodal.
- Tool calling y function calling: no documentado en la informacion disponible.
- Modo thinking: no documentado; el modelo base Qwen3.5 podria incluirlo, pero no se confirma aqui.
- Multilingue: no disponible.
- Inferencia con logits identicos al modelo original: verificable mediante `amafloat verify` (775 tensores) y comparacion de logits entre `.amaf` y `.safetensors`.

## Casos de uso

- Inferencia en GPU de 16 GB: el caso principal. Un T4 gratuito de Colab ejecuta el modelo completo en 12.104 MiB de VRAM a 15,2 tok/s, cuando los pesos BF16 no caben (unos 17.400 MiB solo de pesos GEMV).
- Despliegue en estaciones de trabajo con RTX 30/40 de portatil: en GPUs limitadas por ancho de banda, el modo `--hz` es entre un 7 % y un 20 % mas rapido que BF16, segun el autor, lo que lo hace adecuado para asistentes locales de codigo o chat.
- Prototipado e investigacion en entornos con recursos limitados: permite reproducir exactamente el comportamiento de Qwen3.5-9B sin disponer de A100 o H100.
- Archivado y distribucion de checkpoints: la reduccion del 33 % en disco (19,306 GB a 12,938 GB) abarata el almacenamiento y la transferencia de pesos, con restauracion byte a byte mediante `amafloat decompress`.
- Verificacion de integridad de checkpoints: `amafloat verify` decodifica los 775 tensores de los 4 shards y los compara con los bytes originales, util en pipelines de validacion de modelos.
- Base para pipelines multimodales: tras descomprimir a safetensors, el checkpoint completo (incluida la torre de vision) se puede cargar en transformers u otros runtimes para tareas de vision-lenguaje.
- Evaluacion comparativa de formatos de compresion: sirve como referencia para medir el impacto de la compresion sin perdida en latencia y perplexity (WikiText-2 PPL de 5,4372 con 1.023 tokens).

## Benchmarks y rendimiento

Datos medidos por el autor en una Tesla T4 de 16 GB (15.360 MiB), sm_75, Colab gratuito, driver 580.82 y CUDA 13.0:

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 19,306 GB | 12,938 GB (67,0 %) |
| Pesos GEMV en VRAM | ~17.400 MiB | 11.681 MiB |
| Ejecuta en T4 de 16 GB | No (out of memory) | Si, 12.104 MiB totales |
| Decodificacion (400 tokens, batch 1) | no disponible | 15,2 tok/s (una ejecucion) |
| Perplexity WikiText-2 (1.023 tokens) | no disponible | 5,4372 |
| Carga (`.amaf` a GPU, 2 nucleos de CPU) | no disponible | ~151 s |
| Pico de RAM del host | no disponible | ~7,5 GB |

Validacion de precision: 775 de 775 tensores decodificados bit a bit identicos al original. En el camino del kernel con cabeceras agrupadas (probado en Qwen3.5-4B contra transformers): mismos 5 tokens principales y PPL de 5,6205 frente a 5,6339. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 12.104 MiB para el modelo completo en modo `--hz` (11.681 MiB de pesos GEMV). Con BF16 se necesitan unos 17.400 MiB solo de pesos, mas activaciones.
- GPU recomendadas: Tesla T4 (16 GB) verificada; cualquier NVIDIA con sm_75 o superior. En GPUs limitadas por ancho de banda (RTX 30/40 de portatil) el modo `--hz` rinde entre un 7 % y un 20 % mas que BF16; en la T4, un 10 % mas lento que BF16 cuando el modelo cabe.
- GPU consumer: si, en tarjetas de 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, RTX 5070 Ti y superiores).
- Despliegue: exclusivamente mediante el runtime AmaFloat (`amafloat-run`), compilado con `cargo build --release`; requiere CUDA. No compatible con transformers, vLLM, llama.cpp, Ollama ni TGI sin descomprimir antes a safetensors.
- Latencia y throughput: 15,2 tok/s en T4 con batch 1; carga de ~151 s desde disco con 2 nucleos de CPU y pico de RAM de ~7,5 GB.
- Almacenamiento: 12,938 GB en disco para los 4 shards `.amaf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | VRAM en 16 GB | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-AmaFloat | ~9B | no disponible | `.amaf` sin perdida (67,0 % de BF16) | Si (12.104 MiB) | Apache 2.0 | AmaFloat (Rust/CUDA) |
| Qwen/Qwen3.5-9B (BF16) | ~9B | no disponible | safetensors BF16 | No (~17.400 MiB de pesos) | Apache 2.0 | transformers, vLLM, etc. |
| Qwen3.5-9B cuantizado a 8 bits | ~9B | no disponible | cuantizacion con perdida | Si, previsiblemente | Apache 2.0 | llama.cpp, vLLM, etc. |
| Qwen3.5-9B cuantizado a 4 bits | ~9B | no disponible | cuantizacion con perdida | Si, con margen amplio | Apache 2.0 | llama.cpp, Ollama, etc. |

La comparativa con cuantizaciones de 8 y 4 bits es cualitativa: no se dispone de mediciones de VRAM ni de calidad para esas variantes en la informacion proporcionada. La ventaja diferencial de AmaFloat es la fidelidad bit a bit; su desventaja es la dependencia de un runtime propio y la ausencia de soporte en el ecosistema estandar.

## Limitaciones y advertencias

- transformers y vLLM no pueden leer `.amaf`; es necesario descomprimir a safetensors para usar el ecosistema habitual.
- El megakernel requiere GPU NVIDIA con sm_75 o superior y decodifica con batch 1; no hay soporte documentado para batch mayor ni para CPU.
- El modo `--hz` es mas lento que BF16 en GPUs con poco ancho de banda por computo, como la T4 (aproximadamente un 10 %).
- El rendimiento se ha medido en una unica ejecucion (15,2 tok/s); no hay datos de varianza ni de throughput sostenido.
- El camino del kernel con cabeceras agrupadas se valido en Qwen3.5-4B, no en el 9B; la equivalencia en el 9B se apoya en la verificacion bit a bit de pesos, no en una comparacion de logits publicada.
- La carga inicial es lenta (~151 s) y consume ~7,5 GB de RAM del host.
- Sesgos y riesgo de alucinacion: no documentados en este repositorio; son los heredados del modelo base Qwen3.5-9B y no se han evaluado aqui.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Licencia: Apache 2.0 para el codigo y los pesos, heredada del modelo base; el uso comercial esta permitido segun esa licencia, pero conviene revisar los terminos del modelo base.
- Este repositorio no es un ajuste fino: cualquier comportamiento del modelo es el de Qwen3.5-9B original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-9B-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Codigo, runtime y benchmarks: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de todos los modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
