# loom-draft/MaziyarPanahi-mistral-small-3.1-24b-instruct-2503-hf-loom

## Resumen

`loom-draft/MaziyarPanahi-mistral-small-3.1-24b-instruct-2503-hf-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF cuantizado `Q4_K_M` de `MaziyarPanahi/mistral-small-3.1-24b-instruct-2503-hf-GGUF`, que a su vez deriva de Mistral Small 3.1 24B Instruct (2503) de Mistral AI. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que traduce el grafo de inferencia del GGUF a programas ejecutables sobre el runtime `hrx-loom` / `loom-serve` de ROCm, orientado a aceleradores AMD (en particular Strix Halo, gfx1151).

El interés practico es acotado pero especifico: permite ejecutar un modelo de 24 mil millones de parametros cuantizado a 4 bits sobre hardware AMD integrado mediante un stack nativo (Lemonade, `loom-serve`, `loom-fetch`) con API compatible con OpenAI. El paquete se publica como borrador ("draft runtime") y depende de una revision concreta de `loom-port` (`40c6eb6cf9`) y de backports de `ROCm/hrx-system` (`4804a0259e`), por lo que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo sin recompilar.

El repositorio tiene 0 descargas, 0 likes, 0.0 GB de tamano y fue creado el 15 de diciembre de 2026. La licencia declarada es MIT. No hay informacion sobre idiomas, pipeline ni resultados de rendimiento medidos para esta plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint base Mistral Small 3.1 24B Instruct); el paquete Loom contiene programas generados, no pesos nuevos |
| Parametros totales | 24B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom referencia el preset `max_tokens` = 4.096 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) + programas `.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` |

Datos adicionales de la tarjeta: concurrencia maxima de 1 peticion simultanea, `max_output_tokens` de 4.096, API OpenAI-style `/v1/chat/completions`, schema de tarjeta `loom-card/3`, generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

El modelo subyacente es Mistral Small 3.1 24B Instruct (version 2503) de Mistral AI, un transformer denso de 24B parametros con capacidad de vision y ventana de contexto de 32K tokens. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otro metodo de alineamiento. Tampoco se documenta ninguna innovacion tecnica del modelo base en la tarjeta.

El elemento diferencial de este repositorio no es el modelo sino la capa de portabilidad: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` que implementan el grafo de inferencia del GGUF sobre `loom-serve`, un servidor de inferencia del ecosistema ROCm/hrx-system. La tarjeta indica que la generacion se hizo "solo con el generador, sin LLM en el bucle" y que los programas se compilaron contra `ROCm/hrx-system` en la revision `4804a0259e` con backports de runtime propios de `loom-port`. Se documentan dos opciones de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto y chat multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: la tarjeta lo marca como "not applicable".
- Razonamiento / thinking: "not applicable".
- Razonamiento con esfuerzo configurable (reasoning effort): "not applicable".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: "not applicable" en este paquete (aunque el modelo base Mistral Small 3.1 si soporta vision; el paquete Loom no la expone).
- Entrada o salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "?" (no determinado).
- Capacidades multilingues: no disponible (no se declaran idiomas en la tarjeta).

## Casos de uso

- Despliegue local de un LLM de 24B en hardware AMD integrado: el paquete esta pensado para Strix Halo (gfx1151) con `loom-serve` y `--pool_backing=fixed`, lo que permite servir un modelo Q4_K_M de 24B sin GPU discreta.
- Sustitucion de llama.cpp en entornos ROCm: la tarjeta incluye gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) que comparan la salida de Loom contra una referencia de llama.cpp sobre el mismo GGUF, util para equipos que quieren validar equivalencia numerica antes de migrar.
- Evaluacion de la cadena de herramientas Loom: investigadores que trabajen en `loom-port`, `hrx-loom` o Lemonade pueden usar este paquete como caso de prueba de un modelo grande (24B) para medir compilacion, carga y latencia en gfx1151.
- Prototipos de asistentes conversacionales con contexto largo: los 32.768 tokens permiten resumir documentos extensos o mantener conversaciones largas en una unica peticion, siempre que el caso no requiera concurrencia.
- Generacion de codigo y texto en local para desarrolladores con estaciones AMD: el modelo base Mistral Small 3.1 24B es adecuado para tareas de generacion de codigo y redaccion, aunque el paquete Loom no expone tool calling ni modo thinking.
- Benchmarking de inferencia AMD vs NVIDIA: al ser un artefacto reproducible con versiones fijadas (commit de `loom-port`, revision de `hrx-system`), sirve para comparar throughput y latencia en gfx1151 frente a otras plataformas.
- Integracion en pipelines internos via HTTP: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede conectarse a clientes compatibles con OpenAI sin adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" ("not yet re-measured") y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de 24B, lo que en la practica ronda los 14-16 GB de pesos; el paquete usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta. No se mencionan otras GPU AMD ni NVIDIA.
- Cabe en GPU de consumo: si, en el caso de Strix Halo (memoria unificada). No hay datos para RTX 4090, A100, H100 ni otras.
- Despliegue: `loom-serve` (requiere compilar desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descarga, y Lemonade (`lemonade pull loom-draft/MaziyarPanahi-mistral-small-3.1-24b-instruct-2503-hf-loom`). Las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir este paquete todavia.
- Opciones de inferencia: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (no se han medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma | Estado |
|---|---|---|---|---|---|---|
| Este paquete (Loom, Mistral Small 3.1 24B Q4_K_M) | 24B | 32.768 | Q4_K_M | MIT | AMD gfx1151 / `loom-serve` | Borrador, sin gates medidos |
| `MaziyarPanahi/mistral-small-3.1-24b-instruct-2503-hf-GGUF` | 24B | 32.768 (segun modelo base) | GGUF (varias) | MIT (segun este repo) | llama.cpp y derivados | Checkpoint de origen |
| Mistral Small 3.1 24B Instruct (2503) original | 24B | 32.768 | safetensors | Apache 2.0 (segun el modelo base de Mistral AI; no verificado en la informacion proporcionada) | vLLM, TGI, transformers | Publicado por Mistral AI |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y plataforma de despliegue.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que los programas provienen de `loom-port` `40c6eb6cf9` y que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos; es necesario recompilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, etc.) aparecen como "not yet re-measured" en Strix Halo. No hay garantia documentada de equivalencia con llama.cpp en esta plataforma.
- Sin benchmarks de rendimiento: no hay datos de latencia ni throughput para este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con varios usuarios.
- Tool calling, modo thinking, razonamiento con esfuerzo, decodificacion especulativa, entrada de imagen y audio marcados como "not applicable" en este paquete, aunque el modelo base Mistral Small 3.1 si soporta vision.
- Muestreo no determinado ("?"): no se garantiza el comportamiento de temperature, top_k, seed ni penalizaciones.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado el 15 de diciembre de 2026, lo que sugiere poca validacion comunitaria.
- Licencia MIT declarada en este repositorio, pero conviene verificar la licencia del modelo base original de Mistral AI antes de uso comercial, ya que la informacion proporcionada no la confirma.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son inherentes al modelo base Mistral Small 3.1 24B Instruct.
- Idiomas soportados no declarados en la tarjeta.
- El paquete no es un modelo nuevo: cualquier mejora o regresion respecto al GGUF de origen depende exclusivamente de la implementacion de `loom-serve` y de los kernels generados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-mistral-small-3.1-24b-instruct-2503-hf-loom
- Checkpoint GGUF de origen: https://huggingface.co/MaziyarPanahi/mistral-small-3.1-24b-instruct-2503-hf-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
