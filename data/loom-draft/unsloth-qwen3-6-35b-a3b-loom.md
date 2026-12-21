# loom-draft/unsloth-Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen3.6-35B-A3B-loom` es un paquete de despliegue para AMD Loom, un runtime de inferencia sobre ROCm, que empaqueta el checkpoint GGUF `Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf` de Unsloth. No es un modelo entrenado desde cero: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle). El modelo subyacente es Qwen3.6-35B-A3B, un modelo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B.

El objetivo del paquete es ofrecer una alternativa de ejecución al backend llama.cpp ROCm en hardware AMD Strix Halo, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`). La model card reporta comparativas de rendimiento frente a llama.cpp ROCm b1413 en runners AMD DevLab Dispatch a 85 W: 57,7 tok/s de decodificación en prompt corto y hasta 1.608,7 tok/s de prefill con documentos de 8k tokens. Es un proyecto en estado de borrador (draft runtime): la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.

Su relevancia es acotada pero clara: demuestra la viabilidad de un runtime alternativo sobre Strix Halo con rendimiento comparable (dentro de ±3 %) o superior (+11 % en prefill de 2k) a llama.cpp, usando el mismo GGUF y el mismo hardware, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B), segun la nomenclatura A3B |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (unsloth dynamic quant); el paquete Loom sirve ese preset |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json`, generados a partir de GGUF (`Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y ~3B activos por token. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El checkpoint utilizado es la cuantizacion dinamica `UD-Q4_K_XL` de Unsloth, que reduce el peso en disco y memoria respecto a los pesos completos manteniendo una calidad cercana al original.

La innovacion del paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` especificos para el hardware AMD Strix Halo a partir del GGUF sin modificar, y `loom-serve` los ejecuta con un servidor compatible con OpenAI. El paquete usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`) para las mediciones de rendimiento. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y chat multi-turno con contexto de hasta 40.960 tokens por peticion.
- Razonamiento y modo thinking: la model card indica "not determined" para reasoning/thinking, por lo que no se confirma su disponibilidad en este runtime.
- Tool calling / function calling: la model card indica "not determined".
- Capacidades de agente y razonamiento multi-paso: no determinadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Entrada de imagen: no soportada por Loom (aunque el modelo upstream la soporta).
- Entrada/salida de audio: no aplica.
- API compatible con OpenAI: `/v1/chat/completions`.
- Concurrencia: 1 peticion concurrente.
- Maximo de tokens de salida: 4.096 (preset `max_tokens`).
- Decodificacion especulativa: no aplica (sin drafter ni cabeza MTP).

## Casos de uso

- Despliegue local en Strix Halo: ejecutar Qwen3.6-35B-A3B en un equipo con AMD Ryzen AI Max (Strix Halo) usando Loom como alternativa a llama.cpp ROCm, con rendimiento comparable (57,7 tok/s de decodificacion en prompt corto) y mayor prefill en documentos de 2k-16k tokens.
- Servidor de chat compatible con OpenAI: exponer `/v1/chat/completions` en `127.0.0.1:8080` para integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el cliente.
- Procesamiento de documentos de hasta 32k tokens: el paquete reporta 1.162,1 tok/s de prefill con documentos de 32k tokens, adecuado para resumir, extraer informacion o responder preguntas sobre documentos largos en una sola peticion.
- Prototipado de agentes en local: con contexto de 40.960 tokens y una ventana de salida de 4.096 tokens, permite mantener conversaciones multi-turno con historial extenso en un entorno sin GPU NVIDIA.
- Evaluacion comparativa de runtimes: usar el paquete como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, tal como hace la model card.
- Integracion via Lemonade: `lemonade pull loom-draft/unsloth-Qwen3.6-35B-A3B-loom` permite incorporar el modelo a un flujo de gestion de modelos local; no obstante, la version publicada de Lemonade todavia no puede servir estos programas.
- Generacion de codigo y matematicas: el modelo base Qwen3.6-35B-A3B esta orientado a tareas de razonamiento y codigo, aunque la model card no confirma tool calling ni thinking mode en este runtime.

## Benchmarks y rendimiento

La model card incluye una comparativa de rendimiento frente a llama.cpp ROCm b1413 en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 57,7 | +0 % |
| Decode tok/s, contexto 2k | 55,8 | -1 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1.391,9 | -3 % |
| Prefill tok/s, documento 2k | 1.579,0 | +11 % |
| Prefill tok/s, documento 8k | 1.608,7 | +7 % |
| Prefill tok/s, documento 16k | 1.400,6 | +4 % |
| Prefill tok/s, documento 32k | 1.162,1 | -2 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia: valores medianos de 3 sesiones; Loom medido por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ninguno de los dos motores; margen dentro de ±3 % considerado empate; medicion del 2026-12-20 en runner X2-LA05-S01-D02 con hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). No se reportan resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el GGUF `UD-Q4_K_XL` de 35B MoE con ~3B activos ocupa aproximadamente 20-22 GB en disco, pero no se confirma el pico de memoria en ejecucion.
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max) con ROCm; las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer: el paquete esta orientado a Strix Halo (GPU integrada AMD); no se indica soporte para NVIDIA ni para RTX 4090.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`), Lemonade (no puede servir estos programas en la version publicada), `loom-fetch` para descargar el paquete.
- Latencia y throughput: 57,7 tok/s de decode en prompt corto y 1.608,7 tok/s de prefill con 8k tokens en Strix Halo a 85 W; con concurrencia de 1 peticion.
- Requisito de compilacion: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `85a695125d` de loom-port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Rendimiento |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.6-35B-A3B-loom` | 35B totales / ~3B activos | 40.960 tokens | MIT | Loom (ROCm, Strix Halo) | 57,7 tok/s decode; 1.608,7 tok/s prefill 8k |
| `unsloth/Qwen3.6-35B-A3B-GGUF` (modelo base) | 35B totales / ~3B activos | no disponible | no disponible | llama.cpp, Ollama, vLLM | Referencia de la comparativa (llama.cpp ROCm b1413) |
| llama.cpp ROCm b1413 con el mismo GGUF | 35B totales / ~3B activos | 65.536 tokens (`-c 65536`) | MIT (llama.cpp) | llama.cpp ROCm | Base de comparacion; Loom empata o supera en prefill 2k-16k |

La comparativa se limita al mismo modelo base y al backend de referencia; no se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos.
- Concurrencia limitada a 1 peticion concurrente; no apto para cargas con multiples usuarios simultaneos sin escalado.
- Contexto maximo de 40.960 tokens por peticion, inferior al contexto de 65.536 tokens usado en la comparativa de llama.cpp.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la soporta.
- Tool calling, reasoning/thinking y sampling marcados como "not determined"; no se puede asumir su funcionamiento en produccion.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Correctness gates (`kernel_tests`, `golden`, `compare`, `kl`) marcados como "no evidence"; no hay evidencia publicada de que los kernels generados coincidan con las implementaciones de referencia.
- Rendimiento medido en runners AMD DevLab Dispatch concretos y a 85 W; los runners varian entre sesiones, por lo que las cifras no son directamente extrapolables a otros equipos.
- Licencia MIT del paquete; la licencia del modelo base Qwen3.6-35B-A3B no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.6-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50677150048
