# loom-draft/lmstudio-community-gemma-4-E4B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-E4B-it-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `lmstudio-community/gemma-4-E4B-it-GGUF`, concretamente del archivo `gemma-4-E4B-it-Q4_K_M.gguf`. Lo publica el autor `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar los pesos de Gemma 4 E4B (variante instruct, cuantizacion Q4_K_M) al runtime Loom de ROCm/hrx-system para su ejecucion sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genero con la herramienta `loom-port` (commit `40c6eb6cf9`), compilada contra ROCm/hrx-system `4804a0259e`, y expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`) mediante `loom-serve`. Se trata de un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correccion sobre Strix Halo no se han vuelto a medir.

Su relevancia es acotada pero tecnica: documenta el estado de un port de inferencia alternativo a llama.cpp para hardware AMD, con contexto declarado de 40.960 tokens por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. La licencia declarada del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un port de inferencia; la arquitectura subyacente corresponde al checkpoint Gemma 4 E4B, no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`gemma-4-E4B-it-Q4_K_M.gguf`); paquete Loom (`program/*.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md`) |
| Modelo base | `lmstudio-community/gemma-4-E4B-it-GGUF` @ `99210a7` |
| Runtime | Loom (`loom-serve`, hrx-loom 0.3.0) sobre ROCm/hrx-system |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es un port generado automaticamente con `loom-port` a partir de un GGUF ya existente, sin intervencion de un LLM en el bucle de generacion. Los programas `.loom` y el archivo `weights.loom` se derivan del checkpoint `gemma-4-E4B-it-Q4_K_M.gguf` fijado por sha256 en `model.json.lock`, y `loom-fetch` verifica esa integridad durante la descarga. La configuracion de generacion se documenta en `llm_config.json` y las mediciones y evidencias de las puertas de correccion en `info.json` y `REPORT.md`.

La model card no describe la arquitectura interna del modelo Gemma 4 E4B (tipo de transformer, mecanismos de atencion, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). Lo unico relevante a nivel de runtime es que Loom no soporta entrada de imagen ni audio, aunque el modelo original si las tiene, y que las capacidades de tool calling, razonamiento y muestreo figuran como "not determined" en la tabla de caracteristicas. Tampoco se aplican decodificacion especulativa ni "reasoning effort".

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Concurrencia limitada a 1 peticion simultanea.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom (el modelo original si la tiene).
- Entrada y salida de audio: no soportada por Loom (el modelo original si la tiene).
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Evaluacion de runtimes alternativos en hardware AMD: el paquete sirve para comparar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF, usando las puertas `golden`, `compare` y `kl` de `loom-benchmark`. Es el caso de uso principal declarado por el autor.
- Prototipado local en Strix Halo: con 40.960 tokens de contexto y una unica peticion concurrente, encaja en escenarios de un solo usuario que ejecuta un asistente conversacional sobre un Ryzen AI Max+ 395 sin GPU discreta.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir o extraer informacion de documentos de decenas de miles de tokens en una sola pasada, siempre que la salida no supere los 4.096 tokens.
- Integracion en pipelines existentes compatibles con OpenAI: al exponer `/v1/chat/completions` en `http://127.0.0.1:8080`, cualquier cliente que hable el protocolo de OpenAI puede apuntar al servidor local sin cambios de codigo.
- Banco de pruebas de inferencia cuantizada: la cuantizacion Q4_K_M y las puertas de correccion permiten estudiar la deriva numerica respecto a una ejecucion f32 del mismo GGUF en documentos de 1-2k tokens.
- Validacion de portabilidad de pesos: util para ingenieros que quieran verificar el flujo `loom-fetch` + `loom-serve` con verificacion sha256 de los archivos fuente antes de portar checkpoints propios.
- Docencia y experimentacion con runtimes de inferencia: el paquete documenta de forma reproducible el proceso de generacion de programas (commit de `loom-port`, version de hrx-system, esquema de tarjeta `loom-card/3`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. Una puerta sin ejecucion registrada no constituye evidencia.

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | no medida |
| `golden` | Referencia de llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs | no medida |
| `compare` | Salida greedy frente a llama.cpp, token a token | no medida |
| `kl` | Distancia de las probabilidades de siguiente palabra respecto a la matematica exacta del modelo (ejecucion f32) | no medida |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | no medida |
| `consistency` | Peticiones concurrentes frente a peticiones aisladas | no medida |
| `spec` | Decodificacion especulativa activada frente a desactivada | no medida |
| `agent` | Bucle multi-turno de tool calling | no medida |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | no medida |
| `sampling` | Comportamiento de temperature, top_k, seed y penalizaciones | no medida |
| `logits` | Lectura de logits en host (`llm.logits` activado) | no medida |
| `decision` | Respuestas de decision (choice, score, noul probabilities) frente a llama.cpp | no medida |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete esta orientado a memoria unificada de APU (Strix Halo), no a VRAM discreta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la etiqueta `strix-halo` y la seccion de rendimiento de la model card.
- Compatibilidad con GPU consumer: no disponible; el runtime Loom depende de ROCm/hrx-system y del backend `amdgpu://`, por lo que no se documenta soporte para GPUs NVIDIA ni para GPUs AMD consumer discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-4-E4B-it-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables. Como referencia estructural, el unico punto de comparacion mencionado es llama.cpp, empleado como referencia de correccion (`golden`, `compare`, `kl`) y de rendimiento, pero sin cifras publicadas para este paquete.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-E4B-it-loom` | no disponible | 40.960 tokens | no medido | MIT | Hugging Face (paquete Loom) |
| `lmstudio-community/gemma-4-E4B-it-GGUF` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| llama.cpp sobre el mismo GGUF | no disponible | no disponible | referencia sin cifras publicadas | no disponible | no disponible |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Ausencia total de evidencia de correccion: ninguna de las doce puertas de correccion tiene ejecucion registrada en Strix Halo, por lo que no hay garantia medida de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput publicados para este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta su uso como servidor multiusuario.
- Limite de 4.096 tokens de salida por peticion, que puede resultar insuficiente para tareas de generacion larga.
- Sin soporte de imagen ni audio en Loom, aunque el modelo original si los tiene; no se puede aprovechar la multimodalidad del checkpoint.
- Tool calling, razonamiento y muestreo figuran como "not determined": no hay confirmacion de que funcionen correctamente en este runtime.
- Sin decodificacion especulativa ni control de esfuerzo de razonamiento.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; no hay datos de evaluacion de sesgo ni de tasas de alucinacion.
- Idiomas soportados no documentados en el paquete.
- Dependencia de una cadena de herramientas muy especifica (ROCm/hrx-system, `loom-port`, `loom-fetch`, `loom-serve`) y de compilacion manual desde un commit concreto, lo que complica la reproducibilidad en produccion.
- La licencia MIT declarada corresponde al paquete; no se documenta la licencia del checkpoint base en la informacion proporcionada, por lo que conviene verificarla antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano declarado de 0,0 GB, lo que sugiere metadatos incompletos o un paquete no verificado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-E4B-it-loom
- Modelo base (GGUF): https://huggingface.co/lmstudio-community/gemma-4-E4B-it-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
