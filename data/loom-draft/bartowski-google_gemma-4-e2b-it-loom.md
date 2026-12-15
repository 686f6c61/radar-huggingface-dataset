# loom-draft/bartowski-google_gemma-4-E2B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-E2B-it-loom` es un paquete de ejecucion (formato `.loom`) generado a partir del checkpoint GGUF `google_gemma-4-E2B-it-Q4_K_M.gguf` de bartowski, correspondiente al modelo Google Gemma 4 E2B en version instruct y cuantizado en Q4_K_M. El paquete no contiene pesos propios: incluye programas Loom generados por `loom-port`, el tokenizador, la configuracion (`llm_config.json`) y una tarjeta `model.json` que describe el preset de despliegue.

El objetivo es habilitar la inferencia del modelo sobre GPUs AMD mediante el runtime `loom-serve` (parte de `hrx-system`, bajo el paraguas de ROCm), con una API compatible con OpenAI en `/v1/chat/completions`. Se trata de un artefacto experimental y en estado de borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.

Su relevancia es acotada pero tecnica: sirve como banco de pruebas para el ecosistema Loom en hardware AMD (concretamente Strix Halo, gfx1151) y documenta de forma explicita el estado de las puertas de correccion frente a llama.cpp. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere un artefacto incompleto o recien publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

Otros parametros del preset Loom:

| Parametro | Valor |
|---|---|
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Dispositivo objetivo | `amdgpu://` (Strix Halo, gfx1151) |
| Backing de memoria | `--pool_backing=fixed` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no se indica numero de parametros, composicion del dataset, tokens de entrenamiento ni si hubo RLHF o DPO. Lo unico documentado es el origen del checkpoint: `google_gemma-4-E2B-it-Q4_K_M.gguf`, publicado por bartowski en el repositorio `bartowski/google_gemma-4-E2B-it-GGUF` en el commit `81012ba`.

El paquete Loom se genera con `loom-port` (commit `40c6eb6cf9`), compilado contra `ROCm/hrx-system` (`4804a0259e`) con backports del runtime. La generacion es puramente mecanica ("the generator alone, no LLM in the loop"): no hay fine-tuning ni modificacion de pesos; se traduce el grafo de inferencia del GGUF a programas `.loom`. El paquete incluye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` y `model.json` con su fichero de bloqueo (`model.json.lock`) para verificar los sha256 de los ficheros fuente.

Las capacidades multimodales del modelo original (imagen y audio) no estan soportadas por el runtime Loom, segun la tabla de caracteristicas de la model card.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (limite del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined".
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo original si la tiene).
- Entrada y salida de audio: no soportada por Loom (el modelo original si la tiene).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion del runtime Loom en AMD: el paquete sirve para medir el rendimiento y la correccion de `loom-serve` sobre Strix Halo (gfx1151) frente a llama.cpp, usando las puertas de `loom-benchmark` (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`). Es adecuado porque expone de forma explicita el estado de cada puerta y permite reproducir las mediciones con `REPORT.md`.
- Chat local en equipos con APU AMD Ryzen AI Max+ 395: el modelo cuantizado en Q4_K_M y el preset con `--pool_backing=fixed` permiten levantar un endpoint compatible con OpenAI en un unico equipo con memoria unificada, con un contexto de 40.960 tokens.
- Prototipado de integraciones OpenAI-compatible: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (por ejemplo, un SDK de OpenAI) al endpoint local cambiando unicamente la URL base, sin reescribir la capa de cliente.
- Pruebas de regresion de kernels generados: los tests `kernel_tests` comparan los kernels `.loom` generados contra implementaciones de referencia, lo que permite validar cambios en `loom-port` antes de publicar paquetes.
- Comparacion de fidelidad numerica frente a llama.cpp: las puertas `golden`, `compare` y `kl` permiten medir divergencias token a token y la distancia de las probabilidades de siguiente palabra respecto al calculo exacto en f32 del mismo GGUF.
- Documentacion de compatibilidad de herramientas: la tabla de caracteristicas (tool calling, thinking, sampling, vision) sirve como referencia para saber que funciones del modelo original estan disponibles y cuales no en Loom.
- Analisis de documentos largos de hasta 32k tokens en las pruebas de correccion: las puertas `golden` y `kl` se ejecutan sobre documentos de 1k a 32k tokens, lo que permite validar el comportamiento del modelo en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay evidencia registrada de rendimiento ni de correccion en este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint base esta en Q4_K_M, pero la model card no publica el tamano en memoria ni el consumo medido.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unico dispositivo objetivo documentado (`--device=amdgpu://`).
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a APUs AMD con memoria unificada y no se documenta soporte en GPUs NVIDIA ni en GPUs AMD discretas.
- Opciones de despliegue:
  - `loom-serve` (requiere compilar desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` mientras no exista una release de `hrx-loom` con esa revision).
  - Lemonade (`lemonade pull loom-draft/bartowski-google_gemma-4-E2B-it-loom`), aunque la model card advierte de que las versiones publicadas no pueden servir estos programas todavia.
  - `loom-fetch` para descargar el paquete desde Hugging Face.
- Latencia y throughput: no disponibles. Las mediciones frente a llama.cpp no se han vuelto a realizar.
- Ajustes recomendados por el autor: `completion_spin_ns=4294967295` para espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-google_gemma-4-E2B-it-loom` (este paquete) | no disponible | 40.960 tokens | sin mediciones registradas | MIT | Hugging Face, runtime en borrador |
| `bartowski/google_gemma-4-E2B-it-GGUF` (checkpoint base) | no disponible | no disponible en la informacion | no disponible | MIT (segun este paquete) | Hugging Face |
| llama.cpp (runtime de referencia) | no aplica | no disponible | usado como referencia en las puertas de correccion | MIT | Disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria; la informacion proporcionada solo cubre este paquete y su checkpoint base.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` (`40c6eb6cf9`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` manualmente.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Funciones no determinadas: tool calling, razonamiento/thinking y muestreo aparecen como "not determined", por lo que no se puede asumir su funcionamiento en produccion.
- Multimodalidad no soportada: la entrada de imagen y la entrada/salida de audio del modelo original no estan disponibles en Loom.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con trafico paralelo.
- Limite de salida de 4.096 tokens por peticion (preset `max_tokens`).
- Repositorio con 0 descargas, 0 likes y tamano de 0,0 GB en el momento de la consulta: posible artefacto incompleto o recien publicado.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; al tratarse de un modelo de lenguaje generativo, el riesgo de alucinacion existe y no hay evaluaciones publicadas en este paquete.
- Licencia MIT declarada en la tarjeta, pero la model card no incluye el texto de licencia ni aclara la relacion con la licencia del modelo Gemma original; conviene verificar los terminos del checkpoint base antes de uso comercial.
- Dependencia de hardware concreto: el paquete esta orientado a `amdgpu://` (Strix Halo, gfx1151) y no se documenta soporte en otras GPU.
- El consumo de CPU con `completion_spin_ns=4294967295` es elevado mientras hay trabajo en GPU en vuelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-E2B-it-loom
- Checkpoint base: https://huggingface.co/bartowski/google_gemma-4-E2B-it-GGUF
- Runtime `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
