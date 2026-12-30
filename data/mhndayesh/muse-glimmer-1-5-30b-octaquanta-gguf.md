# mhndayesh/Muse-Glimmer-1.5-30B-OctaQuanta-GGUF

## Resumen

Muse-Glimmer-1.5-30B OctaQuanta (ODCE8) es una cuantizacion experimental en formato GGUF de un unico archivo del modelo base `meta-models/Muse-Glimmer-1.5-30B`, un modelo de lenguaje denso de 27,85 mil millones de parametros con un proyector de vision opcional (ViT-G/14). La publica el usuario de Hugging Face `mhndayesh`, autor del proyecto OctaQuanta, y la cuantizacion se realiza directamente desde BF16 sin QAT ni QAD, empleando tecnicas como la transformada de Hadamard aleatorizada por bloques de 256 (`RHT`) y codecs vectoriales y de trellis (`E8P12`, `QTIP`, `S4_K`).

El objetivo es comprimir un modelo denso de casi 28.000 millones de parametros hasta el rango de 8,55 a 14,80 GB, de modo que las cinco variantes quepan integras en una unica GPU de 16 GB de VRAM sin descarga a CPU. La propuesta es relevante para desarrolladores que quieran ejecutar un modelo multimodal de gran tamano en hardware de consumo o en GPU de estacion de trabajo economicas, aplicando cuantizacion de 2 a 4 bits con perdida de calidad biodegradable.

El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, y esta marcado como experimental. Su principal caveat es la compatibilidad: los tipos GGML personalizados 47–50 requieren un fork especifico de llama.cpp (`mhndayesh/octaquanta-llama.cpp`, rama `octaquanta`, version v0.5.0 o superior), por lo que llama.cpp estandar y LM Studio no pueden cargar estos archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) con proyector de vision opcional ViT-G/14 |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub para el modelo base; denominado comercialmente "30B") |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (la guia de servido usa `-c 4096` como ejemplo de configuracion) |
| Tipos de cuantizacion | e4l4 (Q4_K en `token_embd`/`output`), `E8P12` (2-bit, tipo 47), `QTIP-2.5` (tipo 48), `QTIP-3.0` (tipo 49), mix QTIP-2.5/3.0, `S4_K` (4-bit, tipo 50); proyector en F16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (archivo unico); proyector multimodal en GGUF F16 (`--mmproj`) |

Variantes disponibles en el repo (tamano, PPL WikiText-2 `60x512`, KLD medio frente a BF16 y acierto Top-1):

| Variante | Codec | Tamano (GB) | PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| `muse15_s4k.gguf` | S4_K (4-bit) | 14,80 | 6,7764 ± 0,1415 | 0,0273 | 93,61 % |
| `muse15_qtip30.gguf` | QTIP-3.0 | 11,68 | 6,9520 ± 0,1452 | 0,0638 | 90,69 % |
| `muse15_qtip_mix.gguf` | QTIP-2.5/3.0 | 10,94 | 7,0435 ± 0,1471 | 0,0859 | 88,98 % |
| `muse15_qtip25.gguf` | QTIP-2.5 | 10,11 | 7,2505 ± 0,1518 | 0,1241 | 86,99 % |
| `muse15_e8p12.gguf` | E8P12 (2-bit) | 8,55 | 8,0740 ± 0,1694 | 0,2705 | 80,23 % |
| `Muse-Glimmer-1.5-30B-mmproj-F16.gguf` | F16 ViT-G/14 | 3,85 | no aplica | no aplica | no aplica |

Referencia: BF16 oficial pesa 55,73 GB (PPL 6,6908 ± 0,1397, KLD 0) e `INT4-Q4_K` oficial 15,69 GB (PPL 6,8444 ± 0,1429).

## Arquitectura y entrenamiento

El modelo base es un transformer denso, segun los tags de la model card (`dense`), de 27,85 mil millones de parametros con un componente multimodal opcional: un proyector ViT-G/14 en F16 que se carga mediante `--mmproj` en `llama-server`. La model card no aporta detalles sobre el numero de capas, dimensiones de atencion, tipo de normalizacion ni funcion de activacion, y no se indica el proceso de entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO).

