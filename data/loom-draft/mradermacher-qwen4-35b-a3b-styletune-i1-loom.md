# loom-draft/mradermacher-Qwen4-35B-A3B-StyleTune-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen4-35B-A3B-StyleTune-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen4-35B-A3B-StyleTune.i1-Q4_K_M.gguf` del repositorio `mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF`. Lo publica la organizacion `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un GGUF ya existente al runtime Loom de ROCm (`ROCm/hrx-system`) para su ejecucion sobre GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE y 3B de parametros activos (segun la nomenclatura `35B-A3B`), cuantizado en Q4_K_M. La generacion se realizo con la herramienta `loom-port` (commit `c78994a957`) sin LLM en el bucle, y el paquete expone una API compatible con OpenAI en `/v1/chat/completions` a traves de `loom-serve`.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de 35B en hardware AMD de consumo o semiprofesional sin depender de llama.cpp, con un contexto declarado de 40.960 tokens por peticion. No obstante, se trata de un runtime en estado de borrador: los programas no son servibles con `hrx-loom` 0.3.0 ni con Lemonade en su version publicada, y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir para esta GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura `35B-A3B`; detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del checkpoint) |
| Parametros activos | 3B (segun el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye `weights.loom` generado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y `.loom` (`weights.loom`, `program/*.loom`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | Loom / `hrx-loom` sobre ROCm (`ROCm/hrx-system`) |
| Entrada de imagen | No soportada por Loom (el modelo original si la tiene) |

## Arquitectura y entrenamiento

El checkpoint de origen es un Qwen4 con arquitectura de mezcla de expertos de 35B parametros totales y 3B activos, cuantizado en Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste de estilo; el sufijo `StyleTune` sugiere un ajuste orientado a estilo de respuesta, pero no hay datos publicados en la informacion disponible. Tampoco se detalla el mecanismo de atencion ni innovaciones tecnicas del modelo base.

Lo que si documenta la tarjeta es la capa de portabilidad: `loom-port` traduce el GGUF a programas `.loom` y un fichero `weights.loom`, junto con `tokenizer.json` y `llm_config.json`. El paquete fija las versiones de los ficheros fuente mediante SHA-256 en `model.json.lock`, que `loom-fetch` verifica. El paquete se genero contra `ROCm/hrx-system` en el commit `4804a0259e` con backports del runtime de `loom-port`, lo que implica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia. La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones extensas.
- Salida limitada a 4.096 tokens por peticion segun el preset.
- Tool calling: estado no determinado en la tarjeta.
- Razonamiento / modo thinking: estado no determinado; la tarjeta menciona el concepto pero no confirma soporte.
- Esfuerzo de razonamiento: estado no determinado.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado no determinado.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: no aplica.
- Multilingue: no disponible; no se declaran idiomas en la informacion del repositorio.
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Asistente conversacional local sobre GPU AMD: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, por lo que puede conectarse a cualquier cliente compatible con OpenAI para prototipos de chat en local sin salida a la nube.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre contratos, informes o articulos de decenas de miles de palabras en una sola pasada.
- Evaluacion de cuantizacion Q4_K_M en hardware Strix Halo: el paquete esta pensado para medir el rendimiento de un MoE de 35B en la APU Ryzen AI Max+ 395 frente a llama.cpp, util para decidir la plataforma de despliegue en equipos compactos.
- Generacion de codigo asistida en estaciones de trabajo AMD: un MoE de 35B con 3B activos reduce el coste por token frente a un modelo denso del mismo tamano, lo que lo hace viable para autocompletado y explicacion de codigo en local.
- Integracion en pipelines de desarrollo con API OpenAI: al respetar el esquema `/v1/chat/completions`, puede sustituir a un endpoint remoto en herramientas que ya hablan ese protocolo, siempre que se acepte la limitacion de una peticion concurrente.
- Experimentacion con el runtime Loom: el paquete incluye `REPORT.md`, `info.json` y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`), lo que lo convierte en un banco de pruebas para validar la fidelidad numerica del port frente a llama.cpp.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion interna, sujeta a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada para esta GPU. Una puerta sin ejecucion registrada no constituye evidencia.

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | No re-medido |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp sobre el mismo GGUF | No re-medido |
| `compare` | Salida greedy frente a llama.cpp, token a token | No re-medido |
| `kl` | Distancia de las probabilidades de siguiente palabra frente a la matematica exacta del modelo | No re-medido |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | No re-medido |
| `consistency` | Peticiones concurrentes frente a ejecuciones aisladas | No re-medido |
| `spec` | Decodificacion especulativa activada frente a desactivada | No re-medido |
| `agent` | Bucle multi-turno de tool calling frente a llama.cpp | No re-medido |
| `sampling` | Comportamiento de temperatura, top_k y semilla | No re-medido |
| `logits` | Lectura de logits en host (`llm.logits` activado) | No re-medido |
| `decision` | Respuestas de decision (choice, score, noul) frente a llama.cpp | No re-medido |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B parametros en Q4_K_M, el peso de los tensores ronda los 20 GB, a lo que hay que sumar la cache KV para 40.960 tokens de contexto; el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), la unica plataforma referenciada en la tarjeta.
- Compatibilidad con GPU de consumo: el paquete esta orientado a una APU con memoria unificada; no se documenta soporte para RTX 4090, A100, H100 ni otras GPUs.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/mradermacher-Qwen4-35B-A3B-StyleTune-i1-loom`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir para esta GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y las puertas de correccion frente a llama.cpp estan sin medir en Strix Halo.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen4-35B-A3B-StyleTune-i1-loom` | 35B totales / 3B activos | 40.960 tokens | MIT | Paquete Loom en borrador, sin mediciones |
| `mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF` | 35B totales / 3B activos | No disponible | No disponible | Checkpoint GGUF de origen |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` en el commit `c78994a957` y no son servibles con `hrx-loom` 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Ausencia total de evidencia de correccion: ninguna de las once puertas de la tarjeta tiene ejecucion registrada para Strix Halo, por lo que no hay garantia medida de que la salida coincida con llama.cpp.
- Rendimiento sin medir: no hay cifras de latencia ni throughput frente a llama.cpp en esta GPU.
- Capacidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Sin vision: el runtime Loom no soporta entrada de imagen, aunque el modelo original si la admite.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Salida acotada a 4.096 tokens por peticion, insuficiente para generaciones muy largas.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue ni sobre sesgos linguisticos.
- Riesgo de alucinacion: no evaluado; no hay datos de benchmarks ni de fases de alineacion del modelo base.
- Licencia MIT en el paquete, pero las condiciones del modelo base y del ajuste `StyleTune` no se detallan en la informacion disponible; conviene verificar antes de un uso comercial en produccion.
- Dependencia de versiones fijadas por SHA-256 en `model.json.lock`: cualquier cambio de runtime puede invalidar el paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen4-35B-A3B-StyleTune-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
