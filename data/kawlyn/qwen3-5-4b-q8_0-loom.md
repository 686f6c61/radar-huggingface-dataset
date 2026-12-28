# Kawlyn/qwen3.5-4b-q8_0-loom

## Resumen

Kawlyn/qwen3.5-4b-q8_0-loom es un paquete de inferencia empaquetado para Loom (`hrx-loom` v0.3.0), el runtime de AMD orientado a GPUs RDNA4 (gfx1201, RX 9070 XT y RX 9060), que distribuye los pesos cuantizados en `Q8_0` del modelo Qwen3.5 4B con arquitectura hibrida Gated DeltaNet. El autor, Kawlyn, no entrena un modelo nuevo: publica una configuracion de despliegue optimizada con presets verificados de 16 GB (contexto de 64K) y 8 GB (contexto de 32K), junto con instrucciones para `loom-serve` y Lemonade Server.

El modelo base es Qwen3.5 4B en GGUF, obtenido de `unsloth/Qwen3.5-4B-GGUF` en una revision fijada (commit `e87f176479d0855a907a41277aca2f8ee7a09523`), con un fichero de pesos de 4,48 GB y hash SHA-256 publico. Su relevancia actual radica en que demuestra rendimiento nativo en GPUs AMD de consumo: segun los benchmarks del autor en una RX 9070 XT, Loom alcanza 112,4 tok/s de decodificacion y hasta 10.066 tok/s de prefill, frente a los 60-85 tok/s y 262-6.666 tok/s de `llama.cpp` con ROCm `b12973`.