La innovacion tecnica reside en la cuantizacion de OctaQuanta: se realiza directamente desde BF16 sin QAT ni QAD, con una transformada de Hadamard aleatorizada por bloques de 256 (`RHT`) y codecs vectoriales y de trellis (`E8P12`, `QTIP`, `S4_K`). La variante `S4_K` a 4 bits obtiene una perplejidad de 6,7764 inferior a la referencia BF16 del autor (6,6908 como linea base; el valor cuantizado es ligeramente superior en el dato citado y se califica en la card como "beats Meta!", una afirmacion que debe tomarse con cautela porque las cifras literales muestran PPL superior; la comparacion probablemente alude a la referencia oficial `INT4-Q4_K` con 6,8444). La cuantizacion se valida con pruebas de aguja en contexto y generacion de codigo (20/20 comprobaciones en todas las variantes).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multimodal opcional mediante el proyector ViT-G/14 (procesamiento de imagenes cuando se carga el archivo `mmproj`).
- Generacion de codigo: la model card reporta una comprobacion de codigo pasada (`coding` `merge_intervals` PASS).
- Recuperacion de informacion en contexto largo: supera 20/20 comprobaciones de tipo needle en ventanas de aproximadamente 3.000 y 8.000 tokens (`memo_3k` y `memo_8k`, 5/5 cada una).
- No se menciona soporte de tool calling ni de function calling en la informacion disponible.
- No se menciona soporte nativo de agentes ni razonamiento multi-paso mas alla de lo implicito en la generacion de texto.
- Capacidades multilingues limitadas al ingles declarado.
- Compatible con servidor HTTP local via `llama-server` (endpoints `endpoints_compatible`).

## Casos de uso

- Investigacion de cuantizacion de 2 a 4 bits: el objetivo directo del proyecto; permite reproducir experimentos de cuantizacion vectorial (`E8P12`, `QTIP`, `S4_K`) desde BF16 en GPU de 16 GB para estudiar el compromiso tamano-perdida.
- Ejecucion local de un modelo multimodal de ~28B en GPU de consumo: con 8,55 GB en `e8p12` o 14,80 GB en `s4k` cabe en una RX 9070 XT de 16 GB sin offload a CPU, posibilitando asistentes de texto en escritorio.
- Generacion de codigo en estacion de trabajo unica: la comprobacion `merge_intervals` sugiere calidad funcional aceptable para tareas de codigo pequenas; se usaria con `llama-server` y `-fa 1` para velocidad.
- Servidor API local experimental: `llama-server` expone endpoints HTTP compatibles, utilizable en prototipos de investigacion de bajo coste con un solo archivo GGUF.
- Analisis de documentos con recuperacion en contexto de hasta 8.000 tokens: las pruebas de aguja muestra (`memo_3k`, `memo_8k`) indican capacidad de recuperacion de informacion en contextos medios.
- Pruebas de compatibilidad multiplataforma de cada backend grafico (ROCm, CUDA, Metal, SYCL): el repo mantiene CI y soporte experimental por fabricante para validar kernels personalizados.
- Evaluacion comparativa de codificadores de cuantizacion: las cinco variantes permiten medir el efecto de cada codec sobre la perplejidad y la coincidencia Top-1 en la misma maquina.

## Benchmarks y rendimiento

Se presentan a continuacion los datos recogidos en la model card del autor, medidos en AMD Radeon RX 9070 XT (16 GB, `gfx1201`) con `-ngl 99 -fa 1 -ub 512`. No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

| Modelo | PPL (WikiText-2 60x512) | KLD vs BF16 | Top-1 | pp512 (tok/s) | tg128 (tok/s) | pp2048 (tok/s) | tg128 2-GPU (tok/s) |
|---|---|---|---|---|---|---|---|
| BF16 oficial (ref) | 6,6908 ± 0,1397 | 0,0000 | 100,00 % | — | — | — | — |
| INT4-Q4_K oficial (ref) | 6,8444 ± 0,1429 | — | — | 1.494,0 | 37,7 | 2.173,2 | 31,2 |
| `muse15_s4k` | 6,7764 ± 0,1415 | 0,0273 | 93,61 % | 1.126,3 | 37,0 | 1.680,1 | 30,0 |
| `muse15_qtip30` | 6,9520 ± 0,1452 | 0,0638 | 90,69 % | 1.008,8 | 23,2 | 1.507,0 | 20,7 |
| `muse15_qtip_mix` | 7,0435 ± 0,1471 | 0,0859 | 88,98 % | 1.014,3 | 25,4 | 1.512,0 | 22,2 |
| `muse15_qtip25` | 7,2505 ± 0,1518 | 0,1241 | 86,99 % | 1.016,9 | 28,4 | 1.511,9 | 23,6 |
| `muse15_e8p12` | 8,0740 ± 0,1694 | 0,2705 | 80,23 % | 1.250,5 | 44,2 | 1.753,4 | 39,3 |

Notas del autor: `e8p12` rinde +17,2 % en pp512 y +25,8 % en pp2048 frente a INT4-Q4_K oficial en una GPU; en 2 GPU, pp2048 es de 1.753,4 tok/s y tg128 de 39,3 tok/s. Los valores KLD y Top-1 se midieron contra logits de referencia BF16 oficiales. Estado de verificacion: AMD RDNA4 (`gfx1201`) en vivo; CUDA INT8 IMMA (`sm_75+`), Metal y SYCL solo verificados por paridad matematica emulada en host, pendientes de validacion en hardware real.

## Requisitos de hardware

