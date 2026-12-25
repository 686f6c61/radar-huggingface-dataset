# Kawlyn/qwen3.5-4b-q8_0-loom

## Resumen

Kawlyn/qwen3.5-4b-q8_0-loom es un paquete de inferencia para AMD Loom (`hrx-loom v0.3.0`) que empaqueta el modelo Qwen3.5 4B en cuantizacion pura `Q8_0` (fichero GGUF de 4,48 GB) junto con configuraciones optimizadas para GPU AMD RDNA4: RX 9070 XT (16 GB) y RX 9060 (8 GB). Lo desarrolla el usuario Kawlyn y se apoya en los pesos publicados por unsloth en `unsloth/Qwen3.5-4B-GGUF` (revision `e87f176479d0855a907a41277aca2f8ee7a09523`).

El modelo base Qwen3.5 4B emplea una arquitectura hibrida con Gated DeltaNet, orientada a generacion de texto con ventanas de contexto largas (64K en el preset de 16 GB y 32K en el de 8 GB). El interes de este paquete no esta en el modelo en si, sino en el runtime: Loom reporta 112,4 tok/s de decodificacion, 10,6K tok/s de prefill y 16,5 ms de TTFT en RX 9070 XT, frente a 60-85 tok/s y 87-92 ms de TTFT con `llama.cpp` ROCm `b12973`.

