# foobarbif/Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

`foobarbif/Qwen4-35B-A3B-DFlash2-GGUF` es un drafter GGUF para decodificacion especulativa derivado de `RadixArk/Qwen4-35B-A3B-Dflash2`, pensado para acelerar la inferencia de `Qwen/Qwen4-35B-A3B` en `llama.cpp` mediante el tipo de borrador `--spec-type draft-dflash2`. El repositorio, publicado por el usuario foobarbif el 4 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, incluye ademas recetas de ajuste verificadas para una unica tarjeta Intel Arc Pro B70 de 32 GB, tanto en Windows 10 nativo (SYCL y Vulkan) como en WSL2.

Conviene leer el identificador con atencion: parece un modelo de 35B con 3B activos, pero los metadatos del Hub indican 395.158.784 parametros y un tamano de repositorio de 1,2 GB, coherente con un borrador pequeno (411,2 MiB en Q8_0 y 764,4 MiB en BF16) y no con el modelo generador completo. Se trata, por tanto, de una pieza auxiliar que debe emparejarse con una cuantizacion del modelo base (por ejemplo `unsloth/Qwen4-35B-A3B-GGUF` o `ggml-org/Qwen4-35B-A3B-GGUF`) para obtener ganancias de decodificacion.

Su relevancia actual es practica: documenta el primer port GGUF de DFlash-2 para `llama.cpp` y demuestra que el SYCL de `llama.cpp` paso de 2,35 tok/s a mas de 200 tok/s en una Arc Pro B70 en tres semanas, con 26,18 GiB de VRAM pico en configuracion `UD-Q4_K_XL` y contexto de 131K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash-2 (GGUF) sobre el modelo base Qwen4-35B-A3B; arquitectura interna no detallada |
| Parametros totales | 395.158.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en las configuraciones evaluadas (`-c 131072`) |
| Tipos de cuantizacion | Q8_0 (411,2 MiB) y BF16 (764,4 MiB) para el drafter; el modelo base emparejado se usa en `UD-Q4_K_XL` o en cuantizacion `B70-Pro` de 23,4 GiB |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (parches de conversion y portabilidad MIT, segun el autor) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del borrador ni su proceso de entrenamiento. Lo que si se especifica es su funcion: actua como drafter en un esquema de decodificacion especulativa de arbol dinamico (`DDTree`, presente en la rama `b70-live` de llama.cpp), que propone tokens que el modelo grande verifica en paralelo. Los dos ficheros publicados son el mismo borrador en dos precisiones: `dflash2-Qwen4-35B-A3B-Q8_0.gguf`, recomendado por el autor para SYCL y Vulkan (mitad de VRAM que BF16, paridad exacta con decodificacion codiciosa), y `dflash2-Qwen4-35B-A3B-BF16.gguf`, como referencia completa.

El valor tecnico anadido del repositorio esta en las recetas de inferencia medidas sobre una Arc Pro B70: contexto de 131K con `--kv-unified` y 8 ranuras, `-ctk q8_0 -ctv q4_0` y `--spec-draft-n-max 7` en la rama `b70-live`, frente a `-ctk q8_0 -ctv q8_0 --spec-draft-n-max 4` en `llama.cpp` master. Las pruebas emplean LiveCodeBench-lite de 30 tareas con 600 pruebas unitarias a `T=0.6`, `top_p=0.95` y modo de razonamiento alto, ademas de una sesion de agente de codigo con uso de herramientas de 10 turnos y contexto creciente de 6K a 84K.

## Capacidades

- Actua como borrador (drafter) para decodificacion especulativa en `llama.cpp` con `--spec-type draft-dflash2`.
- Acelera la decodificacion de `Qwen4-35B-A3B` en GPU Intel Arc Pro B70 bajo SYCL y Vulkan.
- Reduce el uso de VRAM frente al borrador BF16 (411,2 MiB frente a 764,4 MiB) manteniendo paridad exacta con genus codicioso.
- Funciona con vocabulario y tokenizador compatibles con `Qwen4-35B-A3B`, por lo que hereda las capacidades conversacionales y de codigo del modelo que acelera.
- Soporte de contexto largo en pruebas: 131.072 tokens con KV cache cuantizada.
- El repositorio no describe capacidades propias de generacion autonoma, tool calling, vision ni audio, al ser una pieza auxiliar.

## Casos de uso

