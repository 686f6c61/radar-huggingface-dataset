# CloudedQuartz/qwen4-onw-npu

## Resumen

`qwen4-onw-npu` es un repositorio de código que implementa un stack de inferencia optimizado para el modelo **Qwen4-35B-A3B** sobre la NPU Intel AI Boost (arquitectura Lunar Lake / NPU 4000) mediante OpenVINO. Lo publica el usuario `CloudedQuartz` y extiende el proyecto `onw` de `ryugyosoft`. No contiene pesos del modelo: es un motor de ejecución y un conjunto de librerías de aceleración.

El paquete implementa técnicas específicas para este modelo: Qwen Sparse Attention (QSA), Gated DeltaNet (GDN), MoE agrupado en prefill, decodificación especulativa con MTP y un acelerador SIMD AVX2 + F16C independiente de la plataforma. El objetivo es ejecutar un modelo MoE de 35.000 millones de parámetros en hardware de portátil con NPU integrada y 32 GB de RAM.

Es relevante por sus cifras medidas en un Core Ultra 7 258V: 14,95-15,02 tok/s de decodificación en caliente con contexto de 128K, 162,5-199,6 tok/s de prefill y una latencia de recuperación de aguja en el medio de 3.726 tokens de 19,8-20,8 s. Publicado el 26 de diciembre de 2026 con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B: MoE con Qwen Sparse Attention (QSA) y Gated DeltaNet (GDN), 4-stream hyper-connections, PLE |
| Parametros totales | 35B (según el nombre del modelo Qwen4-35B-A3B) |
| Parametros activos | A3B, aproximadamente 3B activos (según nomenclatura) |
| Longitud de contexto | 128K (configurado en las mediciones) |
| Tipos de cuantizacion | INT4, NF4 (empaquetado), INT8 (GQA attention y KV), FP16 (logits y RMSNorm), IQ4_NL (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos; el motor usa grafos OpenVINO IR opset13 y un banco de expertos mmap de solo lectura) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo Qwen4-35B-A3B; solo su arquitectura de ejecución. El motor (`src/qwen4_npu/`) implementa un constructor de segmentos completo con hyper-connections de 4 flujos, PLE (Per-Layer Embeddings con hashing n-grama `IQ4_NL`), recurrencia Gated DeltaNet con rollback compacto, QSA con indexador explícito y puntuación en lote, atención GQA empaquetada en INT8 y MoE por fila con banco de expertos mmap y streaming LRU.

Incluye además un decodificador especulativo MTP compartido (`K=1`/`S=2` y `K=3`/`S=4`) con token bonus y rollback, y un acelerador nativo C++17 con AVX2 + F16C (activado por CPUID en tiempo de ejecución) que cubre cuantización/descuantización de KV en INT8, pooling + RMSNorm + RoPE de QSA, top-k/argmax exacto en FP16, combinación de MoE agrupado a 16 vías, decodificación PLE `IQ4_NL` y RMSNorm en FP16. También incorpora rotación Kronecker Hadamard y RMSNorm con `prescale`/`maxscale` para el rango de la NPU 4000.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 128K.
- Razonamiento y recuperación de información en contexto largo (needle retrieval medido a 3.726 tokens de profundidad).
- Decodificación especulativa con MTP (multi-token prediction) y token bonus.
- Prefill agrupado de MoE con ventana de 4.096 filas y ejecución asíncrona con doble búfer.
- Caché de prefijo reutilizable y rollback posicional de claves crudas.
- Servidor HTTP/SSE compatible con la API OpenAI (`/v1/chat/completions`, `/v1/completions`, `stop`, `include_usage`).
- Proxy supervisor bajo demanda con parada por inactividad (libera unos 20 GiB de RAM).
- Tool calling / function calling: no disponible explícitamente en la documentación.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en portátil con NPU: el motor ejecuta Qwen4-35B-A3B sobre Lunar Lake NPU 4000 con 14-15 tok/s y 128K de contexto, sin GPU dedicada.
- Asistentes de código en local: el modelo MoE con 3B activos y prefill de 162-200 tok/s permite autocompletado y generación de código en un portátil, manteniendo el contexto del repositorio en la ventana de 128K.
- Atención al cliente en tiempo real: el servidor OpenAI-compatible (`/v1/chat/completions` con SSE y `stop`) permite integrarlo en backends existentes sin código de adaptación.
- Recuperación sobre documentos largos: la medición de needle retrieval a 3.726 tokens (19,8-20,8 s) sirve para QA sobre contratos, informes o manuales de decenas de miles de tokens.
- Despliegue en edge con ahorro de memoria: el supervisor detiene el backend tras 900 s de inactividad y lo relanza bajo demanda, liberando unos 20 GiB de RAM en equipos con 32 GB.
- Integración en pipelines CI/CD o pruebas: el auditor estructural (`audit.py`) y los tests de matemáticas, SIMD, caché QSA, PLE, MoE agrupado y servidor HTTP se ejecutan en cualquier CPU sin OpenVINO ni pesos.
- Prototipado de decodificación especulativa: el módulo `speculative.py` expone configuración K/S, rollback y telemetría, útil para investigar latencias en hardware heterogéneo.