Es relevante ahora porque cubre un hueco de herramientas: inferencia de modelos Qwen de ultima generacion con cuantizacion de alta fidelidad (Q8_0, sin perdida apreciable de calidad) en GPUs AMD consumer, con presets cerrados y verificados para tarjetas de 8 y 16 GB mediante `loom-serve` o el servidor Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con Gated DeltaNet (transformer + capas recurrentes lineales) |
| Parametros totales | 4B (segun nombre del modelo base Qwen3.5-4B; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K (preset `chat-16gb`), 32K (preset `chat-8gb`) |
| Tipos de cuantizacion | Q8_0 (unica; fichero de 4,48 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5 4B utiliza una arquitectura hibrida que combina atencion con capas Gated DeltaNet, un mecanismo recurrente lineal que reduce el coste de atencion en contextos largos. El paquete de Kawlyn no modifica los pesos: solo los redistribuye en cuantizacion Q8_0 desde `unsloth/Qwen3.5-4B-GGUF` (commit `e87f176479d0855a907a41277aca2f8ee7a09523`, SHA-256 `10cc391b403021dd11c614679d2fd92f611c3681d29e29651b717316965d61e1`) y aÃ±ade configuraciones (`model.json`) y presets de memoria para Loom.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si el modelo base se sometio a RLHF o DPO; esos datos no aparecen ni en la model card ni en los metadatos de Hugging Face. La innovacion tecnica del paquete esta en el runtime: `loom-serve` con `state_slab_bytes=4mib`, `weight_slab_bytes=64mib`, `completion_spin_ns=4294967295` y presets que fijan `rows` (4 en 16 GB, 1 en 8 GB) y `prefill` (1024 o 512) para aprovechar el ancho de banda de memoria de RDNA4.

## Capacidades

- Generacion de texto en ingles y otros idiomas, aunque la lista de idiomas soportados no se detalla en la ficha.
- Razonamiento de multiples pasos y generacion de codigo (el benchmark `code` muestra 2020,4 tok/s de prefill y 111,5 tok/s de decodificacion).
- Contexto largo de hasta 64K tokens en el preset de 16 GB, util para documentos extensos y conversaciones multi-turno.
- Inferencia con cuantizacion Q8_0, que mantiene una calidad muy cercana al modelo en precision original.
- Servicio HTTP local mediante `loom-serve` en `127.0.0.1:8080` con 8 workers, o integracion con Lemonade Server mediante `lemonade pull`.
- Compatibilidad con GPU AMD RDNA4 (gfx1201): RX 9070 XT y RX 9060.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente de chat local en PC con GPU AMD: `lemonade pull Kawlyn/qwen3.5-4b-q8_0-loom` levanta el modelo sobre Lemonade y permite conversaciones multi-turno con 64K de contexto en RX 9070 XT o 32K en RX 9060, con TTFT de 16,5 ms.
- Generacion de codigo asistida en IDE: con 111,5 tok/s de decodificacion y 2020,4 tok/s de prefill en la prueba `code`, el modelo responde en tiempos compatibles con autocompletado y explicacion de fragmentos.
- Procesamiento de documentos largos: el preset `chat-16gb` admite 64K tokens, suficiente para resumir contratos, informes o articulos extensos sin trocear el contexto.
- Servicio de inferencia self-hosted para equipos de desarrollo: `loom-serve` expone una API HTTP en `127.0.0.1:8080` con 8 workers, apta para integrar en herramientas internas sin depender de servicios en la nube.
- Evaluacion de modelos Qwen3.5 en hardware consumer: el paquete incluye presets para tarjetas de 8 GB y 16 GB, lo que permite comparar la calidad de Q8_0 y medir throughput en RDNA4 frente a `llama.cpp` ROCm.
- Prototipado de pipelines de generacion masiva de texto: los 10,6K tok/s de prefill en contextos de 8K hacen viable el procesamiento por lotes de prompts largos en una unica GPU.
- Benchmarking de motores de inferencia: el repositorio publica una tabla comparativa Loom frente a `llama.cpp` ROCm `b12973` con siete casos de prueba, util como referencia para elegir runtime en AMD.

## Benchmarks y rendimiento

Datos publicados por el autor en RX 9070 XT, comparando Loom (`hrx-loom v0.3.0`) con `llama.cpp` ROCm `b12973`:

| Caso | TTFT Loom (ms) | TTFT llama.cpp (ms) | Dec Loom (tok/s) | Dec llama.cpp (tok/s) | Prefill Loom (tok/s) | Prefill llama.cpp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 16,5 | 91,5 | 113,1 | 60,4 | 1458,2 | 262,2 |
| `essay` | 15,5 | 92,4 | 112,4 | 81,8 | 1995,1 | 335,6 |
| `code` | 18,3 | 87,5 | 111,5 | 85,2 | 2020,4 | 423,0 |
| `1k_pp` | 104,1 | 228,4 | 111,1 | 83,9 | 9834,8 | 4484,3 |
| `2k_dec` | 202,3 | 372,6 | 109,3 | 84,1 | 10066,0 | 5463,6 |
| `8k_pp` | 865,2 | 1251,1 | 105,1 | 80,5 | 9273,8 | 6413,4 |
| `8k_dec` | 760,4 | 1205,7 | 104,4 | 81,5 | 10570,5 | 6666,5 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,48 GB para los pesos Q8_0, mas slabs de estado (4 MiB) y pesos (64 MiB); el preset `chat-16gb` reserva 15 GB (`--memory_bytes=15000000000`) y el `chat-8gb` reserva 7,5 GB (`--memory_bytes=7500000000`).
- GPU recomendadas: AMD RX 9070 XT (16 GB, gfx1201) con preset `chat-16gb` y 64K de contexto; AMD RX 9060 (8 GB) con preset `chat-8gb` y 32K de contexto.
- Cabe en GPU consumer: si, en las tarjetas RDNA4 citadas; no se documenta compatibilidad con NVIDIA ni con generaciones AMD anteriores.
- Opciones de despliegue: `loom-serve` (runtime hrx-loom) y Lemonade Server (`lemonade pull`); `llama.cpp` ROCm se usa solo como referencia comparativa en los benchmarks.
- Latencia y throughput: TTFT de 15,5-18,3 ms en prompts cortos, 104,1 ms con prefill de 1K y 865,2 ms con prefill de 8K; decodificacion de 104,4 a 113,1 tok/s; prefill de 1458,2 a 10570,5 tok/s segun el caso.
- No se han publicado mediciones para RX 9060 ni requisitos de CPU, RAM del sistema o version de driver ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en RX 9070 XT |
|---|---:|---:|---|---|---|
| Qwen3.5-4B Q8_0 con Loom (este paquete) | 4B | 64K / 32K | Apache 2.0 | Loom, Lemonade | 112,4 tok/s dec, 16,5 ms TTFT |
| unsloth/Qwen3.5-4B-GGUF | 4B | segun runtime | Apache 2.0 | llama.cpp y otros | No aplica (es la fuente de pesos) |
| Qwen3.5-4B Q8_0 con `llama.cpp` ROCm `b12973` | 4B | segun config | Apache 2.0 | llama.cpp | 60-85 tok/s dec, 87-92 ms TTFT |

No se dispone de datos de modelos comparables de otros desarrolladores ni de benchmarks de calidad que permitan comparar contra alternativas de la misma categoria; no disponible.

## Limitaciones y advertencias

- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinacion del modelo base.
- El paquete esta atado a hardware AMD RDNA4 (gfx1201): los presets y slabs estan ajustados a RX 9070 XT y RX 9060 y no hay evidencia de funcionamiento en otras GPU.
- La cuantizacion Q8_0 ocupa 4,48 GB, por lo que en tarjetas de 8 GB el contexto queda limitado a 32K y `rows=1`, con menor paralelismo.
- Los numeros de rendimiento provienen del autor y no de una evaluacion independiente; conviene reproducirlos antes de fijar expectativas en produccion.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face y se creo el 2026-12-24, por lo que no hay historial de mantenimiento ni comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 4B y el runtime hrx-loom tienen sus propias condiciones que no se detallan en la ficha.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito, lo que limita su uso en flujos que requieran esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-4b-q8_0-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Repositorio y dashboard interactivo: https://kawlyn.github.io/rx9070xt-loom-models/
- Revision de pesos: `e87f176479d0855a907a41277aca2f8ee7a09523` en `unsloth/Qwen3.5-4B-GGUF`
- No se proporcionan enlaces a papers, articulos de blog ni demos adicionales.
