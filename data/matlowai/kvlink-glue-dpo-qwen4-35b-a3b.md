# MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b

## Resumen

`MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b` es un adaptador LoRA de tipo "query-side brevity" desarrollado por MATLOWAI para el modelo base `Qwen/Qwen4-35B-A3B`. Su funcion no es mejorar la capacidad bruta del modelo, sino reducir la verbosidad de las trazas de razonamiento (etiquetas think) del modelo base, de modo que termine antes de generar la respuesta final sin perder exactitud en tareas de codigo. Segun la model card, el adaptador logra una reduccion del 21,3 % en media y del 37,6 % en mediana de tokens de pensamiento, con paridad de exactitud (13/28) en tareas de correccion de bugs multi-repositorio no vistas durante el entrenamiento.

El adaptador forma parte del ecosistema KVDeck (antes KVLink) de MATLOWAI, un sistema de gestion de cache KV para repositorios de codigo precompilados. La idea clave es que el adaptador se acopla unicamente durante la fase de razonamiento y respuesta, mientras que la memoria KV del repositorio se compila sobre los pesos base sin modificar, de modo que activar o desactivar el adaptador no invalida la cache (la model card reporta una divergencia KL de 0,000000 respecto a los pesos base). El adaptador se distribuye en dos formatos: un LoRA GGUF de 36,91 MiB para `llama.cpp`/`llama-server` y un PEFT safetensors de 62,24 MiB para vLLM, SGLang, PyTorch y Flare.

Se trata de un lanzamiento en fase alfa de investigacion, publicado bajo licencia Apache 2.0, con verificacion de hardware limitada a GPUs SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB). El repositorio ocupa 0,2 GB y el modelo base es un MoE de 35B parametros totales con 3B activos, segun la nomenclatura del identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen4-35B-A3B (MoE con DeltaNet y sparse attention, segun tags) |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35B totales, 3B activos segun nomenclatura) |
| Parametros activos | No disponible para el adaptador; 3B en el modelo base (segun nomenclatura) |
| Longitud de contexto | Hasta 196.608 tokens en la configuracion de ejemplo de `llama-server`; el modelo base escala a 10,03M tokens segun la model card |
| Tipos de cuantizacion | LoRA GGUF (36,91 MiB) y PEFT safetensors (62,24 MiB); el modelo base se distribuye en GGUF 4-bit, FP8 y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo que se aplica sobre el modelo base `Qwen/Qwen4-35B-A3B`. Segun los tags del repositorio, el modelo base emplea una arquitectura MoE con DeltaNet y sparse attention, y el adaptador se entrena mediante DPO (Direct Preference Optimization) para penalizar trazas de razonamiento excesivamente largas y favorecer respuestas mas concisas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del LoRA (rango, alpha, modulos objetivo), por lo que esos datos deben considerarse no disponibles.

La innovacion tecnica principal no reside en el adaptador en si, sino en su integracion con el sistema KVDeck: el adaptador se acopla solo durante la decodificacion (fase de query/decode), mientras que la cache KV del repositorio se compila sobre los pesos base sin modificar. Esto permite activar o desactivar el adaptador sin recalcular el prefijo, algo que la model card cuantifica con una divergencia KL de 0,000000 respecto a los pesos base. El adaptador se distribuye con un factor de escala recomendado de 0,35 en `llama-server` y en el cliente daemon de KVDeck. La model card menciona ademas un "think-loop-detector-v1" de 6,6 KB como componente auxiliar independiente.

## Capacidades

- Reduccion de la verbosidad en trazas de razonamiento (etiquetas think) del modelo base, con ahorro reportado del 21,3 % en media y 37,6 % en mediana de tokens de pensamiento.
- Mantenimiento de la exactitud en tareas de correccion de bugs multi-repositorio (13/28 de paridad reportada en tareas no vistas).
- Integracion con cache KV de repositorios de codigo precompilados (bricks `.kvb`) sin invalidacion al activar o desactivar el adaptador.
- Compatibilidad con `llama.cpp`/`llama-server` mediante LoRA GGUF y con vLLM, SGLang, PyTorch y Flare mediante PEFT safetensors.
- Soporte de contexto largo: la configuracion de ejemplo usa 196.608 tokens, y el sistema KVDeck reporta escalado hasta 10,03M tokens en el modelo base.
- Capacidad de edicion de cache KV en caliente (mid-bus swap) con latencias reportadas de 86,2 ms para intercambios de contexto de ~2.000 tokens.
- Soporte de agentes multi-paso y flotas de agentes: la model card reporta una reduccion de recomputo de 26,0x en una flota de 8 agentes al editar un archivo compartido en un repositorio de 317k tokens.
- No se documentan capacidades de vision, audio ni tool calling especificas del adaptador; estas dependerian del modelo base.

