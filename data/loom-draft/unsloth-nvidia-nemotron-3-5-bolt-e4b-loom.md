# loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom

## Resumen

`loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF`, en concreto la variante `NVIDIA-Nemotron-3.5-Bolt-E4B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar el checkpoint original de NVIDIA (distribuido en GGUF por Unsloth) al runtime Loom para su ejecucion sobre GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genera con la herramienta `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (commit `4804a0259e`) y expone una API compatible con OpenAI en `/v1/chat/completions`. La tarjeta advierte de que se trata de un runtime en borrador: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

El modelo subyacente es un Nemotron 3.5 "Bolt" E4B de NVIDIA, presumiblemente un modelo de ~4B parametros efectivos (la nomenclatura E4B sugiere arquitectura MoE, aunque la informacion disponible no lo confirma). La relevancia de este repositorio es acotada: es un artefacto de portabilidad para hardware AMD, no una release oficial del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA Nemotron 3.5 Bolt E4B; la nomenclatura E4B sugiere MoE, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen); el paquete Loom usa pesos `weights.loom` generados a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` (`program/*.loom`, `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento o el proceso de alineacion (RLHF/DPO) del modelo base NVIDIA Nemotron 3.5 Bolt E4B en la informacion proporcionada. La unica referencia estructural es la nomenclatura "E4B", que en la familia Nemotron suele indicar parametros efectivos en un modelo de mezcla de expertos, pero no se confirma en la tarjeta.

Lo que si describe la tarjeta es la capa de portabilidad: `loom-port` genera programas `.loom` y kernels a partir de `llm_config.json` y del checkpoint GGUF, sin LLM en el bucle de generacion. El paquete incluye `model.json` y `model.json.lock` con los hashes SHA-256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` (mediciones y evidencias de gates) y `REPORT.md` (metodologia de medicion). El esquema de tarjeta es `loom-card/3` y el generador es `7742274`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado"; el "reasoning effort" no aplica en este runtime.
- Decodificacion especulativa: no aplica en este runtime.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de modelos en hardware AMD Strix Halo: el paquete permite ejecutar el checkpoint Nemotron 3.5 Bolt E4B en un Ryzen AI Max+ 395 via `loom-serve`, util para medir latencia y throughput en gfx1151 frente a llama.cpp.
- Prototipado de asistentes conversacionales locales: con 40.960 tokens de contexto y API OpenAI-compatible, se puede conectar un cliente estandar (curl, SDK de OpenAI) a un servidor local sin modificar el codigo de la aplicacion.
- Integracion en Lemonade: el flujo previsto es `lemonade pull loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom`, pensado para usuarios del gestor Lemonade en equipos AMD (pendiente de compatibilidad con la release actual).
- Generacion de codigo y tareas de razonamiento de un solo turno: el preset admite hasta 4.096 tokens de salida, adecuado para respuestas tecnicas acotadas, siempre que se valide el comportamiento de tool calling y thinking, hoy no determinado.
- Banco de pruebas de correctitud de kernels: los gates `kernel_tests`, `golden`, `kl`, `compare`, `agent` y `sampling` permiten comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Investigacion de portabilidad de runtimes: al ser un artefacto generado automaticamente sin LLM en el bucle, sirve como caso de estudio de generacion de kernels para ROCm/hrx-system.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de origen es una cuantizacion UD-Q4_K_XL de un modelo E4B, pero no se indica el tamano en bytes del repo (0,0 GB en metadatos) ni el consumo del pool de memoria de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags `strix-halo` y las instrucciones de ejecucion con `--device=amdgpu://`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta orientado a ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade (pendiente de soporte en la release actual).
- Ajustes de ejecucion recomendados por la tarjeta: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles (mediciones pendientes de repetir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom` | no disponible (E4B) | 40.960 tokens | Loom (`.loom`) | MIT | Port para AMD Strix Halo; runtime en borrador |
| `unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF` | no disponible (E4B) | no disponible | GGUF (UD-Q4_K_XL) | no disponible en esta ficha | Checkpoint fuente; ejecutable con llama.cpp |
| NVIDIA Nemotron 3.5 Bolt E4B (upstream) | no disponible (E4B) | no disponible | no disponible | no disponible | Modelo original con vision y audio, no soportados por Loom |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia.
- Sin evidencia de correctitud: todos los gates de la tarjeta figuran como "not yet re-measured"; no hay mediciones de rendimiento en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined".
- Multimodalidad perdida: el modelo upstream soporta imagen y audio, pero Loom no los soporta en este paquete.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por preset.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia MIT declarada en la tarjeta; conviene verificar la licencia del checkpoint fuente (`unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF`) y del modelo NVIDIA original antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto experimental, no de una release estable.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom
- Checkpoint fuente: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
