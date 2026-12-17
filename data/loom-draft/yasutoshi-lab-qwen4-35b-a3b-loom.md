# loom-draft/yasutoshi-lab-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/yasutoshi-lab-Qwen4-35B-A3B-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado de cero. Contiene programas `.loom` generados automaticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `yasutoshi-lab/Qwen4-35B-A3B-GGUF` (concretamente el fichero `Qwen4-35B-A3B-Q4_K_M.gguf`), junto con una tarjeta `model.json`, el tokenizador y la configuracion del modelo. El objetivo es ejecutar el modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador) sobre GPUs AMD mediante el stack ROCm/hrx-system, en particular en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es acotada pero tecnica: demuestra la generacion automatica de kernels y programas de inferencia para un runtime alternativo a llama.cpp, con verificacion por puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, etc.). Sin embargo, el propio autor advierte de que se trata de un runtime en borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system (`4804a0259e`) y no pueden servirse con la version publicada hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el mismo commit de loom-port. Ademas, las mediciones de rendimiento y las puertas de correctitud en Strix Halo aparecen como "not yet re-measured" (sin volver a medir), por lo que no hay evidencia publicada de rendimiento ni de calidad de salida para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun el identificador del modelo base: 35B totales, A3B activos); detalles de capas no disponibles |
| Parametros totales | 35.000 millones (inferido del identificador `Qwen4-35B-A3B`) |
| Parametros activos | 3.000 millones (inferido del identificador `Qwen4-35B-A3B`) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Q4_K_M.gguf`) empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` |
| Modelo base | `yasutoshi-lab/Qwen4-35B-A3B-GGUF` (commit `ac7842c`) |
| Runtime objetivo | AMD Loom sobre ROCm/hrx-system (Strix Halo, gfx1151) |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Generador | `loom-port` commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: es un artefacto de compilacion/portado. El modelo subyacente es Qwen4-35B-A3B en formato GGUF cuantizado a Q4_K_M, con una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimension del modelo, numero de expertos, datos de entrenamiento, tokens vistos, composicion del dataset ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documenta el uso de decodificacion especulativa: la model card indica explicitamente "not applicable" para speculative decoding en este paquete.

La innovacion tecnica del paquete es el propio flujo de portado: `loom-port` genera, sin intervencion de un LLM en el bucle, programas `.loom` y kernels especificos para el runtime Loom a partir del GGUF original. El paquete incluye un conjunto de puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) disenadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, incluyendo comparacion token a token en modo greedy, cercania de probabilidades de siguiente palabra frente a una ejecucion f32 exacta, y comportamiento de llamadas a herramientas en bucles multi-turno. En la version publicada, todas estas puertas figuran como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de que pasen.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: estado "not determined" (no determinado) en la model card.
- Razonamiento / modo thinking: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Capacidades multilingues: no disponibles (idiomas no documentados).

## Casos de uso

