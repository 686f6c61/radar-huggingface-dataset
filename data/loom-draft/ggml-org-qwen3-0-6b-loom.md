# loom-draft/ggml-org-Qwen3-0.6B-loom

## Resumen

`loom-draft/ggml-org-Qwen3-0.6B-loom` es un paquete de despliegue para AMD Loom que empaqueta el checkpoint GGUF sin modificar `Qwen3-0.6B-Q8_0.gguf` (procedente de `ggml-org/Qwen3-0.6B-GGUF`) en forma de programas `.loom` y una tarjeta `model.json`. Lo genera la herramienta `loom-port` a partir del GGUF original, sin intervencion de un LLM en el proceso, y esta pensado para ejecutarse con `loom-serve` sobre GPUs AMD (en concreto, la APU Strix Halo / gfx1151).

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros de la familia Qwen3, cuantizado en Q8_0. El paquete anade una capa de runtime propia (API compatible con OpenAI, gestion de contexto y concurrencia) orientada a ejecucion local en hardware AMD, no a entrenamiento ni a fine-tuning.

Es relevante ahora porque representa un paso hacia un formato de despliegue alternativo a GGUF/llama.cpp para el ecosistema ROCm/AMD, aunque se trata de un runtime en estado draft: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas y que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q8_0 (GGUF de origen); el paquete Loom usa `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen, `Qwen3-0.6B-Q8_0.gguf`) y pesos Loom (`weights.loom`, `program/*.loom`) |
| Tamano del repo | 0,0 GB (segun Hugging Face; el repo no contiene los pesos completos) |
| Modelo base | `ggml-org/Qwen3-0.6B-GGUF` @ `afe8ad3` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 con 0,6 mil millones de parametros. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para este checkpoint; esos datos corresponden a la model card original de Qwen3 y no se incluyen aqui.

Lo especifico de este paquete es la capa de ejecucion: `loom-port` (commit `40c6eb6cf9`) genera programas Loom (`.loom`) y un fichero `weights.loom` a partir del GGUF sin modificar, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime. El paquete incluye `tokenizer.json`, `llm_config.json` (configuracion desde la que se generaron los programas), `info.json` (mediciones, evidencia de puertas y versiones) y `REPORT.md` (metodologia de medicion). No hay innovaciones de arquitectura del modelo en si; la innovacion esta en el formato de despliegue y en las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card (no confirmado).
- Razonamiento / modo thinking: estado "not determined" en la model card (no confirmado).
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined" en la model card.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de inferencia local en AMD Strix Halo: el paquete permite levantar un servidor compatible con OpenAI sobre la APU gfx1151 con `loom-serve`, util para validar el runtime Loom antes de comprometerse con despliegues mayores.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) estan disenadas para comparar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de fidelidad numerica.
- Asistentes conversacionales ligeros en local: con 40.960 tokens de contexto y una API compatible con OpenAI, se puede integrar en aplicaciones de chat de escritorio o en herramientas internas sin depender de la nube.
- Generacion de texto en entornos con recursos limitados: al tratarse de un modelo de 0,6 mil millones de parametros cuantizado en Q8_0, es adecuado para tareas de resumen, clasificacion o reescritura en equipos con GPU integrada AMD.
- Integracion en pipelines de pruebas de CI para el propio runtime Loom: los scripts de `gates.sh` y el `REPORT.md` permiten automatizar la verificacion de que una nueva version de `loom-serve` no degrada la salida respecto a la referencia.
- Desarrollo de herramientas alrededor de `loom-fetch` y `model.json`: el formato de tarjeta (`loom-card/3`) con ficheros fijados por sha256 facilita construir flujos de descarga y verificacion reproducibles para otros modelos empaquetados en Loom.
- Experimentacion con tool calling y agentes multi-turno: aunque el estado es "not determined", las puertas `agent` y `agent_think_off` indican que el runtime contempla bucles de tool calling, por lo que el paquete es un candidato para probar agentes ligeros una vez se publiquen mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia del modelo base, Qwen3-0.6B en Q8_0 ocupa del orden de 0,6-0,7 GB de pesos, pero el paquete Loom no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD con ROCm/hrx-system y no se mencionan GPUs NVIDIA ni consumer de otras marcas.
- Opciones de despliegue:
  - `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete.
  - Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3-0.6B-loom`), aunque la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
  - Compilacion manual de `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue no soportadas o no mencionadas: vLLM, llama.cpp, Ollama y TGI no aparecen como opciones para este paquete (llama.cpp se usa solo como referencia de correccion).
- Latencia y throughput: no disponibles; no se han publicado mediciones en Strix Halo.
- Ajustes de ejecucion relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecimiento elastico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen3-0.6B-loom` | 0,6B | 40.960 tokens | MIT | Loom (`loom-serve`) | Runtime draft; sin mediciones publicadas |
| `ggml-org/Qwen3-0.6B-GGUF` | 0,6B | no disponible en la informacion | MIT (heredada del base) | GGUF (llama.cpp y derivados) | Checkpoint de origen del paquete Loom |
| Qwen3-0.6B (modelo base original) | 0,6B | no disponible en la informacion | MIT | safetensors / GGUF | Modelo subyacente; datos de entrenamiento no incluidos en la informacion |

La comparativa se limita a estos tres elementos porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. No se dispone de cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port` `40c6eb6cf9` y estan compilados contra `ROCm/hrx-system` `4804a0259e` con backports; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: todas las puertas de correccion figuran como "not yet re-measured" en Strix Halo; una puerta sin ejecucion registrada no aporta evidencia.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en gfx1151.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined" en la model card.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe escenarios de servidor con multiples usuarios.
- Salida maxima de 4.096 tokens por peticion, adecuada para respuestas cortas pero insuficiente para generaciones largas.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: inherente a un modelo de 0,6 mil millones de parametros; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint base `ggml-org/Qwen3-0.6B-GGUF`; conviene revisar la licencia del modelo Qwen3 original antes de produccion.
- Tamano del repo en Hugging Face de 0,0 GB: el repositorio no contiene los pesos completos; es necesario usar `loom-fetch` para obtenerlos.
- Dependencia de hardware AMD: el paquete esta orientado a ROCm/hrx-system y a la APU Strix Halo (gfx1151); no hay soporte documentado para otras GPUs.
- El contenido de la model card es material de referencia del autor; no debe interpretarse como instrucciones de ejecucion fuera del flujo documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-0.6B-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Qwen3-0.6B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (plataforma de grabacion de video) y Loom (marca de ropa), no relacionados con este modelo; se descartan.
