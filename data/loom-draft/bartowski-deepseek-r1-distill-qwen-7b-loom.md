# loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom

## Resumen

`loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf` de bartowski, que a su vez es una cuantizacion del modelo DeepSeek-R1-Distill-Qwen-7B. El autor del paquete es `loom-draft` y la generacion se ha realizado con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

El objetivo no es crear un modelo nuevo, sino portar un checkpoint GGUF existente al runtime Loom de AMD (proyecto `ROCm/hrx-system`), orientado a GPUs AMD como la Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una concurrencia de una peticion simultanea.

Es relevante porque ilustra una via alternativa de ejecucion de modelos abiertos sobre hardware AMD integrado, fuera del ecosistema habitual de llama.cpp y CUDA. No obstante, se trata de un runtime en estado de borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correccion en Strix Halo no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de DeepSeek-R1-Distill-Qwen-7B; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 7B (segun el nombre del checkpoint base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | `bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF` @ `3610041` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: redistribuye el checkpoint cuantizado Q4_K_M de `DeepSeek-R1-Distill-Qwen-7B-GGUF` de bartowski y lo traduce a programas Loom mediante `loom-port` (commit `c78994a957`), compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime. Los ficheros generados incluyen `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` con su fichero de bloqueo `model.json.lock` (verificacion sha256 por `loom-fetch`) y `REPORT.md` con la metodologia de medicion.

La arquitectura subyacente corresponde al modelo DeepSeek-R1-Distill-Qwen-7B, un destilado de DeepSeek-R1 sobre la base Qwen-7B. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el destilado. La innovacion tecnica del paquete es de infraestructura, no de modelado: generacion automatica de kernels y programas para el runtime Loom sobre AMD, con soporte de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: no aplicable segun la tabla de caracteristicas de la model card.
- Razonamiento / thinking: no aplicable segun la model card (el paquete no expone modo de razonamiento ni esfuerzo de razonamiento).
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: una unica peticion simultanea.

## Casos de uso

- Asistente conversacional local sobre hardware AMD: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, por lo que puede atender conversaciones multi-turno con historial extenso en una Ryzen AI Max+ 395 sin depender de CUDA.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer informacion de informes, contratos o articulos de decenas de miles de tokens en una sola peticion, con un maximo de 4.096 tokens de salida.
- Prototipado de aplicaciones compatibles con OpenAI: al respetar el esquema de `/v1/chat/completions`, los clientes existentes (SDKs de OpenAI, frameworks de orquestacion) pueden apuntar a `127.0.0.1:8080` sin cambios de codigo, util para validar flujos antes de migrar a un modelo mayor.
- Evaluacion de la ruta de ejecucion Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `consistency`, `spec`, `agent`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Despliegue en entornos sin GPU NVIDIA: para equipos con GPU integrada AMD (gfx1151) donde no hay acceso a CUDA, este paquete ofrece una alternativa de inferencia local con cuantizacion Q4_K_M, que reduce la huella de memoria frente a pesos de 16 bits.
- Generacion de texto por lotes de baja concurrencia: con una sola peticion simultanea, encaja en tareas secuenciales como clasificacion o redaccion asistida en un puesto de trabajo, siempre que no se requiera paralelismo.
- Banco de pruebas para desarrolladores de kernels: los ficheros `program/*.loom` y las puertas de correccion sirven para validar cambios en el runtime `hrx-loom` contra un modelo de 7B conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 7B, por lo que el peso de los pesos ronda los 4-5 GB, a lo que hay que sumar la cache KV para hasta 40.960 tokens de contexto.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD via `amdgpu://` en el runtime Loom.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el runtime Loom no esta pensado para GPU NVIDIA.
- Opciones de despliegue:
  - Lemonade: `lemonade pull loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom` (la model card advierte de que Lemonade aun no puede servir estos programas de borrador).
  - `loom-serve` directo: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom:chat --output=DeepSeek-R1-Distill-Qwen-7B` y `loom-serve --model=DeepSeek-R1-Distill-Qwen-7B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
  - Compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- vLLM, llama.cpp, Ollama y TGI: no aplicables a este paquete; el GGUF de origen si es compatible con llama.cpp, pero el paquete `.loom` no.
- Latencia y throughput: no disponibles (no se han vuelto a medir en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom` | 7B | 40.960 tokens por peticion | `.loom` sobre hrx-loom (AMD) | MIT | Borrador, sin mediciones |
| `bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF` | 7B | Segun configuracion del GGUF (no disponible aqui) | GGUF sobre llama.cpp | MIT (heredada) | Publicado y estable |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` | 7B | No disponible en la informacion proporcionada | Safetensors / transformers | MIT | Publicado y estable |

La diferencia principal frente a los dos anteriores no esta en el modelo, sino en el runtime: el paquete Loom apunta a ejecucion sobre AMD con una API OpenAI, mientras que el GGUF de bartowski y el checkpoint original se ejecutan en el ecosistema llama.cpp o transformers. No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `consistency`, `spec`, `agent`) figuran como no re-medidas en Strix Halo; una puerta sin ejecucion registrada no aporta evidencia.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en Strix Halo.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor con paralelismo.
- Sin tool calling, sin modo de razonamiento, sin decodificacion especulativa, sin vision y sin audio segun la tabla de caracteristicas.
- Estado del muestreo no determinado: no se confirma el comportamiento de temperature, top_k y seed.
- Contexto por peticion de 40.960 tokens y salida maxima de 4.096 tokens; no se especifica si el contexto se puede ampliar.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; el modelo subyacente es un destilado de 7B de DeepSeek-R1, por lo que su fiabilidad en tareas complejas es inferior a la de modelos mayores.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base y del modelo original antes de uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion.
- La busqueda web no ha devuelto informacion relevante sobre este paquete; los resultados corresponden a productos homonimos sin relacion (Loom de grabacion de video y la marca textil Loom).

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom
- Checkpoint base: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
