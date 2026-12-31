# LIghtJUNction/adel-shi

## Resumen

Adel-Shi (诗) v0.3.0 es una familia escalable de cuatro tamanos (`nano`, `base`, `medium` y `large`) de modelos de lenguaje para poesia clasica china, desarrollada por LIghtJUNction. Los modelos emplean pesos ternarios de 1.58 bits (`{-1, 0, +1}`) con un mecanismo lineal en el tiempo y estado `O(1)` en RAM, y ocupan entre 140 KiB y 1,45 MiB en disco. El rango de parametros va de 0,52 M a 6,76 M.

La propuesta resuelve la generacion de poesia reglada (绝句 y 律诗) con rima estricta segun las tablas Pingshui y Xinyun, incluyendo composicion con alusiones clasicas, poemas acrosticos (藏头诗) y poemas palindromicos bidireccionales (回文诗) con rejillas de tono ping-ze autoconsistentes. Su formato es notablemente ligero: todos los tamanos se ejecutan sobre un unico kernel WebAssembly autonomo de 17,52 KiB sin importaciones JS y un motor Python/NumPy sin dependencias.

Es relevante ahora porque demuestra que modelos de dominio especifico por debajo de 7 M de parametros pueden superar en perplejidad, sobre poesia Tang retenida, a un transformer RoPE-GPT en FP32 con un coste de memoria entre dos y tres ordenes de magnitud menor, lo que abre despliegues en navegador, entornos embebidos y dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM lineal (familia ADEL), pesos ternarios 1.58-bit, descrita por el autor como `SO(5)^N` por capa |
| Parametros totales | 0,52 M (`nano`), 0,99 M (`base`), 2,73 M (`medium`), 6,76 M (`large`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se reporta perplejidad con ventanas de 64, 256 y 512 tokens; el estado es `O(1)` en RAM y no crece con la longitud) |
| Tipos de cuantizacion | 1.58-bit ternario nativo (`{-1, 0, +1}`, formato `ADL2`) |
| Idiomas soportados | zh (chino) |
| Licencia | MIT |
| Formato de pesos | `.bin` propio (`ADL2`), con vocabulario UTF-8 de 3.072 entradas y tabla de fonologia Pingshui/Xinyun embebida; kernel adicional en WebAssembly (`adel_lm.wasm`) |

Configuracion por tamano:

| Tamano | Capas | Dimension (`D`) | Estado `O(1)` | Peso en disco |
|---|---:|---:|---:|---:|
| `nano` | 3 | 100 | 3,91 KiB | 140,1 KiB |
| `base` | 4 | 140 | 7,11 KiB | 245,7 KiB |
| `medium` | 6 | 220 | 16,33 KiB | 628,4 KiB |
| `large` | 8 | 320 | 31,25 KiB | 1,45 MiB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de espacio de estados (SSM) derivado de la investigacion upstream ADEL, con inferencia lineal en el tiempo y estado de tamano constante. Los pesos se almacenan en ternario de 1.58 bits nativo, sin paso de cuantizacion posterior, y se ejecuta con un kernel WebAssembly completamente autonomo de 17.938 bytes sin importaciones JS, ademas de un motor de inferencia en Python/NumPy sin dependencias. El vocabulario tiene 3.072 entradas e incorpora 54 caracteres de alusion y acrostico adicionales respecto a versiones previas, junto con una tabla fonologica Pingshui/Xinyun embebida en los propios pesos.

El entrenamiento parte de 30.637 poemas Tang y Song estrictamente rimados en Pingshui, de los cuales 4.809 incluyen alusiones, con cero fugas desde el conjunto de validacion. El pipeline tiene tres fases: preentrenamiento base, SFT de "Soul + Allusion" (con 92 ejemplares verificados de骈俪用典 generados por un modelo maestro) y alineamiento DPO sobre 916 pares ternarios de 1.58 bits, con precision DPO del 100 % reportada en los cuatro tamanos. Se distribuyen los checkpoints de las tres fases en `checkpoints/` (`*_base.bin`, `*_sft.bin`, `*_dpo.bin`) para reproducibilidad y estudios de ablacion. El anclaje persistente de tema (`W_top`) se amplio a 7 caracteres de cuerpo.

## Capacidades

