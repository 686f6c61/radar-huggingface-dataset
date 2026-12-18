# loom-draft/ukisai-Swift-Qwen3.8-27B-loom

## Resumen

`loom-draft/ukisai-Swift-Qwen3.8-27B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ukisai/Swift-Qwen3.8-27B-GGUF`, concretamente el fichero `Swift-Qwen3.8-27B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se distribuye con licencia MIT. No es un modelo nuevo ni un fine-tuning: es una portabilidad del checkpoint original a un runtime alternativo orientado a GPUs AMD (ROCm/hrx-system), con foco en el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso, y expone un servidor compatible con la API de OpenAI en `/v1/chat/completions`. Su interes practico es permitir ejecutar el modelo Qwen3.8-27B cuantizado en Q4_K_M sobre hardware AMD sin depender de llama.cpp, con un preset de contexto de 40.960 tokens y 4.096 tokens maximos de salida por peticion. Es, sin embargo, un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia y las mediciones de rendimiento y correccion no estan re-medidas en esta tarjeta.

La relevancia actual es acotada: se trata de un artefacto experimental (107 descargas, 0 likes, repositorio de 0,0 GB) dirigido a desarrolladores que quieran probar la pila Loom sobre Strix Halo, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint `Swift-Qwen3.8-27B`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa `weights.loom` generado desde ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas Loom (`.loom`, `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es `ukisai/Swift-Qwen3.8-27B`, un checkpoint de 27.000 millones de parametros de la familia Qwen3.8, distribuido en GGUF con cuantizacion Q4_K_M. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se especifica si la arquitectura base emplea attention lineal, decodificacion especulativa u otras innovaciones; la tarjeta de Loom indica explicitamente que la decodificacion especulativa "no aplica" en este paquete.

La innovacion tecnica relevante de este artefacto no esta en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system, con kernels generados y un preset de ejecucion (`completion_spin_ns=4294967295` para espera activa de finalizaciones GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado). El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom contra una referencia de llama.cpp sobre el mismo GGUF; en esta tarjeta todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Capacidad de vision: el modelo original la tiene, pero Loom **no** la soporta (entrada de imagen marcada como no soportada).
- Tool calling: estado "not determined" en la tarjeta; existe una puerta `agent` para bucles multi-turno de tool calling, pero sin evidencia registrada.
- Razonamiento / thinking mode: estado "not determined"; existen puertas `reasoning` y `reasoning effort` sin determinar.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible.
- Concurrencia: limitada a 1 peticion simultanea.
- Audio: no aplica.

## Casos de uso