- Codificacion asistida en local sobre una Arc Pro B70: emparejando el borrador `Q8_0` con Unsloth Dynamic v3.5 `UD-Q4_K_XL` se obtenian 204,1/237,6 tok/s de decodificacion en contexto corto con 205,9 tok/s a 32K y 200,7 tok/s a 128K, lo que hace viable la generacion de codigo interactive en una sola tarjeta de 32 GB.
- Despliegue en estaciones de trabajo Intel sin GPU NVIDIA: el SYCL nativo en Windows 10 llega a 334,8 tokens/s agregados con 8 ranuras (`-np 8`), suficiente para atender peticiones concurrentes internas.
- Agentes de codigo multi-turno con contexto creciente: en la sesion de 10 turnos (6K a 84K) con uso de herramientas, el borrador `dflash2-Q8_0` en `b70-live` SYCL cerro en 37,2 s con 93,3% de pass@1 en LCB-30 a 3 semillas.
- Evaluacion de esquemas especulativos en CI: el repositorio ofrece numeros reproducibles y comandos de referencia que permiten detectar regresiones de rendimiento entre commits de `llama.cpp`.
- Servidores de inferencia en entornos con presupuesto justo de VRAM: el borrador Q8_0 ocupa 411,2 MiB frente a 764,4 MiB en BF16, un ahorro relevante cuando el modelo base deja apenas 1-2 GiB libres en 32 GB.
- Seleccion de cuantizacion alternativa: para VRAM ajustada, la receta con `B70-Pro` reduce el pico a 23,39 GiB a costa de bajar a 90,0% de pass@1 (27/30, 1 semilla).
- Validacion de rendimiento en Vulkan: con `llama.cpp` master y Vulkan se mide 94,6/105,4 tok/s y 79,8 tok/s a 128K, cifras utiles para comparar rutas de backend en la misma GPU.

## Benchmarks y rendimiento

Mediciones del autor en 1x Intel Arc Pro B70 32 GB (Windows 10 22H2, driver 32.0.101.9175, contexto 131K, mediana de al menos 3 ejecuciones en caliente), siempre con `Qwen4-35B-A3B` y un drafter:

| Build y configuracion | Plataforma | Decode c1 (med / codigo) | Decode 32K | Decode 128K | Prefill 32K / 128K | c8 Total tokens/s | Agente 10 turnos | LCB-30 pass@1 | VRAM pico |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B-Line v1.5.13.2 + W4A16 RTN + DBlaze-V4 (tuned) | WSL2 | 286,7 / 368,4 | 339,4 | 313,8 | 5.990 / 5.861 | 600,3 | 19,4 s | 94,4% (85/90, 3 semillas) | 25,16 GiB |
| B-Line v1.5.13.2 + W4A16 RTN + RadixArk DFlash-2 | WSL2 | 302,4 / 380,5 | 319,6 | 335,3 | 6.172 / 6.044 | 584,7 | 78,5 s | 90,0% (27/30, 1 semilla) | 25,09 GiB |
| llama.cpp `b70-live` SYCL + `UD-Q4_K_XL` + `dflash2-Q8_0` (base) | Win10 nativo | 188,5 / 226,6 | 207,2 | 201,1 | 3.143 / 2.985 | 329,4 | 36,9 s | 96,7% (29/30, 1 semilla) | 26,16 GiB |
| llama.cpp `b70-live` SYCL + `UD-Q4_K_XL` + `dflash2-Q8_0` (tuned) | Win10 nativo | 183,1 / 217,8 | 193,0 | 195,0 | 3.137 / 3.005 | 302,9 | 37,2 s | 93,3% (84/90, 3 semillas) | 26,18 GiB |
| llama.cpp `b70-live` SYCL + `B70-Pro` + `dflash2-Q8_0` | Win10 nativo | 187,5 / 215,6 | 200,7 | 208,3 | 3.324 / 3.161 | 336,5 | 35,7 s | 90,0% (27/30, 1 semilla) | 23,39 GiB |
| llama.cpp master Vulkan + `UD-Q4_K_XL` + `dflash2-Q8_0` | Win10 nativo | 94,6 / 105,4 | 84,5 | 79,8 | 1.425 / 1.095 | 108,3 | 92,1 s | 96,7% (29/30, 1 semilla) | 28,63 GiB |
| llama.cpp master SYCL + `UD-Q4_K_XL` + `dflash2-Q8_0` | Win10 nativo | 74,7 / 82,0 | 74,3 | 67,3 | 1.847 / 1.326 | 138,1 | 77,8 s | 93,3% (28/30, 1 semilla) | 27,49 GiB |
| llama.cpp master SYCL + `B70-Pro` + `dflash2-Q8_0` | Win10 nativo | 64,9 / 76,1 | 58,6 | 59,4 | 1.867 / 1.342 | 146,6 | 80,4 s | 86,7% (26/30, 1 semilla) | 24,72 GiB |

