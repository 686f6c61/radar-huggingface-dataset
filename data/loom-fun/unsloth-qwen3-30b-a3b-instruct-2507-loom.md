# loom-fun/unsloth-Qwen3-30B-A3B-Instruct-2507-loom

## Resumen

Loom-fun/unsloth-Qwen3-30B-A3B-Instruct-2507-loom es un paquete de despliegue en formato `.loom` (programas Loom mas un fichero `model.json` de descripcion) generado por el usuario loom-fun a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF`, en su cuantizacion Q4_K_M. No se trata de un modelo nuevo ni de un fine-tune: es un artefacto de empaquetado orientado al runtime `loom-serve` sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es Qwen3-30B-A3B-Instruct-2507, un transformer de mezcla de expertos (MoE) de la familia Qwen3 con 30 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. La version 2507 es la iteracion instruct de julio de 2025, publicada originalmente por Alibaba Qwen y redistribuida en GGUF por Unsloth.

La relevancia de este paquete es de infraestructura, no de modelado: ofrece presets de memoria, comandos de servicio y mediciones de rendimiento frente a llama.cpp (ROCm y Vulkan) sobre hardware AMD de consumo y workstation, un nicho donde el soporte de alto rendimiento esta menos maduro que en CUDA. La licencia declarada del paquete es MIT y la del checkpoint base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), modelo base Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 30 mil millones (30B) |
| Parametros activos | aproximadamente 3 mil millones por token (3B) |
| Longitud de contexto | no disponible en la informacion proporcionada para el modelo base (las mediciones del paquete llegan a 32k tokens de contexto en decodificacion y prefill) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete Loom); el checkpoint base Qwen3-30B-A3B-Instruct-2507 se distribuye bajo Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf`) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only con capas de mezcla de expertos: 30B parametros totales con unos 3B activos por token, lo que reduce el coste computacional por token a costa de un mayor footprint de memoria (hay que residenciar todos los expertos). La variante Instruct-2507 incorpora el ajuste instructivo de Qwen para julio de 2025, con datos de entrenamiento, numero de tokens y detalles de RLHF/DPO no disponibles en la informacion proporcionada.

El paquete Loom no modifica los pesos. Anade un preset de ejecucion para `loom-serve` con dos opciones relevantes: `completion_spin_ns=4294967295`, que activa espera activa (busy-wait) en las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de usar backing elastico. El paquete se genero con el flujo `loom-skills` e incluye presets separados para Strix Halo (`chat`) y R9700 (`chat-r9700`).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados de Qwen3-30B-A3B-Instruct-2507.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen3 Instruct.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Ejecucion en GPUs AMD via ROCm (gfx1151 y gfx1201) y gestion de memoria con pool fijo.
- Soporte de multiples peticiones concurrentes: el paquete documenta una medicion agregada con 4 streams.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para este paquete.

## Casos de uso

