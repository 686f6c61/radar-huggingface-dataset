# holden093/Qwen4-35B-A3B-XE2

## Resumen

Qwen4-35B-A3B-XE2 es una cuantizacion nativa para Intel Xe2 del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de vision-lenguaje desarrollado por Qwen y cuantizado de forma independiente por el usuario holden093. El objetivo es ejecutar un modelo de 35.000 millones de parametros totales (con 3.000 millones activos, de ahi el sufijo A3B) en hardware de portatil con GPU integrada Intel Arc 140V, mediante el formato propietario `.sluice` y el motor `sluice.cpp`.

La relevancia de esta publicacion radica en que adapta la carga a las unidades matriciales XMX de Intel Xe2 con rejillas enteras de complemento a dos y escalas FP16 por grupo de 32, en lugar de las tablas de busqueda pensadas para SIMD de CPU o CUDA que usan los formatos GGUF sub-byte. Incluye dos variantes cuantizadas (`Q3_L-D8` de 16,8 GiB, recomendada, y `Q4-D8` de 20,3 GiB, de maxima calidad), una tabla n-gram PLE compartida en BF16 y un proyector de vision BF16.

El modelo conserva decodificacion especulativa MTP de profundidad 1, proyecciones PLE en BF16 y una lista de expertos calientes embebida. La ficha documenta las metricas de calidad frente al modelo base BF16, los requisitos de hardware y las limitaciones del soporte restringido al stack de Intel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 20.480.458.752 (pesos completos segun metadatos del Hub; el nombre del modelo indica 35B) |
| Parametros activos | 3B (sufijo A3B; no se detalla el numero exacto en la informacion) |
| Longitud de contexto | Hasta 128K (evaluado en 128K con decodificacion especulativa) |
| Tipos de cuantizacion | `XE2_Q8` (densas), `XE2_Q4`, `XE2_Q3` (expertos); sin `XE2_Q2` en los ficheros publicados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.sluice` v1 (16,8 y 20,3 GiB) y GGUF (tabla PLE BF16 de 38,1 GiB y proyector vision de 861 MiB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal imagen-texto, segun el pipeline declarado `image-text-to-text` y el tag `vision`. La variante publicada aqui no ha sido reentrenada: es una cuantizacion post-entrenamiento construida con `holden093/sluice-quant` sobre las herramientas `IST-DASLab/GSQ` y `IST-DASLab/RCO`.

El formato `.sluice` v1 emplea rejillas enteras de complemento a dos a nivel de grano fino (`XE2_Q8`: [-128, 127]; `XE2_Q4`: [-8, 7]; `XE2_Q3`: [-4, 3]; `XE2_Q2`: [-2, 1]) con escalas FP16 no negativas por grupo de 32, alineacion de 64 bytes por plano y 4096 bytes por experto, sin tablas de busqueda en memoria y con desempaquetado sin ramas `uint32 -> 4×int8` y una operacion `dpas` de Xe2 por tile. Esto habilita el streaming directo de expertos desde NVMe con `O_DIRECT`.

Las dos variantes incorporan decodificacion especulativa MTP (multi-token prediction) de profundidad 1 horneada (`blk.40.*`), proyecciones PLE en BF16 (`blk.1.ple_*`) y una lista de expertos calientes embebida. La cuantizacion se realizo en una estacion de trabajo con Intel Core i7-14700K, 128 GiB DDR4-3200 y AMD Radeon RX 7900 XTX de 24 GiB; GSQ requirio unas 13,5 horas con ~11,7 GiB de VRAM y ~9,8 GiB de RAM, y el RCO enmascarado unos 89 minutos con ~18,3 GiB de VRAM y ~42 GiB de RAM.

## Capacidades

- Generacion de texto y razonamiento general con ventana de contexto de hasta 128K tokens.
- Procesamiento de imagen y texto mediante el proyector BF16 (`qwen3vl_merger`), habilitado con `--mmproj`.
- Programacion de codigo: la suite `sluice-agent` reporta 12/12 tareas resueltas en 484 s (`Q3_L-D8`) y 601 s (`Q4-D8`).
- Razonamiento multi-paso y ejecucion de agentes dentro de `sluice-agent`.
- Decodificacion especulativa de profundidad 1 integrada para incrementar el rendimiento sin configuracion adicional.
- Recuperacion de informacion en contexto largo: 10/10 en pruebas de aguja en 20K, 64K y 128K.
- No se documentan capacidades de tool calling ni de audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en portatil de gama ultrabaja: con 16,8 GiB de fichero y streaming de expertos desde NVMe, se puede ejecutar un MoE multimodal en un Intel Core Ultra 7 258V con 32 GiB de RAM. La suite `sluice-agent` de 12 tareas a 484 s ilustra su viabilidad para tareas de programacion interactivas.
- Analisis de documentos extensos con imagenes: la ventana de 128K y la recuperacion 10/10 permiten preguntar por informacion concreta en informes, contratos o manuales que superen las 100.000 palabras, incluidos diagramas o capturas.
- Servidor local compartido: `sluice-server` mantuvo 211 peticiones con 0 errores y un crecimiento de 0,1 MiB en una prueba de 16 minutos, lo que lo hace apto para un endpoint interno de pequeno equipo.
- Asistente de vision sobre OCR y capturas: el proyector BF16 permite analizar capturas de pantalla o fotos en flujos de trabajo locales sin enviar imagenes a la nube.
- Generacion y revision de codigo C/C++: la perplejidad de 2,1065 (0,9974× del BF16) en el corpus de codigo y un top-1 del 96,26% en `Q4-D8` lo hacen util para autocompletado y revision en entornos con codigo propietario.
- Prototipado de agentes con contexto largo: la memoria reducida en modo `--cache-mib 8192` (12,7 GiB RSS y 23,4 tok/s) permite encadenar llamadas de agente en equipos con 16 GiB de RAM util.
- Evaluacion de cuantizacion y reproducibilidad: el paquete `reproduce/`, los ficheros `SHA256SUMS` y `PAYLOAD_SHA256.json` permiten a investigadores auditar el impacto de GSQ y RCO sobre el modelo base.

## Benchmarks y rendimiento

Rendimiento medido en Intel Core Ultra 7 258V con Arc 140V, cache-mib 12288 (10240 a 128K), `-b 2048 --temp 0 --warm-tokens 64 -n 64`, mediana de 3 ejecuciones:

| Metrica | `Q3_L-D8` (por defecto) | `Q4-D8` (maxima calidad) |
|---|---:|---:|
| Prompt 1,3K (draft profundidad 1) | 437 / 31,1 tok/s | 378 / 26,2 tok/s |
| Prompt 8K (draft profundidad 1) | 515 / 31,5 tok/s | 485 / 27,0 tok/s |
| Prompt 20K (draft profundidad 1) | 566 / 30,8 tok/s | 549 / 23,8 tok/s |
| Prompt 128K (draft profundidad 1) | 505 / 25,7 tok/s | 490 / 21,3 tok/s |
| RAM ajustada (`--cache-mib 8192`, `-n 128`) | 23,4 tok/s (12.694 MiB RSS) | 21,2 tok/s (13.036 MiB RSS) |
| Aguja en contexto (20K/64K/128K) | 10/10 | 10/10 |
| Suite `sluice-agent` | 12/12 (484 s) | 12/12 (601 s) |
| Servidor, 16 min | 211 peticiones, 0 errores, +0,1 MiB | 191 peticiones, 0 errores, +0,1 MiB |

Calidad frente al BF16 de referencia, en particiones disjuntas (`wikitext-2` test, 6.132 posiciones, PPL ref. 6,5761; corpus C/C++, 4.088 posiciones, PPL ref. 2,1119):

| Particion | Modelo | PPL (ratio) | KL medio | Top-1 | Enrutado top-8 |
|---|---|---:|---:|---:|---:|
| Prosa | `XE2-Q3_L-D8` | 6,7354 (1,0242×) | 0,124805 | 87,07% | 90,68% |
| Prosa | `XE2-Q4-D8` | 6,6409 (1,0099×) | 0,055273 | 91,14% | 93,84% |
| Codigo | `XE2-Q3_L-D8` | 2,1321 (1,0096×) | 0,071184 | 93,54% | 85,50% |
| Codigo | `XE2-Q4-D8` | 2,1065 (0,9974×) | 0,030658 | 96,26% | 90,17% |

## Requisitos de hardware

- VRAM: la carga esta pensada para memoria unificada; con `--cache-mib 8192` el proceso consume 12.694 MiB (Q3_L) y 13.036 MiB (Q4) de RSS en el equipo objetivo. No se especifica una cifra de VRAM dedicada.
- Hardware de referencia: Intel Core Ultra 7 258V (4P+4E sin SMT), 32 GiB LPDDR5X (~100 GB/s) y GPU integrada Intel Arc 140V (Xe2) via SYCL/Level Zero.
- Almacenamiento: NVMe PCIe 4.0 imprescindible para el streaming de expertos con `O_DIRECT` y las lecturas de la tabla PLE.
- Vision: el proyector BF16 (861 MiB) se ejecuta en la NPU 4 de Intel o en CPU.
- GPU recomendadas: Intel Arc 140V (iGPU Xe2) es el objetivo declarado; no se documentan resultados en A100, H100 ni RTX 4090.
- Despliegue: solo `sluice.cpp` (libreria `sluice`), con los binarios `sluice-cli`, `sluice-agent`, `sluice-server` y `sluice-download`; no se indican vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: aproximadamente 30-31 tok/s generacion con prompts de 1,3K a 20K y 25,7 tok/s a 128K con `Q3_L-D8`, y unos 566 tok/s de procesamiento de prompt a 20K.
- Requiere Apache-2.0 del modelo base mas la pila propietaria de `sluice.cpp`; no hay datos de latencia ni throughput fuera de esta plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XE2 (`Q3_L-D8`) | 35B totales, 3B activos | 128K | 437/31,1 tok/s (1,3K), PPL 1,0242× BF16 en prosa | Apache-2.0 | Hub, motor `sluice.cpp` |
| Qwen4-35B-A3B-XE2 (`Q4-D8`) | 35B totales, 3B activos | 128K | 378/26,2 tok/s (1,3K), PPL 1,0099× BF16 en prosa | Apache-2.0 | Hub, motor `sluice.cpp` |
| Qwen4-35B-A3B (BF16 base) | 35B totales, 3B activos | 128K | Referencia PPL 6,5761 (prosa) y 2,1119 (codigo); no se publican tok/s | Apache-2.0 | Hub |

No se incluyen en la informacion disponible comparativas con otros MoE cuantizados (por ejemplo, variantes GGUF de otros autores) ni con modelos de vision-lenguaje de tamano similar.

## Limitaciones y advertencias

- El autor declara que es un experimento personal construido con modelos de IA frontera y hardware local, con configuraciones de cuantizacion ajustadas a un portatil de gama ultrabaja; no pretende competir con laboratorios de investigacion especializados.
- Despliegue restringido: los ficheros `.sluice` solo se cargan con `sluice.cpp`, que no se encuentra en distribuciones estandar como vLLM, llama.cpp, Ollama o TGI. El proyector de vision es GGUF pero las dos variantes principales son propietarias.
- El formato `.sluice` v1 no ha sido validado fuera del hardware Intel Xe2 del autor; no hay pruebas de calidad ni velocidad en CUDA, ROCm (salvo la estacion de cuantizacion) o CPU.
- La cuantizacion introduce perdida medible: en prosa, la ratio de PPL frente a BF16 es 1,0242× en `Q3_L-D8` y 1,0099× en `Q4-D8`, con un top-1 del 87,07% y 91,14% respectivamente; en tareas muy sensibles a la precision conviene usar `Q4-D8`.
- Riesgo de alucinacion inherente al modelo base: no se documentan evaluaciones de veracidad o sesgo en la informacion disponible.
- No se especifican idiomas soportados; se recomienda validar el comportamiento en castellano antes de ponerlo en produccion.
- Los parametros registrados en el Hub (20.480.458.752) no coinciden con el nombre comercial (35B-A3B); conviene verificar los recuentos reales antes de planificar memoria.
- Las metricas de rendimiento corresponden a una configuracion concreta (`-b 2048 --temp 0 --warm-tokens 64`, alimentacion de red electrica, escritorio activo) y no son extrapolables a otros equipos.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero el codigo de `sluice.cpp` y `sluice-quant` tiene una licencia no especificada en la informacion, por lo que debe revisarse antes de un despliegue comercial.
- La ventana de 128K requiere un cache de 10.240 MiB, lo que excede la memoria disponible en portatiles con 16 GiB; el uso en 128K exige al menos 32 GiB de RAM.

## Enlaces

- Hugging Face: https://huggingface.co/holden093/Qwen4-35B-A3B-XE2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`)
- Motor de inferencia: https://github.com/holden093/sluice.cpp
- Pipeline de cuantizacion: https://github.com/holden093/sluice-quant
- GSQ: https://github.com/IST-DASLab/GSQ
- RCO: https://github.com/IST-DASLab/RCO
- Paquete de reproduccion (en el propio repo): `reproduce/README.md`
- Sumas de verificacion: `SHA256SUMS`, `PAYLOAD_SHA256.json`
