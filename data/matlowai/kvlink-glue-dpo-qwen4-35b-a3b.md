# MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b

## Resumen

`kvlink-glue-dpo-qwen4-35b-a3b` es un adaptador LoRA opcional publicado por MATLOWAI (bajo el proyecto KVDeck, anteriormente denominado KVLink) para el modelo base `Qwen/Qwen4-35B-A3B`. Su proposito es acortar las trazas de razonamiento del modelo base (etiquetas think) en tareas de codigo, manteniendo la precision, sin invalidar la memoria KV precompilada del repositorio. El adaptador se entrenó con DPO sobre el modelo base y se distribuye en dos formatos: un LoRA GGUF de 36,91 MiB para `llama.cpp`/`llama-server` y un adaptador PEFT en safetensors de 62,24 MiB para vLLM, SGLang, PyTorch y Flare.

El modelo base `Qwen4-35B-A3B` es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos (la nomenclatura A3B indica parametros activos), con ventana de contexto extensa (el ejemplo de la model card usa `n_ctx=196608`, es decir, 192k tokens, y un limite duro de razonamiento de 65.536 tokens). El adaptador es compatible con el sistema de memoria KV KVDeck, que compila bloques de memoria del repositorio sobre los pesos base sin modificarlos; el adaptador solo se acopla durante la fase de razonamiento y respuesta.

