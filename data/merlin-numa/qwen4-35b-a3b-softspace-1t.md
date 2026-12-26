# merlin-numa/qwen4-35b-a3b-softspace-1t

## Resumen

`qwen4-35b-a3b-softspace-1t` es un paquete de runtime de inferencia y adaptadores sellados, publicado por Merlin Numa (Aquarius Lab), para el modelo base `Qwen/Qwen4-35B-A3B` de Qwen. No redistribuye los pesos del modelo base: lo que distribuye es un motor de ejecución independiente escrito en CUDA, C11, AVX2 e `io_uring`, junto con bóvedas de especialistas `mlora` y pruebas formales en Lean 4, orientado a ejecutar un MoE de 35B parámetros totales en una GPU de consumo de 8 GB.

Su propuesta central es sustituir las cachés KV de crecimiento lineal y el tráfico de expertos por PCIe propios de Ollama, llama.cpp o vLLM por una cavidad KV paginada de huella fija (56,88 MiB para `b=1`) con acceso aleatorio hasta un horizonte de un billón de tokens, combinada con streaming directo desde NVMe mediante `io_uring` y cálculo de expertos fríos en CPU con AVX2 de 256 bits. El autor reporta 70,95 tok/s con lote de 4 y 37,55 tok/s en decodificación cálida con lote de 1 sobre una RTX 3070 de 8 GB.

Es relevante ahora porque aborda dos cuellos de botella habituales del despliegue local de MoE: el tamaño de la caché KV en contextos muy largos y la transferencia de expertos entre host, disco y GPU. No obstante, el repositorio no contiene pesos (0,0 GB), no tiene descargas ni valoraciones, y las cifras provienen exclusivamente del propio autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B); runtime híbrido GPU CUDA + CPU AVX2 + NVMe `io_uring` |
| Parametros totales | 35B (según el nombre del modelo base; no detallado en la model card) |
| Parametros activos | 3B (según el sufijo `A3B` del nombre; no detallado en la model card) |
| Longitud de contexto | Horizonte de 1 billón de tokens en arquitectura paginada de acceso aleatorio `o(1)`; no es un prefill serial de 1 billón de tokens |
| Tipos de cuantizacion | `q4_0`, `q2lm` |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | Apache 2.0 (runtime y adaptadores); los pesos base se rigen por su licencia upstream |
| Formato de pesos | No disponible (las bóvedas de especialistas están en formato sellado `hwm1`; los pesos base no se redistribuyen) |

Otras métricas declaradas por el autor: caché KV fija en GPU de 56,88 MiB (`b=1`) y 62,51 MiB (`b=4`); tabla de estado `hwm1` de 10.304 bits; pico de RAM de 2,08 GiB con 0 bytes de swap; arranque en 3,2 s; bóvedas de especialistas de 178,8 KB.

## Arquitectura y entrenamiento

El componente distribuido no es un modelo entrenado desde cero, sino un runtime de inferencia y un conjunto de adaptadores sobre `Qwen/Qwen4-35B-A3B`. El motor combina tres piezas. Primero, una tabla de estado `hwm1` de 10.304 bits que almacena por experto la ubicación (GPU, RAM o NVMe), la cuantización, un bit de calidez de 2 bits y una etiqueta de paridad de impar, con rechazo de manipulación de 128/128 casos de bit único. Segundo, un mecanismo de streaming desde NVMe con `io_uring` (`IORING_OP_READ_FIXED`, 4 búferes registrados de 1 MiB) que sirve bloques de expertos directamente al host. Tercero, una cavidad KV de tres niveles: huellas de centroides en L2 (16 bytes por página, con poda por cota superior `sc044`), un anillo GPU fijo de red `d4` cuantizada con FWHT-4 y, por último, una bóveda dispersa `mmap` autenticada.

El cálculo de expertos fríos se delega a cinco núcleos de CPU fijados con AVX2 (`_mm256_maddubs_epi16`), que devuelven solo un vector de salida de 8 KiB y no consumen ancho de banda PCIe para pesos; el núcleo 0 queda libre para el driver CUDA. La promoción de expertos es por flanco para evitar que las visitas puntuales desplacen a los expertos calientes alojados en VRAM. El paquete incluye además nueve teoremas en Lean 4.37.1 y un kernel de verificación dual de 108,68 millones de evaluaciones.

No se proporciona información sobre los datos de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. Tampoco se detalla el proceso de construcción de los adaptadores `mlora` ni los datos usados para generar las bóvedas de especialistas.

## Capacidades

