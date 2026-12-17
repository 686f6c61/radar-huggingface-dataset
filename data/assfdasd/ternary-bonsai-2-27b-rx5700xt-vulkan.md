# assFDASD/Ternary-Bonsai-2-27B-RX5700XT-Vulkan

## Resumen

Este repositorio no contiene pesos de un modelo nuevo, sino un parche de optimizacion para el runtime Vulkan de llama.cpp aplicado al modelo cuantizado ternario `prism-ml/Ternary-Bonsai-2-27B-gguf` en formato `PTQ1_0` (5,53 GiB). Lo publica el usuario `assFDASD` y su objetivo es acelerar la decodificacion de dicho modelo en tarjetas AMD RDNA 1 de 8 GB, en concreto la Radeon RX 5700 XT (`RADV NAVI10` / `gfx1010`), bajo Linux.

El problema que resuelve es concreto: RDNA 1 no expone instrucciones de punto entero (`int dot: 0`), por lo que el kernel `mul_mat_vecq_ptq1_0.comp` no puede usarse y llama.cpp cae al camino en coma flotante `mul_mat_vec_ptq1_0.comp`, que representa el 88,2 % de la latencia por token. El parche sustituye la recurrencia de multiplicacion, desplazamiento y mascara en base 3 por una tabla de consulta LUT en memoria compartida y aumenta la reutilizacion de filas por grupo de trabajo.

El resultado medido con `llama-bench` es un incremento de `1,65x` (+65,1 %) en `tg128` (de 12,01 a 19,83 tok/s), sin tocar los pesos y con acumulacion FP32 exacta. Es relevante para quien quiera ejecutar modelos ternarios de 27B en GPU de gama media antigua sin perder calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base cuantizado en ternario `PTQ1_0`; no se detalla la arquitectura del transformer subyacente) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16 384 tokens (configuracion de ejemplo con `-c 16384` y cache KV cuantizada `q4_0`) |
| Tipos de cuantizacion | `PTQ1_0` (ternario, 5,53 GiB en disco / 5,95 GB de fichero GGUF); cache KV `q4_0` en el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y parche); runtime MIT |
| Formato de pesos | GGUF (el repositorio no aloja pesos, solo el parche `rx5700xt_ptq1_0_rdna1.patch`) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base `Ternary-Bonsai-2-27B` ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el esquema de cuantizacion ternaria `PTQ1_0`, que codifica los pesos en valores `{-1.0, 0.0, +1.0}` y se ejecuta en llama.cpp mediante kernels Vulkan especificos.

