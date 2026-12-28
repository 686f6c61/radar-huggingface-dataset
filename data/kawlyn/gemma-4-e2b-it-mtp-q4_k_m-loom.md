# Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom

## Resumen

Gemma 4 E2B-it es un modelo de generacion de texto de la familia Gemma 4 de Google, en su variante instruct (it) y con tamano compacto (E2B). Esta ficha cubre un paquete de despliegue publicado por Kawlyn bajo el identificador `Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom`, que empaqueta el modelo en cuantizacion Q4_K_M junto con pesos MTP (multi-token prediction) en Q8_0 para decodificacion especulativa.

El paquete esta orientado a GPUs AMD RDNA4 (RX 9070 XT de 16 GB y RX 9060 de 8 GB) mediante el runtime `hrx-loom` (v0.3.0) y su servidor `loom-serve`, integrable con Lemonade Server. Segun los datos del autor, ofrece decodificacion especulativa nativa con `draft_depth=3` y streaming PLE, con un contexto de 32K tokens incluso en tarjetas de 8 GB.

Su relevancia radica en que demuestra el uso de decodificacion especulativa con MTP sobre hardware AMD consumer, alcanzando velocidades de decodificacion de 247-357 tok/s en RX 9070 XT, muy por encima de la alternativa `llama.cpp` ROCm con `draft-mtp` en los mismos casos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B-it) con MTP para decodificacion especulativa; detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | Q4_K_M para el modelo principal (3,11 GB); Q8_0 para los pesos MTP (97,8 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B-it, de la familia Gemma 4 de Google, distribuido en formato GGUF por Unsloth (`unsloth/gemma-4-E2B-it-GGUF`, revision `0314792d7f1f7e229411f620751375812bb9faf2`). El paquete de Kawlyn anade encima los pesos MTP (`mtp-gemma-4-E2B-it.gguf`, 97,8 MB en Q8_0) que habilitan decodificacion especulativa nativa con profundidad de borrador (`draft_depth`) de 3 tokens, acelerando la generacion reduciendo el numero de pasos de verificacion sobre el modelo principal.

El runtime `hrx-loom v0.3.0` implementa ademas PLE streaming (streaming de pesos) y presets de memoria (`chat-16gb` y `chat-8gb`) que permiten mantener 32K de contexto tanto en GPUs de 16 GB (RX 9070 XT) como de 8 GB (RX 9060). Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no se documentan en la informacion disponible.

## Capacidades

- Generacion de texto en modo instruct, orientada a conversacion y tareas generales de lenguaje.
- Decodificacion especulativa nativa mediante pesos MTP con `draft_depth=3`.
- Contexto de 32K tokens para conversaciones y documentos largos.
- Pipelining de prefill y decodificacion con streaming de pesos (PLE).
- Servido via `loom-serve` y via Lemonade Server (`lemonade pull`).
- Orientado a hardware AMD RDNA4 (gfx1201): RX 9070 XT y RX 9060.
- Soporte de tool calling, agentes, vision, audio o modo thinking no disponible en la informacion proporcionada.

## Casos de uso

- Chat local en GPU AMD consumer: el paquete esta pensado para levantar un servidor de generacion de texto en una RX 9070 XT o RX 9060 mediante `lemonade pull` o `loom-serve`, con 32K de contexto y decodificacion de hasta 357 tok/s.
- Prototipado rapido de asistentes conversacionales: con 32K de contexto se pueden mantener historiales largos y documentos de referencia sin recortar; el TTFT de 11-14 ms (casos cortos) permite respuestas percibidas como instantaneas.
- Procesado de documentos largos en local: los casos `8k_pp` y `8k_dec` del benchmark muestran prefill de ~14-16K tok/s y decodificacion de ~169-290 tok/s sobre 8K de contexto, adecuado para resumenes y extraccion sobre textos extensos.
- Generacion de codigo asistida en IDE: el caso `code` del benchmark alcanza 357 tok/s de decodificacion y 2.442 tok/s de prefill en RX 9070 XT, muy por encima de `llama.cpp` ROCm (163 tok/s y 1.311 tok/s respectivamente).
- Servidor compatible con OpenAI via Lemonade: al integrarse con Lemonade Server, puede exponerse como backend local para clientes que hablen con endpoints compatibles, evitando servicios en la nube.
- Evaluacion comparativa de decodificacion especulativa: los benchmarks incluidos (`short`, `essay`, `code`, `1k_pp`, `2k_dec`, `8k_pp`, `8k_dec`) permiten reproducir y comparar `loom` MTP frente a `llama.cpp` ROCm `draft-mtp` en el mismo hardware.
- Despliegue en tarjetas de 8 GB: el preset `chat-8gb` (`memory_bytes=7500000000`, `ctx=32768`, `rows=1`, `pf=512`, `d=3`) permite correr el modelo con 32K de contexto en una RX 9060.

## Benchmarks y rendimiento

Resultados en RX 9070 XT: `loom` con MTP `d=3` frente a `llama.cpp` ROCm `b12973` con `draft-mtp`.

| Caso | Loom TTFT (ms) | llama-mtp TTFT (ms) | Loom dec (tok/s) | llama-mtp dec (tok/s) | Loom pp (tok/s) | llama-mtp pp (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 11,0 | 191,1 | 129,3 | 34,0 | 1908,2 | 109,9 |
| `essay` | 11,4 | 450,9 | 247,0 | 103,1 | 2459,3 | 62,1 |
| `code` | 13,9 | 25,9 | 357,4 | 163,0 | 2442,5 | 1311,1 |
| `1k_pp` | 74,6 | 95,2 | 222,1 | 74,4 | 13691,2 | 10719,8 |
| `2k_dec` | 132,5 | 165,1 | 199,4 | 96,8 | 15338,3 | 12311,9 |
| `8k_pp` | 563,0 | 604,8 | 168,8 | 81,0 | 14245,8 | 13262,6 |
| `8k_dec` | 500,5 | 605,5 | 289,6 | 127,6 | 16052,1 | 13269,1 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos en Q4_K_M de 3,11 GB mas pesos MTP Q8_0 de 97,8 MB; con KV cache para 32K de contexto el paquete esta disenado para caber en 8 GB (`memory_bytes=7500000000`) y en 16 GB (`memory_bytes=15000000000`).
- GPU objetivo: AMD RX 9070 XT (16 GB) y RX 9060 (8 GB), arquitectura RDNA4 (gfx1201).
- Compatibilidad con NVIDIA u otras GPUs: no disponible en la informacion proporcionada.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom`) o `loom-serve` standalone con archivo `model.json` y presets `chat-16gb` / `chat-8gb`.
- Latencia y throughput (RX 9070 XT, segun autor): 11,0-13,9 ms de TTFT en casos cortos, 132-563 ms en contextos de 1K-8K; decodificacion de 129-357 tok/s; prefill de 1.9K-16K tok/s segun caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it (Q4_K_M + MTP, paquete Loom) | no disponible | 32K | 129-357 tok/s dec y 1.9K-16K tok/s pp en RX 9070 XT (datos del autor) | Apache 2.0 | HF: `Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom` |
| Gemma 4 E2B-it Q4_K_M via llama.cpp ROCm `draft-mtp` | no disponible | no especificado | 34-163 tok/s dec y 62-13.269 tok/s pp en RX 9070 XT (mismos casos) | Apache 2.0 (heredada del base) | Base en `unsloth/gemma-4-E2B-it-GGUF` |
| `unsloth/gemma-4-E2B-it-GGUF` (base GGUF) | no disponible | no especificado | no disponible | Apache 2.0 | HF: `unsloth/gemma-4-E2B-it-GGUF` |

No hay en la informacion proporcionada datos de modelos comparables de otros autores o familias en la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- Modelo base de la familia Gemma 4 E2B-it: los sesgos conocidos del modelo base no estan documentados en la informacion disponible.
- No hay datos de benchmarks de calidad (razonamiento, codigo, matematicas) del modelo; las cifras publicadas miden rendimiento de inferencia, no calidad de salida.
- Riesgo de alucinacion: no disponible (no se documenta en la informacion proporcionada).
- Idiomas soportados: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; se debe verificar la licencia de los pesos base de Gemma 4 en su model card original.
- El paquete esta especificamente optimizado para GPUs AMD RDNA4 (RX 9070 XT / RX 9060) con el runtime `hrx-loom`; no se documenta compatibilidad con otras GPUs o runtimes.
- Los benchmarks son del autor y no han sido validados de forma independiente.
- El repositorio tiene un tamano reportado de 0,0 GB, lo que sugiere que el paquete contiene configuracion y no los pesos (que se descargan de `unsloth/gemma-4-E2B-it-GGUF` en la revision indicada); conviene verificar que la descarga de pesos sigue disponible en esa revision.
- El numero de descargas (20) y likes (0) indica adopcion muy baja; el runtime `hrx-loom` v0.3.0 es reciente y poco contrastado.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
