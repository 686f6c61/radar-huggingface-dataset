# Kai9987kai/sonapse-pico-c99

## Resumen

`sonapse-pico-c99` es un runtime de inferencia escrito en C99 puro, sin dependencias externas, para el formato de modelo compacto `.pico` v1 creado por Kai Piper (`kai9987kai`) dentro del proyecto `SONAPSE-PICO`. No es un modelo de lenguaje en el sentido habitual: es una biblioteca y CLI que verifica, parsea y ejecuta artefactos `.pico`, concretamente el modelo `GRU-256` cuantizado a INT4 mediante QAT que ocupa 129.896 bytes en disco.

El problema que resuelve es el coste de ejecutar ese artefacto con Python y NumPy: el runtime original consume aproximadamente 31 MB de RSS pico y unos 943 KB de pesos descomprimidos en FP32. La implementación en C99 reduce el RSS pico a 2,93 MB en modo FP32 y a 2,18 MB en modo empaquetado, con latencias de paso de 159 µs y 266 µs respectivamente en un host x86_64 con AVX2/FMA.

Su relevancia radica en la paridad numérica verificada frente al runtime de referencia (100 % de coincidencia de acciones en 1.952 pasos, con una diferencia máxima de logit de 3,815e-6, es decir, 2 ULP de float32) y en la ausencia total de asignaciones en el montón durante `pico_agent_step()`, lo que lo hace apto para entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia en C99 para modelos GRU y connectome del formato `.pico` v1; el artefacto de referencia es un `GRU-256` |
| Parametros totales | no disponible (el artefacto de referencia ocupa 129.896 bytes en INT4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `i4`, `i8`, `f16`, `f32` (soportados como dtypes de tensor del formato `.pico` v1) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pico` v1 (cabecera JSON UTF-8 con checksum SHA-256 final de 32 bytes) |

## Arquitectura y entrenamiento

El componente distribuido es un runtime, no un modelo entrenado. Implementa en C99 (`src/pico_runtime.h` y `src/pico_runtime.c`, enlazando solo `libc` y `libm`) el parseo de la cabecera JSON del formato `.pico` v1 con comprobaciones de límites, la verificación del checksum SHA-256 final mediante una implementación propia de FIPS 180-4, la decodificación portable de escalas y pesos IEEE-754 `f16`, y la ejecución de las dos familias de modelo del formato: `gru` y `connectome`.

Soporta empaquetado INT4 en filas de ancho impar en orden row-major (por ejemplo `w_ih [768, 55]`), algo que el runtime de referencia gestiona de forma distinta. Ofrece cuatro modos de memoria: `PICO_MODE_FP32` (descuantiza a FP32 al cargar, máxima velocidad con batch=1), `PICO_MODE_PACKED` (mantiene los pesos empaquetados y descuantiza al vuelo en cada matvec, con 7,3 veces menos RAM de pesos: 129,16 KB frente a 943,02 KB), `PICO_MODE_MMAP_STREAM` (lee matrices directamente desde un fichero mapeado o buffer inmutable) y `PICO_MODE_ROM` (además transmite los sesgos desde el modelo, ahorrando 6.160 bytes por modelo PICO-1). Incluye planificación estática de memoria para comprobar si un modelo, sus sesiones y sus workers caben en un presupuesto de RAM antes de asignar almacenamiento.

No hay información sobre entrenamiento del modelo subyacente: el artefacto `exports/pico-1/model.pico` es un `GRU-256` con cuantización INT4 QAT procedente del repositorio `SONAPSE-PICO`, pero no se detallan datos, tokens ni proceso de ajuste.

## Capacidades

- Inferencia de modelos secuenciales de las familias `gru` y `connectome` definidas en el formato `.pico` v1.
- Verificación de integridad de ficheros `.pico` mediante SHA-256 (rechaza corrupción de 1 bit con `PICO_ERR_CHECKSUM` y ficheros truncados o con magic incorrecto con `PICO_ERR_FORMAT`).
- Parseo estricto de cabeceras JSON UTF-8 sin bibliotecas externas.
- Decodificación portable de `f16` a `f32` en C99 puro, con casos límite verificados (`0`, `1`, `-2`, `65504`, subnormal mínimo, `inf`, `nan`).
- Ejecución con cero asignaciones de montón dentro de `pico_agent_step()` en modo empaquetado.
- Cuatro modos de memoria con distinto compromiso entre velocidad y huella: FP32, PACKED, MMAP_STREAM y ROM.
- Planificación estática de memoria para validar presupuestos de RAM antes de la asignación.
- Inferencia sin heap en aplicaciones embebidas: el llamador puede suministrar todo el almacenamiento para carga, inferencia y checkpoints.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües en el sentido de un LLM; su función es ejecutar los modelos `.pico` que se le suministren.

## Casos de uso

- Despliegue en microcontroladores y sistemas embebidos: el modo `PICO_MODE_PACKED` mantiene los pesos en 129,16 KB y no realiza asignaciones en el montón durante el paso de inferencia, lo que permite ejecutar el `GRU-256` en dispositivos con presupuestos de RAM muy ajustados.
- Verificación de integridad en pipelines de distribución de modelos: el runtime valida el SHA-256 final del cuerpo `.pico` y rechaza ficheros corruptos o truncados antes de cargarlos, útil como paso de control de calidad en un repositorio de artefactos.
- Sustitución de runtimes Python en producción: reduce el RSS pico de 31,3 MB a 2,18-2,93 MB (10,4 a 14 veces menos) y la latencia de paso de 246,58 µs a 159,02 µs en modo FP32, lo que simplifica el empaquetado y elimina la dependencia de NumPy.
- Inferencia de baja latencia con batch=1: el modo FP32 alcanza 6.289 pasos por segundo frente a 4.056 del runtime Python en el mismo host, adecuado para agentes reactivos con bucles de control cortos.
- Validación de paridad numérica en CI: los autotests (`pico_cli selftest`) cubren vectores NIST SHA-256, casos límite de `f16`, corrupción de 1 bit y ficheros mal formados, y pueden integrarse como pruebas de regresión frente al runtime de referencia.
- Ejecución desde almacenamiento inmutable o mapeado: el modo `PICO_MODE_MMAP_STREAM` permite leer matrices directamente desde un fichero mapeado o un buffer de solo lectura, útil cuando los pesos residen en memoria flash o en un sistema de ficheros de solo lectura.
- Integración en aplicaciones con presupuesto de memoria fijo: la planificación estática de memoria comprueba antes de asignar si el modelo, las sesiones y los workers caben en el presupuesto disponible, evitando fallos en tiempo de ejecución.

## Benchmarks y rendimiento

Paridad frente al runtime de referencia `runtime.py`:

| Modelo y traza | Modo | Episodios / pasos | Paridad de accion | Max \|Δlogit\| | Media \|Δlogit\| | Estado |
|---|---|---:|---:|---:|---:|---|
| `pico-1/model.pico` (`GRU-256`, `TEST0..+49`) | C99 FP32 | 50 / 1.952 | 1.952 / 1.952 (100,00 %) | 3,815e-06 | 3,537e-07 | PASS (< 1e-5) |
| `pico-1/model.pico` (`GRU-256`, `TEST0..+49`) | C99 PACKED | 50 / 1.952 | 1.952 / 1.952 (100,00 %) | 3,815e-06 | 4,148e-07 | PASS (< 1e-5) |
| `fixtures/connectome_mixed.pico` (`i4`+`i8`+`f16`+`f32`, dims impares) | C99 FP32 | 10 / 250 | 250 / 250 (100,00 %) | 4,768e-07 | 7,748e-08 | PASS (< 1e-5) |
| `fixtures/connectome_mixed.pico` | C99 PACKED | 10 / 250 | 250 / 250 (100,00 %) | 4,768e-07 | 8,643e-08 | PASS (< 1e-5) |
| `fixtures/gru_quant_bias.pico` (`in_dim=7`) | C99 FP32 | 8 / 240 | 240 / 240 (100,00 %) | 3,576e-07 | 5,423e-08 | PASS (< 1e-5) |
| `fixtures/gru_quant_bias.pico` (`in_dim=7`) | C99 PACKED | 8 / 240 | 240 / 240 (100,00 %) | 3,576e-07 | 6,082e-08 | PASS (< 1e-5) |
| `ascent_core28_5k.pico` (`SONAPSE-PICO-ASCENT`, sesgos `f16`) | C99 FP32 | 50 / 2.287 | 2.287 / 2.287 (100,00 %) | 2,384e-06 | 2,898e-07 | PASS (< 1e-5) |
| `ascent_core28_5k.pico` | C99 PACKED | 50 / 2.287 | 2.287 / 2.287 (100,00 %) | 2.861e-06 | 3,825e-07 | PASS (< 1e-5) |

Huella, latencia y memoria frente a Python + NumPy (`exports/pico-1/model.pico`, batch=1):

| Runtime | Tamano de codigo | Tiempo de carga | Latencia por paso | RAM de pesos | RAM de estado y scratch | RSS pico del proceso |
|---|---:|---:|---:|---:|---:|---:|
| Python + NumPy (`runtime.py`, 1 hilo) | Python + NumPy | 12,46 ms | 246,58 µs (4.056 /s) | ~943,0 KB | ~7,0 KB | 31.332 KB (30,6 MB) |
| C99 FP32 (`-O3 -march=native`) | 27,1 KB obj / 51 KB CLI stripped | 5,26 ms | 159,02 µs (6.289 /s) | 943,02 KB | 7,02 KB | 3.004 KB (2,93 MB) |
| C99 PACKED (`--packed`) | 27,1 KB obj / 51 KB CLI stripped | 3,60 ms | 266,20 µs (3.757 /s) | 129,16 KB | 7,02 KB | 2.232 KB (2,18 MB) |

Nota del autor: el pico de `|logit|` en los 50 episodios `TEST0` es 30,36, donde 1 ULP de float32 equivale a 1,91e-6, de modo que 3,815e-6 corresponde a 2 ULP.

## Requisitos de hardware

- VRAM/RAM de pesos: 943,02 KB en modo FP32 y 129,16 KB en modo PACKED para el artefacto `pico-1/model.pico`; estado y scratch adicionales de 7,02 KB.
- RSS pico del proceso: 2,93 MB en modo FP32 y 2,18 MB en modo PACKED, frente a 30,6 MB del runtime Python.
- GPU: no aplica; el runtime es de CPU y enlaza solo `libc` y `libm`. No se menciona soporte de aceleración por GPU.
- Cabe en cualquier GPU consumer y en cualquier CPU x86_64; las mediciones se tomaron en un host Linux x86_64 con 4 vCPU y AVX2/FMA.
- Opciones de despliegue: compilación nativa con `make all size` (SIMD) o `PORTABLE=1` para `-O3` genérico; CLI `pico_cli` con subcomandos `selftest` y modo `--packed`; uso como biblioteca embebida mediante `src/pico_runtime.h`.
- Throughput estimado: 6.289 pasos/s en modo FP32 y 3.757 pasos/s en modo PACKED con batch=1; tiempo de carga de 5,26 ms y 3,60 ms respectivamente.
- Ahorro adicional: el modo `PICO_MODE_ROM` ahorra 6.160 bytes por modelo PICO-1 al transmitir los sesgos desde el modelo; la inferencia compacta ahorra 4.944 bytes de scratch por worker en los cuatro modos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos comparables en la información disponible. La única referencia de rendimiento es el runtime `runtime.py` de Python + NumPy del propio proyecto `SONAPSE-PICO`, ya recogida en las tablas anteriores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni capacidades multilingües. Es un runtime para artefactos `.pico` v1 de las familias `gru` y `connectome`.
- La licencia no está especificada en la información disponible, por lo que no puede confirmarse el uso comercial sin consultar el repositorio upstream.
- Los datos de entrenamiento, composición del dataset y proceso de ajuste del modelo `GRU-256` subyacente no están disponibles.
- La longitud de contexto y los idiomas soportados no están disponibles.
- Las mediciones se realizaron en un único host Linux x86_64 con 4 vCPU y AVX2/FMA; el rendimiento en otras arquitecturas (ARM, sin AVX2) no está documentado.
- El modo PACKED es más lento que FP32 (266,20 µs frente a 159,02 µs por paso) a cambio de 7,3 veces menos RAM de pesos; la elección depende del presupuesto de memoria.
- El runtime depende del formato `.pico` v1 y de las dos familias de modelo implementadas; artefactos de otras versiones o arquitecturas no están soportados.
- No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) porque el artefacto no es un modelo de propósito general evaluable con esas métricas.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/sonapse-pico-c99
- Repositorio upstream `SONAPSE-PICO`: https://github.com/kai9987kai/SONAPSE-PICO (commit `fce93a2`)
- Artefacto de referencia: `exports/pico-1/model.pico` (129.896 bytes), SHA-256 completo `96d2bff1aaeb945320215af62a3177dcd7e0a8044672be3bb8895ea24dfc12a5`
- SHA-256 del cuerpo interno `.pico` (32 bytes finales): `4d6e9c82f083715b424e90e15f96502ac52a363c0bce031ef705c74c06143416`