- Generacion de poesia clasica china reglada en formas 绝句 y 律诗, con rima Pingshui y Xinyun.
- Continuacion de versos con alusiones clasicas y antithesis paralela fortalecidas mediante SFT y DPO.
- Poesia acrostica (藏头诗) de 4 caracteres (绝句) y 8 caracteres (律诗) con cumplimiento estricto de tono ping-ze y ausencia de caracteres repetidos.
- Poesia palindromica bidireccional (回文诗), con busqueda beam sobre rejillas ping-ze autoduales y rimas independientes para la lectura directa (【正读】) e inversa (【倒读】).
- API de alto nivel en Python (`compose`, `acrostic`, `palindrome`) y CLI (`adel-shi`) con bandera `--audit` para auditar el cumplimiento reglado.
- Ejecucion en navegador mediante WebAssembly y en Python sin dependencias, con inferencia de coste efectivo constante en memoria.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: el unico idioma declarado es el chino; el vocabulario parece orientado a chino clasico.

## Casos de uso

- Composicion asistida con alusiones clasicas: usar `compose` con una primera linea que contiene referencias historicas (por ejemplo, el ejemplo oficial "八骏长嘶困槽枥") para obtener una 七绝 completa, ya que el vocabulario de 3.072 entradas reserva 54 caracteres de alusion y el modelo se entreno con 4.809 poemas con alusiones.
- Generacion masiva de poemas acrosticos para calendarios, felicitaciones y edema de marca: `acrostic("新年快乐", form="七绝")` produce versos con letras iniciales forzadas, tono ping-ze estricto y cero repeticiones de caracteres, verificable con `--audit`.
- Poesia palindromica de exhibicion: `palindrome("金山寺", form="七绝")` devuelve texto directo e inverso con rimas Pingshui independientes, util para edicion de poemarios o demostraciones culturales.
- Inferencia en navegador sin backend: el kernel `adel_lm.wasm` de 17,9 KiB con cero importaciones JS permite ejecutar los cuatro tamanos en un cliente web con estado `O(1)` de hasta 31,25 KiB, ideal para demos estaticas en GitHub Pages o playgrounds educativos.
- Fogde de datos para entrenamiento de modelos mayores: el pipeline de tres fases y los checkpoints (`base`, `sft`, `dpo`) sirven como generador controlado de corpus rimado y como referencia de alineamiento DPO sobre pesos ternarios.
- Despliegue embebido y offline: los modelos caben entre 140 KiB y 1,45 MiB, por lo que se pueden empaquetar en microcontroladores con RAM limitada, aplicaciones de escritorio o extensiones donde no hay GPU ni red.
- Investigacion sobre cuantizacion ternaria y SSM lineales: la comparativa publicada frente a un RoPE-GPT FP32 de 1,07 M en perplejidad concatenada con 8x OOD (65,90-46,85 frente a 484,89) permite replicar ablaciones de escalado con `training/`.

## Benchmarks y rendimiento

Evaluacion del autor sobre 1.480 poemas Tang retenidos, `V=3.072`. Se reporta perplejidad sobre el cuerpo (`Val Body PPL`), con el valor entre parentesis correspondiente a lo indicado en la tabla original como "base":

| Modelo | Arquitectura | Parametros | Disco 1.58-bit | Estado `O(1)` | PPL @ 64 | PPL @ 256 (4x OOD) | PPL @ 512 (8x OOD) |
|---|---|---:|---:|---:|---:|---:|---:|
| Adel-Shi v3 `nano` | 3L `D=100` `SO(5)^20` | 0,52 M | 140,1 KiB | 3,91 KiB | 75,48 (base 66,54) | 68,08 (base 60,89) | 65,90 (base 59,34) |
| Adel-Shi v3 `base` | 4L `D=140` `SO(5)^28` | 0,99 M | 245,7 KiB | 7,11 KiB | 65,70 (base 59,37) | 60,96 (base 55,33) | 58,17 (base 53,17) |
| Adel-Shi v3 `medium` | 6L `D=220` `SO(5)^44` | 2,73 M | 628,4 KiB | 16,33 KiB | 51,63 (base 49,57) | 47,13 (base 45,53) | 45,44 (base 44,01) |
| Adel-Shi v3 `large` | 8L `D=320` `SO(5)^64` | 6,76 M | 1,45 MiB | 31,25 KiB | 51,73 (base 48,67) | 48,45 (base 45,56) | 46,85 (base 44,01) |
| RoPE-GPT FP32 de referencia | 4L `D=144`, 4 cabezas | 1,07 M | 4.193,1 KiB | 2.304,0 KiB (`O(L)`) | 81,91 | 250,18 | 484,89 |

