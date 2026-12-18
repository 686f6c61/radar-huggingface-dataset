# loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom` es un paquete de despliegue para el runtime Loom de AMD, generado por la herramienta `loom-port` a partir del checkpoint GGUF `Qwen_Qwen3.6-35B-A3B-Q4_K_M.gguf` de bartowski. No es un modelo nuevo ni un fine-tune: es una conversión del checkpoint original a programas `.loom` y una tarjeta `model.json` que permiten ejecutar el modelo en GPUs AMD mediante el stack `hrx-system` (ROCm).

El modelo subyacente, Qwen3.6-35B-A3B, es un transformer de tipo MoE (mezcla de expertos) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que lo situa en la categoria de modelos eficientes de gran tamano. La cuantizacion Q4_K_M reduce el peso en disco a unos pocos GB y permite inferencia en hardware consumer de gama alta, en particular en el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) de AMD, que es el objetivo declarado de este paquete.

La relevancia de esta ficha radica en que documenta una via alternativa de despliegue (Loom sobre ROCm) frente a llama.cpp, con una API compatible con OpenAI, aunque el propio autor advierte de que el runtime esta en estado de borrador y las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom usa ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 35B parametros totales y 3B activos, lo que implica que solo una fraccion de los expertos se activa por token. Esta configuracion busca reducir el coste computacional por token manteniendo una capacidad de representacion propia de un modelo de 35B. El checkpoint utilizado es `Qwen_Qwen3.6-35B-A3B-Q4_K_M.gguf`, una cuantizacion de 4 bits de tipo K-quant media, producida por bartowski.

El paquete Loom no modifica el checkpoint: `loom-port` genera programas `.loom` y un `model.json` a partir del GGUF original, y `loom-fetch` verifica los ficheros fuente por SHA-256. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Concurrencia limitada a 1 peticion simultanea en esta configuracion.
- Limite de salida de 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta Loom.
- Razonamiento / modo thinking: estado "no determinado" en la tarjeta Loom.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Decodificacion especulativa: no aplicable en esta configuracion.

## Casos de uso

- Asistente conversacional local en Strix Halo: el paquete esta disenado para ejecutarse en el Ryzen AI Max+ 395 con `loom-serve`, sirviendo una API compatible con OpenAI en `127.0.0.1:8080`, lo que permite integrarlo en aplicaciones locales sin depender de la nube.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada.
- Prototipado de agentes en hardware AMD: aunque el tool calling no esta confirmado, la API compatible con OpenAI facilita conectar el modelo a frameworks de agentes para experimentar con flujos multi-turno.
- Evaluacion de runtime Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `agent`, `sampling`) pensadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del modelo base facilita su uso comercial y su redistribucion.
- Investigacion sobre inferencia MoE cuantizada: el checkpoint Q4_K_M con 3B parametros activos permite estudiar el equilibrio entre calidad y coste computacional en GPUs integradas de AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta Loom indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un modelo de 35B ocupa del orden de 20 GB, aunque la cifra exacta no se proporciona en la informacion.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: el paquete esta orientado a Strix Halo; no se documenta soporte para otras GPU consumer.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port `c78994a957`), Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom`), y `loom-fetch` para descargar el paquete.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo aun no se han repetido.
- Nota importante: el runtime esta en estado de borrador; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B (paquete Loom) | 35B totales / 3B activos | 40.960 tokens | MIT | Hugging Face (loom-draft) |
| Qwen_Qwen3.6-35B-A3B-GGUF (bartowski) | 35B totales / 3B activos | no disponible | MIT | Hugging Face (bartowski) |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al checkpoint base de bartowski, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. La diferencia principal entre ambos es el formato: el de bartowski es un GGUF estandar para llama.cpp, mientras que el paquete Loom contiene programas `.loom` y una tarjeta `model.json` para el runtime de AMD.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` y requieren un build especifico de `loom-serve`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven.
- Rendimiento y correccion sin verificar: todas las puertas de correccion y las mediciones en Strix Halo aparecen como "not yet re-measured".
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con carga concurrente.
- Limite de salida de 4.096 tokens por peticion.
- Tool calling y modo thinking no determinados; no se recomienda asumir su funcionamiento en produccion.
- Entrada de imagen no soportada por Loom, aunque el modelo original la soporta.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base de bartowski y del modelo Qwen original.
- El paquete pesa 0,1 GB, lo que sugiere que los pesos se descargan por separado mediante `loom-fetch`; hay que verificar la integridad con SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom
- Checkpoint base: https://huggingface.co/bartowski/Qwen_Qwen3.6-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
