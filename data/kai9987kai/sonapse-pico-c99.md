# Kai9987kai/sonapse-pico-c99

## Resumen

`sonapse-pico-c99` es un runtime de inferencia escrito en C99 puro, sin dependencias externas más allá de `libc` y `libm`, publicado por el usuario Kai9987kai (Kai Piper) bajo el identificador `Kai9987kai/sonapse-pico-c99`. No se trata de un modelo con pesos entrenados al uso, sino de una biblioteca y verificador de paridad bit a bit para el formato compacto de modelos neurales `.pico` v1 definido dentro del proyecto SONAPSE-PICO. El objetivo es sustituir el runtime original en Python + NumPy (~31 MB de RSS máximo y ~943 KB de pesos desquantizados en FP32) por un binario autocontenido de 27,1 KB de objeto y 51 KB de CLI strippeada.

El repositorio ocupa 0,0 GB, no declara licencia, idiomas ni pipeline, y cuenta con 0 descargas y 0 likes en el momento de la consulta. La model card describe el sistema como un runtime y verificador, con soporte para los cuatro tipos de tensor del formato (`i4`, `i8`, `f16`, `f32`), dos familias de modelo (`gru` y `connectome`) y cuatro modos de memoria (FP32, PACKED, MMAP_STREAM y ROM), incluyendo gestión estática de memoria y ausencia de asignaciones en el heap durante `pico_agent_step()`.

Su relevancia actual es acotada pero concreta para despliegues embebidos: permite ejecutar modelos minúsculos (el artefacto de referencia `pico-1/model.pico` ocupa 129 896 bytes) con reducción de 7,3× en RAM de pesos en modo PACKED y 14× en RSS de proceso respecto a Python + NumPy, manteniendo paridad de acciones del 100 % en las trazas probadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime en C99 para modelos del formato `.pico` v1; familias soportadas `gru` y `connectome` |
| Parametros totales | No aplica al runtime; el artefacto de referencia `pico-1/model.pico` es un GRU-256 INT4-QAT de 129 896 bytes en disco |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `i4`, `i8`, `f16`, `f32` (los cuatro tipos de tensor del formato `.pico` v1) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `.pico` v1 (cabecera JSON UTF-8 con checksum SHA-256 final de 32 bytes); empaquetado INT4 row-major de ancho impar (`w_ih [768, 55]`) |

## Arquitectura y entrenamiento

El componente publicado es un runtime y verificador de formatos, no un modelo entrenado. Implementa en C99 estricto la lectura y ejecución de los artefactos `.pico` v1 generados por SONAPSE-PICO: verificación del checksum SHA-256 final mediante una implementación propia de FIPS 180-4, parseo estricto de la cabecera JSON UTF-8 con comprobaciones de límites y sin biblioteca JSON externa, decodificación portable de `f16` IEEE-754 a `f32` en C99 puro, y ejecución de las operaciones matriciales que corresponden a las familias `gru` y `connectome`.

El modo PACKED mantiene los pesos `i4`/`i8`/`f16` comprimidos en RAM y desquantiza al vuelo durante las multiplicaciones matriz-vector, logrando 129,16 KB de RAM de pesos frente a 943,02 KB en modo FP32 (7,3× menos) y sin asignaciones en el heap dentro de `pico_agent_step()`. El modo MMAP_STREAM lee las matrices directamente desde fichero mapeado o buffer inmutable, apto para aplicaciones embebidas sin heap; el modo ROM añade lectura de sesgos desde ROM, ahorrando 6 160 bytes por modelo PICO-1. Además incorpora planificación estática de memoria para comprobar si un modelo, sus sesiones y sus workers caben en un presupuesto de RAM antes de reservar almacenamiento, y un modo de inferencia compacta que ahorra 4 944 bytes de scratch por worker en PICO-1.