- Despliegue local de un LLM de 30B en un Ryzen AI Max+ 395: el preset `chat` permite servir el modelo con `loom-serve` sobre la iGPU Strix Halo sin GPU dedicada, con 86,1 tok/s de decodificacion en prompt corto.
- Servicio en workstation con Radeon AI PRO R9700: el preset `chat-r9700` esta dimensionado para los 32 GB de la tarjeta, adecuado para entornos de desarrollo con hardware AMD profesional.
- Procesamiento de documentos largos: el prefill medido a 32k tokens (930,2 tok/s) permite ingerir documentos extensos en pipelines de resumen o extraccion antes de generar la respuesta.
- Atencion al cliente automatizada: la ventana de contexto larga del modelo base y la API compatible con OpenAI facilitan integrarlo en backends conversacionales existentes sin reescribir el cliente.
- Evaluacion comparativa de runtimes AMD: las tablas de rendimiento frente a llama.cpp ROCm y Vulkan sirven para decidir el motor de inferencia en funcion del perfil (decodificacion frente a prefill).
- Servicio multi-usuario ligero: la medicion de 4 streams con 177,1 tok/s agregados indica viabilidad para un pequeno equipo interno con concurrencia moderada.
- Prototipado de asistentes de codigo en local: al ser un modelo instruct de proposito general con capacidad de codigo, permite iterar sin coste de API en hardware AMD de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se incluyen mediciones de rendimiento del runtime sobre Strix Halo (gfx1151):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 86,1 | +4 % | 77 % |
| Decodificacion tok/s, contexto 2k | 72,2 | +0 % | 71 % |
| Decodificacion tok/s, contexto 32k | 36,7 | +1 % | 86 % |
| Prefill tok/s, documento 1k | 2387,9 | +60 % | 24 % |
| Prefill tok/s, documento 2k | 2404,1 | +61 % | 25 % |
| Prefill tok/s, documento 8k | 2036,3 | +64 % | 30 % |
| Prefill tok/s, documento 16k | 1491,6 | +58 % | 30 % |
| Prefill tok/s, documento 32k | 930,2 | +47 % | 28 % |
| 4 streams, decodificacion agregada tok/s | 177,1 | +11 % | 44 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211` con el mismo GGUF y los mismos prompts; mediana de 3 sesiones (2 en el caso de 4 streams). Mediciones de llama.cpp del 2026-11-13 (run 43376548212) y de Loom del 2026-12-01 (run 46576111498), en runners AMD DevLab Dispatch Strix Halo. Roofline calculada para 216 GB/s y 59 TFLOP/s. No hay mediciones publicadas para la Radeon AI PRO R9700 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 30B totales ocupa aproximadamente 18-19 GB de pesos; con overhead de contexto y pool fijo, el preset esta pensado para los 32 GB de la R9700 y para la memoria unificada del Strix Halo.
- GPU soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se documenta soporte para RTX 4090, A100 o H100; el paquete es exclusivo de ROCm sobre las GPU AMD indicadas.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/unsloth-Qwen3-30B-A3B-Instruct-2507-loom`). No se menciona soporte de vLLM, llama.cpp u Ollama para este paquete concreto, aunque el GGUF base si puede usarse con llama.cpp.
- Latencia y throughput: 86,1 tok/s de decodificacion en prompt corto y 2387,9 tok/s de prefill a 1k en Strix Halo; 177,1 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 (este paquete) | 30B | ~3B | no disponible | MIT (paquete) / Apache 2.0 (base) | Presets para AMD Strix Halo y R9700, runtime loom-serve |
| unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF | 30B | ~3B | no disponible | Apache 2.0 | Mismo checkpoint GGUF sin preset de runtime; ejecutable con llama.cpp |
| llama.cpp ROCm / Vulkan (runtime) | n/a | n/a | n/a | MIT | Motor de referencia en las mediciones; Loom supera su prefill entre un 47 % y un 64 % |

No se dispone de datos de benchmarks del modelo que permitan comparar calidad frente a alternativas de distinto tamano o familia.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion del Qwen3-30B-A3B-Instruct-2507 subyacente se hereda sin cambios.
- Solo se distribuye la cuantizacion Q4_K_M; no hay variantes Q8, Q5 o de mayor precision en este repositorio.
- El soporte de hardware esta restringido a dos GPUs AMD concretas; no hay garantia de funcionamiento en otras arquitecturas.
- El uso de `completion_spin_ns=4294967295` consume CPU en espera activa, lo que puede degradar el rendimiento de otras cargas en el mismo equipo.
- El paquete tiene 83 descargas y 0 likes, con fecha de creacion en 2026: trazabilidad y mantenimiento limitados.
- El modelo base se distribuye bajo Apache 2.0, pero conviene verificar los terminos de Qwen3 antes de un uso comercial a gran escala; el paquete Loom declara MIT.
- No hay informacion sobre idiomas soportados, sesgos medidos ni evaluaciones de seguridad en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3-30B-A3B-Instruct-2507-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46576111498
- Run de medicion de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300491
