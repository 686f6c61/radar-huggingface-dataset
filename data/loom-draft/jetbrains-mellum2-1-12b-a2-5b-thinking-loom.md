# loom-draft/JetBrains-Mellum2.1-12B-A2.5B-Thinking-loom

## Resumen

JetBrains-Mellum2.1-12B-A2.5B-Thinking-loom es un paquete de despliegue en formato Loom generado a partir del checkpoint GGUF oficial JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF (cuantizacion Q4_K_M), publicado por el usuario loom-draft. No se trata de un modelo nuevo ni de un fine-tune: el checkpoint original de JetBrains se mantiene sin modificar y lo que aporta este repositorio son los programas `.loom` y la tarjeta `model.json` necesarios para ejecutarlo sobre GPUs AMD mediante el runtime hrx-loom.

El modelo subyacente, por nomenclatura, es un transformer de tipo Mixture of Experts con 12B de parametros totales y 2,5B activos por token, con modo de razonamiento (thinking) y una ventana de contexto de 40.960 tokens por peticion segun la propia tarjeta. Su relevancia es acotada pero especifica: permite ejecutar un modelo de razonamiento de 12B en hardware AMD consumer (Strix Halo, gfx1151) sin depender de CUDA ni de llama.cpp, exponiendo una API compatible con OpenAI.

El paquete se publica como borrador de runtime: la tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo y que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (inferida de la nomenclatura 12B-A2.5B; no detallada en la informacion disponible) |
| Parametros totales | 12B (segun nombre del modelo) |
| Parametros activos | 2,5B (segun nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `weights.loom` (paquete Loom) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. La nomenclatura "12B-A2.5B" indica un diseno Mixture of Experts con 12.000 millones de parametros totales y 2.500 millones activos por token, y el sufijo "Thinking" indica que el checkpoint esta entrenado o ajustado para emitir etiquetas think antes de la respuesta final. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo original.

Lo que si documenta la tarjeta es la capa de despliegue: el paquete se genero con `loom-port` (commit `bbb57cca9b`), sin LLM en el bucle, contra ROCm/hrx-system `4804a0259e` con backports de runtime. Incluye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` con ficheros fuente fijados por sha256, `info.json` con mediciones y evidencias de puertas, y `REPORT.md` con la metodologia. El checkpoint fuente es `Mellum2.1-12B-A2.5B-Thinking-Q4_K_M.gguf` del repositorio de JetBrains en la revision `42f68c5`.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking): la tarjeta marca la capacidad de reasoning/thinking como "not determined", aunque el nombre del checkpoint la sugiere.
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Muestreo configurable: estado "not determined"; las puertas de sampling (temperature, top_k, seed, min_p, penalizaciones) no se han vuelto a medir.
- Servidor HTTP compatible con OpenAI: si, mediante `/v1/chat/completions`.
- Contexto largo: 40.960 tokens por peticion.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponible.
- Concurrencia: limitada a una peticion simultanea.

## Casos de uso

- Asistente de codigo local en estaciones AMD: el modelo puede servirse en una maquina con Ryzen AI Max+ 395 mediante `loom-serve` y consumirse desde un IDE o CLI con la API de chat completions, evitando GPUs NVIDIA.
- Razonamiento en local con contexto largo: con 40.960 tokens de ventana se pueden pasar ficheros completos o documentacion extensa para tareas de analisis y resumen en una sola peticion.
- Prototipado de agentes con razonamiento: el modo thinking permite cadenas de razonamiento antes de responder; util para evaluar flujos multi-paso, aunque el soporte de tool calling no esta confirmado.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete esta pensado como artefacto de comparacion, con puertas de correccion (golden, compare, kl, agent, sampling, logits) definidas para medir equivalencia numerica frente al checkpoint GGUF de referencia.
- Despliegue en entornos sin CUDA: sirve para validar cargas de trabajo de inferencia sobre ROCm en hardware consumer, con una unica peticion concurrente, adecuado para uso personal o de laboratorio.
- Integracion con Lemonade: la tarjeta documenta `lemonade pull loom-draft/JetBrains-Mellum2.1-12B-A2.5B-Thinking-loom` como via de instalacion, aunque advierte de que las versiones publicadas todavia no pueden servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 12B en Q4_K_M ocupa aproximadamente entre 7 y 8 GB de pesos, a lo que hay que sumar la cache KV para 40.960 tokens.
- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395 con memoria unificada.
- GPU NVIDIA: no aplicable; el paquete esta generado para el backend ROCm/hrx-system.
- Cabe en GPU consumer: si, en APUs Strix Halo con memoria unificada; no hay datos para otras GPUs AMD.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar, Lemonade como cliente. La tarjeta advierte de que hay que compilar `loom-serve` desde el commit de `loom-port` `bbb57cca9b` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas no incluyen esa revision.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a realizar.

## Comparativa con modelos similares

No se han publicado datos comparativos en la informacion disponible. La unica comparacion mencionada es metodologica: el paquete define puertas de correccion frente a llama.cpp ejecutando el mismo GGUF, pero sin resultados registrados. Como referencia estructural del propio modelo, la alternativa directa es el checkpoint original de JetBrains en formato GGUF, que se ejecuta con llama.cpp en lugar de con Loom.

| Aspecto | Este paquete (Loom) | Checkpoint GGUF original (JetBrains) |
|---|---|---|
| Formato | `.loom` + `weights.loom` + `model.json` | GGUF Q4_K_M |
| Runtime | hrx-loom / loom-serve (ROCm) | llama.cpp |
| Contexto | 40.960 tokens | no disponible |
| Licencia | MIT | MIT |
| Estado | Borrador, sin mediciones | Publicado por JetBrains |

## Limitaciones y advertencias

- Estado de borrador: la tarjeta indica que hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: ninguna de las puertas (golden, compare, kl, agent, sampling, logits, decision, etc.) tiene ejecucion registrada para Strix Halo.
- Tool calling, reasoning y sampling figuran como "not determined": no hay garantia de que funcionen correctamente en produccion.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor multiusuario.
- Salida maxima de 4.096 tokens por peticion, inferior al contexto de entrada.
- Sin datos de idiomas soportados; no se puede asumir buen rendimiento en castellano.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/JetBrains-Mellum2.1-12B-A2.5B-Thinking-loom
- Checkpoint base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
