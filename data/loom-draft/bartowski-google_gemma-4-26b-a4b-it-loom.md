# loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `google_gemma-4-26B-A4B-it-Q4_K_M.gguf` de bartowski, que a su vez deriva del modelo `google/gemma-4-26B-A4B-it` de Google. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `40c6eb6cf9`), compilada contra `ROCm/hrx-system` (`4804a0259e`), sin intervencion de un LLM en el proceso de generacion.

El objetivo del paquete es ejecutar el modelo en GPU AMD mediante el runtime Loom (`loom-serve`, `loom-fetch`, integracion con Lemonade), orientado a hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El checkpoint base es un modelo MoE de 26B parametros totales con 4B activos segun la nomenclatura `26B-A4B`, cuantizado en Q4_K_M.

Es relevante porque documenta un camino de despliegue alternativo a llama.cpp para modelos Gemma 4 en GPUs AMD integradas con memoria unificada, si bien el propio autor advierte de que se trata de un runtime en borrador: los programas generados no son servibles con `hrx-loom` 0.3.0 publicado ni con Lemonade, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; nomenclatura MoE `26B-A4B`) |
| Parametros totales | 26B (segun nombre del checkpoint base) |
| Parametros activos | 4B (segun nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun metadatos del repo Loom) |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Gemma 4 mas alla de lo que indica el nombre del checkpoint (`26B-A4B`), que sugiere un transformer con mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos por token. Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El paquete Loom en si no reentrena el modelo: toma el GGUF `google_gemma-4-26B-A4B-it-Q4_K_M.gguf` de `bartowski/google_gemma-4-26B-A4B-it-GGUF` (revision `10f3b41`) y genera programas `.loom` y pesos `weights.loom` mediante `loom-port`, un generador de codigo de kernels y runtime para GPUs AMD. La tarjeta indica que el checkpoint se usa sin modificar y que la generacion se hizo sin un LLM en el bucle. El runtime objetivo es `hrx-loom`/`loom-serve` sobre ROCm, con opciones de despliegue como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado" en la tarjeta.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en Strix Halo: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para asistentes conversacionales en un equipo AMD Ryzen AI Max+ 395 con memoria unificada, siempre que se compile `loom-serve` desde el commit indicado.
- Evaluacion de runtime alternativo a llama.cpp: util para comparar la fidelidad de kernels Loom frente a la referencia llama.cpp sobre el mismo GGUF mediante las puertas `golden`, `compare` y `kl`.
- Prototipado de agentes con tool calling: la tarjeta incluye puertas `agent` y `agent_think_off` para validar bucles multi-turno de llamadas a herramientas, aunque el estado actual de tool calling es "no determinado".
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden resumir o consultar documentos extensos en una sola peticion, con un limite de 4.096 tokens de salida.
- Integracion con Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom`, pensado para entornos de escritorio con GPU AMD.
- Pruebas de cuantizacion Q4_K_M en produccion: permite medir calidad y latencia de una cuantizacion de 4 bits de un MoE de 26B en hardware de consumo con memoria compartida.
- Validacion de consistencia bajo concurrencia: la puerta `consistency` compara las respuestas concurrentes con las secuenciales, relevante si se planea servir a varios usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 26B parametros, lo que en la practica implica del orden de 15-17 GB de pesos, pero la informacion proporcionada no confirma cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU NVIDIA o consumer dedicadas: no disponible en la informacion proporcionada.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`), `loom-fetch` de `hrx-loom==0.3.0`, Lemonade (no puede servir estos programas hasta que una release de `hrx-loom` incluya la revision).
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.
- Concurrencia: 1 peticion simultanea segun la tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom` | 26B totales / 4B activos | 40.960 tokens | Loom (desde GGUF Q4_K_M) | MIT | Borrador; no servible con hrx-loom 0.3.0 |
| `bartowski/google_gemma-4-26B-A4B-it-GGUF` | 26B totales / 4B activos | no disponible | GGUF | no disponible | Checkpoint de origen, ejecutable con llama.cpp |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | no disponible | safetensors (upstream) | no disponible | Modelo original con vision y audio |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas generados no funcionan con `hrx-loom` 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de correccion: ninguna puerta de calidad (`golden`, `compare`, `kl`, `consistency`, etc.) tiene ejecucion registrada en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput.
- Capacidades sin determinar: tool calling, modo thinking y muestreo figuran como "no determinado".
- Modalidades recortadas: la entrada de imagen y el audio del modelo upstream no estan soportadas por Loom.
- Concurrencia limitada a 1 peticion simultanea.
- Contexto efectivo limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia: la tarjeta declara MIT para el paquete Loom; la licencia del modelo base Gemma 4 no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-15), lo que sugiere un artefacto recien publicado y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
