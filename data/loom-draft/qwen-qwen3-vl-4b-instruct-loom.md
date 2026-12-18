# loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom` es un paquete de ejecucion para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3VL-4B-Instruct-Q4_K_M.gguf` del modelo Qwen/Qwen3-VL-4B-Instruct, sin modificar los pesos. No es un modelo nuevo ni un fine-tune: es una distribucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generada automaticamente por la herramienta `loom-port` a partir del GGUF oficial de Qwen.

El interes practico reside en que permite servir el modelo multimodal Qwen3-VL-4B en GPUs AMD, en concreto en el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante una API compatible con `/v1/chat/completions` de OpenAI. La model card advierte que se trata de un runtime en estado draft: los programas se generaron contra una revision concreta de `hrx-system` y no funcionan todavia con la version publicada `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve`.

El modelo base es un transformer multimodal de 4B parametros de Qwen con licencia MIT, cuantizado en Q4_K_M. En esta distribucion Loom, la entrada de imagen no esta soportada por el runtime (aunque el modelo upstream si la admite), el contexto por peticion es de 40.960 tokens, la concurrencia es de una peticion y el maximo de tokens de salida es 4.096.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL); runtime Loom sobre GGUF |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado en programas `.loom` y `weights.loom` |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct-GGUF @ `1cd86af` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL de 4.000 millones de parametros. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden a la model card oficial de Qwen y no se reproducen en el paquete Loom.

La capa especifica de esta distribucion es el runtime: `loom-port` (commit `c78994a957`) traduce el grafo del GGUF a programas `.loom` ejecutables por `loom-serve`, compilado contra `hrx-system` (commit `4804a0259e`) con backports de runtime. El paquete incluye `model.json` con hashes sha256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` con medidas y evidencia de gates, y `REPORT.md` con la metodologia. La tarjeta indica que no se ha usado ningun LLM en el bucle de generacion.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: no aplicable en esta distribucion.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom en esta version, aunque el modelo upstream Qwen3-VL-4B-Instruct si la admite.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: una sola peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en AMD Strix Halo: servir Qwen3-VL-4B en un Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, aprovechando la memoria unificada del APU para cargar el GGUF Q4_K_M sin GPU dedicada.
- Asistente conversacional de contexto largo: con 40.960 tokens por peticion, el modelo puede mantener conversaciones multi-turno o analizar documentos extensos en una sola llamada, siempre que la longitud de salida no supere 4.096 tokens.
- Evaluacion de runtimes alternativos: el paquete sirve como banco de pruebas para comparar Loom frente a llama.cpp sobre el mismo GGUF, con gates de correctitud (golden, compare, kl, sampling, logits) definidos en `loom-benchmark`.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes existentes (SDKs de OpenAI, frameworks de orquestacion) apuntando a `http://127.0.0.1:8080`.
- Prototipado de agentes de un solo hilo: la concurrencia de 1 peticion y la ausencia de evidencia sobre tool calling lo hacen apto solo para prototipos secuenciales, no para cargas concurrentes.
- Base para portar el modelo a otras GPUs AMD: los programas `.loom` generados por `loom-port` pueden regenerarse contra otras revisiones de `hrx-system` para extender el soporte mas alla de gfx1151.
- Referencia de reproducibilidad: los ficheros `model.json.lock`, `info.json` y `REPORT.md` permiten auditar hashes, versiones y comandos usados en las mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavia", y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Un gate sin ejecucion registrada no constituye evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 4B, por lo que el peso ronda los pocos GB, pero la tarjeta no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El dispositivo se selecciona con `--device=amdgpu://`.
- GPU consumer: no hay datos de compatibilidad con GPUs NVIDIA ni con otras AMD distintas de gfx1151.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom`). La tarjeta advierte que la version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de runtime recomendadas en la tarjeta: `--pool_backing=fixed` para reservar el pool de memoria al arranque, y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de la tarjeta).
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom` | 4B | 40.960 tokens (Loom) | `.loom` + GGUF Q4_K_M, runtime Loom | MIT | Runtime draft; sin imagen en Loom; sin benchmarks registrados |
| `Qwen/Qwen3-VL-4B-Instruct-GGUF` | 4B | no disponible en la informacion | GGUF, llama.cpp / otros | MIT | Modelo base oficial; soporta entrada de imagen |
| `Qwen/Qwen3-VL-4B-Instruct` (formato original) | 4B | no disponible en la informacion | safetensors, transformers / vLLM | MIT | Version upstream sin cuantizar; vision activa |

La comparativa se limita al modelo base y a su distribucion Loom porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. No se dispone de cifras de rendimiento para contrastar.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra `hrx-system` `4804a0259e` y no funcionan con `hrx-loom 0.3.0` publicado ni con Lemonade sin recompilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correctitud: todos los gates de la tarjeta figuran como "not yet re-measured"; no hay pruebas registradas de que la salida coincida con la referencia de llama.cpp.
- Sin benchmarks de rendimiento: no hay comparativa medida frente a llama.cpp en Strix Halo.
- Entrada de imagen deshabilitada en Loom aunque el modelo upstream la soporta; el caso de uso multimodal no esta disponible en este paquete.
- Tool calling y muestreo sin determinar: no hay evidencia de que funcionen correctamente en este runtime.
- Concurrencia limitada a una peticion; no apto para cargas de produccion concurrentes.
- Salida maxima de 4.096 tokens por respuesta, lo que puede truncar tareas de generacion larga aunque el contexto de entrada sea amplio.
- Hardware restringido: solo se documenta Strix Halo (gfx1151); no hay datos de otras GPUs.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; aplican los del modelo base Qwen3-VL-4B-Instruct.
- Licencia MIT: permite uso comercial, pero el estado draft del runtime y la ausencia de gates superados desaconsejan produccion sin validacion propia.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-4B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