## Casos de uso

- Correccion de bugs en repositorios grandes: el adaptador reduce el numero de tokens de razonamiento antes de emitir el parche, lo que abarata la inferencia en tareas SWE-bench-like donde el modelo base ya tiene el repositorio en cache KV. Es adecuado porque mantiene la paridad de exactitud (13/28) mientras recorta la latencia de decodificacion.
- Flotas de agentes de codigo con contexto compartido: en escenarios donde varios agentes comparten un mismo repositorio precompilado, activar el adaptador solo en la fase de razonamiento evita recalcular el prefijo y reduce el coste agregado. La model card reporta 26,0x menos recomputo en una flota de 8 agentes.
- Asistentes de codigo en IDE con presupuesto de latencia ajustado: al acortar las trazas de pensamiento, el tiempo hasta la primera respuesta util disminuye, lo que mejora la experiencia en autocompletado y revision de parches.
- Edicion incremental de cache KV en pipelines de CI/CD: el sistema KVDeck permite intercambiar contextos de repositorio en ~86 ms sin sangrado de informacion obsoleta, util para validar parches contra multiples versiones de un mismo codigo.
- Despliegue en GPUs de consumo con cuantizacion 4-bit: el LoRA GGUF de 36,91 MiB se carga en ~12 ms en `llama-server` y puede combinarse con checkpoints GGUF 4-bit del modelo base en RTX 4090, 3090 o L40S, segun la model card.
- Investigacion sobre eficiencia de razonamiento: el adaptador sirve como caso de estudio de DPO aplicado a la longitud de trazas de pensamiento, con controles negativos y resultados estadisticos reportados (p = 0,0235).
- Evaluacion de sistemas de cache KV: los bricks `.kvb` y el inspector de 3 niveles de KVDeck permiten auditar el comportamiento de la cache en escenarios de actualizacion cascada de hechos (200 actualizaciones reportadas sin sangrado obsoleto).

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Reduccion de tokens de pensamiento (media) | -21,3 % | Tareas de correccion de bugs multi-repositorio no vistas |
| Reduccion de tokens de pensamiento (mediana) | -37,6 % | Tareas de correccion de bugs multi-repositorio no vistas |
| Significancia estadistica | p = 0,0235 | Comparacion frente al modelo base sin adaptador |
| Exactitud | 13/28 (paridad) | Mismo conjunto de tareas no vistas |
| Divergencia KL respecto a pesos base | 0,000000 | Cache KV del repositorio compilada sobre pesos base |
| Reduccion de recomputo en flota de 8 agentes | 26,0x | Edicion de 1 archivo compartido en repositorio de 317k tokens |
| Latencia de intercambio de contexto (mid-bus swap) | 86,2 ms | Intercambio de Mini-Tetris (1.984t) por Mini-Snake (2.048t) con 23,9k tokens intactos |
| Carga en frio desde SSD | 0,14 s | Segun la model card |
| Comparativa head-to-head vs CacheBlend/EPIC | 69/72 pooled | Pure-RoPE, segun la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- El adaptador en si ocupa 36,91 MiB (GGUF) o 62,24 MiB (PEFT safetensors), por lo que su huella de VRAM es despreciable frente al modelo base.
- El requisito real de VRAM viene del modelo base Qwen4-35B-A3B, que con 35B parametros totales y 3B activos puede ejecutarse en configuraciones cuantizadas de 4-bit en GPUs de consumo, segun la model card.
- GPUs verificadas por el autor: SM120 Blackwell, concretamente RTX PRO 6000 96 GiB y RTX 5090 32 GiB.
- GPUs comunitarias no verificadas por el autor: H100 80 GiB y H200 141 GiB con checkpoint FP8; RTX 4090, 3090, L40S y T4 con GGUF 4-bit via `llama.cpp` o BF16 multi-GPU.
- La model card advierte explicitamente de no ejecutar FP8 en RTX 4090 (24 GB) ni en L40S (48 GB).
- Opciones de despliegue: `llama.cpp`/`llama-server` (LoRA GGUF, carga en ~12 ms), vLLM, SGLang, PyTorch y Flare (PEFT safetensors), y el cliente daemon de KVDeck (`KVLinkDaemonClient`).
- Configuracion de ejemplo en `llama-server`: `-c 196608 --temp 1.0 --top-p 0.95 --top-k 20 --presence-penalty 0.0` con `--lora-scaled` a 0,35.
- No se proporcionan cifras de throughput (tokens/s) ni latencia por token en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b | LoRA DPO sobre Qwen4-35B-A3B | Adaptador de 36,91 MiB (GGUF) / 62,24 MiB (PEFT) | Hasta 196.608 tokens en ejemplo; base escala a 10,03M | Apache 2.0 | Hugging Face, 410 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (modelo base) | MoE con DeltaNet y sparse attention | 35B totales, 3B activos | No disponible en la informacion | No disponible en la informacion | Hugging Face (referenciado como base) |
| Yang et al. (NeurIPS 2025, arXiv:2502.16002) | Metodo de cache KV (KVLink original) | No aplica (metodo) | No disponible | No disponible | arXiv |
| CacheBlend / EPIC | Metodos de cache KV | No aplica (metodos) | No disponible | No disponible | Referenciados en la model card |

