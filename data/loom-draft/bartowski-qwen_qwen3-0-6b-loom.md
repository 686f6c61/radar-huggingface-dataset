# loom-draft/bartowski-Qwen_Qwen3-0.6B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-0.6B-loom` es un paquete de inferencia en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3-0.6B-GGUF`, concretamente la cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` y su proposito no es ofrecer un modelo nuevo, sino empaquetar Qwen3-0.6B para el runtime Loom de ROCm/hrx-system, orientado a GPUs AMD (el tag `strix-halo` apunta a los APU Ryzen AI Max+ 395 con gfx1151).

El paquete se ha generado con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervencion de un LLM en el bucle, y expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`. Es relevante ahora porque demuestra el flujo de portado de checkpoints GGUF populares a un runtime alternativo para hardware AMD, aunque se trata de un borrador: la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros con 32.768 tokens de contexto por peticion, una concurrencia de 1 peticion y un maximo de 4.096 tokens de salida segun el preset. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B, checkpoint GGUF `Q4_K_M` empaquetado en programas Loom) |
| Parametros totales | 0,6 mil millones (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md`); el checkpoint de origen es GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | hrx-loom / loom-serve (build de borrador) |
| Hardware objetivo | AMD (tag `strix-halo`, gfx1151) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 con 0,6 mil millones de parametros. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO del checkpoint original; esa informacion no aparece en la model card proporcionada.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` genera programas `.loom` y un `model.json` a partir del GGUF `Qwen_Qwen3-0.6B-Q4_K_M.gguf` (commit `60b85c0` de `bartowski/Qwen_Qwen3-0.6B-GGUF`), con kernels generados y comprobaciones de correctitud frente a llama.cpp (gates `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`). En el momento de publicar la ficha, ninguno de esos gates tiene medicion registrada para Strix Halo: todos figuran como "not yet re-measured".

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de 32.768 tokens por peticion.
- Tool calling / function calling: estado "not determined" en la model card (sin verificar).
- Razonamiento / thinking: estado "not determined"; `reasoning effort` no aplica.
- Decodificacion especulativa: no aplica en este paquete.
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Pruebas de portabilidad de modelos GGUF a hardware AMD: el paquete permite validar el flujo `loom-fetch` + `loom-serve` sobre un checkpoint conocido (Qwen3-0.6B Q4_K_M) y comparar su salida frente a llama.cpp mediante los gates de correctitud.
- Prototipado de asistentes conversacionales ligeros en local: con 32.768 tokens de contexto y una API compatible con OpenAI, se puede sustituir un endpoint de OpenAI por `http://127.0.0.1:8080/v1/chat/completions` en scripts de prueba sin cambiar el codigo cliente.
- Evaluacion de runtimes en APUs AMD Strix Halo (gfx1151): el tag `strix-halo` y las opciones `completion_spin_ns` y `pool_backing=fixed` estan pensadas para medir latencia y throughput en Ryzen AI Max+ 395.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/bartowski-Qwen_Qwen3-0.6B-loom`, lo que permite usar el paquete desde el gestor de modelos de Lemonade una vez que la version publicada soporte la revision de runtime requerida.
- Generacion de texto corta en entornos con recursos limitados: al tratarse de un modelo de 0,6 B en Q4_K_M, es adecuado para tareas de clasificacion, resumen breve o completado en equipos sin GPU dedicada de gran VRAM, siempre que se acepte la concurrencia de 1 peticion.
- Banco de pruebas de gates de correctitud: los scripts `gates.sh` de loom-benchmark permiten reproducir comparaciones token a token frente a llama.cpp (`golden`, `compare`, `kl`) sobre documentos de 1k a 32k tokens.
- Base para experimentos de cuantizacion y empaquetado: al partir de un GGUF de bartowski, sirve como caso de estudio para generar paquetes Loom de otros checkpoints de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de correctitud figuran sin medicion registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 0,6 B en Q4_K_M el peso ronda unos cientos de MB, pero la model card no publica cifras de memoria del paquete Loom.
- GPU recomendadas: hardware AMD con soporte ROCm/hrx-system; el tag `strix-halo` apunta a AMD Ryzen AI Max+ 395 (gfx1151). No se documentan otras GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el runtime se invoca con `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3-0.6B-loom`). Requiere un build de borrador de `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 publicado y Lemonade todavia no sirven estos programas.
- Parametros de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3-0.6B-loom | 0,6 B | 32.768 | Loom (`loom-serve`, AMD) | MIT | Borrador, gates sin medir |
| bartowski/Qwen_Qwen3-0.6B-GGUF | 0,6 B | 32.768 (segun Qwen3-0.6B) | GGUF (llama.cpp y derivados) | MIT | Checkpoint de origen, commit `60b85c0` |
| Qwen/Qwen3-0.6B | 0,6 B | 32.768 (segun Qwen3-0.6B) | safetensors (Transformers, vLLM) | MIT | Modelo original de Qwen |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento del paquete Loom para comparar numericamente frente a llama.cpp.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `40c6eb6cf9` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Rendimiento sin medir: no hay comparacion publicada frente a llama.cpp en gfx1151.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined" en la model card.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por preset.
- Modelo pequeno (0,6 B): mayor riesgo de alucinacion y menor calidad en tareas complejas que modelos de mayor tamano; no hay datos de sesgos publicados en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Dependencia de hardware AMD/ROCm: no se documenta soporte para GPU NVIDIA ni CPU.
- Licencia MIT: permite uso comercial, pero el paquete depende de un runtime en estado de borrador, lo que traslada el riesgo a la estabilidad del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-0.6B-loom
- Checkpoint base: https://huggingface.co/bartowski/Qwen_Qwen3-0.6B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
