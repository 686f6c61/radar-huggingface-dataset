# loom-draft/unsloth-Qwen3.5-9B-MTP-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-9B-MTP-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-9B-MTP-GGUF`, en concreto del fichero `Qwen3.5-9B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y su proposito no es aportar pesos nuevos, sino ofrecer una implementacion del modelo Qwen3.5-9B (variante MTP, cuantizacion UD-Q4_K_XL) ejecutable sobre el runtime Loom de ROCm/hrx-system, orientado a GPUs AMD (la tarjeta menciona Strix Halo, gfx1151).

El modelo subyacente es Qwen3.5-9B, un transformer de ~9.000 millones de parametros de la familia Qwen, con capacidad multimodal de entrada de imagen en el modelo original. El paquete Loom, en cambio, no soporta entrada de imagen: la propia tarjeta lo marca como no soportado por Loom. La relevancia de esta publicacion es acotada: es un borrador de runtime (`loom-port` commit `c78994a957`) que no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde ese mismo commit.

El contexto configurado es de 40.960 tokens por peticion, con 1 peticion concurrente y un maximo de 4.096 tokens de salida (preset `max_tokens`). El repositorio ocupa 0.0 GB y acumula 81 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, variante MTP); runtime Loom sobre ROCm/hrx-system |
| Parametros totales | ~9B (segun el nombre del modelo base; no se detalla en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF Q4_K_XL, de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura interna del modelo Qwen3.5-9B ni su proceso de entrenamiento: no hay datos de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas del modelo base. Lo unico verificable es que el paquete envuelve el checkpoint GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-9B-MTP-GGUF` (revision `9716a63`), sin modificarlo, y que la generacion de los programas `.loom` la realiza `loom-port` (commit `c78994a957`) sin LLM en el bucle.

La innovacion tecnica del paquete es de runtime, no de modelo: programas `.loom` generados para el stack Loom de ROCm/hrx-system, con soporte de API compatible con OpenAI (`/v1/chat/completions`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). La tarjeta indica que la decodificacion especulativa y el "reasoning effort" no son aplicables en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado" en la tarjeta.
- Entrada de imagen: no soportada por Loom, aunque el modelo original la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo (gfx1151): el paquete esta orientado explicitamente a Ryzen AI Max+ 395; sirve para probar el stack Loom sobre hardware AMD con un modelo de 9B en Q4_K_XL.
- Evaluacion de runtime frente a llama.cpp: la tarjeta define puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `agent`) pensadas para comparar la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF.
- Asistente conversacional de contexto medio: con 40.960 tokens de ventana y 4.096 de salida, admite conversaciones multi-turno con documentos de hasta decenas de miles de tokens.
- Prototipado de servidores compatibles con OpenAI: el endpoint `/v1/chat/completions` permite integrarlo con clientes que ya hablan el protocolo OpenAI, sin adaptadores.
- Pruebas de cuantizacion Q4_K_XL en produccion: permite medir calidad y latencia de la cuantizacion UD-Q4_K_XL de Unsloth sobre el runtime Loom.
- Banco de pruebas de agentes multi-turno con tool calling: la puerta `agent` de la tarjeta esta disenada para validar renderizado exacto de prompts, reutilizacion de historial y validez de llamadas a herramientas, aunque su estado es "no re-medido".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "aun no se han re-medido", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano (9B en Q4_K_XL) se situa en el entorno de 5-6 GB de pesos, pero la tarjeta no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete esta generado para el runtime Loom de ROCm/hrx-system, no para CUDA.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade. La tarjeta advierte de que hrx-loom 0.3.0 publicado y Lemonade aun no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de servido: `lemonade pull loom-draft/unsloth-Qwen3.5-9B-MTP-loom`, o `loom-fetch` + `loom-serve --model=Qwen3.5-9B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-9B-MTP-loom` | ~9B | 40.960 tokens | `.loom` sobre Loom (ROCm/hrx-system) | MIT | Borrador de runtime; sin mediciones; solo AMD gfx1151 |
| `unsloth/Qwen3.5-9B-MTP-GGUF` | ~9B | no disponible en la informacion | GGUF (Q4_K_XL) | no disponible en la informacion | Checkpoint base sin modificar; ejecutable con llama.cpp |
| Qwen3.5-9B (modelo original) | ~9B | no disponible en la informacion | safetensors / GGUF | no disponible en la informacion | Incluye entrada de imagen, que Loom no soporta |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Todas las puertas de correccion estan sin re-medir; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de entrada de imagen, aunque el modelo Qwen3.5-9B original si la tiene.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinado": no se puede asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- El repositorio ocupa 0.0 GB y tiene 81 descargas y 0 likes: no hay senales de adopcion ni de mantenimiento.
- La licencia MIT se declara en la tarjeta, pero no se detallan restricciones adicionales del modelo base ni de los pesos originales.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-9B-MTP-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
