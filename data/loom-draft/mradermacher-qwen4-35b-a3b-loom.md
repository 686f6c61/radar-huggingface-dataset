# loom-draft/mradermacher-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/mradermacher-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `mradermacher/Qwen4-35B-A3B-GGUF` en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system, con el objetivo de servir el modelo sobre GPUs AMD, en concreto los runners Strix Halo.

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE y 3B de parametros activos, distribuido en GGUF. El paquete no modifica los pesos: aporta el runtime y la configuracion de ejecucion para Loom, con API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y 1 peticion concurrente.

Su relevancia es acotada pero tecnica: es una publicacion en estado de borrador ("draft runtime") que demuestra el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF en Strix Halo, con mejoras de decodificacion del 8-12 % pero penalizacion fuerte en prefill (-83 a -85 %). Requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del checkpoint; detalle interno no disponible) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El checkpoint base es `mradermacher/Qwen4-35B-A3B-GGUF`, un Qwen4 con arquitectura de mezcla de expertos de 35B parametros totales y 3B activos, publicado en GGUF por `mradermacher`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO: la model card de este paquete no los documenta.

El aporte de este repositorio no esta en los pesos sino en el runtime: los programas `.loom` generados por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), con backports de runtime propios. El preset fija `max_tokens` a 4.096, 40.960 tokens de contexto por peticion y 1 peticion concurrente. La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica. Tampoco se han publicado evidencias de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`), que figuran como "no evidence".

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con 1 peticion concurrente.
- Limite de salida de 4.096 tokens segun el preset.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Servicio de chat local sobre GPU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con `loom-serve` y consumirlo con `curl` o cualquier cliente que hable el protocolo, sin necesidad de recompilar el modelo.
- Procesamiento de documentos largos de hasta 40k tokens: el contexto del preset permite pasar articulos, contratos o informes completos en una sola peticion, aunque el prefill es lento (165-170 tok/s), por lo que es mas adecuado para cargas donde la latencia de prefill no es critica.
- Evaluacion comparativa de runtimes: el repositorio incluye una metodologia reproducible (mismo GGUF, mismo runner, mismos prompts) que sirve para medir Loom frente a llama.cpp ROCm en tareas de decodificacion.
- Prototipado de agentes en una unica peticion concurrente: con 1 slot de concurrencia y 4.096 tokens de salida, encaja en flujos secuenciales de un solo usuario, no en servidores multiusuario.
- Generacion de codigo asistida en local: el modelo base Qwen4-35B-A3B esta orientado a tareas generales y de codigo, y el paquete permite ejecutarlo en hardware AMD de gama integrada sin depender de CUDA.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/mradermacher-Qwen4-35B-A3B-loom`, aunque advierte que las versiones publicadas de Lemonade todavia no pueden servir estos programas.
- Banco de pruebas de kernels generados: util para desarrolladores de Loom que quieran validar los kernels generados por `loom-port` sobre un modelo MoE real, si bien las puertas de correccion aun no tienen evidencia publicada.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D07, limite de 85 W, Linux, 2026-12-20) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 59,3 | +9 % |
| Decode tok/s, contexto 2k | 57,9 | +8 % |
| Decode tok/s, contexto 32k | 55,4 | +12 % |
| Prefill tok/s, documento 1k | 169,8 | -83 % |
| Prefill tok/s, documento 2k | 168,8 | -84 % |
| Prefill tok/s, documento 8k | 167,5 | -85 % |
| Prefill tok/s, documento 16k | 166,3 | -85 % |
| Prefill tok/s, documento 32k | 165,6 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La roofline no se calculo.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (iGPU con memoria unificada), segun la model card; los benchmarks se hicieron en runners AMD DevLab Dispatch con limite de 85 W.
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 35B, lo que en la practica exige del orden de 20 GB de memoria, pero la model card no lo confirma.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD via ROCm/hrx-system, no a NVIDIA.
- Cabe en GPU de consumo: no disponible; Strix Halo es un SoC con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade (con la advertencia de que las versiones publicadas aun no lo soportan). No se menciona vLLM, llama.cpp, Ollama ni TGI como opciones para este paquete.
- Latencia y throughput: decode de 55,4-59,3 tok/s segun contexto; prefill de 165,6-169,8 tok/s. El preset usa `completion_spin_ns=4294967295` (espera activa de completaciones GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen4-35B-A3B-loom` | 35B totales / 3B activos | 40.960 tokens (preset Loom) | 55-59 tok/s decode, 165-170 tok/s prefill en Strix Halo | MIT | HF, runtime borrador |
| `mradermacher/Qwen4-35B-A3B-GGUF` (mismo GGUF sin empaquetar) | 35B totales / 3B activos | no disponible | no disponible | MIT (segun el paquete) | HF |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 35B totales / 3B activos | 65.536 tokens (`-c 65536`) | Inferior en decode (hasta -12 %), superior en prefill (hasta +85 %) | MIT | disponible |

No hay datos publicados de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra un commit concreto de `loom-port` y hrx-loom 0.3.0 ni Lemonade pueden servirlos todavia; hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la de llama.cpp o con la matematica exacta del modelo.
- Prefill muy lento: entre el 83 % y el 85 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos o documentos de 16k-32k tokens.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta uso multiusuario sin escalado externo.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling, razonamiento, modo thinking y muestreo figuran como "no determinado".
- Idiomas soportados no disponibles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia MIT, sin restricciones comerciales conocidas, aunque la model card no detalla condiciones adicionales.
- El modelo base tiene 35B totales con 3B activos; el rendimiento en tareas complejas depende del checkpoint Qwen4 subyacente, del que no se aportan metricas de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen4-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con los benchmarks: https://github.com/loom-fun/loom-port/actions/runs/50609979751
