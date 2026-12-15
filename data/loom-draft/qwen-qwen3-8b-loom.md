# loom-draft/Qwen-Qwen3-8B-loom

## Resumen

`loom-draft/Qwen-Qwen3-8B-loom` es un paquete de despliegue para AMD Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` generados y una tarjeta `model.json` para ejecutar el checkpoint GGUF sin modificar `Qwen/Qwen3-8B-GGUF` (concretamente la variante `Qwen3-8B-Q4_K_M.gguf`) sobre hardware AMD mediante `loom-serve`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin ningún LLM en el bucle de generación.

El interés del paquete es de infraestructura: permite servir Qwen3-8B cuantizado en Q4_K_M a través de una API compatible con OpenAI (`/v1/chat/completions`) con un límite de 40.960 tokens de contexto por petición, 4.096 tokens máximos de salida y una concurrencia de una sola petición. La tarjeta advierte explícitamente de que se trata de un runtime en borrador: los programas provienen de un commit concreto de `loom-port` (`40c6eb6cf9`) compilado contra `ROCm/hrx-system` (`4804a0259e`), y ni `hrx-loom 0.3.0` ni Lemonade pueden servirlos todavía sin recompilar `loom-serve`.

El repositorio ocupa 0,0 GB y no registra descargas ni likes. La licencia declarada es MIT. Las capacidades de tool calling, razonamiento y muestreo figuran como "not determined", y todas las puertas de corrección (kernel_tests, golden, compare, kl, agent, sampling, etc.) aparecen como "not yet re-measured" en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8B (segun el nombre del modelo base; no se detalla en la tarjeta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) mas programas `.loom` y `weights.loom` generados |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica el modelo: es un paquete de compilacion para Loom. Los ficheros `program/*.loom` y `weights.loom` se generan con `loom-port` a partir de `llm_config.json` y del checkpoint GGUF `Qwen3-8B-Q4_K_M.gguf` de `Qwen/Qwen3-8B-GGUF` (revision `7c41481`). El paquete incluye `tokenizer.json`, `model.json` con bloqueo de hashes sha256 verificados por `loom-fetch`, `info.json` con las mediciones y versiones, y `REPORT.md` con la metodologia.

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8.000 millones de parametros. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas del runtime Loom en esta tarjeta, salvo la existencia de un modo de espera activa para completaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto en chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta.
- Razonamiento / thinking: estado "not determined" en la tarjeta.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat en hardware AMD: el paquete permite levantar un endpoint `/v1/chat/completions` con `loom-serve` sobre una GPU AMD (por ejemplo, Strix Halo gfx1151) y consumirlo desde clientes compatibles con OpenAI sin reescribir integraciones.
- Evaluacion de la pila Loom frente a llama.cpp: al fijar el mismo GGUF Q4_K_M como referencia, sirve para comparar fidelidad de logits, divergencias greedy y comportamiento de muestreo entre ambos runtimes.
- Prototipado de asistentes con contexto largo: con 40.960 tokens por peticion se pueden procesar documentos extensos o historiales de conversacion largos en un unico turno, siempre que la tarea tolere una concurrencia de una sola peticion.
- Integracion en Lemonade: el flujo documentado `lemonade pull loom-draft/Qwen-Qwen3-8B-loom` permite desplegar el paquete desde el gestor de Lemonade cuando la version de `hrx-loom` incluya la revision necesaria.
- Pruebas de regresion de kernels: las puertas `kernel_tests`, `golden`, `compare` y `kl` descritas en la tarjeta estan pensadas para validar los kernels generados contra implementaciones de referencia y contra llama.cpp.
- Analisis de rendimiento en Strix Halo: el paquete esta etiquetado para `strix-halo` y permite medir throughput y latencia en Ryzen AI Max+ 395 (gfx1151), aunque las mediciones de esta version aun no se han repetido.
- Generacion de codigo y texto general: al estar basado en Qwen3-8B, el modelo subyacente es apto para generacion de codigo y texto, pero las capacidades concretas de tool calling y razonamiento no estan verificadas en este paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la tarjeta indica que los resultados para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es Q4_K_M de un modelo de 8B, pero la tarjeta no publica cifras de memoria.
- GPU objetivo: AMD Strix Halo (gfx1151), segun la etiqueta `strix-halo` y la seccion de rendimiento.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el runtime documentado es `loom-serve` sobre `amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y compilacion manual de `loom-serve` con Bazel desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han repetido para esta version.
- Nota de despliegue: `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-8B-loom` | 8B (heredado) | 40.960 tokens | GGUF Q4_K_M + programas `.loom` | MIT | Publicado en HF, 0 descargas, runtime en borrador |
| `Qwen/Qwen3-8B-GGUF` | 8B | no disponible en la informacion | GGUF | no disponible en la informacion | Checkpoint base oficial en HF |
| `Qwen/Qwen3-8B` | 8B | no disponible en la informacion | safetensors | no disponible en la informacion | Modelo base en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit de `loom-port` (`40c6eb6cf9`) contra `ROCm/hrx-system` (`4804a0259e`) y no son servibles por `hrx-loom 0.3.0` ni por Lemonade sin recompilar `loom-serve`.
- Sin evidencias de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; una puerta sin ejecucion registrada no aporta evidencia.
- Tool calling y razonamiento sin determinar: la tarjeta marca ambas capacidades como "not determined", por lo que no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe escenarios de alto trafico.
- Salida maxima de 4.096 tokens por peticion.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Sin datos de benchmarks ni de rendimiento medido en esta version.
- Licencia MIT declarada en la tarjeta; conviene verificar las condiciones del checkpoint base `Qwen/Qwen3-8B-GGUF`, cuya licencia no se detalla en la informacion disponible.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB, lo que sugiere un paquete vacio o incompleto en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-8B-loom
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