No hay información sobre datos de entrenamiento, RLHF, DPO ni innovaciones de aprendizaje: el artefacto de referencia es un GRU-256 con cuantización INT4-QAT ya existente en upstream, y este repositorio solo proporciona el runtime de paridad.

## Capacidades

- Ejecución de inferencia del formato `.pico` v1 en C99 sin dependencias externas más allá de `libc` y `libm`.
- Verificación de integridad de ficheros `.pico` mediante SHA-256 FIPS 180-4 (rechazo de corrupción de 1 bit con `PICO_ERR_CHECKSUM` y de ficheros truncados o con magic erróneo con `PICO_ERR_FORMAT`).
- Parseo estricto de cabeceras JSON UTF-8 con comprobaciones de límites.
- Decodificación portable de `f16` IEEE-754 (casos límite `0`, `1`, `-2`, `65504`, subnormal mínimo, `inf`, `nan`) y de escalas/ pesos asociados.
- Soporte de todos los tipos de tensor del formato: `i4`, `i8`, `f16`, `f32`, incluido packing INT4 row-major de ancho impar.
- Soporte de las familias de modelo `gru` y `connectome`.
- Cuatro modos de memoria: `PICO_MODE_FP32`, `PICO_MODE_PACKED`, `PICO_MODE_MMAP_STREAM` y `PICO_MODE_ROM`.
- Inferencia sin asignaciones en el heap durante `pico_agent_step()` en modo PACKED.
- Planificación estática de memoria previa a la reserva de almacenamiento.
- Compilación con SIMD nativa (`-O3 -march=native`, AVX2/FMA) o portable (`PORTABLE=1`).
- No se declaran capacidades de generación de texto, razonamiento, uso de herramientas, agentes ni multilingüismo.

## Casos de uso

- Despliegue embebido sin heap: aplicaciones en las que el binario y todos los buffers de carga, inferencia y checkpoints se asignan de forma estática (por ejemplo, firmware de microcontroladores o sistemas con RAM acotada), aprovechando los modos MMAP_STREAM y ROM y el planificador estático para validar el presupuesto de memoria antes de reservar.
- Sustitución de runtime Python + NumPy en servidores ligeros: el binario de CLI strippeada de 51 KB reduce el RSS máximo de proceso de 31 332 KB a 3 004 KB en modo FP32 y a 2 232 KB en modo PACKED, eliminando la dependencia de Python y NumPy en imágenes de contenedor.
- Verificación de paridad en pipelines de CI: `pico_cli selftest` y los tests `make test` permiten comprobar SHA-256, decodificación `f16`, rechazo de corrupción de 1 bit y paridad de acciones frente al `runtime.py` upstream, integrándose en comprobaciones de integridad de artefactos publicados.
- Inferencia de bajo coste con presupuesto de RAM reducido: en modo PACKED, el modelo `pico-1/model.pico` ocupa 129,16 KB de pesos y 7,02 KB de estado y scratch, adecuado para workers concurrentes con memoria limitada.
- Auditoría y forense de ficheros `.pico`: validación de checksums internos y del cuerpo SHA-256 del archivo, más rechazo de cabeceras malformadas, como paso previo al despliegue de artefactos de terceros.
- Integración en herramientas de línea de comandos: la CLI strippeada de 51 KB permite ejecutar trazas y mediciones de paridad directamente contra el repositorio upstream sin construir el entorno Python.

## Benchmarks y rendimiento

### Paridad frente al runtime upstream `runtime.py`

