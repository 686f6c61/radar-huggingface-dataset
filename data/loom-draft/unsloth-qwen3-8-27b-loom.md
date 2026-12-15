# loom-draft/unsloth-Qwen3.8-27B-loom

## Resumen

Loom-draft/unsloth-Qwen3.8-27B-loom es un paquete de despliegue para el runtime Loom de AMD, no un modelo entrenado desde cero. Concretamente, contiene los programas `.loom` generados por la herramienta loom-port a partir del checkpoint GGUF sin modificar unsloth/Qwen3.8-27B-GGUF (variante UD-Q4_K_XL), junto con un `model.json` que actua como ficha del paquete. El modelo subyacente es Qwen3.8-27B, un modelo abierto de tipo "hybrid thinking" orientado a programacion agentica y chat, segun la informacion disponible.

El paquete esta pensado para ejecutar el modelo sobre GPUs AMD, en particular la Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el servidor `loom-serve` o el gestor Lemonade. Su relevancia actual es acotada: se trata de un borrador de runtime (draft runtime) generado contra una revision concreta de ROCm/hrx-system que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir, por lo que requiere compilar `loom-serve` desde el mismo commit de loom-port.

El repositorio tiene 0 descargas y 0 likes, tamano de 0.0 GB y fue creado y actualizado el 2026-12-14. La licencia declarada es MIT. No hay datos publicados de benchmarks ni de rendimiento medido para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B, descrito como "hybrid thinking"; detalles de arquitectura no incluidos) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de Unsloth Dynamic) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) y programas `.loom` + `weights.loom` (formato del runtime Loom) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.8-27B en la documentacion proporcionada, mas alla de la descripcion generica de "hybrid thinking open model for agentic coding and chat". Tampoco hay datos sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras).

Lo que si esta documentado es la capa de despliegue: el paquete se genera con loom-port (commit `1e66114734`), construido contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime de loom-port. La generacion es puramente mecanica ("the generator alone, no LLM in the loop") a partir del GGUF `Qwen3.8-27B-UD-Q4_K_XL.gguf` de unsloth, fijado al commit `4af51b3`. El paquete incluye `model.json` y `model.json.lock` con hashes sha256 verificados por `loom-fetch`, los programas `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- El modelo base se describe como "hybrid thinking" y orientado a programacion agentica y chat, aunque el estado de las capacidades de razonamiento en este paquete figura como "not determined".
- Tool calling: estado "not determined" en la ficha del paquete.
- Razonamiento / thinking y esfuerzo de razonamiento: estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplica.
- Muestreo (temperature, top_k, seed, etc.): estado "not determined".
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete esta disenado para ejecutar Qwen3.8-27B cuantizado en UD-Q4_K_XL sobre la Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, lo que permite servir un modelo de 27B en un equipo de escritorio con GPU integrada AMD.
- Servicio de chat con API compatible con OpenAI: expone `/v1/chat/completions` en `127.0.0.1:8080`, por lo que puede conectarse a clientes existentes que hablen el protocolo OpenAI sin adaptadores propios.
- Evaluacion de documentos de hasta 32k tokens: el preset admite 32.768 tokens de contexto por peticion, adecuado para resumir o consultar documentos largos en un unico turno.
- Integracion con Lemonade: se puede instalar con `lemonade pull loom-draft/unsloth-Qwen3.8-27B-loom` una vez que la version publicada de hrx-loom soporte la revision requerida (actualmente no es posible con hrx-loom 0.3.0).
- Pruebas de portabilidad de runtimes: util para desarrolladores que quieran validar los programas `.loom` generados por loom-port frente a las puertas de correccion de loom-benchmark (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, etc.).
- Generacion de codigo asistida en local: el modelo base se presenta como orientado a programacion agentica, por lo que puede usarse como asistente de codigo en un entorno sin dependencia de la nube, siempre que se valide el soporte real de tool calling en este paquete (no determinado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base tiene 27B parametros en cuantizacion Q4_K_XL, pero no se publica el consumo de memoria medido para este paquete.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la documentacion del paquete.
- GPU consumer: el paquete esta orientado a Strix Halo (GPU integrada de AMD); no se documenta compatibilidad con NVIDIA ni con otras GPUs AMD.
- Despliegue: `loom-serve` (via `hrx-loom` o compilado desde el commit de loom-port) y Lemonade. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a realizar.
- Opciones de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.8-27B-loom | 27B | 32.768 tokens (preset Loom) | `.loom` + GGUF Q4_K_XL | MIT | HF, 0 descargas, runtime en borrador |
| unsloth/Qwen3.8-27B-GGUF | 27B | no disponible | GGUF (UD-Q4_K_XL) | no disponible | HF (checkpoint fuente) |
| Qwen3.8-27B (original) | 27B | no disponible | no disponible | no disponible | descrito como modelo abierto "hybrid thinking" |

La comparativa con alternativas de la misma categoria (por ejemplo, otros modelos de 27B en GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision de ROCm/hrx-system que hrx-loom 0.3.0 y Lemonade no pueden servir todavia; es necesario compilar `loom-serve` desde el commit `1e66114734` de loom-port.
- Sin evidencia de correccion: todas las puertas de loom-benchmark (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas, por lo que no hay evidencia registrada de que la salida coincida con la de llama.cpp.
- Capacidades clave sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo aparecen como "not determined".
- Sin soporte de imagen: aunque el modelo original tiene vision, Loom no la soporta en este paquete.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida por peticion.
- Repositorio sin uso: 0 descargas y 0 likes; tamano de 0.0 GB en el momento de la consulta.
- Idiomas soportados no disponibles.
- Licencia MIT declarada en el paquete; la licencia del modelo base no se detalla en la informacion proporcionada, por lo que conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.8-27B-loom
- Checkpoint fuente: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/1e66114734e032661b212fdc544fbdbeecf97c79
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