- Generación de texto en inglés como tarea declarada (`pipeline_tag: text-generation`).
- Inferencia sobre un MoE de 35B parámetros con 3B activos en GPU de 8 GB, gracias al reparto de expertos entre GPU, CPU y NVMe.
- Gestión de contexto de hasta 1 billón de tokens en modo paginado y disperso, con memoria KV activa constante (56,88 MiB en `b=1`) desde 1M hasta 1T tokens.
- Recuperación exacta autenticada sobre la bóveda dispersa: el autor reporta 0,31 ms de recall a partir del token 999,9 mil millones y 696/696 rechazos de manipulación en la caché KV.
- Decodificación especulativa con borrador de 4 tokens (`--spec-draft 4`), con 94,23% de aceptación reportado y paridad exacta de tokens 64/64.
- Aplicación de adaptadores especialistas ortogonales `mlora` con latencia declarada de 0,41 ms (128/128 rechazos de manipulación en la tabla de estado de `mlora`).
- Ejecución en lote concurrente (`b=4`) con decodificación agrupada.
- Despliegue en GPUs Turing (`sm_75`) y Ampere (`sm_86`), sin instrucciones exclusivas de Ampere (`ldgsts`).
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni capacidades de agente.

## Casos de uso

- Análisis de corpus masivos en local: la cavidad KV paginada de acceso aleatorio permite consultar documentos situados a miles de millones de tokens de distancia sin aumentar la memoria activa; encaja en auditorías de repositorios o archivos legales donde se interroga un corpus completo en lugar de un fragmento.
- Asistente de código sobre un repositorio íntegro: el modelo base de 35B/3B activos encaja en una GPU de 8 GB, y el horizonte largo evita recortar el contexto; útil en equipos con hardware de consumo que necesitan mantener referencias cruzadas entre módulos.
- Servicio de chat con concurrencia moderada: el throughput declarado de 70,95 tok/s con lote de 4 sustenta un pequeño servicio multiusuario en una sola RTX 3070, con la ventaja de no requerir vLLM ni Ollama.
- Despliegue en máquinas sin VRAM holgada: el modo `io_uring` con 2,08 GiB de RAM pico y 0 bytes de swap permite ejecutar el modelo completo directamente desde un NVMe en equipos de escritorio de 8-16 GB de RAM.
- Recuperación exacta sobre archivos históricos: la bóveda dispersa autenticada (`hwm1`) sirve para recordar hechos concretos de un flujo de trabajo largo con protección contra manipulación, relevante en registros de auditoría.
- Investigación de técnicas de contexto largo: el paquete es un banco de pruebas reproducible (pruebas Lean, kernel de verificación, recibos de ejecución) para medir cuantización de caché KV y streams de bajo nivel.
- Instrumentación de borde en entornos restringidos: la ausencia de dependencias de Ollama, vLLM o llama.cpp y la vinculación directa a CUDA/C11 simplifica el empaquetado en sistemas embebidos con NVIDIA Turing.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (sin verificación independiente; el repositorio no está aún validado por terceros):

