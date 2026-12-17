# loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom

## Resumen

`loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen4-35B-A3B-Cyber-Q4_K_M.gguf` del autor `sergiogmn`, un fine-tune de tipo Cyber sobre un modelo Qwen4 de 35.000 millones de parametros totales y 3.000 millones activos (arquitectura Mixture-of-Experts). El paquete no contiene pesos nuevos: genera programas `.loom` y una tarjeta `model.json` a partir del GGUF original mediante la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso.

El objetivo es servir ese GGUF concreto en GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), exponiendo una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o de Lemonade. El contexto por peticion esta fijado en 40.960 tokens, con 1 peticion concurrente y un maximo de 4.096 tokens de salida. Es relevante ahora porque documenta el estado temprano del ecosistema Loom para modelos MoE cuantizados en hardware AMD integrado, aunque se trata de un borrador de runtime con la mayoria de puertas de correccion sin medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun el nombre del checkpoint base (no se detalla en la informacion disponible) |
| Parametros totales | 35.000 millones (35B, segun el identificador del modelo) |
| Parametros activos | 3.000 millones (3B, segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original); empaquetado como programas `.loom` y `weights.loom` para el runtime Loom |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Decodificacion especulativa | no aplicable en este paquete |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | no aplicable |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Esfuerzo de razonamiento | no determinado |
| Muestreo (sampling) | no determinado |

## Arquitectura y entrenamiento

El checkpoint subyacente es un MoE de 35B parametros totales con 3B activos por token, segun el identificador `Qwen4-35B-A3B-Cyber`. El sufijo "Cyber" indica un fine-tune orientado a ciberseguridad, pero la informacion disponible no detalla el dataset, el numero de tokens de entrenamiento, ni si hubo RLHF, DPO u otro ajuste por preferencias. Tampoco se documenta la arquitectura exacta del bloque (atencion, atencion lineal, SSM o hibrida) ni innovaciones tecnicas del modelo base.

Lo que si describe la model card es la capa de despliegue: `loom-port` traduce el GGUF `Q4_K_M` a un conjunto de kernels y programas Loom compilados contra ROCm/hrx-system `4804a0259e`, con backports de runtime. El paquete incluye `model.json` y su lock con hashes sha256 verificados por `loom-fetch`, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. La decodificacion especulativa no aplica y la concurrencia esta limitada a una peticion.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida de hasta 4.096 tokens por respuesta (limite del preset).
- Capacidad de vision: el modelo upstream la tiene, pero Loom no la soporta en este paquete.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado (la tarjeta menciona etiquetas think como caracteristica del modelo base, pero no confirma su soporte en Loom).
- Esfuerzo de razonamiento configurable: no determinado.
- Sampling (temperatura, top_k, semilla, penalizaciones): no determinado.
- Multilingue: no disponible; no se declaran idiomas soportados.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Asistente de ciberseguridad en local: al ser un fine-tune "Cyber" sobre un MoE de 35B (3B activos), puede responder consultas de analisis de vulnerabilidades, explicacion de CVEs o redaccion de informes tecnicos en un equipo con GPU AMD, sin depender de la nube.
- Analisis de documentos largos: con 40.960 tokens de contexto por peticion, es adecuado para resumir o extraer informacion de logs extensos, informes de auditoria o codigo fuente de varios ficheros en una sola pasada.
- Chat multi-turno en estacion de trabajo: la API compatible con OpenAI permite integrarlo en clientes existentes (por ejemplo, interfaces tipo chat) apuntando a `http://127.0.0.1:8080/v1/chat/completions`.
- Prototipado de agentes en hardware AMD: aunque el tool calling no esta confirmado, el paquete expone el endpoint necesario para probar bucles de agente y validar el comportamiento del runtime Loom en Strix Halo.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp sobre el mismo GGUF (gates `golden`, `kl`, `compare`, `agent`), aunque en esta version las mediciones aun no se han repetido.
- Despliegue en equipos con memoria unificada: al tratarse de un MoE Q4_K_M de 35B en un APU como el Ryzen AI Max+ 395, encaja en escenarios donde no hay GPU dedicada de gran VRAM y se prioriza ejecucion local.
- Generacion de codigo asistida en entornos aislados: un modelo Cyber local puede usarse para revisar parches o sugerir correcciones sin enviar codigo propietario a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 35B ocupa del orden de 20-22 GB de pesos; el runtime Loom usa un pool de memoria fijo (`--pool_backing=fixed`) que se reserva por adelantado, por lo que conviene dimensionar la memoria unificada o VRAM con margen sobre el tamano de los pesos.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU dedicadas: no se documentan requisitos ni pruebas en A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta orientado a AMD con ROCm/hrx-system, no a CUDA.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom`) y, para el borrador, una compilacion propia de `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no hay mediciones registradas en esta version.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo en la informacion disponible, por lo que la comparativa se limita a caracteristicas estructurales. Las alternativas de la misma categoria (MoE de ~35B con ~3B activos en GGUF) no se identifican en las fuentes proporcionadas.

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (Loom) | 35B / 3B | 40.960 tokens por peticion | Q4_K_M | MIT | Loom (AMD) |
| Qwen4-35B-A3B-Cyber-GGUF (original) | 35B / 3B | no disponible | Q4_K_M | MIT (segun este paquete) | llama.cpp y compatibles |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron con `loom-port` `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Hasta que exista una release con esa revision, hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de calidad (`golden`, `kl`, `compare`, `agent`, `sampling`, etc.) estan sin medir en Strix Halo, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Capacidades del modelo sin confirmar en Loom: tool calling, razonamiento/thinking, esfuerzo de razonamiento y sampling figuran como "not determined".
- Vision no soportada: el modelo upstream acepta imagenes, pero Loom no las procesa en este paquete.
- Concurrencia limitada a una peticion y salida maxima de 4.096 tokens, lo que restringe escenarios de alto trafico o respuestas muy largas.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion: no cuantificado; al ser un fine-tune "Cyber" sin documentacion de entrenamiento, conviene validar sus respuestas en dominios sensibles.
- Sesgos conocidos: no disponibles.
- Licencia MIT declarada por el empaquetador; conviene verificar que la licencia del checkpoint base `sergiogmn/Qwen4-35B-A3B-Cyber-GGUF` permite el uso comercial antes de produccion.
- Dependencia de hardware AMD: el paquete esta construido para ROCm/hrx-system y no se documenta soporte en CUDA.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el proyecto esta en fase temprana.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom
- Checkpoint base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