Se trata de una ficha de despliegue y optimizacion, no de un entrenamiento nuevo: la licencia Apache 2.0 del base se mantiene, y el interes practico esta en sustituir backends CUDA con una alternativa nativa para RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (etiquetas: `hybrid`, `gated-deltanet`) |
| Parametros totales | 4B (segun nombre del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K (preset `chat-16gb`), 32K (preset `chat-8gb`) |
| Tipos de cuantizacion | Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-Q8_0.gguf`, 4,48 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5 4B emplea una arquitectura hibrida que combina atencion con Gated DeltaNet, un mecanismo de estado lineal con compuertas que reduce el coste de procesar secuencias largas frente a la atencion cuadratica clasica. El paquete de Kawlyn no modifica los pesos: los referencia desde `unsloth/Qwen3.5-4B-GGUF` mediante una revision fijada y verificable por SHA-256 (`10cc391b403021dd11c614679d2fd92f611c3681d29e29651b717316965d61e1`), lo que garantiza reproducibilidad.

La innovacion tecnica del paquete esta en el plano del runtime: `hrx-loom` v0.3.0 ejecuta el GGUF `Q8_0` directamente sobre RDNA4 con slab de pesos (`weight_slab_bytes`), slab de estado (`state_slab_bytes`) y un numero configurable de workers, con presets que ajustan contexto, filas (`rows`) y tamano de prefill (`prefill`) al presupuesto de memoria de la GPU. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva (`pipeline_tag: text-generation`).
- Contexto largo configurable: 64K tokens en tarjetas de 16 GB y 32K en tarjetas de 8 GB.
- Decodificacion con memoria de estado lineal mediante Gated DeltaNet, adecuada para prefills largos (hasta 10.066 tok/s en los benchmarks del autor).
- Servidor HTTP compatible con API local via `loom-serve` (`--listen=127.0.0.1:8080`).
- Distribucion mediante Lemonade Server (`lemonade pull Kawlyn/qwen3.5-4b-q8_0-loom`).
- Soporte de tool calling, agentes, vision u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Servidor de chat local en GPU AMD: con `loom-serve` y el preset `chat-16gb` se expone un endpoint HTTP con 64K de contexto y 112 tok/s de decodificacion, suficiente para asistentes conversacionales de un solo usuario sin salir del equipo.
- Sustitucion de `llama.cpp` en entornos ROCm: los benchmarks del autor muestran un TTFT de 16,5-18,3 ms frente a 87,5-92,4 ms y una decodificacion de 111-113 tok/s frente a 60-85 tok/s, por lo que resulta adecuado cuando la latencia de arranque y el throughput importan en una RX 9070 XT.
- Procesado de documentos largos en 16 GB: el preset de 64K permite resumir, extraer entidades o responder preguntas sobre documentos extensos con un prefill de hasta 9.858 tok/s en pruebas de 1K y 9.273 tok/s en pruebas de 8K.
- Despliegue en RX 9060 de 8 GB: con `chat-8gb` (`ctx=32768`, `rows=1`, `pf=512`) el modelo cabe en 7,5 GB de VRAM reservada, ideal para estaciones compactas o equipos de desarrollo con una unica GPU de gama media.
- Evaluacion comparativa de runtimes: el paquete fija version, revision y hash de los pesos, de modo que sirve como banco de pruebas reproducible para medir mejoras de Loom entre versiones sobre el mismo GGUF.
- Integracion en flujos de generacion de codigo asistida: las pruebas `code` del autor (111,5 tok/s de decodificacion, 2.020 tok/s de prefill) lo situan como opcion para autocompletado y generacion en entornos locales sin depender de CUDA.

## Benchmarks y rendimiento

Resultados publicados por el autor en una RX 9070 XT comparando Loom (`hrx-loom` v0.3.0) con `llama.cpp` ROCm `b12973`. No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 16,5 | 91,5 | 113,1 | 60,4 | 1.458,2 | 262,2 |
| `essay` | 15,5 | 92,4 | 112,4 | 81,8 | 1.995,1 | 335,6 |
| `code` | 18,3 | 87,5 | 111,5 | 85,2 | 2.020,4 | 423,0 |
| `1k_pp` | 104,1 | 228,4 | 111,1 | 83,9 | 9.834,8 | 4.484,3 |
| `2k_dec` | 202,3 | 372,6 | 109,3 | 84,1 | 10.066,0 | 5.463,6 |
| `8k_pp` | 865,2 | 1.251,1 | 105,1 | 80,5 | 9.273,8 | 6.413,4 |
| `8k_dec` | 760,4 | 1.205,7 | 104,4 | 81,5 | 10.570,5 | 6.666,5 |

## Requisitos de hardware

- VRAM estimada: los pesos `Q8_0` ocupan 4,48 GB. El preset `chat-16gb` reserva un presupuesto de memoria de 15 GB (`--memory_bytes=15000000000`, `state_slab_bytes=4mib`, `weight_slab_bytes=64mib`, `rows=4`, `prefill=1024`, contexto 64K); el preset `chat-8gb` reserva 7,5 GB (`rows=1`, `prefill=512`, contexto 32K).
- GPUs recomendadas: AMD RX 9070 XT (16 GB) y RX 9060 (8 GB), ambas RDNA4 con ISA gfx1201. El paquete esta etiquetado especificamente para estas tarjetas.
- GPU de consumo: si, cabe en tarjetas de 8 GB y 16 GB de la familia RDNA4. No hay datos para GPUs NVIDIA o AMD de generaciones anteriores, que no estan soportadas por los presets publicados.
- Opciones de despliegue: `loom-serve` (standalone), Lemonade Server (`lemonade pull`), y descarga previa del GGUF con `hf download`. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput estimados en RX 9070 XT: TTFT de 15,5-18,3 ms en peticiones cortas, 104,1 ms en prefill de 1K y 865,2 ms en prefill de 8K; decodificacion de 104,4-113,1 tok/s; prefill de 9.273,8-10.570,5 tok/s. No hay datos de throughput del preset de 8 GB.

## Comparativa con modelos similares

| Aspecto | Qwen3.5 4B Q8_0 Loom (Kawlyn) | `llama.cpp` ROCm b12973 | `unsloth/Qwen3.5-4B-GGUF` |
|---|---|---|---|
| Parametros | 4B | 4B (mismo modelo) | 4B |
| Cuantizacion | Q8_0 | Q8_0 (mismo fichero) | Multiples (incluye Q8_0) |
| Contexto | 64K / 32K por preset | Configurable por el usuario | Configurable por el usuario |
| Rendimiento | 112,4 tok/s dec, 10,6K tok/s pp en RX 9070 XT | 60,4-85,2 tok/s dec, 262-6.666 tok/s pp | No disponible |
| Licencia | apache-2.0 | no disponible aqui | apache-2.0 (heredada) |
| Disponibilidad | Paquete Loom + pesos referenciados | Compliacion propia | Repositorio GGUF base |

No se dispone de datos de modelos comparables de otro proveedor con arquitectura Gated DeltaNet en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta restringido al runtime `hrx-loom` v0.3.0 y a GPUs AMD RDNA4 (gfx1201): los presets y el hash de pesos no son portables a otros backends ni a tarjetas NVIDIA.
- Los benchmarks son mediciones del autor (un unico entorno, RX 9070 XT) y no se acompana de codigo de repro­duccion ni de semillas; hay que tratarlos como orientativos.
- No hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar la calidad de razonamiento del modelo base desde esta ficha.
- `Q8_0` consume mas VRAM que cuantizaciones de 4 bits; en 8 GB el contexto queda limitado a 32K y a `rows=1`, lo que reduce el paralelismo de peticiones.
- No se lista el conjunto de idiomas soportados; la calidad multilingue del modelo base no esta documentada en esta ficha.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones adicionales del modelo base Qwen3.5 y de `unsloth/Qwen3.5-4B-GGUF` antes de producción.
- Riesgo habitual de alucinacion y sesgos propios del modelo base: no se documenta ningun ajuste de alineamiento ni evaluaciones de seguridad en el paquete.
- El autor publica la descarga y un informe interactivo externo (`lemoncream.paniclab.org`); conviene revisar la integridad del fichero con el SHA-256 indicado antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-4b-q8_0-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Revision fijada del base: `e87f176479d0855a907a41277aca2f8ee7a09523`
- Informe interactivo y benchmarks: https://lemoncream.paniclab.org/
- Libreria de inferencia: `hrx-loom` v0.3.0 (sin URL publica en la informacion disponible)
- Paper, blog o repositorio adicionales: no disponible
