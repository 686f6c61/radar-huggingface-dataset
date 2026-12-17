# loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom

## Resumen

`loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF` (archivo `Qwen4-35B-A3B-Uncensored-v6-Q4_K_M-GSQ.gguf`), una variante "uncensored" de un modelo Qwen de 35B totales con 3B activos (MoE). Lo publica el usuario `loom-draft` bajo licencia MIT y esta orientado al ecosistema AMD Loom / hrx-system sobre GPUs AMD (en concreto Strix Halo, gfx1151).

No es un modelo entrenado desde cero ni un fine-tune propio: es un artefacto de portabilidad que traduce un GGUF ya cuantizado a programas Loom ejecutables con `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es de nicho: permite ejecutar un MoE de 35B/3B en hardware AMD con el runtime Loom, pero el propio autor advierte de que es un "draft runtime" que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir.

El contexto por peticion es de 40.960 tokens, con 1 peticion concurrente y un maximo de 4.096 tokens de salida segun el preset. La ficha tiene muy poca informacion tecnica verificada: la mayoria de gates de correctitud y las mediciones de rendimiento aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre 35B-A3B; no detallada en la model card) |
| Parametros totales | 35B (segun el nombre del checkpoint; no confirmado en la card) |
| Parametros activos | 3B (segun el nombre del checkpoint; no confirmado en la card) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GSQ) en el GGUF de origen; el paquete Loom se publica como BF16 en el nombre del preset de `loom-fetch` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; paquete Loom (`.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json`) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo") |
| Generador | `loom-port` commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Schema de card | `loom-card/3` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base. Por el identificador `Qwen4-35B-A3B` se trata de un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, pero no hay en la informacion proporcionada datos sobre numero de capas, dimension de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El sufijo "Uncensored" indica que el checkpoint de origen ha sido modificado o ajustado para reducir rechazos, pero no se detalla el metodo.

Lo que si describe la card es el proceso de portabilidad: `loom-port` (solo el generador, sin LLM en el bucle) transforma el GGUF `Qwen4-35B-A3B-Uncensored-v6-Q4_K_M-GSQ.gguf` en programas `.loom` y un `model.json` con los ficheros fuente fijados por sha256. El paquete se construyo contra una revision concreta de ROCm/hrx-system con backports de runtime, y el autor indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el mismo commit de `loom-port` con Bazel. No hay innovaciones de decodificacion especulativa: la card marca "speculative decoding" como "not applicable".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos o conversaciones multi-turno extensas.
- Tool calling: estado "not determined" en la card; no hay evidencia de que funcione.
- Razonamiento / thinking mode: estado "not determined"; no hay evidencia.
- Reasoning effort: estado "not determined".
- Entrada de imagen: estado "not determined".
- Entrada y salida de audio: estado "not determined".
- Sampling (temperature, top_k, seed, min_p, penalizaciones): estado "not determined".
- Multilingue: no disponible; la card no lista idiomas.
- Concurrencia: limitada a 1 peticion simultanea.
- Salida maxima: 4.096 tokens por peticion.

## Casos de uso

- Ejecucion local en Strix Halo: el paquete esta pensado para correr sobre AMD Ryzen AI Max+ 395 (gfx1151) con `loom-serve` y `--device=amdgpu://`, aprovechando la memoria unificada del APU para cargar un MoE de 35B en Q4_K_M.
- Sustitucion de llama.cpp en entornos AMD: la card compara explicitamente contra llama.cpp con gates de correctitud (kernel_tests, golden, compare, kl, sampling, logits), por lo que sirve para validar el runtime Loom frente a la referencia en el mismo GGUF.
- Servicio de chat local con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes que esperen ese contrato (por ejemplo, un frontend o un script de curl) en un despliegue de una sola peticion concurrente.
- Procesamiento de documentos de hasta 40.960 tokens: el contexto por peticion permite resumir o extraer informacion de documentos largos en una sola pasada, siempre que la salida quepa en 4.096 tokens.
- Evaluacion de portabilidad de GGUF a Loom: util para desarrolladores que quieran comprobar como `loom-port` traduce un checkpoint cuantizado concreto y que gates pasan o fallan.
- Experimentacion con variantes "uncensored": para investigadores que quieran medir el comportamiento de un checkpoint sin filtros de rechazo, con la advertencia de que no hay benchmarks publicados.
- Integracion con Lemonade: la card documenta `lemonade pull loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom`, aunque advierte de que la version publicada de Lemonade todavia no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured" y que todos los gates de correctitud aparecen como "not yet re-measured":

| Gate | Estado en Strix Halo |
|---|---|
| `kernel_tests` | not yet re-measured |
| `golden` | not yet re-measured |
| `compare` | not yet re-measured |
| `kl` | not yet re-measured |
| `vision` | not yet re-measured |
| `consistency` | not yet re-measured |
| `spec` | not yet re-measured |
| `agent` | not yet re-measured |
| `agent_think_off` | not yet re-measured |
| `sampling` | not yet re-measured |
| `logits` | not yet re-measured |
| `decision` | not yet re-measured |

## Requisitos de hardware

- VRAM estimada: no disponible en la card. Para un MoE de 35B en Q4_K_M, la estimacion habitual ronda los 20-22 GB de pesos, pero no hay dato confirmado en la informacion proporcionada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponible; la card solo menciona Strix Halo.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta generado para `amdgpu://` y no hay evidencia de soporte en NVIDIA ni en GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con Bazel), `loom-fetch` para descargar el paquete, y Lemonade (con la advertencia de que la version publicada no puede servirlo todavia).
- Flags relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa numerica. La unica referencia directa es el checkpoint GGUF de origen y la implementacion de referencia llama.cpp:

| Modelo / runtime | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom` | 35B totales / 3B activos (segun nombre) | 40.960 tokens | MIT | Paquete Loom | Draft runtime; gates sin re-medir |
| `AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF` | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | GGUF (Q4_K_M) | Checkpoint de origen |
| llama.cpp sobre el mismo GGUF | 35B totales / 3B activos (segun nombre) | no disponible | MIT (llama.cpp) | GGUF | Referencia de correctitud y rendimiento en la card |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron contra una revision concreta de hrx-system y requieren compilar `loom-serve` desde el commit `c78994a957` de `loom-port`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia.
- Sin evidencia de correctitud: los 12 gates de correctitud aparecen como "not yet re-measured"; no hay garantia verificada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Capacidades sin determinar: tool calling, thinking, reasoning effort, vision, audio y sampling figuran como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con varios usuarios.
- Salida maxima de 4.096 tokens por peticion; las respuestas largas se truncaran.
- Variante "uncensored": el checkpoint de origen ha sido modificado para reducir rechazos, con el riesgo asociado de generar contenido inapropiado o no alineado; no se documenta el metodo de modificacion.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de MMLU, HumanEval, GSM8K ni similares.
- Idiomas soportados: no disponibles; no se puede asumir un buen rendimiento en castellano.
- Licencia MIT declarada en la card, pero la licencia del checkpoint de origen no aparece en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Sesgos conocidos: no documentados.
- El paquete esta atado a hardware AMD gfx1151; no hay evidencia de funcionamiento en otras GPU.
- El nombre del preset de `loom-fetch` es `Qwen4-35B-A3B-Uncensored-BF16`, mientras que el GGUF de origen es Q4_K_M; la card no aclara la relacion exacta entre ambos formatos.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom
- Checkpoint de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web proporcionados corresponden a Loom (la herramienta de grabacion de video) y a Loom (la marca de ropa), no relacionados con este paquete de modelos.
