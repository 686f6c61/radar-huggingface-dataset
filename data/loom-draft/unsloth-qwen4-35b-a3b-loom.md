# loom-draft/unsloth-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen4-35B-A3B-loom` es un paquete de ejecucion para AMD Loom (archivos `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en cuantizacion `UD-Q4_K_XL`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero: es una compilacion de programas de kernels y runtime que permiten servir el modelo Qwen4-35B-A3B (arquitectura MoE de 35B parametros totales y 3B activos, segun la nomenclatura del checkpoint) sobre GPU AMD Strix Halo.

El paquete se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso, y expone un servidor compatible con la API `/v1/chat/completions` de OpenAI mediante `loom-serve` o Lemonade. Su relevancia es practica: ofrece una alternativa a llama.cpp ROCm en hardware AMD integrado, con una mejora medida del 9 % en decodificacion a contexto corto y del 16 % a 32k tokens, a cambio de un prefill entre un 77 % y un 79 % mas lento.

Se trata de un runtime en estado de borrador: requiere compilar `loom-serve` desde el commit de `loom-port` indicado, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. El paquete fija un contexto de 40.960 tokens por peticion, una concurrencia de 1 y un maximo de 4.096 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun la nomenclatura Qwen4-35B-A3B del checkpoint base); detalles de capas no disponibles |
| Parametros totales | 35B (segun nomenclatura del checkpoint) |
| Parametros activos | 3B (segun nomenclatura del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, segun la convencion de nombres del checkpoint. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimension de atencion, funcion de activacion, datos de entrenamiento, numero de tokens vistos, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo especifico de este repositorio no es el entrenamiento, sino el empaquetado: `loom-port` compila programas `.loom` (kernels y logica de ejecucion) para el checkpoint GGUF en cuantizacion `UD-Q4_K_XL`, junto con una tarjeta `model.json` que fija contexto, concurrencia y `max_tokens`. No se aplica decodificacion especulativa: el GGUF no incluye cabecera MTP y no hay drafter publicado para este modelo exacto. La inferencia se ejecuta con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos en una sola pasada.
- Salida de hasta 4.096 tokens por peticion segun el preset.
- Tool calling: no determinado en la model card.
- Razonamiento y modo thinking: no determinado.
- Effort de razonamiento: no determinado.
- Decodificacion especulativa: no aplicable (no hay cabecera MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada o salida de audio: no aplicable.
- Muestreo: estrategia no determinada.
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta pensado para servir Qwen4-35B-A3B en GPU integrada AMD con 85 W de limite de potencia, donde alcanza 46-47,5 tok/s de decodificacion. Es adecuado cuando se quiere un asistente conversacional local sin depender de GPUs NVIDIA.
- Asistente conversacional de un solo usuario: con concurrencia de 1 peticion, el servidor Loom encaja en escenarios de escritorio o workstation personal, enviando peticiones `curl` o desde un cliente compatible con la API de OpenAI.
- Analisis de documentos de hasta ~30k tokens: el contexto de 40.960 tokens permite resumir o responder preguntas sobre documentos largos en una sola pasada, aunque con la penalizacion de prefill del 77-79 % frente a llama.cpp.
- Evaluacion comparativa de runtimes AMD: util como punto de medida reproducible frente a llama.cpp ROCm (`llamacpp-rocm/b1421`) con el mismo GGUF, los mismos prompts y los mismos runners DevLab.
- Prototipado de aplicaciones sobre la API de OpenAI: usar `loom-serve` o Lemonade como backend local sustituyendo `base_url` en un cliente existente.
- Investigacion sobre compilacion de kernels para AMD: los programas `.loom`generados por `loom-port` sirven como referencia de la generacion automatica de kernels para un GGUF concreto.

## Benchmarks y rendimiento

Medido en runners AMD DevLab Dispatch Strix Halo a 85 W. Comparativa de Loom frente al mejor llama.cpp ROCm/Vulkan, con el mismo GGUF, los mismos prompts y sin ajuste fino en ninguno de los dos motores. Mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,5 | +9 % |
| Decode tok/s, contexto 2k | 46,7 | +9 % |
| Decode tok/s, contexto 32k | 46,4 | +16 % |
| Prefill tok/s, documento 1k | 255,1 | -77 % |
| Prefill tok/s, documento 2k | 256,7 | -77 % |
| Prefill tok/s, documento 8k | 254,7 | -79 % |
| Prefill tok/s, documento 16k | 259,7 | -78 % |
| Prefill tok/s, documento 32k | 259,3 | -77 % |
| 4 streams, decode agregado tok/s | no medido | — |
| Decodificacion especulativa, tokens aceptados | no aplicable | — |

Metodologia: llama.cpp ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con la configuracion por defecto del preset y espera activa. Loom medido por el cliente, llama.cpp por el servidor. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Margen dentro de ±3 % se considera empate. Roofline no calculado. Medido el 2026-12-29 en el runner DevLab Dispatch X2-LA05-S01-D02, Linux, hrx-loom `loom-serve from loom-port 85a695125d` (hrx-system `cffb8e5`). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B parametros en cuantizacion `UD-Q4_K_XL` (aproximadamente 4 bits por peso) el volumen ronda los 18-20 GB, lo que explica el foco en Strix Halo (memoria unificada de gran capacidad); no obstante, el dato exacto no figura en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo, unica plataforma medida (runners DevLab Dispatch a 85 W de limite de potencia).
- Gestion de memoria: `--pool_backing=fixed` reserva el pool del preset de antemano en lugar de crecer de forma elastica.
- No cabe en GPUs de consumo de 8-12 GB; el tamano del checkpoint descarta ese rango.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/unsloth-Qwen4-35B-A3B-loom`) o `loom-serve` directo, instalando `hrx-loom[hf]==0.3.0` y descargando con `loom-fetch`. Requiere compilar `loom-serve` desde el commit de `loom-port` `85a695125d` hasta que una release de hrx-loom incluya esa revision.
- Throughput esperado: 46-47,5 tok/s de decodificacion y 254-260 tok/s de prefill en Strix Halo a 85 W.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B, Loom) | 35B totales / 3B activos | 40.960 tokens | 47,5 tok/s decode, ~255 tok/s prefill (Strix Halo 85 W) | MIT | `.loom` en Hugging Face, runtime en borrador |
| Qwen4-35B-A3B en llama.cpp ROCm `b1421` | 35B totales / 3B activos | 65.536 tokens (`-c 65536`) | ~77-79 % mas rapido en prefill, ~9-16 % mas lento en decode | MIT (del paquete) | `llamacpp-rocm/b1421`, disponible |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B totales / 3B activos | no disponible | no disponible | MIT (segun tags del paquete) | GGUF en Hugging Face |

La comparativa de calidad frente a otros modelos de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavia; hay que compilar `loom-serve` desde el commit indcado de `loom-port`.
- Correctitud sin evidencia: las puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card, por lo que no hay garantia publicada de equivalencia numerica frente a la referencia de llama.cpp.
- Prefill marcadamente inferior: entre un 77 % y un 79 % mas lento que llama.cpp, lo que penaliza escenarios con documentos largos o prompts extensos pese al buen decode.
- Concurrencia de 1: no apto para servir varios usuarios simultaneos sin escalar instancias.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la soporta.
- Tool calling, modo razonamiento y estrategia de muestreo sin determinar; no asumir su funcionamiento en produccion.
- Licencia MIT declarada por el publicador del paquete; verificar las condiciones del checkpoint de origen (`unsloth/Qwen4-35B-A3B-GGUF`) antes de uso comercial.
- La busqueda web no devolvio resultados relevantes: los enlaces encontrados corresponden a Loom (la plataforma de grabacion de video) y Loom (la marca de ropa), no al runtime AMD Loom.
- Alucinaciones y sesgos: no hay datos publicados en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/loom-draft/unsloth-Qwen4-35B-A3B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/52451675573
