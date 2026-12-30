# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark

## Resumen

NemoChonk-Nano-95B-Heretic es un modelo de la familia NemoChonk/Mistral5, publicado por el usuario momokokong, que se distribuye en el repositorio `NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark`. El repositorio no contiene los pesos del modelo, sino un paquete de inferencia precompilado para una sola unidad NVIDIA DGX Spark (SoC GB10, 128 GB de LPDDR5X unificada, arquitectura `sm_121a`, CUDA 13.1): binario `aarch64`, parche unificado, script de arranque, informe de traspaso y resultados de benchmarks. El autor indica que el modelo base es de 95 000 millones de parámetros con 7 000 millones activos (nomenclatura A7B), lo que apunta a una arquitectura de mezcla de expertos; la model card no detalla la arquitectura interna.

La relevancia de esta publicación es de tipo de despliegue, no de investigación: empaqueta un fork de `andginja/spark.cu` (versión v12.0.0-zhtw, base `ec12ece` más el commit `22ae5ea`) con parches de sesgo hacia chino tradicional de Taiwán, correcciones de visión, decodificación especulativa con EAGLE-3 y DFlash2, y un mecanismo de "Bandit" que degrada la ruta especulativa cuando la temperatura es mayor que cero para evitar caminos lentos. El autor aporta un drafter DFlash2 entrenado con QAT en NVFP4 y 6 épocas, y afirma haber reducido la brecha de cuantización NVFP4 de -0,0113 a +0,0013.

