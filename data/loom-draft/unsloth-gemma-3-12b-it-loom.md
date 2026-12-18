# loom-draft/unsloth-gemma-3-12b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-12b-it-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto `ROCm/hrx-system`) que empaqueta el checkpoint GGUF `gemma-3-12b-it-UD-Q4_K_XL.gguf` de Unsloth, derivado a su vez de Gemma 3 12B Instruct de Google. No es un modelo nuevo ni un fine-tune: es una traduccion del GGUF a programas `.loom` y una tarjeta `model.json` generadas con la herramienta `loom-port`, pensadas para ejecutarse sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interes practico esta en que permite servir Gemma 3 12B Instruct cuantizado en Q4_K_XL sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), sin pasar por llama.cpp. El paquete expone 40.960 tokens de contexto por peticion, un maximo de 4.096 tokens de salida y una concurrencia de 1 peticion simultanea.

Es un artefacto en estado de borrador ("Draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y las medidas de rendimiento y las puertas de correccion sobre Strix Halo figuran como "not yet re-measured". Su utilidad hoy es experimental, para evaluar el ecosistema Loom, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 12B Instruct, checkpoint GGUF de Unsloth); empaquetado como programas Loom (`.loom`) |
| Parametros totales | 12B (segun el checkpoint base `gemma-3-12b-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion del paquete |
| Licencia | MIT (declarada en la tarjeta del paquete) |
| Formato de pesos | GGUF de origen (`gemma-3-12b-it-UD-Q4_K_XL.gguf`), empaquetado como `weights.loom` y `program/*.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Version del esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957`, contra `ROCm/hrx-system` `4804a0259e` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `gemma-3-12b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-12b-it-GGUF` en la revision `d15e4c7` y genera, con `loom-port` (sin LLM en el bucle), programas `.loom` y kernels que ejecutan el modelo sobre el runtime Loom de ROCm. La arquitectura subyacente es la de Gemma 3 12B Instruct: un transformer denso de 12.000 millones de parametros. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no se documentan en la informacion proporcionada.

Los ficheros del paquete incluyen `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida. El paquete esta construido contra una revision concreta de `hrx-system` con backports del runtime de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no lo sirven, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no aplicable en este paquete.
- Razonamiento / modo thinking: no aplicable en este paquete.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original de Gemma 3 si la admite.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Evaluacion del runtime Loom en hardware AMD: sirve para medir la viabilidad de ejecutar Gemma 3 12B cuantizado en Q4_K_XL sobre Strix Halo (gfx1151) mediante `loom-serve` y comparar frente a llama.cpp, una vez se publiquen las medidas pendientes.
- Prototipos de chat local con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (por ejemplo, scripts con `curl` o SDK compatibles con OpenAI) apuntando a `http://127.0.0.1:8080` sin reescribir integraciones.
- Pruebas de integracion con Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/unsloth-gemma-3-12b-it-loom`, util para validar el flujo de distribucion de paquetes Loom, aunque la ejecucion requiere el `loom-serve` compilado desde el commit indicado.
- Analisis de documentos de hasta 40.960 tokens: el contexto por peticion permite pasar articulos, informes o ficheros de codigo largos en una sola consulta, siempre que la latencia sea aceptable con concurrencia 1.
- Generacion de respuestas de hasta 4.096 tokens: adecuado para resumenes extensos, redaccion de informes o explicaciones largas en un unico turno.
- Banco de pruebas de correccion frente a llama.cpp: el paquete define puertas (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) que permiten validar la fidelidad numerica de los kernels generados respecto a la referencia de llama.cpp sobre el mismo GGUF.
- Desarrollo de kernels y backends ROCm: los programas `.loom` generados y el `REPORT.md` sirven como material de partida para quien trabaje en `hrx-system` o en `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF de 12B en cuantizacion UD-Q4_K_XL, lo que en la practica ronda los 7-8 GB de pesos, mas overhead del runtime y del pool de memoria (el paquete recomienda `--pool_backing=fixed`, que reserva el pool por adelantado).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el dispositivo `amdgpu://`.
- Cabe en GPU de consumo: no hay datos confirmados para este paquete; el perfil de memoria de un 12B en Q4_K_XL es compatible con GPUs de 12-16 GB, pero no se ha medido en Loom.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade como cliente de descarga. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las medidas de la tarjeta) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las medidas en Strix Halo estan pendientes de repetir.

## Comparativa con modelos similares

| Aspecto | `loom-draft/unsloth-gemma-3-12b-it-loom` | `unsloth/gemma-3-12b-it-GGUF` | Gemma 3 12B Instruct (original) |
|---|---|---|---|
| Naturaleza | Paquete Loom (programas `.loom` + `model.json`) | Checkpoint GGUF para llama.cpp y derivados | Modelo base de Google |
| Parametros | 12B | 12B | 12B |
| Contexto | 40.960 tokens por peticion | Segun runtime (no disponible aqui) | No disponible en la informacion |
| Cuantizacion | UD-Q4_K_XL | Multiples variantes GGUF | Pesos originales |
| Hardware objetivo | AMD (Strix Halo, gfx1151) via Loom | CPU/GPU con llama.cpp | GPUs TPU/GPU |
| Tool calling / thinking | No aplicable | Depende del runtime | Si (en el modelo original) |
| Vision | No soportada por Loom | Depende del runtime | Si |
| Licencia | MIT (segun la tarjeta del paquete) | Ver la del repo de Unsloth | Ver la licencia de Gemma |
| Estado | Borrador, medidas pendientes | Publicado | Publicado |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hace falta compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas de la tarjeta figuran como "not yet re-measured"; no hay pruebas registradas de fidelidad frente a llama.cpp ni de estabilidad.
- Sin medidas de rendimiento: no hay latencia ni throughput publicados para Strix Halo.
- Concurrencia 1: no apto para cargas con multiples usuarios simultaneos.
- Sin tool calling, sin modo thinking, sin decodificacion especulativa y sin entrada de imagen (aunque el modelo base si soporta vision).
- Muestreo no determinado: el comportamiento de temperature, top_k, seed y penalizaciones no esta verificado.
- Tamano del repo reportado como 0.0 GB en Hugging Face, lo que no refleja el contenido real; conviene verificar los ficheros antes de desplegar.
- Licencia: la tarjeta declara MIT para el paquete, pero el modelo base Gemma 3 tiene su propia licencia que debe revisarse antes de uso comercial; el paquete no sustituye esas condiciones.
- Idiomas soportados no documentados en el paquete.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas para este empaquetado; son los del modelo base Gemma 3 12B Instruct.
- El ajuste `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU, lo que puede afectar a despliegues con otros procesos en la misma maquina.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-12b-it-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-3-12b-it-GGUF (revision `d15e4c7`)
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system (revision `4804a0259e`)
- Generador loom-port: https://github.com/loom-fun/loom-port (commit `c78994a9570a94d0da032681a66503a79bf138f7`)
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