La innovacion tecnica del parche se centra en el kernel `mul_mat_vec_ptq1_0.comp`. Primero, construye una tabla de consulta firmada de `256 x 5` en memoria compartida (`5,12 KB` de los `64 KB` de LDS disponibles), lo que elimina la recurrencia base-3 por peso y el seguimiento de `ysum[]`. Segundo, en `ggml-vulkan.cpp` incrementa las filas por grupo de trabajo para `PTQ1_0` de `2*rm_stdq` a `8*rm_stdq` en los pipelines `f32_f32` y `f16_f32`, amortizando la inicializacion de la LUT y las cargas de activaciones sobre 4 veces mas filas. No modifica ningun otro tipo de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva mediante llama.cpp (`llama-cli`, `llama-server`, `llama-bench`).
- Servidor compatible con la API de OpenAI (`llama-server`), con parametros de muestreo documentados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.05`.
- Decodificacion especulativa opcional mediante `--spec-type ngram-mod`, recomendada para edicion o reescritura de codigo, sin VRAM adicional.
- Ejecucion 100 % en GPU Vulkan (`-ngl 99`) con atencion flash (`-fa on`) y cache KV cuantizada.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 27B en GPU de 8 GB: el modelo ternario `PTQ1_0` ocupa 5,53 GiB, por lo que cabe integro en una RX 5700 XT con `-ngl 99` y deja margen para cache KV cuantizada a 16K de contexto.
- Servidor de desarrollo compatible con OpenAI: `llama-server` expone un endpoint local en `127.0.0.1:8080` que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Edicion y reescritura de codigo asistida: combinando el modelo con `--spec-type ngram-mod` se obtiene borrador especulativo sin coste de VRAM, util en tareas de reescritura repetitiva.
- Recuperacion de rendimiento en hardware RDNA 1: el parche eleva la decodificacion de 11,6 a 20,3 tok/s en `llama-cli`, lo que hace viable la generacion interactiva en tarjetas que de otro modo quedarian por debajo del umbral de uso comodo.
- Evaluacion comparativa de cuantizaciones ternarias: `llama-bench` con los parametros documentados (`-ngl 99 -fa 1 -ctk q4_0 -ctv q4_0 -b 256 -ub 64 -r 3`) permite reproducir y comparar el rendimiento antes y despues del parche.
- Despliegue en estaciones Linux con compositor de escritorio: el autor advierte que en 8 GB con compositor activo conviene usar el modelo base parcheado en lugar de la variante `PTQ1_0-mtp` (7,01 GB), que deja unos 18 MiB libres y resulta mas lenta en RDNA 1.
- Reproduccion de builds personalizados de llama.cpp: el flujo documentado (checkout del commit `751851bfd6e0cb217eadcb5d086b5affc391db66`, `git apply`, compilacion con `-DGGML_VULKAN=ON -DGGML_NATIVE=ON`) sirve como base para otros parches de kernel Vulkan.

## Benchmarks y rendimiento

Datos medidos por el autor con `llama-bench` (`-ngl 99 -fa 1 -ctk q4_0 -ctv q4_0 -b 256 -ub 64 -r 3`) sobre AMD Radeon RX 5700 XT 8 GB (`RADV NAVI10`, `vulkan-radeon` 26.3.1, CachyOS), runtime `PrismML-Eng/llama.cpp` en el commit `751851bfd6e0cb217eadcb5d086b5affc391db66`:

| Build | `pp512` (tok/s) | `tg128` (tok/s) | Aceleracion |
|---|---:|---:|---:|
| `PrismML-Eng/llama.cpp` stock | 70,90 ± 1,03 | 12,01 ± 0,14 | 1,00x |
| Parcheado (`rx5700xt_ptq1_0_rdna1.patch`) | 70,37 ± 0,99 | 19,83 ± 0,17 (pico 20,59) | 1,65x (+65,1 %) |

En `llama-cli` la decodificacion real pasa de 11,6 tok/s a 20,3 tok/s (+75 %). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,53 GiB para los pesos `PTQ1_0` (fichero GGUF de 5,95 GB); con cache KV `q4_0` a 16K de contexto cabe en 8 GB.
- GPU objetivo: AMD Radeon RX 5700 XT 8 GB (`RADV NAVI10` / `gfx1010`, RDNA 1). El parche esta disenado especificamente para arquitecturas sin `int dot`.
- GPU recomendadas: RX 5700 XT como caso documentado; no se proporcionan datos para A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: si, en RX 5700 XT de 8 GB. La variante `PTQ1_0-mtp` (7,01 GB) deja unos 18 MiB libres con compositor activo y es mas lenta en RDNA 1.
- Opciones de despliegue: llama.cpp con backend Vulkan (`-DGGML_VULKAN=ON -DGGML_NATIVE=ON`), binarios `llama-cli`, `llama-server` y `llama-bench`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: `pp512` de 70,37 tok/s y `tg128` de 19,83 tok/s (pico 20,59) en la configuracion medida; 20,3 tok/s en `llama-cli`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RX 5700 XT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B `PTQ1_0` + parche | 27B (ternario) | 16 384 (config. ejemplo) | 19,83 tok/s `tg128` | Apache-2.0 | Pesos en `prism-ml/Ternary-Bonsai-2-27B-gguf`, parche en este repo |
| Ternary-Bonsai-2-27B `PTQ1_0` stock | 27B (ternario) | 16 384 (config. ejemplo) | 12,01 tok/s `tg128` | Apache-2.0 | Pesos en `prism-ml/Ternary-Bonsai-2-27B-gguf` |
| Ternary-Bonsai-2-27B `PTQ1_0-mtp` | 27B (ternario) | no disponible | mas lento que el base parcheado en RDNA 1 | Apache-2.0 | Pesos en `prism-ml/Ternary-Bonsai-2-27B-gguf` (7,01 GB) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo un parche de codigo y requiere descargar el GGUF original de `prism-ml/Ternary-Bonsai-2-27B-gguf` (5,95 GB).
- El parche esta atado a un commit concreto de `PrismML-Eng/llama.cpp` (`751851bfd6e0cb217eadcb5d086b5affc391db66`); aplicarlo sobre otra revision puede fallar o invalidar las mediciones.
- Las mejoras se han medido unicamente en RX 5700 XT (`gfx1010`) con `vulkan-radeon` 26.3.1 y CachyOS; no hay datos para otras GPU o controladores.
- La variante `PTQ1_0-mtp` (7,01 GB) no cabe con holgura en 8 GB con compositor activo y es mas lenta en RDNA 1 por la ausencia de `int dot` en la cabeza MTP.
- No se documentan sesgos, tasas de alucinacion, idiomas soportados ni evaluaciones de calidad del modelo base.
- Licencia Apache-2.0 en pesos y parche, MIT en el runtime: permiten uso comercial, pero no se detallan restricciones adicionales del modelo base.
- El autor no publica datos de descargas ni validacion externa (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Repositorio del parche: https://huggingface.co/assFDASD/Ternary-Bonsai-2-27B-RX5700XT-Vulkan
- Modelo base cuantizado: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Runtime llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