| Metrica | Valor declarado | Comparativa del autor |
|---|---|---|
| Decodificacion agrupada `b=4` | 70,95 tok/s | 6,02x sobre `q4_0` `b=4` sin optimizar (11,79 tok/s) |
| Trafico PCIe en `b=4` | 4,37 GiB | 7,53x menos que 32,90 GiB |
| Decodificacion calida `b=1` | 37,55 tok/s | +51,2% sobre 24,83 tok/s |
| Decodificacion fria `b=1` (`--spec-draft 4`) | 27,21 tok/s | 5,86x frente a 4,64 tok/s |
| Aceptacion especulativa | 94,23% | Paridad exacta 64/64 tokens |
| Trafico PCIe en `b=1` | 1,12 GiB | 4,15x menos que 4,65 GiB |
| Streaming NVMe por `io_uring` | 23,87 tok/s | RAM pico 2,08 GiB, 0 swap, arranque 3,2 s |
| Memoria host fijada | 21,6 GiB (pack fijado) | 10,4x mas RAM que el modo NVMe |
| Similitud coseno de `q4_0` | 0,9991 | Frente a pesos de referencia |
| Reduccion de la cache KV | 343.370.683x | Frente a 18,19 PiB en bf16 |
| Escaneo de huellas L2 | 26,7-35,5 us | 0 paginas perdidas con `sc044` |
| Recall autenticado | 0,31 ms en el token 999,9B | 0 paginas omitidas |
| Cuantizacion `d4` | 99,83% coseno | 1,964x reduccion de MSE, 0 errores de paridad |
| Estabilidad rotacional 1T (`ag07`) | 0 errores | 466,0x ganancia de resolucion temprana |
| Kernel de verificacion dual | 50,18 Gevals/s | 108,68 millones de evaluaciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: cabe en una GPU de consumo de 8 GB (probado en RTX 3070). La caché KV activa ocupa 56,88 MiB en `b=1` y 62,51 MiB en `b=4`; el resto del presupuesto lo ocupan los expertos calientes cargados en VRAM.
- GPUs compatibles según el autor: arquitecturas Turing (`sm_75`) y Ampere (`sm_86`). No usa `ldgsts`, por lo que evita requisitos exclusivos de Ampere.
- RAM del host: 2,08 GiB en modo streaming NVMe con 0 bytes de swap; 21,6 GiB si se usa el paquete fijado de pesos.
- Almacenamiento: NVMe requerido para el modo streaming, con 4 búferes registrados de 1 MiB con `IORING_OP_READ_FIXED` dentro del `RLIMIT_MEMLOCK` por defecto.
- CPU: se recomienda un procesador con AVX2; el modo de expertos fríos fija 5 núcleos AVX2 y deja el núcleo 0 para el driver CUDA.
- Opciones de despliegue: runtime propio basado en CUDA, C11, AVX2, `io_uring` y Python. Requiere CUDA y sea probablemente Linux por el uso directo de `io_uring` (no se detalla en la ficha). No emplea Ollama, vLLM, llama.cpp ni TGI.
- Latencia y throughput declarados: 37,55 tok/s cálido y 27,21 tok/s frío en `b=1`; 70,95 tok/s en `b=4`; arranque de 3,2 s; recall de 0,31 ms; adaptadores `mlora` en 0,41 ms.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye una comparación contra modelos de la misma categoría con datos contrastables; el propio autor solo ofrece comparativas consigo mismo (la variante `q4_0` sin optimizar y su línea base anterior de 24,83 tok/s). Candidatos razonables para contrastar serían otros MoE de pequeño número de parámetros activos como Mixtral 8x7B o Qwen MoE de 30B, pero no hay datos en la ficha para elaborar la tabla sin inventarlos.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 valoraciones, creado el 23 de diciembre de 2026: no existe validación independiente de ninguna de las cifras de rendimiento.
- El tamaño del repositorio es de 0,0 GB: no contiene pesos. Sin descargar `Qwen/Qwen4-35B-A3B` por separado, el paquete no es ejecutable. El script de descarga apunta a un repositorio upstream cuya disponibilidad no está contrastada.
- La afirmación de contexto de un billón de tokens se refiere a memoria KV paginada con acceso aleatorio, no a un prefill serial de un billón de tokens; debe evaluarse con esa salvedad.
- El horizonte de 1T se sostiene sobre un anillo fijo de 56,88 MiB y bóvedas dispersas: la retención es selectiva, no completa, y la calidad de recuperación fuera de la ventana reciente no está medida en esta ficha.
- Gran parte de las métricas (ponderaciones de cuantización, podas, cuantización de centrípetas) carecen de detalle suficiente para reproducirlas; el autor remite a los PDF de Zenodo y monografía, que no se han consultado aquí.
- Idioma: solo inglés declarado. No hay datos de rendimiento multilingüe.
- Licencia Apache 2.0 para el runtime y adaptadores; los pesos base se rigen por la licencia de Qwen, que debe consultarse antes de uso comercial.
- Dependencia estricta de `io_uring`, AVX2 y CUDA Turing/Ampere; no funciona en hardware sin NVMe o con sistemas que no expongan esa interfaz.
- Riesgo de alucinación y sesgos propios del modelo base no documentados en la model card; el autor no publica evaluaciones de seguridad ni de calidad generativa.
- El uso de etiquetas `think` y de modos de razonamiento no se menciona; no asuma capacidades de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/merlin-numa/qwen4-35b-a3b-softspace-1t
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub emparejado: https://github.com/libdense/qwen4-35b-a3b-softspace-1t
- Stack local completo (`softspace-local-ai`): https://github.com/libdense/softspace-local-ai
- Motor `jolt` de streaming: https://github.com/libdense/softspace-local-ai/tree/main/engines/jolt_dsv41
- `jolt` x `pulsar` 2.8t: https://github.com/libdense/softspace-local-ai/tree/main/engines/jolt_pulsar_kimi
- `hyperfactor-ipr` swarmchamber: https://github.com/libdense/hyperfactored-ipr
- Monografía (PDF): https://github.com/libdense/softspace-local-ai/blob/main/paper/softspace_local_ai_preprint_v1.0.0.pdf
- Zenodo, registro 1: https://zenodo.org/records/25550206
- Zenodo, registro 2: https://zenodo.org/records/25549668