| Modelo y traza | Modo | Episodios / pasos | Paridad de accion | Max \|Δlogit\| | Media \|Δlogit\| | Estado |
|---|---|---:|---:|---:|---:|---|
| `pico-1/model.pico` GRU-256, TEST0..+49 | C99 FP32 | 50 / 1 952 | 1 952 / 1 952 (100,00 %) | 3,815e-06 | 3,537e-07 | PASS (< 1e-5) |
| `pico-1/model.pico` GRU-256, TEST0..+49 | C99 PACKED | 50 / 1 952 | 1 952 / 1 952 (100,00 %) | 3,815e-06 | 4,148e-07 | PASS (< 1e-5) |
| `fixtures/connectome_mixed.pico` (i4+i8+f16+f32, dims impares) | C99 FP32 | 10 / 250 | 250 / 250 (100,00 %) | 4,768e-07 | 7,748e-08 | PASS (< 1e-5) |
| `fixtures/connectome_mixed.pico` (i4+i8+f16+f32, dims impares) | C99 PACKED | 10 / 250 | 250 / 250 (100,00 %) | 4,768e-07 | 8,643e-08 | PASS (< 1e-5) |
| `fixtures/gru_quant_bias.pico` (sesgos 1D f16/i8/i4, in_dim=7) | C99 FP32 | 8 / 240 | 240 / 240 (100,00 %) | 3,576e-07 | 5,423e-08 | PASS (< 1e-5) |
| `fixtures/gru_quant_bias.pico` (sesgos 1D f16/i8/i4, in_dim=7) | C99 PACKED | 8 / 240 | 240 / 240 (100,00 %) | 3,576e-07 | 6,082e-08 | PASS (< 1e-5) |
| `ascent_core28_5k.pico` SONAPSE-PICO-ASCENT, TEST0 | C99 FP32 | 50 / 2 287 | 2 287 / 2 287 (100,00 %) | 2,384e-06 | 2,898e-07 | PASS (< 1e-5) |
| `ascent_core28_5k.pico` SONAPSE-PICO-ASCENT, TEST0 | C99 PACKED | 50 / 2 287 | 2 287 / 2 287 (100,00 %) | 2,861e-06 | 3,825e-07 | PASS (< 1e-5) |

Nota de la model card: el pico de `|logit|` en los 50 episodios TEST0 es 30,36, donde 1 ULP en float32 es 1,91e-6, por lo que 3,815e-6 equivale a 2 ULP.

### Huella, latencia y memoria frente a Python + NumPy (`exports/pico-1/model.pico`, batch=1)

| Runtime | Tamano de binario / codigo | Tiempo de carga | Latencia por paso (b=1) | RAM de pesos | RAM de estado + scratch | RSS pico del proceso |
|---|---:|---:|---:|---:|---:|---:|
| Python + NumPy (`runtime.py`, 1 hilo) | Python + NumPy | 12,46 ms | 246,58 µs (4 056 /s) | ~943,0 KB | ~7,0 KB | 31 332 KB (30,6 MB) |
| C99 FP32 (`-O3 -march=native`) | 27,1 KB obj / 51 KB CLI stripped | 5,26 ms | 159,02 µs (6 289 /s) | 943,02 KB | 7,02 KB | 3 004 KB (2,93 MB, 10,4× menos) |
| C99 PACKED (`--packed`) | 27,1 KB obj / 51 KB CLI stripped | 3,60 ms | 266,20 µs (3 757 /s) | 129,16 KB (7,3× menos) | 7,02 KB | 2 232 KB (2,18 MB, 14,0× menos) |

### Autotests (`pico_cli selftest`)

| Prueba | Resultado |
|---|---|
| Vector NIST SHA-256 (`"abc"`) | PASS |
| Casos limite IEEE-754 `f16 -> f32` | PASS |
| Corrupcion de 1 bit rechazada (`PICO_ERR_CHECKSUM`) | PASS |
| Magic erroneo y fichero truncado rechazados (`PICO_ERR_FORMAT`) | PASS |

