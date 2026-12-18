# loom-draft/unsloth-Qwen3.6-27B-loom

## Resumen

`loom-draft/unsloth-Qwen3.6-27B-loom` es un paquete de ejecucion para AMD Loom que contiene el checkpoint GGUF `Qwen3.6-27B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.6-27B-GGUF`, convertido a programas `.loom` y acompanado de una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: es una reempaquetacion del GGUF cuantizado en Q4_K_XL para el runtime Loom sobre ROCm/hrx-system, orientada a GPUs AMD integradas tipo Strix Halo (gfx1151).

El paquete lo genera `loom-port` (commit `c78994a957`) a partir del checkpoint de unsloth fijado en `82d411a`, sin ningun LLM en el bucle. Su interes practico es permitir servir un modelo de 27B en cuantizacion Q4_K_XL con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD, algo que los runtimes habituales (llama.cpp, vLLM) no cubren con la misma pila.

Es un paquete en estado de borrador: el autor advierte de que la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo. El repositorio ocupa 0,0 GB y acumula 58 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint Qwen3.6-27B; no se detalla en la informacion disponible) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | unsloth/Qwen3.6-27B-GGUF @ `82d411a` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo subyacente: la model card solo describe el proceso de generacion del paquete Loom. Lo unico documentado es que se parte del GGUF `Qwen3.6-27B-UD-Q4_K_XL.gguf` de unsloth, se fija su hash y se generan los programas `.loom`, el tokenizador (`tokenizer.json`) y la configuracion (`llm_config.json`) mediante `loom-port`, una herramienta de generacion de codigo sin intervencion de un LLM.

Los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) y las innovaciones tecnicas del modelo base no aparecen en la informacion disponible. Si se documenta la pila de ejecucion: runtime ROCm/hrx-system en revision `4804a0259e`, con backports de `loom-port`, y opciones de lanzamiento como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), que son los ajustes usados en las mediciones de la tarjeta.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el modelo base lo soporta, pero el paquete no lo confirma.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable en Loom.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la admite.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Multilingue: no disponible (no se enumeran idiomas).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete expone `/v1/chat/completions` con `loom-serve`, de modo que un Ryzen AI Max+ 395 puede atender un asistente de texto con 40.960 tokens de contexto sin depender de CUDA.
- Procesamiento de documentos largos: con 40.960 tokens por peticion y documentos de referencia de 1k a 32k tokens usados en las puertas de correccion, encaja en resumen y extraccion sobre informes extensos, siempre que se acepte una sola peticion concurrente.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3.6-27B-loom` permite incorporar el modelo a un entorno Lemonade existente, util para equipos que ya gestionan modelos locales desde esa herramienta.
- Evaluacion comparativa frente a llama.cpp: el paquete incluye puertas de correccion (tokens greedy, top-5 log-probs, KL frente a una ejecucion f32, consistencia en concurrencia) pensadas para validar la fidelidad numerica del runtime Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de runtime en ROCm: para desarrolladores que quieran probar `hrx-loom` y `loom-serve` en gfx1151 antes de que la revision este incluida en una release estable.
- Inferencia de un 27B en cuantizacion Q4_K_XL con memoria contenida: el preset fija el pool de memoria al arranque (`--pool_backing=fixed`), lo que facilita planificar el consumo en equipos con memoria unificada.
- Casos con tool calling o agentes multi-turno: no recomendables todavia; la tarjeta marca tool calling como no determinado y las puertas `agent` y `agent_think_off` no tienen ejecucion registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la informacion disponible. La tarjeta tampoco incluye mediciones de rendimiento: indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han vuelto a medir".

Estado de las puertas de correccion (todas sin ejecucion registrada, "not yet re-measured" en Strix Halo):

| Puerta | Descripcion | Estado |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a referencias | Sin medir |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp, prompts cortos y documentos de 1k-32k | Sin medir |
| `compare` | Salida greedy frente a llama.cpp token a token | Sin medir |
| `kl` | Distancia de probabilidades a la matematica exacta del modelo (ejecucion f32) | Sin medir |
| `vision` | Entrada de imagen frente a llama.cpp | Sin medir |
| `consistency` | Misma salida en peticiones concurrentes que en aislado | Sin medir |
| `spec` | Decodificacion especulativa activada frente a desactivada | Sin medir |
| `agent` | Bucle multi-turno de tool calling frente a llama.cpp | Sin medir |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | Sin medir |
| `sampling` | temperature, top_k y seed; distribucion del primer token frente a llama.cpp | Sin medir |
| `logits` | Lectura de logits en host frente a llama.cpp | Sin medir |
| `decision` | Respuestas de decision (choice, score, noul probabilities) frente a llama.cpp | Sin medir |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Un checkpoint de 27B en Q4_K_XL ocupa del orden de 15-16 GB en pesos, pero el paquete no publica la cifra ni el consumo del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la tarjeta.
- GPU NVIDIA: no disponible; el runtime documentado es ROCm/hrx-system, no hay soporte CUDA descrito.
- Cabe en GPU de consumo: no se confirma para ninguna tarjeta concreta; el unico hardware referenciado es Strix Halo.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade. La tarjeta advierte de que `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia y que hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Descarga del paquete: `loom-fetch huggingface:loom-draft/unsloth-Qwen3.6-27B-loom:chat --output=Qwen3.6-27B`.
- Latencia y throughput: no disponibles; no hay mediciones registradas.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput agregado en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.6-27B-loom` | 27B | 40.960 tokens (preset Loom) | Paquete `.loom` (desde GGUF Q4_K_XL) | MIT | Runtime AMD Loom/ROCm; estado borrador; sin mediciones |
| `unsloth/Qwen3.6-27B-GGUF` | 27B | No disponible en la informacion | GGUF | MIT (heredada) | Checkpoint base sin modificar; usable con llama.cpp y otros runtimes GGUF |
| `Qwen3.6-27B` (upstream) | 27B | No disponible en la informacion | Pesos originales | MIT (heredada) | Modelo original; admite entrada de imagen segun la tarjeta |

No hay datos de rendimiento comparado en la informacion disponible, por lo que la comparativa se limita a formato, licencia y soporte de runtime.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system y `hrx-loom` 0.3.0 publicado, asi como Lemonade, no pueden servirlos todavia. Hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: ninguna de las doce puertas de correccion tiene ejecucion registrada en Strix Halo; no hay prueba publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput publicados para este paquete.
- Tool calling y razonamiento: ambos figuran como "not determined"; no se debe asumir que funcionen en produccion.
- Vision no disponible: el modelo upstream acepta imagenes, pero Loom no las soporta en este paquete.
- Concurrencia de 1: inadecuado para cargas con multiples usuarios simultaneos.
- Salida limitada a 4.096 tokens por peticion por el preset `max_tokens`, muy por debajo del contexto de 40.960 tokens.
- Dependencia de hardware: solo documentado para gfx1151 (Strix Halo); no hay soporte descrito para NVIDIA u otras GPU.
- Idiomas y sesgos: no se documenta el conjunto de idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia MIT declarada en la tarjeta; conviene verificar la licencia del checkpoint base antes de uso comercial, aunque el paquete la hereda como MIT.
- Repositorio vacio en la practica (0,0 GB): los pesos se obtienen al ejecutar `loom-fetch`, que verifica los sha256 fijados en `model.json.lock`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.6-27B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.6-27B-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