La comparativa con modelos de la misma categoria (adaptadores de brevedad de razonamiento) no esta disponible en la informacion proporcionada. Los unicos puntos de comparacion son el modelo base y los metodos de cache KV citados en la model card (CacheBlend, EPIC y el KVLink original de Yang et al.).

## Limitaciones y advertencias

- Fase alfa de investigacion: la model card indica explicitamente que el sistema esta "activamente siendo endurecido" y que la verificacion de hardware se limita a GPUs SM120 Blackwell; el resto de configuraciones son "community-testable / unverified".
- Los resultados de reduccion de tokens (-21,3 % media, -37,6 % mediana) y de paridad de exactitud (13/28) proceden del autor y no han sido replicados de forma independiente.
- El adaptador esta disenado para reducir la verbosidad de las trazas de razonamiento; en tareas que requieran razonamiento extenso, la reduccion de tokens podria traducirse en perdida de calidad, aunque la model card reporta paridad en su conjunto de evaluacion.
- La exactitud reportada es de 13/28, lo que indica que el modelo base y el adaptador fallan en mas de la mitad de las tareas evaluadas; no es un sistema de correccion de bugs totalmente fiable.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones multilingues; los idiomas soportados figuran como no disponibles.
- La licencia del adaptador es Apache 2.0, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que no se detalla en la informacion disponible; es necesario verificar los terminos del modelo base antes de uso comercial.
- El sistema KVDeck depende de un repositorio externo (`matlowai/KVDeck`, commit `e107cad`) y de un cliente daemon especifico; no es un adaptador generico que funcione sin ese ecosistema.
- La model card advierte de colisiones de nombres: el proyecto se renombro de KVLink a KVDeck para evitar conflicto con Yang et al. (NeurIPS 2025); el slug del repositorio y los nombres de fichero se mantienen por compatibilidad.
- El contexto de 196.608 tokens corresponde a la configuracion de ejemplo, no a un limite garantizado del adaptador; el limite real depende del checkpoint del modelo base utilizado.
- La verificacion de hardware no cubre GPUs Hopper ni Ada/Ampere de forma oficial, y la model card desaconseja FP8 en GPUs de 24 GB y 48 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Repositorio GitHub de KVDeck: https://github.com/matlowai/KVDeck
- Think loop detector v1: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Playground ZeroGPU: https://huggingface.co/spaces/matlod/kvdeck-playground-zerogpu
- Notebook de ejemplo en Colab: https://colab.research.google.com/github/matlowai/KVDeck/blob/main/examples/kvlink_midbus_yoink_playground.ipynb
- Paper de referencia (colision de nombres): arXiv:2502.16002 (Yang et al., NeurIPS 2025)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint NVFP4 del base: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Checkpoint GGUF del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Checkpoint HyperFlare del base: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Herramienta de direccion de video: https://huggingface.co/MATLOWAI/H3-Dials