- Evaluacion de runtimes alternativos de inferencia en AMD: el paquete sirve para comparar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF Q4_K_M, usando las puertas de correctitud incluidas (`golden`, `compare`, `kl`, `sampling`, `logits`). Es adecuado porque el propio paquete define el protocolo de comparacion y la referencia exacta (mismo checkpoint en el commit `ac7842c`).
- Prototipado en APUs Strix Halo (Ryzen AI Max+ 395): ejecutar un MoE de 35B en Q4_K_M sobre memoria unificada de un APU AMD permite experimentar con modelos grandes en equipos sin GPU dedicada de gran VRAM. La idoneidad depende de que se compile `loom-serve` desde el commit indicado, ya que la version publicada hrx-loom 0.3.0 no sirve estos programas.
- Integracion en Lemonade como servidor local compatible con OpenAI: una vez disponible una release de hrx-loom que incluya la revision necesaria, el paquete se puede desplegar con `lemonade pull` y consumir desde clientes que hablen el endpoint `/v1/chat/completions`. Util para entornos de desarrollo que ya usan Lemonade como capa de servicio local.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos extensos en un flujo de una sola peticion, siempre que la salida quepa en los 4.096 tokens maximos.
- Banco de pruebas de kernels generados: los programas `.loom` y los tests `kernel_tests` permiten validar kernels generados automaticamente contra implementaciones de referencia, un caso de uso orientado a ingenieros de compiladores y runtime mas que a aplicaciones finales.
- Reproducibilidad de artefactos de portado: el paquete fija versiones (loom-port `c78994a957`, hrx-system `4804a0259e`, checkpoint `ac7842c`) y verificacion sha256 mediante `loom-fetch`, lo que permite reproducir el entorno exacto de generacion en un pipeline de CI interno.
- Experimentacion con cuantizacion Q4_K_M en MoE: util para medir el impacto de la cuantizacion de 4 bits en un modelo de 35B con 3B activos, comparando salidas frente a la referencia f32 a traves de la puerta `kl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured" (no se han vuelto a medir), y que todas las puertas de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K, latencia ni throughput en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia aritmetica, un checkpoint de 35.000 millones de parametros en Q4_K_M ocupa aproximadamente 19-21 GB de pesos (unos 4,5 bits por parametro mas escalas y metadatos), a lo que hay que sumar la cache KV para 40.960 tokens de contexto; el total exacto no esta documentado en la informacion proporcionada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada. No se documentan otras GPUs soportadas.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete esta orientado a AMD Loom sobre ROCm/hrx-system y no se menciona soporte para GPUs NVIDIA ni para GPUs AMD discretas.
- Cabe en GPU de consumo: no disponible; el unico hardware mencionado es el APU Strix Halo, cuyo comportamiento de memoria es distinto al de una GPU de consumo con VRAM dedicada.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull loom-draft/yasutoshi-lab-Qwen4-35B-A3B-loom`). Ambas opciones requieren, segun la advertencia del autor, recompilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 publicado y Lemonade aun no pueden servir estos programas.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de rendimiento de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/yasutoshi-lab-Qwen4-35B-A3B-loom` (este paquete) | 35B totales / 3B activos (MoE) | 40.960 tokens | No disponible (puertas "not yet re-measured") | MIT | Publicado en Hugging Face; requiere `loom-serve` recompilado desde loom-port `c78994a957` |
| `yasutoshi-lab/Qwen4-35B-A3B-GGUF` (modelo base) | 35B totales / 3B activos (MoE) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Publicado en Hugging Face (commit `ac7842c`); formato GGUF Q4_K_M |
| llama.cpp como runtime de referencia | No aplica (runtime) | No disponible | Usado como referencia de correctitud en las puertas del paquete | No disponible en la informacion proporcionada | Proyecto open source ampliamente disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (MoE de ~35B con ~3B activos) mas alla del propio modelo base y del runtime de referencia llama.cpp. Cualquier comparacion de rendimiento con alternativas como otros MoE de tamano similar no estaria respaldada por la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas `.loom` se generaron contra ROCm/hrx-system `4804a0259e` con backports de loom-port; la version publicada hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de correctitud publicada: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo. Una puerta sin ejecucion registrada no aporta evidencia.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en cargas de produccion con multiples usuarios.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`), insuficiente para tareas que requieran respuestas muy largas en una sola llamada.
- Tool calling, modo thinking, esfuerzo de razonamiento y muestreo figuran como "not determined": no hay garantia documentada de que funcionen correctamente en este paquete.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tiene; no se puede usar como modelo multimodal en este runtime.
- Decodificacion especulativa no aplicable, por lo que no se puede acelerar la generacion por esa via.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue en este paquete.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada; se heredan del modelo base Qwen4-35B-A3B, del que no se aportan datos.
- Licencia MIT declarada en la tarjeta del paquete; no se documenta la licencia del checkpoint base `yasutoshi-lab/Qwen4-35B-A3B-GGUF`, por lo que conviene verificarla antes de uso comercial.
- Dependencia de hardware especifico: el unico hardware mencionado es AMD Strix Halo (gfx1151); no hay soporte documentado para GPUs NVIDIA ni para otras GPUs AMD.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/yasutoshi-lab-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