- VRAM estimada: entre 8,55 GB (`e8p12`) y 14,80 GB (`s4k`) para el modelo; con el proyector de vision F16 (3,85 GB) adicionales.
- GPU recomendadas por el autor: AMD Radeon RX 9070 XT de 16 GB, donde las cinco variantes caben integras sin `-ot` (offload a CPU). No se dan recomendaciones especificas para NVIDIA o Apple, aunque se menciona el soporte experimental en CUDA (`sm_75+`), Metal y SYCL.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB de VRAM o mas (por ejemplo RX 9070 XT, RTX 4080/4090), y es especialmente util para modelos de ~28B; en tarjetas de 8–12 GB las variantes `e8p12` y `qtip25` son las mas adecuadas.
- Opciones de despliegue: `octaquanta-llama.cpp` (rama `octaquanta`, v0.5.0+), con servidor `llama-server` y binarios precompilados de Windows (`octaquanta-llama-v0.5.0-win-x64-rocm-rdna234.zip` y `cpu-avx2`). No es compatible con llama.cpp estandar ni con LM Studio.
- Latencia y throughput: medidos en RX 9070 XT: 1.126 tok/s en prefill y 37 tok/s en generacion para `s4k`; 1.250 tok/s y 44 tok/s para `e8p12`; en 2 GPU, 1.753 tok/s y 39 tok/s para `e8p12`.
- Advertencia de configuracion en Windows 16 GB WDDM: usar siempre `-ub 512`; con `-ub 1024` se produce un "precipicio" de expulsión de VRAM.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoria y tamano con datos en la informacion proporcionada, salvo las propias referencias internas del proyecto:

| Referencia | Tamano | PPL (WikiText-2) | Velocidad (RX 9070 XT) | Licencia | Uso |
|---|---|---|---|---|---|
| BF16 oficial (base) | 55,73 GB | 6,6908 | — | Apache 2.0 | Maxima calidad, no cabe en 16 GB |
| INT4-Q4_K oficial | 15,69 GB | 6,8444 | 1.494 pp / 37,7 tg | Apache 2.0 | Encaja en 16 GB |
| `s4k` OctaQuanta | 14,80 GB | 6,7764 | 1.126 pp / 37 tg | Apache 2.0 | Mejor PPL que Q4_K oficial a menor tamano |
| `e8p12` OctaQuanta | 8,55 GB | 8,0740 | 1.250 pp / 44 tg | Apache 2.0 | Mas rapido, calidad degradada |

No se dispone de datos de terceros (Llama, Qwen, Mistral, DeepSeek) en la informacion proporcionada para una comparativa externa.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (`octaquanta-llama.cpp`, rama `octaquanta`, v0.5.0+); llama.cpp estandar y LM Studio no cargan los tipos GGML 47–50.
- Estado experimental: validacion en hardware real solo para AMD RDNA4 (`gfx1201`); CUDA, Metal y SYCL estan verificados solo por paridad matematica emulada.
- La variante `e8p12` a 2 bits pierde aproximadamente 20 puntos de coincidencia Top-1 (80,23 %) y eleva el KLD a 0,2705, con PPL de 8,07 frente a 6,69 del BF16.
- La license Apache 2.0 del modelo base aplica a estas derivaciones, aunque el autor no da avisos adicionales sobre uso comercial; no hay informacion sobre sesgos del modelo original.
- Riesgo de alucinacion no cuantificado; los unicos controles reportados son las pruebas de aguja y codigo.
- El modelo base esta entrenado solo en ingles; no hay soporte declarado para castellano ni otros idiomas.
- No se detalla la longitud de contexto maxima; la guia de servido usa `-c 4096`.
- No se menciona soporte de tool calling, function calling ni agentes.
- En ventanas con salida de 8.000 tokens o similar, la cuantizacion de 2 bits puede degradar la recuperacion de informacion; el autor no publica KLD desglosado por longitud de contexto.
- La card contiene una referencia a "beats Meta!" junto a valores de PPL ligeramente superiores al BF16, por lo que la comparativa debe revisarse en el informe tecnico antes de aceptarla.
- No se han publicado datos de sesgo ni de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mhndayesh/Muse-Glimmer-1.5-30B-OctaQuanta-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Proyecto OctaQuanta: https://github.com/mhndayesh/OctaQuanta
- Fork llama.cpp: https://github.com/mhndayesh/octaquanta-llama.cpp
- Releases v0.5.0: https://github.com/mhndayesh/octaquanta-llama.cpp/releases/tag/v0.5.0
- Fork Strata: https://github.com/mhndayesh/octaquanta-Strata
- Modelos Strata en Hugging Face: https://huggingface.co/mhndayesh/Muse-Glimmer-1.5-30B-OctaQuanta-Strata
- Coleccion OctaQuanta: https://huggingface.co/collections/mhndayesh/octaquanta
- Informe tecnico (T031): https://github.com/mhndayesh/OctaQuanta/blob/main/benchmarks/T031_MUSE15_REPORT.md