## Benchmarks y rendimiento

Mediciones del autor en Core Ultra 7 258V, 32 GB de RAM, contexto 128K, turbo desactivado y 2 hilos de host:

| Metrica | Resultado |
|---|---|
| Decodificacion en caliente (pico) | 14,95-15,02 tok/s |
| Decodificacion E2E | 14,21-14,38 tok/s |
| Latencia por bloque | 138,0 ms minimo / 142,0 ms medio (MTP K=2, S=4) |
| Recuperacion de aguja (3.726 tokens, centro) | 19,8-20,8 s sin contencion; 22,1-23,7 s con carga ligera |
| Throughput de prefill | 162,5-199,6 tok/s (S=64, ventana de 4.096 filas) |
| Top-k/argmax FP16 sobre 4 x 248.320 logits | 0,116 ms (vs 6,01 ms en NumPy, 52x) |
| Puntuacion directa FP16 a 32.768 bloques | 0,37-0,39 ms/capa (vs 1,54-1,57 ms escalonado, 4x) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: Intel AI Boost NPU 4000 (Lunar Lake), con OpenVINO opset13; en las mediciones, Core Ultra 7 258V con 32 GB de RAM.
- Memoria: el supervisor indica que la carga del backend ocupa del orden de 20 GiB de RAM.
- GPUs: no se documentan GPUs dedicadas; el motor está orientado a la NPU y el acelerador nativo funciona en cualquier CPU con AVX2 + F16C.
- Despliegue: OpenVINO para la NPU, librería nativa C++17 (`build.py` autodetecta g++, clang++, MSVC o CMake), servidor HTTP propio y supervisor reverse proxy (`:8001 → :8000`).
- Opciones como vLLM, llama.cpp, Ollama y TGI: no disponibles para este stack.
- Latencia y throughput: según la tabla de benchmarks (142 ms/bloque, 162,5-199,6 tok/s de prefill).

## Comparativa con modelos similares

| Modelo / stack | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen4-onw-npu` (motor Qwen4-35B-A3B) | 35B MoE (A3B) | 128K | 14,2-15,0 tok/s decode; 162,5-199,6 tok/s prefill en NPU Lunar Lake | Apache 2.0 | Hugging Face (código, sin pesos) |
| `ryugyosoft/onw` | no disponible | no disponible | no disponible | no disponible | Hugging Face (base del proyecto) |
| Qwen4-35B-A3B (modelo base) | 35B MoE (A3B) | no disponible | no disponible | no disponible | no disponible en la información |

## Limitaciones y advertencias

- El repositorio no incluye pesos del modelo, binarios de `onw` ni DLL de Intel `npukit`: hay que obtenerlos por separado antes de ejecutar inferencia real.
- Las cifras de rendimiento corresponden a un único hardware (Core Ultra 7 258V con 32 GB de RAM y turbo desactivado); no hay mediciones en otras configuraciones.
- Los tests de NPU (`tests/test_qsa_npu.py`) se omiten automáticamente si no hay NPU configurada, por lo que la cobertura real de hardware es limitada en CI.
- La cuantización agresiva (INT4/NF4/INT8) y el empaquetado de expertos pueden degradar la calidad frente a pesos en FP16 o BF16; no se documentan evaluaciones de calidad.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no disponibles; no hay garantías multilingües documentadas.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el proyecto extiende `onw`, cuyas condiciones de licencia no se especifican aquí.
- No se documenta soporte de tool calling ni de capacidades multimodales.
- El supervisor solo detiene servidores que él mismo inició, lo que limita la gestión de instancias lanzadas manualmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CloudedQuartz/qwen4-onw-npu
- Proyecto base `onw` (ryugyosoft): https://huggingface.co/ryugyosoft/onw
- Documentación interna referenciada: `ARCHITECTURE.md`, `BENCHMARKS.md`, `onw_integration/README.md` (en el propio repositorio)
