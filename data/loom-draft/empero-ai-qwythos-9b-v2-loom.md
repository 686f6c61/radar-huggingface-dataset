# loom-draft/empero-ai-Qwythos-9B-v2-loom

## Resumen

`loom-draft/empero-ai-Qwythos-9B-v2-loom` es un paquete de despliegue en formato Loom (programas `.loom` y tarjeta `model.json`) generado a partir del checkpoint GGUF `empero-ai/Qwythos-9B-v2-GGUF`, en concreto la cuantizacion `Qwythos-9B-v2-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se orienta a la ejecucion del modelo sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a traves del runtime `hrx-loom` y del servidor `loom-serve`.

No se trata de un modelo nuevo ni de un fine-tune adicional: es un empaquetado de inferencia que traduce el GGUF original a programas Loom generados con `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso de generacion. Su relevancia es acotada pero concreta: permite servir un modelo de 9B en cuantizacion Q4_K_M sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), algo que hasta ahora dependia de llama.cpp u otras rutas.

El paquete es un "draft runtime": la version publicada de `hrx-loom` (0.3.0) y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano declarado es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwythos-9B-v2; no se detalla en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | `empero-ai/Qwythos-9B-v2-GGUF` @ `97c11b0` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `Qwythos-9B-v2` (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). Lo unico que se puede afirmar con certeza es que el checkpoint de origen es un GGUF cuantizado en Q4_K_M y que el paquete Loom se genera a partir de ese fichero mediante `loom-port`, que produce programas `.loom` y un fichero `weights.loom` a partir de `llm_config.json` y `tokenizer.json`.

La innovacion tecnica del paquete no esta en el modelo sino en la ruta de ejecucion: Loom compila kernels especificos para el dispositivo AMD y los expone mediante `loom-serve`. La tarjeta menciona opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No se documenta decodificacion especulativa ni atencion lineal; la tabla de caracteristicas marca la decodificacion especulativa como "not applicable".

## Capacidades

- Generacion de texto conversacional a traves de una API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta; existe una puerta de correccion `agent` para bucles multi-turno con llamadas a herramientas, pero sin medicion registrada.
- Razonamiento / modo thinking: estado "not determined"; el "reasoning effort" se marca como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo de origen si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; hay una puerta `sampling` definida pero sin ejecucion registrada.
- Multilingue: no disponible.

## Casos de uso

- Servicio local de chat sobre Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` en un Ryzen AI Max+ 395 con `loom-serve` y consumirlo desde cualquier cliente compatible con OpenAI, sin depender de CUDA.
- Asistente de documento largo en local: con 40.960 tokens de contexto por peticion, el modelo puede procesar documentos extensos (contratos, informes, codigo de un repositorio pequeno) en una sola pasada, siempre que la tarea no requiera concurrencia.
- Prototipado de agentes con tool calling: aunque el soporte no esta confirmado ("not determined"), la existencia de las puertas `agent` y `agent_think_off` indica que el runtime contempla bucles multi-turno con herramientas; es un escenario a validar antes de produccion.
- Evaluacion comparativa de runtimes AMD: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) frente a llama.cpp sobre el mismo GGUF, lo que lo hace util para medir fidelidad numerica de Loom frente a la referencia.
- Generacion de codigo y texto tecnico en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/AMD, cubre puestos de trabajo o servidores con aceleradores AMD donde no hay ruta CUDA disponible.
- Integracion en Lemonade: el flujo documentado (`lemonade pull loom-draft/empero-ai-Qwythos-9B-v2-loom`) apunta a su uso dentro del gestor de modelos de Lemonade, una vez que la version publicada de `hrx-loom` incluya la revision necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 9B en Q4_K_M ocupa del orden de 5 a 6 GB de pesos, pero la tarjeta no publica la cifra ni el consumo del pool de memoria de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags y la seccion de rendimiento.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para la ruta AMD (`--device=amdgpu://...`).
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que esa version publicada no sirve estos programas y hay que compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull`.
- Descarga de artefactos: `loom-fetch huggingface:loom-draft/empero-ai-Qwythos-9B-v2-loom:chat --output=Qwythos-9B-v2`.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete ni del modelo base en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable. A modo de referencia estructural:

| Modelo / paquete | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/empero-ai-Qwythos-9B-v2-loom` | 9B | 40.960 tokens | Loom (`.loom`) sobre GGUF Q4_K_M | MIT | Draft runtime, 0 descargas |
| `empero-ai/Qwythos-9B-v2-GGUF` | 9B | no disponible | GGUF | MIT (heredada) | Checkpoint de origen |
| Alternativas de 9B en GGUF (p. ej. familias Qwen/Llama de 8-9B) | 8-9B | variable | GGUF | variable | no comparado en la informacion disponible |

La comparativa de rendimiento frente a llama.cpp esta prevista en la propia tarjeta (puertas `golden` y `compare`), pero las mediciones no se han registrado todavia.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `c78994a957` y no los sirven ni `hrx-loom` 0.3.0 ni Lemonade en su version publicada; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de correccion figuran como "not yet re-measured"; no hay pruebas registradas de que la salida coincida con la referencia de llama.cpp.
- Concurrencia de 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos.
- Sin soporte de imagen en Loom, pese a que el modelo de origen si la tiene.
- Tool calling, razonamiento y muestreo sin confirmar ("not determined").
- Licencia MIT en el paquete; conviene verificar la licencia y condiciones del modelo base `empero-ai/Qwythos-9B-v2-GGUF` antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo, toxicidad o tendencia a alucinar del modelo base.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- El repositorio declara 0.0 GB de tamano y 0 descargas, lo que sugiere un paquete recien creado y sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwythos-9B-v2-loom
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-v2-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