La relevancia del adaptador radica en que permite reducir el numero de tokens generados en tareas de arreglo de bugs (SWE-bench-like) sin reentrenar el modelo base ni recomputar el cache KV, algo util en pipelines de agentes de codigo donde el coste por token de razonamiento es significativo. Es un lanzamiento en fase alpha / research preview, con resultados reportados pero no definitivamente probados: en 28 tareas no vistas, las respuestas fueron de media un 16,6% mas cortas, con un intervalo del 95% que va de -35,5% a +3,9%, y la precision fue identica (13/28 en ambas ejecuciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Qwen4-35B-A3B); el adaptador se acopla a atencion/proyecciones del modelo base, compatible con KVDeck (DeltaNet y sparse attention en el base) |
| Parametros totales | No disponible (el adaptador pesa 36,91 MiB en GGUF y 62,24 MiB en safetensors; el modelo base es Qwen4-35B-A3B) |
| Parametros activos | No disponible para el adaptador; el base es A3B (3.000 millones activos) |
| Longitud de contexto | 196.608 tokens en los ejemplos de uso (base y adaptador); el razonamiento maximo por defecto es 262.144 tokens con un minimo duro de 65.536 |
| Tipos de cuantizacion | GGUF LoRA y safetensors PEFT (precision original del adaptador); el modelo base se usa en FP8, NVFP4, BF16 o GGUF 4-bit segun la ruta de hardware |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT, 62,24 MiB) y GGUF (36,91 MiB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado con DPO (Direct Preference Optimization) sobre `Qwen/Qwen4-35B-A3B`. El adaptador se aplica unicamente a la fase de lectura/decodificacion del modelo base (query/decode reader), de modo que el cache KV precompilado del repositorio (los "bricks" `.kvb` de KVDeck) permanece calculado sobre la KL del modelo base sin el adaptador, declarada como `Base-KV KL = 0.000000`. Al alternar el adaptador no se produce re-prefill, lo que evita el coste de recomputar la memoria del repositorio.

La innovacion principal del adaptador es su integracion con KVDeck, un sistema de memoria KV a nivel de repositorio que soporta ventanas de mas de 10 millones de tokens segun la documentacion del proyecto, actualizaciones en cascada de facts y edicion de ficheros en `.kvcore/` en menos de un milisegundo. El adaptador se entrena para que el modelo base genere trazas think mas breves y respuestas mas concisas en tareas de parcheo de codigo. La model card reporta que la tasa de aprendizaje usada fue `1.5e-5` en ambos recibos de entrenamiento (corregido el 23 de diciembre de 2026; antes figuraba `5e-5` por error). No se especifica el numero de tokens de entrenamiento ni la composicion del dataset (los tags mencionan `swe-bench` y `code`).

## Capacidades

- Generacion de texto y razonamiento de largo alcance con etiquetas think (modo de pensamiento extendido) en el modelo base; el adaptador acorta esas trazas.
- Generacion y parcheo de codigo orientado a tareas tipo SWE-bench (arreglo de bugs en repositorios).
- Edicion y actualizacion incremental de memoria KV de repositorio sin re-prefill (a traves del daemon KVDeck).
- Acoplamiento dinamico del adaptador en tiempo de inferencia via `preload_lora` y `resident_step` del cliente KVLinkDaemonClient.
- Compatibilidad con tool calling / function calling y agentes multi-paso (heredado del modelo base Qwen4; no se detalla en la model card).
- Soporte de formatos de despliegue multiples: GGUF LoRA para `llama.cpp` (carga en ~12 ms) y PEFT para vLLM, SGLang, PyTorch y Flare.
- Modo de edicion de repositorio con ficheros `.kvcore/` y bricks `.kvb` de KVDeck.
- Posible integracion con el detector de bucles de pensamiento `think-loop-detector-v1` (6,6 KB, standalone en Python/Rust/C++).

## Casos de uso

- **Agentes de codigo sobre repositorios grandes**: con KVDeck el modelo base mantiene en cache la memoria KV de repositorios de hasta 10 millones de tokens y el adaptador acorta el razonamiento en cada parche, reduciendo el coste de tokens de razonamiento por tarea en pipelines de arreglo de bugs.
- **Pipelines CI/CD de reparacion automatica**: el adaptador se aplica con `llama-server --lora-scaled ...:0.35` sobre un GGUF 4-bit, de modo que el agente genera el parche mas corto y con precision equivalente, reduciendo el tiempo de cada intento.
- **Edicion colaborativa de repositorios multi-fichero**: el daemon KVDeck permite editar un fichero compartido en un repositorio de 12 ficheros y 317k tokens con recomputo 26,0x menor en una flota de 8 agentes (segun la demo reportada), manteniendo los bricks KV sin invalidar.
- **Despliegues con vLLM/SGLang en GPU Hopper (H100/H200)**: usar el safetensors PEFT de 62,24 MiB con el checkpoint `Qwen/Qwen4-35B-A3B-FP8` para servir agentes de codigo en produccion.
- **Kits de investigacion de memoria KV a largo contexto**: comparar el comportamiento del modelo base con y sin el adaptador sobre ventanas de 192k tokens, usando el cliente `KVLinkDaemonClient` y el parametro `lora_scale=0.35`.
- **Entornos de escritorio con RTX 5090 o RTX PRO 6000**: ruta verificada en SM120 Blackwell con `jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202` o `nvidia/Qwen4-35B-A3B-NVFP4` para agentes de codigo locales.
- **Playground sin dependencias**: el espacio de Hugging Face `Olmicro Playground` (ZeroGPU) permite probar KVDeck y el detector de bucles de pensamiento sin entrenamiento ni GPU dedicada.

## Benchmarks y rendimiento

Segun la model card, en 28 tareas de arreglo de bugs no vistas (dos ejecuciones por tarea, 56 pares):

| Metrica | Sin adaptador | Con adaptador (2 ejecuciones) | Comentario |
|---|---|---|---|
| Longitud media de respuesta | linea base | 16,6% mas corta (IC 95%: -35,5% a +3,9%) | primera ejecucion -21,3%; segunda -11,6% |
| Precision (tareas superadas) | 13/28 (primera ejecucion) | 13/28 en ambas ejecuciones | paridad reportada |
| Recomputo de cache KV | n/a | 0 (Base-KV KL = 0.000000) | sin re-prefill al alternar adaptador |
| Edicion de `.kvcore/` | n/a | 0,14 s de carga en frio desde SSD | segun demo de KVDeck |
| Flota de 8 agentes, edicion compartida en repo de 317k | recomputo completo | 26,0x menos recomputo (8/8 aprobados) | demo reportada de KVDeck |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- **VRAM del adaptador**: 36,91 MiB en GGUF o 62,24 MiB en safetensors adicionales sobre la huella del modelo base; el adaptador por si solo no define un requisito de VRAM independiente.
- **VRAM del modelo base**: no disponible en la informacion proporcionada; depende del checkpoint y la cuantizacion elegidos.
- **GPU verificadas (SM120 Blackwell)**: RTX PRO 6000 96 GiB y RTX 5090 32 GiB, con `jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202` o `nvidia/Qwen4-35B-A3B-NVFP4`.
- **GPU Hopper**: H100 80 GiB y H200 141 GiB con `Qwen/Qwen4-35B-A3B-FP8` (comunitario, no verificado por el autor). No ejecutar FP8 en RTX 4090 de 24 GB ni en L40S de 48 GB.
- **GPU consumer / Ada / Ampere / T4**: `unsloth/Qwen4-35B-A3B-GGUF` en 4 bits con `llama.cpp` y el GGUF LoRA a escala 0.35; alternativa multi-GPU en BF16.
- **CPU**: el detector `think-loop-detector-v1` y el playground `Olmicro` no requieren GPU ni entrenamiento.
- **Opciones de despliegue**: `llama.cpp` / `llama-server` (carga del LoRA ~12 ms), vLLM, SGLang, PyTorch, Flare y el daemon KVDeck con `KVLinkDaemonClient`.
- **Latencia y throughput**: no disponibles; la model card solo reporta 0,14 s para cargas en frio desde SSD de KVDeck y 12 ms para la carga del LoRA GGUF.

## Comparativa con modelos similares

No se dispone de una comparativa numerica con modelos de la misma categoria (adaptadores LoRA para acortar razonamiento) en la informacion proporcionada. Los modelos comparables mencionados en la model card son otros backends o checkpoints para el mismo modelo base, no adaptadores equivalentes:

| Modelo | Base | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| `kvlink-glue-dpo-qwen4-35b-a3b` (este) | Qwen4-35B-A3B | 192k en ejemplos; razonamiento hasta 256k | Apache-2.0 | LoRA GGUF 36,91 MiB / PEFT safetensors 62,24 MiB |
| `Qwen/Qwen4-35B-A3B-FP8` | Qwen4-35B-A3B | no disponible | Apache-2.0 (base) | FP8 (H100/H200) |
| `nvidia/Qwen4-35B-A3B-NVFP4` | Qwen4-35B-A3B | no disponible | no disponible | NVFP4 (SM120) |
| `unsloth/Qwen4-35B-A3B-GGUF` | Qwen4-35B-A3B | no disponible | Apache-2.0 (base) | GGUF 4-bit (consumer) |
| `think-loop-detector-v1` | n/a | n/a | Apache-2.0 / MIT | standalone 6,6 KB |

## Limitaciones y advertencias

- **Alpha / research preview**: el proyecto KVDeck y el adaptador estan en fase activa de endurecimiento; los resultados se describen como "probados pero no definitivamente probados" en la propia model card.
- **Resultados dependientes de la semilla**: la longitud reducida tiene un IC del 95% que cruza cero (-35,5% a +3,9%); el efecto no se puede considerar estadisticamente solido con 28 tareas.
- **Mecanismo de parada**: en la primera ejecucion, una parada de seguridad termino el razonamiento en 6 de las 28 respuestas con el adaptador y en ninguna sin el, por lo que parte del ahorro podria deberse a esa parada. No se fijo una metrica principal antes del test (corregido el 23 de diciembre de 2026).
- **Riesgo de alucinacion y sesgos**: no se documentan en la informacion proporcionada; aplique las advertencias habituales de los modelos de codigo del base Qwen4.
- **Idiomas**: no disponibles; la model card no declara cobertura multilingue mas alla del ingles de los ejemplos.
- **Compatibilidad de hardware**: solo verificado en SM120 Blackwell; el resto de GPU es comunitario. No ejecutar FP8 en RTX 4090 (24 GB) ni L40S (48 GB).
- **Licencia**: Apache-2.0 (compatible con uso comercial), pero el sistema KVDeck se describe con doble licencia Apache-2.0 / MIT; verifique los terminos del repositorio `matlowai/KVDeck` antes de integrarlo en produccion.
- **Colision de nombres**: el repositorio se renombro de `KVLink` a `KVDeck` para evitar conflictos con Yang et al. (NeurIPS 2025, arXiv:2502.16002); el slug `kvlink` y los nombres de fichero se conservan por compatibilidad.
- **Caveat de produccion**: cualquier integracion debe probar la interaccion entre el adaptador, la version de KVDeck (`@ e107cad`) y el checkpoint concreto del modelo base, ya que las rutas de hardware y checkpoints son distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Detector de bucles de pensamiento: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Playground Olmicro (ZeroGPU): https://huggingface.co/spaces/matlod/kvdeck-playground-zerogpu
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia de atencion dispersa y cache KV (Yang et al., NeurIPS 2025): https://arxiv.org/abs/2502.16002
- Atlantis-Hub: https://huggingface.co/MATLOWAI/H3-Dials