Del conjunto de pruebas, el autor recomienda `UD-Q4_K_XL` frente a `B70-Pro` porque este ultimo fue inferior en comprobaciones de codigo de una semilla (86,7%-93,3% frente al rendimiento con `UD-Q4_K_XL`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden velocidad y pass@1 en LiveCodeBench-lite, no calidad general del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo base + borrador): 23,39 GiB como minimo medido (configuracion `B70-Pro`) y hasta 28,63 GiB con Vulkan y `UD-Q4_K_XL`.
- GPU recomendadas segun el autor: 1x Intel Arc Pro B70 de 32 GB (unica GPU verificada en la informacion disponible).
- No se documenta soporte de CUDA, ROCm ni GPU de consumo (RTX 4090, etc.) en este repositorio.
- Opciones de despliegue: `llama.cpp` con `--spec-type draft-dflash2`, rama `KeganHollern/llama.cpp:b70-live` (SYCL, Windows nativo) o B-Line v1.5.13.2 (WSL2).
- Backends soportados y medidos: SYCL y Vulkan en Windows 10 22H2; SYCL en WSL2.
- Bandera de KV cache medida: `-ctk q8_0 -ctv q4_0` con `--spec-draft-n-max 7` en `b70-live`, y `-ctk q8_0 -ctv q8_0 --spec-draft-n-max 4` en master.
- Latencia multi-turno: sesion de agente de 10 turnos (6K a 84K) en 35,5 s con `b70-live` SYCL, 37,2 s con `dflash2-Q8_0`, 92,1 s con Vulkan master y 19,4 s con B-Line en WSL2.
- Throughput agregado con 8 ranuras (`-np 8 --kv-unified`): 329,4 tokens/s con `dflash2-Q8_0` en `b70-live` SYCL y 600,3 tokens/s en B-Line WSL2.

## Comparativa con modelos similares

| Drafter / configuracion | Precision del borrador | Tamano | Plataforma probada | Requiere `llama.cpp` | Licencia | Rendimiento LCB-30 (1 semilla salvo indicado) |
|---|---|---|---|---|---|---|
| `dflash2-Q8_0` (este repo) | Q8_0 | 411,2 MiB | Arc Pro B70 (SYCL/Vulkan) | Si (`draft-dflash2`) | Apache-2.0 (+ MIT en parches) | 96,7% base, 93,3% tuned (3 semillas) |
| `dflash2-BF16` (este repo) | BF16 | 764,4 MiB | Arc Pro B70 | Si (`draft-dflash2`) | Apache-2.0 | No disponible |
| RadixArk DFlash-2 (upstream) | no disponible | no disponible | WSL2 con B-Line | No (motor B-Line) | Apache-2.0 | 90,0% (27/30, 1 semilla) |
| DBlaze-V4 (tuned) | no disponible | no disponible | WSL2 con B-Line | No | no disponible | 94,4% (85/90, 3 semillas) |

La comparacion relevante es frente a DBlaze-V4 en WSL2, que rinde mas en decodificacion (hasta 368,4 tok/s en contexto corto frente a 237,6 con este borrador tuned) y en el agente de 10 turnos (19,4 s frente a 37,2 s), pero requiere un motor distinto (B-Line) y no es una pieza GGUF de `llama.cpp`.

## Limitaciones y advertencias

- No es un modelo autonomo: es un borrador que necesita una cuantizacion completa de `Qwen4-35B-A3B` cargada en paralelo; usarlo solo no produce texto util.
- Las mediciones provienen de un unico hardware (1x Intel Arc Pro B70 32 GB) y de un conjunto de 30 tareas de codigo; la varianza entre semillas es significativa (por ejemplo, 96,7% en 1 semilla frente a 93,3% en 3 semillas con la misma configuracion).
- La calidad del modelo base no queda medida por estas pruebas: no hay MMLU, GSM8K ni HumanEval publicados en el repositorio.
- Varias configuraciones dependen de ramas y commits concretos (`b70-live` `00dfde65`, B-Line `v1.5.13.2`); `llama.cpp` master no incluye aun la FlashAttention DPAS Xe2 con KV mixta Q8_0/Q4_0 ni el selector dinamico DDTree.
- La receta `B70-Pro` queda por detras de `UD-Q4_K_XL` en correcciones de codigo (86,7%-93,3% frente a valores superiores), segun el propio autor.
- Idiomas soportados no documentados; el rendimiento multilingue dependera del modelo base elegido.
- Las conversiones están bajo Apache-2.0 y los parches de portabilidad MIT (declarado por el autor); conviene verificar la licencia upstream de DFlash-2 (indicada como anadida el 8 de diciembre de 2026) antes de uso comercial.
- El repositorio tiene 28.683 descargas pero solo 5 likes, lo que reduce la probabilidad de que los fallos hayan sido reportados por terceros.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible; son los del modelo base emparejado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo base drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion recomendada (Unsloth Dynamic v3.5): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizacion alternativa: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Release complementario con cuantizacion compacta B70-Pro: https://huggingface.co/foobarbif/Qwen4-35B-A3B-B70-GGUF
- Rama de `llama.cpp` usada en las pruebas: https://github.com/KeganHollern/llama.cpp (rama `b70-live`)
- Motor B-Line v1.5.13.2 (WSL2): no se proporciona URL en la informacion disponible