Tambien se indica precision DPO del 100 % en los cuatro tamanos frente a 916 pares DPO ternarios. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula en GPU; el estado `O(1)` ocupa entre 3,91 KiB (`nano`) y 31,25 KiB (`large`) y los pesos entre 140 KiB y 1,45 MiB, por lo que la ejecucion es viable en CPU, en WebAssembly o en dispositivos embebidos.
- GPU recomendadas: no son necesarias; el rango de tamano (0,52-6,76 M de parametros) no requiere aceleracion dedicada. Cualquier CPU moderna o incluso un microcontrolador con RAM suficiente es apto.
- Compatibilidad con GPU de consumo: si, cualquier GPU de consumo puede ejecutarlo, aunque resulta sobredimensionada; no se reportan cifras de VRAM porque el modelo no esta pensado para GPU.
- Opciones de despliegue: kernel WebAssembly `adel_lm.wasm` con cero importaciones JS, paquete Python `adel-shi` (con extra `[fast]` para NumPy), CLI `adel-shi` y playground en GitHub Pages. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Adel-Shi v3 `nano` | 0,52 M | no disponible (estado `O(1)`) | PPL @ 64: 75,48; PPL @ 512: 65,90 | MIT | Hugging Face, GitHub, PyPI, WebAssembly |
| Adel-Shi v3 `base` | 0,99 M | no disponible (estado `O(1)`) | PPL @ 64: 65,70; PPL @ 512: 58,17 | MIT | Hugging Face, GitHub, PyPI, WebAssembly |
| Adel-Shi v3 `medium` | 2,73 M | no disponible (estado `O(1)`) | PPL @ 64: 51,63; PPL @ 512: 45,44 | MIT | Hugging Face, GitHub, PyPI, WebAssembly |
| Adel-Shi v3 `large` | 6,76 M | no disponible (estado `O(1)`) | PPL @ 64: 51,73; PPL @ 512: 46,85 | MIT | Hugging Face, GitHub, PyPI, WebAssembly |
| RoPE-GPT FP32 de referencia | 1,07 M | `O(L)`, hasta 512 en la evaluacion | PPL @ 64: 81,91; PPL @ 512: 484,89 | no disponible | baseline interno del autor |

No se han identificado en la informacion proporcionada otros modelos publicos comparables de poesia clasica china en peso ternario; la unica comparacion disponible es con el baseline RoPE-GPT del propio autor.

## Limitaciones y advertencias

- Dominio extremadamente restringido: el modelo esta entrenado solo para poesia clasica china; el vocabulario de 3.072 entradas no cubre prosa moderna, codigo ni otros idiomas.
- Tamano minimo: con 0,52-6,76 M de parametros, la cobertura lexica es muy limitada y la calidad depende de plantillas y restricciones regladas impuestas por el motor, no de comprension general.
- Sesgos: no se documentan sesgos, pero el corpus se limita a poesia Tang y Song y a 4.809 poemas con alusiones seleccionados por el autor; los temas y referencias culturales son historicamente acotados.
- Alucinacion: no se han publicado evaluaciones de fidelidad de alusiones o de errores semanticos; la rima y el tono estan garantizados por construccion, no asi la coherencia contenida.
- Licencia: MIT, permisiva para uso comercial y modificacion, a condicion de conservar el aviso de copyright (c) 2026 LIghtJUNction.
- Repositorio practicamente vacio en Hugging Face: el repositorio en HF ocupa 0,0 GB y tiene 0 descargas y 0 likes; los pesos binarios citados en la model card deben obtenerse desde el repositorio principal de GitHub o el paquete de PyPI.
- Dependencia de un formato propio (`ADL2`) y de una libreria especifica (`adel-shi`), con ausencia de exportacion a safetensors o GGUF, lo que reduce la interoperabilidad con el ecosistema habitual.
- Longitud de contexto no especificada formalmente; las metricas solo cubren ventanas de hasta 512 tokens.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K), solo perplejidad sobre corpus de poesia, y provienen exclusivamente del autor sin replicacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/LIghtJUNction/adel-shi
- Repositorio principal en GitHub: https://github.com/LIghtJUNction/adel-shi
- Playground web: https://lightjunction.github.io/adel-shi/
- Mirror en Hugging Face Spaces: https://huggingface.co/spaces/LIghtJUNction/adel-shi
- Paquete PyPI: `pip install -U "adel-shi[fast]"`
- Investigacion upstream: https://github.com/LIghtJUNction/adel
