# loom-draft/tobil-qmd-query-expansion-1.7B-loom

## Resumen

`loom-draft/tobil-qmd-query-expansion-1.7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `tobil/qmd-query-expansion-1.7B-gguf`, concretamente la cuantizacion `q4_k_m`. Lo publica la organizacion `loom-draft` y se genera con la herramienta `loom-port`, sin intervencion de un LLM en el proceso. El objetivo del modelo base es la expansion de consultas (query expansion) en el contexto de QMD, una tarea de recuperacion de informacion en la que se reformula una consulta del usuario en variantes mas ricas para mejorar la recuperacion documental.

El modelo tiene 1.700 millones de parametros, lo que lo situa en la gama pequena y apta para ejecucion en hardware de consumo o en APUs con memoria unificada como AMD Strix Halo. Esta ficha se centra en la variante Loom, que no modifica los pesos: empaqueta el GGUF original con kernels y un runtime especifico para ROCm/hrx-system, con una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia actual es limitada pero especifica: es un ejemplo temprano de empaquetado de modelos GGUF para el ecosistema Loom sobre GPUs AMD, con soporte de contexto de 40.960 tokens por peticion y una unica peticion concurrente. El paquete se marca explicitamente como "draft runtime", por lo que no es un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 1.7B, familia Qwen3 segun el identificador de ejemplo `Qwen3-1.7B`) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF `q4_k_m`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el dataset de entrenamiento ni el proceso de alineacion del modelo base `tobil/qmd-query-expansion-1.7B-gguf`. El identificador de ejemplo en la documentacion (`Qwen3-1.7B`) sugiere que el modelo base deriva de la familia Qwen3, pero no se confirma en la informacion proporcionada.

Lo que si se documenta es el proceso de conversion a Loom: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF original sin modificarlo, compilados contra ROCm/hrx-system (commit `cffb8e5e85`) con backports de runtime. El paquete no incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa no es aplicable. El runtime expone una API compatible con OpenAI y emplea espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de asignacion fija (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto orientada a expansion de consultas (query expansion) para recuperacion de informacion.
- API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (valor `max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Decodificacion especulativa: no aplica.
- Capacidades multilingues: no disponible.

## Casos de uso

- Expansion de consultas en motores de busqueda: el modelo recibe una consulta corta del usuario y genera variantes reformuladas que se envian a un indice documental para mejorar el recall. Su tamano de 1.7B permite latencias bajas en este paso intermedio.
- Reescritura de consultas en pipelines RAG: antes de la recuperacion vectorial, el modelo amplia la consulta con sinonimos y terminos relacionados; el contexto de 40.960 tokens permite incluir historial conversacional o fragmentos de documentos previos.
- Servicio local en APUs AMD Strix Halo: el paquete Loom esta disenado para ejecutarse en GPUs AMD con memoria unificada mediante `loom-serve`, lo que lo hace adecuado para despliegues en el borde o en estaciones de trabajo sin GPU dedicada.
- Prototipado con API compatible con OpenAI: al exponer `/v1/chat/completions`, se puede integrar en aplicaciones existentes que ya consumen esa interfaz sin cambiar el codigo cliente.
- Evaluacion comparativa de runtimes: el paquete incluye una metodologia de benchmark frente a llama.cpp ROCm, por lo que sirve para medir el rendimiento de Loom frente a llama.cpp en el mismo GGUF y hardware.
- Generacion de variantes de busqueda en comercio electronico o catalogos: el modelo puede reformular consultas ambiguas de productos en terminos mas especificos antes de consultar el catalogo.
- Filtrado y normalizacion de consultas en entornos con requisitos de privacidad: al ejecutarse localmente con licencia MIT, no requiere enviar consultas a servicios externos.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) en runners AMD DevLab Dispatch Strix Halo a 85 W, pero todos los valores de la tabla aparecen como no medidos (`—`) o no aplicables (`n/a`). No se han publicado resultados numericos de benchmarks en la informacion disponible.

La metodologia si esta documentada: misma GGUF, mismo runner, mismos prompts, Loom con espera activa, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajustes en ninguno de los dos motores, y margen considerado empate dentro de +-3 %. La medicion se realizo el 2026-12-20 en un runner X2-LA03-S03-D05 con Linux y `loom-serve` del commit `85a695125d`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 1.7B en Q4_K_M se situa en torno a 1-1,5 GB de pesos, mas el overhead del contexto, pero la informacion proporcionada no lo confirma.
- GPU recomendadas: AMD Strix Halo (memoria unificada), unico hardware documentado en los benchmarks.
- Cabe en GPU de consumo: no disponible; el paquete esta orientado a ROCm/hrx-system y no se documenta soporte para GPUs NVIDIA ni para CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/tobil-qmd-query-expansion-1.7B-loom`). La version publicada hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput: no disponibles (la tabla de rendimiento no contiene valores medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/tobil-qmd-query-expansion-1.7B-loom` | 1.7B | 40.960 | Loom (GGUF empaquetado) | MIT | Runtime draft para AMD Strix Halo |
| `tobil/qmd-query-expansion-1.7B-gguf` | 1.7B | no disponible | GGUF | no disponible | Modelo base sin empaquetar |
| Qwen3-1.7B | 1.7B | no disponible | safetensors / GGUF | no disponible | Familia sugerida por el identificador de ejemplo |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port` `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay validacion publicada de la fidelidad de los kernels generados frente a llama.cpp.
- Benchmarks sin medir: la tabla de rendimiento frente a llama.cpp no contiene valores, solo la metodologia.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling y modo de razonamiento sin determinar.
- Idiomas soportados no disponibles; el modelo base esta orientado a expansion de consultas, no a generacion generalista.
- Sin soporte documentado de vision ni audio.
- Licencia MIT: permite uso comercial, pero el modelo base `tobil/qmd-query-expansion-1.7B-gguf` no tiene licencia documentada en la informacion disponible, por lo que conviene verificar sus terminos antes de un uso comercial.
- Repositorio de 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos no estan alojados en este repositorio o que el tamano reportado no es fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/tobil-qmd-query-expansion-1.7B-loom
- Modelo base: https://huggingface.co/tobil/qmd-query-expansion-1.7B-gguf
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50648819877