El modelo es de licencia MIT, no declara idiomas soportados en los metadatos y no tiene descargas ni "likes" en el momento de la consulta. El tamaño del repositorio figura como 0,0 GB, por lo que los artefactos no están disponibles en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la model card; la nomenclatura A7B (95B totales / 7B activos) indica mezcla de expertos. El paquete de inferencia se apoya en el motor `spark.cu` con decodificación especulativa EAGLE-3 y DFlash2 |
| Parametros totales | 95 000 millones (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 7 000 millones (según el sufijo A7B del nombre; no confirmado) |
| Longitud de contexto | Pool KV configurable: 1 048 576 tokens por defecto (4 vías) y 2 097 152 tokens en modo de benchmark (8 vías). El contexto máximo teórico del modelo no se indica |
| Tipos de cuantizacion | NVFP4 (mencionado por el QAT del drafter DFlash2), WHT16-NVFP4; no se especifica la cuantización de los pesos principales |
| Idiomas soportados | No disponible en metadatos. La model card describe ajustes específicos para chino tradicional de Taiwán y pruebas en inglés |
| Licencia | MIT |
| Formato de pesos | No disponible. El repositorio publica un binario `aarch64` CUDA 13.1 (`sm_121a`), un parche `.patch`, un script `.sh` y JSON de resultados; el drafter EAGLE-3 se cita como `.safetensors` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá del nombre (`NemoChonk-Nano-95B-A7B-Heretic`, con etiquetas `nemochonk` y `mistral5` que sugieren la familia Mistral/NemoChonk) y de la referencia a 95B totales con 7B activos. No constan datos sobre número de tokens de entrenamiento, composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación.

Sí describe la capa de sistema que acompaña al modelo. Se trata de una portación de `andginja/spark.cu` a la versión v12.0.0 con tres añadidos: (1) sesgo `--zh-tw-bias -3.0` y un conjunto de datos "Tier-1-zhTW / Band-0" de 156 125 filas para forzar chino tradicional en contextos `zh_tw`, junto con interpolación bicúbica de Pixtral y `kMaxVisionImgTokens = 65536`; (2) desbloqueo de la degradación Bandit con temperatura mayor que cero y la variable `SPARK_V12_START_EAGLE=1`, que arranca con EAGLE-3 de tres "tap" y sube o baja dinámicamente a DFlash2 según el rendimiento medido; (3) un drafter `DFlash2-zhTW-v2` entrenado por el autor con QAT NVFP4 (6 épocas, EMA) que, según la tabla publicada, eleva `val.df5` de 2,4013 a 2,5569 y corrige el desvío de cuantización NVFP4 de -0,0113 a +0,0013. El autor reporta 20/20 tests unitarios de CPU host superados y `graph_destroys=0` en todos los benchmarks.

## Capacidades

- Generación de texto y prosa en chino tradicional de Taiwán, con sesgo configurable (`--zh-tw-bias -3.0`) para evitar fugas a chino simplificado (medidas como `<think>`/visión/`cn_it` = 0/0/2 en el benchmark A27).
- Generación de código en chino (`zh_code_t1 = 97,68`) e inglés (`en_code_t0 = 103,35`).
- Salida estructurada JSON en inglés (`struct_json_en_t0 = 153,42`) y chino tradicional (`struct_json_zhtw_t0/t1 = 125,86/118,01`).
- Capacidad de visión: el parche aplica interpolación `INTER_CUBIC` de Pixtral y admite hasta 65 536 tokens por imagen (`kMaxVisionImgTokens`). Las pruebas de visión pasan en el benchmark A27.
- Soporte de herramientas: las pruebas de tools se reportan como 3/3 superadas.
- Decodificación especulativa de dos niveles: EAGLE-3 (tres taps) y DFlash2, con conmutación dinámica según carga y temperatura.
- Modo de razonamiento con etiquetas think: las métricas de pureza verifican que no se filtran etiquetas think en la salida.
- Atención concurrente multi-usuario: el motor admite 4 vías con pool KV de 1M y 8 vías con 2M.

## Casos de uso

- Servicio de chat en chino tradicional en una DGX Spark: el modelo se sirve con el script `launch_heretic_v12.sh` en modo de 4 vías con pool KV de 1M tokens; el sesgo `--zh-tw-bias -3.0` mantiene la variante taiwanesa del chino, algo relevante para atención al cliente en Taiwán.
- Atención al cliente multi-turno con contexto largo: el pool KV de 1 048 576 tokens permite mantener conversaciones con historial extenso sin recortar; el benchmark de 4 concurrentes en chino reporta 180,46 tok/s agregados.
- Generación de código en pipelines de integración continua: con tool calling (3/3 en las pruebas) y salida JSON estable (`struct_json_en_t0 = 153,42`), el modelo puede invocarse como componente de generación de parches o de consultas estructuradas en un flujo automatizado.
- Procesamiento documental con visión: la configuración admite hasta 65 536 tokens por imagen con Pixtral, adecuada para extraer datos de capturas, formularios o páginas densas y devolver JSON.
- Razonamiento con modo de pensamiento: las métricas de pureza (0 fugas de etiquetas think) permiten usar el modo de razonamiento sin contaminar la salida hacia el usuario; útil en asistentes que deben mostrar solo la respuesta final.
- Prototipado en un único equipo de escritorio con SoC GB10: el binario precompilado `aarch64-sm121a-cu131` evita compilar el motor; el autor mide 20,16 GiB de RAM libre al finalizar el benchmark, dato que ayuda a dimensionar el servicio junto con otros procesos.
- Evaluación de decodificación especulativa: los JSON de resultados `A24a` a `A27` permiten reproducir experimentos de conmutación EAGLE-3/DFlash2 y comparar el impacto de la cuantización NVFP4 en modelos de 95B en una sola máquina.

## Benchmarks y rendimiento

Los datos son de la propia model card y miden rendimiento del motor de inferencia con `--max-batch 8 --kv-tokens 2097152 --zh-tw-bias -3.0`, no calidad académica del modelo base. La columna A27 corresponde a la configuración final (Bandit + drafter DFlash2-zhTW-v2) frente a la referencia A24a (v11.0.3). Las unidades de las métricas de velocidad no están explícitas salvo en Prefill, donde se indica tok/s; el tamaño muestral reducido (10 preguntas en `diag_mean`) limita su interpretación.

| Métrica | A24a (v11.0.3) | A25a (v12, E3) | A27 (v12, Bandit + v2) | Delta A27 vs A24a |
|---|---:|---:|---:|---:|
| `diag_mean` (10 preguntas, hilo único) | 107,70 | 102,45 | 104,96 | -2,74 |
| `zh_tw_prose_t1` | 88,46 | 79,01 | 93,08 | +4,62 |
| `struct_json_en_t0` | 148,40 | 141,98 | 153,42 | +5,02 |
| `struct_json_zhtw_t0 / t1` | 115,25 / 111,38 | 110,98 / 109,87 | 125,86 / 118,01 | +10,61 / +6,63 |
| `zh_code_t1 / en_code_t0` | 94,41 / 94,10 | 97,22 / 98,51 | 97,68 / 103,35 | +3,27 / +9,25 |
| `conc_4_zh` (4 concurrentes, chino) | 177,37 | 180,80 | 180,46 | +3,09 |
| `c8_zh` (8 concurrentes, chino) | 317,10 | 324,93 | 319,81 | +2,71 |
| Tech2Wild C1 (mediana / agregado) | 141,13 / 125,03 | 140,10 / 128,31 | 141,02 / 128,40 | -0,11 / +3,37 |
| Tech2Wild C2 / C3 / C4 | 169,47 / 202,82 / 227,84 | 167,59 / 204,22 / 225,40 | 169,84 / 205,54 / 229,03 | +0,37 / +2,72 / +1,19 |
| Prefill 8k / 32k / 64k (tok/s) | 9 301,8 / 9 842,7 / 10 534,8 | 9 526,7 / 10 772,8 / 10 671,6 | 9 509,4 / 10 769,6 / 10 673,4 | +207,6 / +926,9 / +138,6 |
| Pureza (etiquetas think / visión en simplificado / `cn_it`) | 0/0 / 3 | 0/0 / 2 | 0/0 / 2 | — |
| Visión / Tools / `tb32_980` | PASS / 3/3 / True | PASS / 3/3 / True | PASS / 3/3 / True | — |
| RAM extra libre al final (`mem_end`) | 21,02 GiB | 21,10 GiB | 20,16 GiB | -0,86 GiB |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Plataforma objetivo declarada: una sola NVIDIA DGX Spark con SoC GB10, 128 GB de LPDDR5X unificada, arquitectura `sm_121a` y CUDA 13.1, sobre CPU `aarch64`.
- El binario precompilado está compilado específicamente para `aarch64-sm121a-cu131`; no es portable a GPU x86 (A100, H100, RTX 4090) sin recompilar el motor, y no se proporcionan instrucciones ni resultados en esas plataformas.
- Memoria: el autor reporta 20,16 GiB de RAM extra libre al finalizar el benchmark A27 en modo de 8 vías, lo que da una referencia del margen disponible en el SoC durante servicio. No se especifica el consumo pico total.
- Opciones de despliegue: `spark.cu` v12.0.0-zhtw, invocado mediante `scripts/launch_heretic_v12.sh`. Las variables relevantes son `SPARK_MODEL` (ruta al modelo base), `SPARK_EAGLE3` (safetensors del drafter EAGLE-3), `SPARK_DFLASH` (drafter DFlash2), `SPARK_V12_START_EAGLE=1`, `PARALLEL` y `SPARK_KV_TOKENS`.
- Configuración por defecto: 4 vías con pool KV de 1 048 576 tokens para un único usuario activo. Para benchmark de 8 vías: `PARALLEL=8 SPARK_KV_TOKENS=2097152`.
- Throughput reportado en el propio hardware: prefilling de 9 509,4 tok/s a 8k, 10 769,6 tok/s a 32k y 10 673,4 tok/s a 64k; generación de 180,46 en 4 concurrentes y 319,81 en 8 concurrentes (métricas del arnés, unidades no detalladas).
- No se ofrecen soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Criterio | NemoChonk-Nano-95B-Heretic (este repo) | NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2 | NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW |
|---|---|---|---|
| Tipo de artefacto | Motor de inferencia precompilado + parches sobre `spark.cu` v12.0.0-zhtw | Drafter especulativo DFlash2 | Drafter especulativo EAGLE-3 de 3 taps |
| Parámetros | 95B totales / 7B activos (por nombre) | No disponible | No disponible |
| Contexto | Pool KV de 1M o 2M según paralelismo | Depende del motor que lo invoca | Depende del motor que lo invoca |
| Licencia | MIT | No disponible | No disponible |
| Propósito | Despliegue completo en DGX Spark GB10 | Acelerar decodificación con salida de calidad; `val.df5` 2,4013 a 2,5569 | Arranque conservador con degradación bajo temperatura |

| Criterio | `andginja/spark.cu` (upstream) | Este fork v12.0.0-zhtw |
|---|---|---|
| Plataforma | GB10 / `sm_121a` | GB10 / `sm_121a` |
| Ajustes de idioma | No disponibles | `--zh-tw-bias -3.0`, Tier-1-zhTW / Band-0 (156 125 filas) |
| Visión | No disponible | Pixtral `INTER_CUBIC`, `kMaxVisionImgTokens = 65536` |
| Estrategia especulativa | No disponible | EAGLE-3 + DFlash2 con degradación Bandit a T > 0 |
| Licencia | No disponible | MIT (repo hijo) |

Para comparar con alternativas de modelos del mismo tamaño (por ejemplo, Mixtral u otros MoE de ~90-100B) no hay datos de benchmarks de calidad publicados aquí; la comparativa se limita a diferencias de motor e ingeniería.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo (tamaño de repo 0,0 GB). Es necesario obtener el modelo base `NemoChonk-Nano-95B-A7B-Heretic` por separado, cuya disponibilidad y licencia no se documentan aquí.
- La cuantización NVFP4 introduce riesgo de pérdida de calidad; el autor reporta medir y corregir la brecha en el drafter, pero no se aportan evaluaciones de calidad del modelo cuantizado frente al original.
- Los benchmarks publicados miden velocidad y pruebas funcionales sobre 10 preguntas, con unidades no especificadas en varios casos; no sustituyen a evaluaciones de calidad tipo MMLU, HumanEval o GSM8K.
- Restricción de plataforma: el binario es exclusivamente `aarch64` para `sm_121a` con CUDA 13.1; no está verificado en A100, H100 ni GPU de consumo.
- El sesgo `--zh-tw-bias -3.0` es un ajuste orientado a chino tradicional de Taiwán; puede penalizar la calidad en chino simplificado o en otros idiomas, y no se documentan pruebas en idiomas distintos del chino y el inglés.
- La decodificación especulativa depende de dos drafters externos (EAGLE-3 y DFlash2); sin ellos el rendimiento cae a los valores del modo base, cuyo dato no se reporta.
- El número de descargas y "likes" es cero, y la publicación es muy reciente (creada el 2026-12-29), por lo que no existe validación independiente de las cifras del autor.
- Licencia MIT permite uso comercial y modificación, pero no exime de responsabilidad por los datos usados en los adaptadores de sesgo de idioma (tier zh-TW / Band-0), cuya procedencia y derechos no se detallan.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación del modelo base ni del ajuste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark
- Fork en GitHub (`v12.0.0-heretic-visfix-cjk`): https://github.com/momokokong/spark.cu/tree/v12.0.0-heretic-visfix-cjk
- Drafter DFlash2-zhTW-v2: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2
- Drafter EAGLE-3 3-Tap zh-TW: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Upstream `spark.cu`: https://github.com/andginja/spark.cu