- Evaluacion de la pila Loom sobre Strix Halo: ejecutar el modelo en un APU AMD Ryzen AI Max+ 395 para medir latencia, throughput y correccion frente a llama.cpp antes de adoptar Loom en un proyecto. Es el caso de uso principal del paquete.
- Prototipado de asistentes conversacionales locales: el endpoint OpenAI-style permite conectar clientes existentes (SDKs de OpenAI, interfaces tipo chat) sin cambios de codigo, con contexto de 40.960 tokens para conversaciones largas.
- Procesamiento de documentos extensos en local: con 40.960 tokens de ventana se pueden resumir o consultar informes, contratos o transcripciones de hasta decenas de miles de palabras en una sola peticion, siempre que el hardware AMD soporte el modelo Q4_K_M.
- Investigacion de portabilidad de kernels: el paquete incluye programas `.loom` generados y un `REPORT.md` con el metodo de medicion, util para estudiar como se traduce un GGUF a kernels ROCm y comparar precision (puertas `kl`, `logits`, `compare`).
- Integracion en pipelines de desarrollo con Lemonade: una vez que una release de `hrx-loom` incluya la revision necesaria, el comando `lemonade pull` permite desplegar el modelo como servidor local para pruebas de integracion.
- Banco de pruebas de cuantizacion Q4_K_M: comparar la calidad de Q4_K_M en 27B frente a otras cuantizaciones o runtimes sobre el mismo checkpoint, usando las puertas de correccion como criterio objetivo.
- Despliegue en entornos sin GPU NVIDIA: al estar orientado a ROCm/AMD, cubre escenarios donde no hay CUDA disponible y se quiere evitar la dependencia de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La tarjeta de Loom incluye una seccion "Performance vs llama.cpp" para Strix Halo (gfx1151) pero indica que "the results for this package are not yet re-measured", por lo que no hay cifras de latencia ni throughput. Las puertas de correccion aparecen todas sin medicion registrada:

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de kernels generados vs referencia | no medido |
| `golden` | Tokens greedy y top-5 log-probs vs llama.cpp (1k-32k) | no medido |
| `compare` | Salida greedy token a token vs llama.cpp | no medido |
| `kl` | Distancia de probabilidades next-word vs matematica exacta (f32) | no medido |
| `vision` | Entrada de imagen vs llama.cpp | no medido |
| `consistency` | Salida concurrente vs secuencial | no medido |
| `spec` | Decodificacion especulativa on/off | no medido |
| `agent` | Bucle multi-turno de tool calling vs llama.cpp | no medido |
| `agent_think_off` | Igual con thinking off | no medido |
| `sampling` | Comportamiento de temperature, top_k, seed, penalizaciones | no medido |
| `logits` | Lectura de logits en host vs llama.cpp | no medido |
| `decision` | Respuestas de decision (choice, score, noul) vs llama.cpp | no medido |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es de 27B en Q4_K_M, lo que en la practica implica del orden de 15-18 GB de pesos, mas overhead de contexto; no se confirma en la tarjeta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada del APU. El paquete esta pensado para ROCm/hrx-system.
- GPU recomendadas: no disponibles; la tarjeta solo referencia Strix Halo. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no confirmado; depende de la memoria unificada del APU Strix Halo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull loom-draft/ukisai-Swift-Qwen3.8-27B-loom`). **Advertencia**: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Configuracion de ejecucion recomendada: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este paquete ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/ukisai-Swift-Qwen3.8-27B-loom` | 27B | 40.960 (preset Loom) | Loom (`.loom`, `weights.loom`) desde GGUF Q4_K_M | MIT | Runtime en borrador; solo Strix Halo; sin vision; 1 peticion concurrente |
| `ukisai/Swift-Qwen3.8-27B-GGUF` | 27B | no disponible | GGUF (Q4_K_M) | MIT (heredada) | Checkpoint de origen; ejecutable con llama.cpp y runtimes GGUF habituales |
| `ukisai/Swift-Qwen3.8-27B` (modelo base) | 27B | no disponible | safetensors (presumible) | MIT (heredada) | Modelo original; soporta vision segun la tarjeta de Loom |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- **Runtime en estado de borrador**: los programas provienen de `loom-port` `c78994a957`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit.
- **Sin mediciones de rendimiento ni correccion**: todas las puertas de correccion y la comparativa con llama.cpp en Strix Halo aparecen como "not yet re-measured". No hay evidencia publicada de que la salida coincida con llama.cpp.
- **Vision no soportada**: el modelo original acepta imagenes, pero Loom no; la entrada de imagen esta marcada como no soportada.
- **Tool calling, thinking y muestreo sin determinar**: el estado de estas capacidades es "not determined"; no se recomienda asumir que funcionan en produccion.
- **Concurrencia limitada a 1 peticion**: no apto para cargas con multiples usuarios simultaneos.
- **Salida maxima de 4.096 tokens** por peticion segun el preset.
- **Idiomas no disponibles**: no se especifica la cobertura linguistica del checkpoint.
- **Licencia MIT**: permisiva para uso comercial, pero se hereda del checkpoint base; conviene verificar los terminos del modelo original `ukisai/Swift-Qwen3.8-27B` y de Qwen3.8.
- **Riesgo de alucinacion y sesgos**: no documentados en la informacion proporcionada; al tratarse de un modelo de lenguaje de 27B cabe esperar el comportamiento habitual de la familia, pero no hay datos especificos.
- **Hardware muy especifico**: orientado a AMD Strix Halo (gfx1151) y ROCm; no hay soporte documentado para NVIDIA u otras GPUs.
- **Repositorio de 0,0 GB y 107 descargas**: artefacto experimental con adopcion minima; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ukisai-Swift-Qwen3.8-27B-loom
- Checkpoint base: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
