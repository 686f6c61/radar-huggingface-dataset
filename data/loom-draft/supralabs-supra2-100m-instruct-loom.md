# loom-draft/SupraLabs-Supra2-100M-Instruct-loom

## Resumen

SupraLabs-Supra2-100M-Instruct-loom es un paquete de ejecucion para AMD Loom, generado a partir del checkpoint GGUF sin modificar SupraLabs/Supra2-100M-Instruct (fichero `Supra2-100M-SFT-F16.gguf`, commit `2c90ade`). Lo publica el usuario loom-draft y su proposito no es ofrecer un modelo nuevo, sino portar un modelo de 100 millones de parametros al runtime Loom de ROCm/hrx-system, de modo que pueda servirse con `loom-serve` o con Lemonade en GPUs AMD, en particular en el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete contiene programas `.loom` generados por loom-port (commit `85a695125d`), una tarjeta `model.json`, el tokenizador y la configuracion `llm_config.json`, pero no pesos nuevos: los pesos se descargan del repositorio base. La relevancia actual es acotada y experimental: se trata de un runtime en estado de borrador que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

Se distribuye bajo licencia MIT, con 31 descargas y 0 likes en el momento de la consulta, y con el modelo base identificado como SupraLabs/Supra2-100M-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Supra2-100M-Instruct; no se detalla en la informacion proporcionada) |
| Parametros totales | 100M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 2.048 tokens por peticion |
| Tipos de cuantizacion | F16 (checkpoint `Supra2-100M-SFT-F16.gguf`); no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas Loom (`.loom`, `weights.loom`) con `model.json` |
| Maximo de tokens de salida | 2.048 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tool calling | no aplicable |
| Razonamiento / thinking | no aplicable |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen | no aplicable |
| Entrada / salida de audio | no aplicable |
| Muestreo | no determinado |
| Schema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Supra2-100M-Instruct ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO). Lo unico que se indica es que el checkpoint utilizado es `Supra2-100M-SFT-F16.gguf`, lo que sugiere un ajuste supervisado (SFT) en precision F16, sin mas detalle.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: loom-port (commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports propios) traduce el GGUF a programas `.loom` y una tarjeta `model.json` con ficheros fuente fijados por sha256. El paquete se ejecuta con `loom-serve` sobre `amdgpu://` y admite dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria en lugar de crecimiento elastico). El generador se ejecuto sin LLM en el bucle.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 2.048 tokens por peticion y hasta 2.048 tokens de salida.
- Servicio de una unica peticion concurrente.
- Tool calling: no aplicable segun la tarjeta.
- Razonamiento o modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen y de audio: no aplicable.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado en la tarjeta.

## Casos de uso

- Pruebas de integracion del runtime Loom en AMD: el paquete sirve para validar `loom-serve` y el flujo `loom-fetch` sobre `amdgpu://` con un modelo pequeno de 100M, antes de portar checkpoints mayores.
- Evaluacion de Lemonade con paquetes Loom: util para comprobar el flujo `lemonade pull loom-draft/SupraLabs-Supra2-100M-Instruct-loom` una vez que una release de hrx-loom incluya la revision necesaria.
- Referencia de correccion frente a llama.cpp: el paquete define puertas (`golden`, `compare`, `kl`, `sampling`, `logits`, etc.) que comparan la salida de Loom con llama.cpp sobre el mismo GGUF; es un banco de pruebas para desarrolladores del runtime.
- Chat local de baja latencia en Strix Halo: con 100M de parametros en F16 y una sola peticion concurrente, encaja en escenarios de demostracion y pruebas de humo en el Ryzen AI Max+ 395.
- Generacion de texto acotada en pipelines internos: respuestas cortas (hasta 2.048 tokens) con prompts de hasta 2.048 tokens, adecuado para tareas simples de clasificacion o continuacion de texto en entornos de desarrollo.
- Banco de pruebas de cuantizacion y kernels: las pruebas `kernel_tests` y `kl` permiten medir la fidelidad numerica de los kernels generados frente a implementaciones de referencia y a una ejecucion f32 del mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 100M de parametros en F16 el peso ronda los 200 MB, mas overhead del runtime y del pool de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- Compatibilidad con GPU consumer: no se documenta soporte para GPUs NVIDIA ni para otras AMD distintas de gfx1151.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Ajustes de ejecucion recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete Loom, por lo que la comparativa se limita a caracteristicas del modelo base y del formato de despliegue.

| Modelo / paquete | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| SupraLabs-Supra2-100M-Instruct-loom | 100M | 2.048 tokens | Loom (`.loom` + `model.json`) sobre GGUF F16 | MIT | Borrador; puertas sin re-medir |
| SupraLabs/Supra2-100M-Instruct (base) | 100M | no disponible | GGUF (`Supra2-100M-SFT-F16.gguf`) | MIT | Checkpoint de referencia |
| llama.cpp sobre el mismo GGUF | 100M | no disponible | GGUF | MIT (del modelo) | Referencia usada por las puertas de Loom |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de un commit concreto de loom-port y no los sirven hrx-loom 0.3.0 ni Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna puerta de correccion ni medicion de rendimiento ha sido re-medida en Strix Halo; no hay garantia publicada de equivalencia con llama.cpp.
- Contexto muy limitado: 2.048 tokens por peticion, insuficiente para documentos largos o conversaciones extensas.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Sin tool calling, sin modo thinking, sin decodificacion especulativa, sin vision ni audio.
- Muestreo no determinado: el comportamiento de temperature, top_k, seed y penalizaciones no esta verificado.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el paquete depende de un runtime experimental y de un modelo base cuyas condiciones de entrenamiento y sesgos no se documentan.
- Riesgo de alucinacion: no evaluado; un modelo de 100M tiene capacidad limitada de razonamiento y factualidad.
- Dependencia de hardware concreto: orientado a AMD gfx1151; no se documenta funcionamiento en otras GPUs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/SupraLabs-Supra2-100M-Instruct-loom
- Modelo base: https://huggingface.co/SupraLabs/Supra2-100M-Instruct
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