Entorno de medida: host Linux x86_64 con 4 vCPU, GCC, AVX2/FMA, commit `fce93a2` del repositorio upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el runtime es CPU puro en C99. Consumo de RAM en modo FP32: 943,02 KB de pesos y 7,02 KB de estado y scratch. En modo PACKED: 129,16 KB de pesos y 7,02 KB de estado y scratch.
- GPU recomendadas: no aplica; el runtime no utiliza GPU.
- Capacidad en GPU de consumo: no aplica.
- CPU: x86_64 con AVX2/FMA para la compilación nativa; compilable en modo genérico con `PORTABLE=1` (`-O3`).
- Opciones de despliegue: biblioteca C enlazable (`src/pico_runtime.h` + `src/pico_runtime.c`) o CLI `pico_cli` de 51 KB strippeada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 159,02 µs por paso (6 289 pasos/s) en FP32 y 266,20 µs (3 757 pasos/s) en PACKED, con batch=1 y el binario nativo; tiempo de carga de 5,26 ms (FP32) y 3,60 ms (PACKED), frente a 12,46 ms en Python + NumPy.

## Comparativa con modelos similares

| Runtime | Lenguaje y dependencias | Tamano de codigo | Latencia por paso (batch=1) | RAM de pesos | RSS pico | Estado de paridad |
|---|---|---|---|---|---|---|
| Python + NumPy (`runtime.py`, upstream) | Python 3 + NumPy | no disponible | 246,58 µs (4 056 /s) | ~943,0 KB | 31 332 KB | Referencia |
| `sonapse-pico-c99` modo FP32 | C99, solo `libc` + `libm` | 27,1 KB obj / 51 KB CLI | 159,02 µs (6 289 /s) | 943,02 KB | 3 004 KB | Paridad 100 % en las trazas citadas |
| `sonapse-pico-c99` modo PACKED | C99, solo `libc` + `libm` | 27,1 KB obj / 51 KB CLI | 266,20 µs (3 757 /s) | 129,16 KB | 2 232 KB | Paridad 100 % en las trazas citadas |

No se han identificado otros runtimes comparables en la información disponible. Los tres lazos comparados son los dos modos de este runtime y el runtime Python upstream; no hay datos de licencia para ninguno de los tres en la información consultada.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo entrenado ni pesos; es un runtime y verificador para el formato `.pico` v1, por lo que no puede usarse para generación de texto, razonamiento ni tareas cognitivas genéricas.
- La licencia de `sonapse-pico-c99` no está declarada en la información disponible; no se puede garantizar su uso comercial, modificación ni redistribución sin consultar la fuente original.
- No se declaran idiomas soportados ni pipeline asociado; tampoco hay licencia declarada del repositorio.
- El modo PACKED es más lento por paso que FP32 (266,20 µs frente a 159,02 µs, ~40 % más lento) a cambio de 7,3× menos RAM de pesos; la elección de modo implica un compromiso explícito entre memoria y latencia.
- El rendimiento medido corresponde a un host concreto (Linux x86_64, 4 vCPU, GCC, AVX2/FMA); en arquitecturas sin SIMD o con compilación `PORTABLE=1` no se han publicado cifras.
- La paridad se ha validado en trazas y fixtures concretos (`TEST0..+49`, `connectome_mixed.pico`, `gru_quant_bias.pico`, `ascent_core28_5k.pico`); no hay datos de paridad fuera de esos conjuntos.
- El parseo de cabeceras JSON debe auditarse con entradas malformadas adicionales, aunque la model card indica comprobaciones de límites y rechazo de magic erróneo y truncado.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento multilingüe porque el runtime no genera contenido por sí mismo.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kai9987kai/sonapse-pico-c99
- Repositorio upstream SONAPSE-PICO: https://github.com/kai9987kai/SONAPSE-PICO
- Commit de referencia: `fce93a2` (dentro de https://github.com/kai9987kai/SONAPSE-PICO)
- Artefacto verificado: `exports/pico-1/model.pico` (129 896 bytes), SHA-256 de fichero completo `96d2bff1aaeb945320215af62a3177dcd7e0a8044672be3bb8895ea24dfc12a5`
- SHA-256 del cuerpo interno `.pico` (32 bytes finales): `4d6e9c82f083715b424e90e15f96502ac52a363c0bce031ef705c74c06143416`
