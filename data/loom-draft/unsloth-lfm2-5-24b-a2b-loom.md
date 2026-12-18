# loom-draft/unsloth-LFM2.5-24B-A2B-loom

## Resumen

`loom-draft/unsloth-LFM2.5-24B-A2B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/LFM2.5-24B-A2B-GGUF`, concretamente la variante `LFM2.5-24B-A2B-UD-Q4_K_XL.gguf`. El modelo subyacente es LFM2.5-24B-A2B de Liquid AI, un modelo de arquitectura Mixture-of-Experts (MoE) con 24.000 millones de parametros totales y aproximadamente 2.000 millones activos por token, segun la nomenclatura A2B. El paquete ha sido producido por el autor `loom-draft` mediante la herramienta `loom-port`, sin intervencion de un LLM en el proceso de generacion.

El objetivo de este repositorio no es distribuir un modelo nuevo, sino ofrecer una via de ejecucion del GGUF original sobre GPU AMD (en concreto el SoC Ryzen AI Max+ 395 "Strix Halo", gfx1151) usando el runtime Loom/ROCm. Es relevante porque permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sin depender de llama.cpp, y porque documenta de forma explicita el estado de validacion de cada capacidad.

Se trata de un borrador ("Draft runtime"): los programas generados corresponden a un commit concreto de `loom-port` y requieren una version de `hrx-loom` posterior a la publicada (0.3.0), por lo que Lemonade y la version publicada de `hrx-loom` no pueden servirlos todavia. Ademas, las mediciones de rendimiento y las puertas de correccion sobre Strix Halo no se han vuelto a medir en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), segun la nomenclatura del modelo base LFM2.5-24B-A2B; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 24B (segun nombre del modelo base) |
| Parametros activos | 2B aproximados (sufijo A2B del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0,0 GB (no incluye los pesos; se descargan con `loom-fetch`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | unsloth/LFM2.5-24B-A2B-GGUF @ `aacc778` |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura interna del modelo base; solo hereda la del checkpoint `unsloth/LFM2.5-24B-A2B-GGUF`, que por su nombre corresponde a un modelo MoE de Liquid AI con 24B de parametros totales y unos 2B activos por token. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo original.

Lo que si documenta la tarjeta es la capa de ejecucion: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin modificar, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports del runtime. El paquete incluye `model.json` y `model.json.lock` con hashes sha256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de las puertas de correccion, y `REPORT.md` con la metodologia. La ejecucion usa `--pool_backing=fixed` (reserva fija del pool de memoria) y, en las mediciones de rendimiento, `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU).

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre Strix Halo: desplegar el modelo en un Ryzen AI Max+ 395 con `loom-serve` y exponer un endpoint `/v1/chat/completions` compatible con OpenAI, util para prototipos en equipos sin GPU NVIDIA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir o extraer informacion de documentos tecnicos de decenas de miles de tokens en una sola pasada, siempre que la longitud de salida no supere los 4.096 tokens.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, etc.) disenadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace adecuado para validar la fidelidad numerica de un runtime alternativo.
- Integracion en Lemonade: una vez que una version de `hrx-loom` incluya el commit requerido, el modelo puede descargarse e invocarse con `lemonade pull loom-draft/unsloth-LFM2.5-24B-A2B-loom`, integrándose en el flujo de trabajo de esa plataforma.
- Inferencia con cuantizacion Q4_K_XL en memoria unificada: el formato UD-Q4_K_XL reduce el peso del modelo respecto a FP16, lo que lo hace viable en sistemas con memoria compartida CPU/GPU como Strix Halo.
- Banco de pruebas para desarrollo de kernels: los programas `.loom` generados y las puertas `kernel_tests` permiten validar kernels contra implementaciones de referencia, util para desarrolladores del runtime ROCm/hrx-system.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento y de las puertas de correccion sobre Strix Halo (gfx1151) "no se han vuelto a medir" en este paquete. Las puertas listadas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen todas como "not yet re-measured", por lo que no hay evidencia registrada de su cumplimiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 24B de parametros en cuantizacion Q4_K_XL, el peso ronda los 12-14 GB, pero la tarjeta no publica una cifra de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No se mencionan otras GPU.
- Compatibilidad con GPU consumer: no disponible; el paquete esta generado especificamente para el backend ROCm/hrx-system en AMD.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`, aunque se requiere compilar desde el commit `c78994a957` de `loom-port`), o Lemonade (`lemonade pull loom-draft/unsloth-LFM2.5-24B-A2B-loom`), con la salvedad de que la version publicada de `hrx-loom` (0.3.0) y Lemonade todavia no pueden servir estos programas.
- Opciones de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a realizar para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-LFM2.5-24B-A2B-loom` | 24B totales / ~2B activos (MoE) | 40.960 tokens | Loom (`.loom` + GGUF base) | MIT | Paquete de ejecucion para Strix Halo; runtime en borrador |
| `unsloth/LFM2.5-24B-A2B-GGUF` | 24B totales / ~2B activos (MoE) | no disponible | GGUF | MIT (heredada) | Checkpoint fuente sin modificar; ejecutable con llama.cpp |
| LFM2.5-24B-A2B (Liquid AI) | 24B totales / ~2B activos (MoE) | no disponible | no disponible | MIT (segun el paquete) | Modelo original; detalles no disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit concreto de `loom-port` y no son servibles con `hrx-loom` 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones recientes: todas las puertas de correccion y las cifras de rendimiento sobre Strix Halo aparecen como "not yet re-measured", por lo que no hay evidencia publicada de fidelidad numerica ni de velocidad.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado adicional.
- Salida maxima de 4.096 tokens: limita tareas de generacion larga aunque el contexto de entrada sea de 40.960 tokens.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Sin datos de sesgos ni de riesgo de alucinacion en la informacion proporcionada; al ser un modelo de 24B con 2B activos, conviene validar sus respuestas en dominios criticos.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint base y del runtime ROCm/hrx-system, que deben verificarse por separado.
- El repositorio no contiene los pesos (tamano 0,0 GB); es necesario descargarlos con `loom-fetch` desde el checkpoint base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-LFM2.5-24B-A2B-loom
- Checkpoint base: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
