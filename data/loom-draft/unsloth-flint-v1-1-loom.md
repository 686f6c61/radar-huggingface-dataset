# loom-draft/unsloth-flint-v1.1-loom

## Resumen

`loom-draft/unsloth-flint-v1.1-loom` es un paquete de despliegue para la plataforma AMD Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` generados automáticamente por `loom-port` a partir del checkpoint GGUF `flint-v1.1-UD-Q4_K_XL.gguf` publicado por Unsloth (`unsloth/flint-v1.1-GGUF`, revisión `3a53d35`), junto con la tarjeta `model.json`, el tokenizador y la configuración del modelo. El objetivo es ejecutar el modelo base de forma nativa sobre GPUs AMD (en concreto Strix Halo, gfx1151) sin pasar por llama.cpp.

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade, con una ventana de contexto de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una concurrencia de una petición simultánea. Es relevante porque representa un intento de portar modelos GGUF al stack ROCm/hrx-system de AMD con generación de kernels automática, aunque se publica como borrador de runtime: la versión estable `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde el commit concreto de `loom-port`.

El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta. La licencia declarada es MIT y el modelo base es `unsloth/flint-v1.1-GGUF`. No se dispone de información sobre la arquitectura interna del modelo Flint v1.1, su número de parámetros ni sus idiomas en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete solo describe el runtime Loom; el modelo base es Flint v1.1, arquitectura no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`flint-v1.1-UD-Q4_K_XL.gguf`) empaquetado como `weights.loom` y programas `.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición simultánea |
| API | Compatible con OpenAI (`/v1/chat/completions`), puerto 8080 por defecto |
| Plataforma objetivo | AMD Strix Halo (gfx1151), ROCm/hrx-system |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo Flint v1.1 en la documentación disponible: no se indica si es un transformer denso, un MoE, un modelo híbrido ni su número de parámetros. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

Lo que sí describe la tarjeta es la arquitectura del paquete de despliegue. `loom-port` (commit `bbb57cca9b`) genera programas `.loom` y kernels a partir del GGUF sin modificar los pesos, compilados contra ROCm/hrx-system (`4804a0259e`). El runtime `loom-serve` ofrece dos opciones relevantes de configuración: `completion_spin_ns=4294967295`, que activa espera activa en CPU mientras hay trabajo en la GPU, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elástica. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json`, `model.json` con bloqueo de hashes sha256 y un `REPORT.md` con la metodología de medición.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, apto para documentos largos en una sola llamada.
- Salida limitada a 4.096 tokens por petición según el preset `max_tokens`.
- Concurrencia de una sola petición: no hay soporte de batching concurrente en esta configuración.
- Tool calling: estado no determinado en la tarjeta (`not determined`).
- Razonamiento / modo thinking: estado no determinado.
- Sampling: estado no determinado (temperatura, top_k, semilla y penalizaciones sin verificar).
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD Strix Halo: el modelo se sirve con `loom-serve` o Lemonade y responde por HTTP en el puerto 8080, lo que permite integrarlo en herramientas de chat sin depender de CUDA ni de llama.cpp.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer información de informes y contratos en una sola petición, siempre que la salida no supere los 4.096 tokens.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, los clientes existentes (SDKs de OpenAI, frameworks de agentes) pueden apuntar a `http://127.0.0.1:8080` cambiando solo la URL base y el nombre de modelo (`RecursiveSI/flint-v1.1`).
- Evaluación de rendimiento del stack ROCm/Loom frente a llama.cpp: el paquete incluye `REPORT.md` y puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, entre otras) pensadas para comparar token a token contra la referencia de llama.cpp sobre el mismo GGUF.
- Inferencia privada en hardware de escritorio: al ejecutarse íntegramente en local sobre una APU Strix Halo, evita enviar datos a servicios en la nube, útil en entornos con requisitos de confidencialidad.
- Base para desarrollo de kernels: los programas `.loom` generados y la configuración `llm_config.json` sirven como punto de partida para quien quiera extender `loom-port` o depurar la generación de kernels para otros modelos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las mediciones de rendimiento en Strix Halo (gfx1151) «no se han vuelto a medir» y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como «not yet re-measured», es decir, sin evidencia registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del GGUF no se indica en la tarjeta (el repo ocupa 0,0 GB porque solo contiene programas y metadatos; los pesos se descargan con `loom-fetch`).
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), con ROCm/hrx-system.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de `amdgpu://` y del runtime hrx-loom.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `bbb57cca9b` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/unsloth-flint-v1.1-loom`).
- Opciones de runtime recomendadas: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Plataforma | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-flint-v1.1-loom` | Paquete Loom sobre GGUF Q4_K_XL | 40.960 tokens | MIT | AMD Strix Halo (gfx1151) | Borrador de runtime |
| `unsloth/flint-v1.1-GGUF` | Checkpoint GGUF original | no disponible | MIT (heredada) | llama.cpp y compatibles | Publicado |
| llama.cpp sobre el mismo GGUF | Runtime de referencia | según configuración | MIT | CPU, CUDA, ROCm, Metal | Estable |

La comparación directa con otros modelos de la misma categoría (mismo tamaño o misma tarea) no está disponible porque no se documentan los parámetros ni el rendimiento del modelo Flint v1.1. La única comparación explícita en la tarjeta es frente a llama.cpp ejecutando el mismo GGUF, y las mediciones correspondientes aún no se han registrado.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra una revisión concreta de ROCm/hrx-system (`4804a0259e`) y no los sirven ni `hrx-loom 0.3.0` publicado ni Lemonade sin compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: todas las puertas de calidad figuran como no re-medidas, por lo que no hay garantía verificada de que la salida coincida con llama.cpp.
- Funcionalidades sin determinar: tool calling, razonamiento, sampling y penalizaciones están marcados como `not determined`; no deben asumirse en producción.
- Concurrencia limitada a una petición simultánea, lo que descarta cargas de trabajo con múltiples usuarios concurrentes.
- Límite de 4.096 tokens de salida por petición, insuficiente para tareas de generación muy larga.
- Plataforma restringida a AMD Strix Halo (gfx1151); no hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- Sin datos de sesgos, alucinación ni cobertura de idiomas: no disponibles.
- Licencia MIT declarada en la tarjeta; conviene verificar que la licencia del modelo base `unsloth/flint-v1.1-GGUF` sea compatible antes de uso comercial.
- El nombre de modelo que espera la API (`RecursiveSI/flint-v1.1`) difiere del ID del repositorio, lo que puede confundir en integraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-flint-v1.1-loom
- Modelo base GGUF: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
