# loom-draft/ibm-granite-granite-4.2-3b-loom

## Resumen

`loom-draft/ibm-granite-granite-4.2-3b-loom` es un paquete de despliegue para el runtime Loom de AMD, generado a partir del checkpoint GGUF sin modificar `ibm-granite/granite-4.2-3b-GGUF` (concretamente la cuantizacion `Q4_K_M`). No es un modelo nuevo ni un fine-tune: es una traduccion del grafo de inferencia a programas `.loom` y una tarjeta `model.json` que permiten servir el modelo sobre GPU AMD mediante `loom-serve` o Lemonade.

El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `85a695125d`), compilada contra `ROCm/hrx-system` (commit `cffb8e5e85`). El modelo subyacente es un Granite 4.2 de 3.000 millones de parametros de IBM, orientado a generacion de texto y chat, con una ventana de contexto declarada de 40.960 tokens por peticion en este paquete.

Su relevancia es acotada pero concreta: permite ejecutar Granite 4.2 3B en GPUs AMD (en particular Strix Halo, gfx1151) sin depender de llama.cpp, exponiendo una API compatible con OpenAI. Es un paquete en estado de borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Granite 4.2 3B de IBM; el paquete es un artefacto de despliegue Loom) |
| Parametros totales | 3B (segun el nombre del checkpoint base `granite-4.2-3b`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + programas `.loom` y `weights.loom` generados por `loom-port` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento: la model card solo describe el artefacto de despliegue. Se sabe que el checkpoint de origen es `ibm-granite/granite-4.2-3b-GGUF` en su revision `c40945d`, fichero `granite-4.2-3b-Q4_K_M.gguf`, y que el paquete se ha generado con `loom-port` sin ningun LLM en el bucle ("the generator alone, no LLM in the loop").

Tecnicamente, lo relevante del paquete es el runtime: `loom-port` traduce el grafo del GGUF a kernels y programas `.loom` para el backend `hrx-system` de ROCm. La tarjeta documenta dos parametros de ejecucion: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. No se documenta decodificacion especulativa (marcada como "not applicable") ni cuantizacion adicional mas alla de la Q4_K_M del checkpoint.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" (no determinado) en la model card.
- Razonamiento / modo thinking: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo: el paquete esta pensado para ejecutar Granite 4.2 3B en un Ryzen AI Max+ 395 (gfx1151) con `loom-serve` o Lemonade, evitando la dependencia de llama.cpp en ese hardware.
- Servidor de chat compatible con OpenAI en local: expone `/v1/chat/completions` en `http://127.0.0.1:8080`, por lo que cualquier cliente que hable el protocolo de OpenAI puede apuntar al endpoint sin cambios de codigo.
- Procesado de documentos largos: los 40.960 tokens de contexto por peticion permiten tareas de resumen, extraccion o preguntas y respuestas sobre documentos de decenas de miles de tokens en una sola pasada.
- Evaluacion de runtimes alternativos: util para comparar el backend Loom frente a llama.cpp sobre el mismo GGUF, ya que la tarjeta define puertas de correccion (kernel_tests, golden, compare, kl) que comparan tokens greedy y log-probs contra la referencia de llama.cpp.
- Prototipado de agentes y bucles multi-turno: la tarjeta contempla puertas `agent` y `agent_think_off` para validar renderizado exacto del prompt, reutilizacion de historial y validez de llamadas a herramientas, aunque su estado actual es "not yet re-measured".
- Integracion en Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/ibm-granite-granite-4.2-3b-loom`, lo que facilita su uso dentro de ese ecosistema de servidores locales.
- Reproducibilidad de despliegues: `model.json.lock` fija los ficheros fuente con verificacion sha256 mediante `loom-fetch`, util en entornos donde se exige trazabilidad del artefacto servido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete "are not yet re-measured" en Strix Halo (gfx1151), y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un modelo de 3B en cuantizacion Q4_K_M, el peso ronda los 2 GB, pero la tarjeta no publica la cifra exacta ni el consumo del pool de memoria de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun las mediciones previstas en la tarjeta.
- Compatibilidad con GPU consumer: no disponible. El paquete esta generado contra `ROCm/hrx-system` y su backend es `amdgpu://`, por lo que no se documenta soporte en GPU NVIDIA ni en CPU.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (no re-medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/ibm-granite-granite-4.2-3b-loom` | 3B | 40.960 tokens | Paquete Loom sobre GGUF Q4_K_M, `loom-serve` / Lemonade | MIT | Borrador; puertas sin re-medir |
| `ibm-granite/granite-4.2-3b-GGUF` | 3B | no disponible en la informacion | GGUF, ejecutable con llama.cpp | MIT (heredada) | Checkpoint de origen, revision `c40945d` |
| Otros modelos de 3B en GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

La comparativa se limita al checkpoint de origen, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Estado de borrador: la model card advierte de que el paquete se genero con un commit concreto de `loom-port` y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) tiene ejecucion registrada en Strix Halo; la propia tarjeta senala que "a gate without a recorded run shows no evidence".
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en el hardware objetivo.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servidores con carga concurrente.
- Salida limitada a 4.096 tokens por peticion (preset `max_tokens`), muy por debajo de la ventana de contexto de 40.960 tokens.
- Dependencia de hardware AMD: el backend es `amdgpu://` sobre `hrx-system`; no se documenta soporte para GPU NVIDIA, CPU ni otros aceleradores.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse sobre el modelo base Granite 4.2 3B.
- Licencia MIT declarada en la tarjeta del paquete; conviene verificar la licencia del checkpoint de origen antes de uso comercial en produccion.
- El uso de `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU, lo que puede afectar a la latencia de otros procesos en el mismo equipo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ibm-granite-granite-4.2-3b-loom
- Checkpoint base: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
