# hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4

## Resumen

`hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4` es una cuantizacion FITQ 1.0 (`t4`) del drafter especulativo DFlash-2 extraido de `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo generativo completo: es un componente auxiliar de decodificacion especulativa que propone tokens candidatos para que el modelo objetivo (Muse-Glimmer-1.5-30B) los verifique de forma lossless. El artefacto ocupa 1,496 GB en disco (1,393 GiB en VRAM activa) y elimina por completo las matmuls 2D en BF16, por lo que no requiere `cuBLASLt`.

Su relevancia actual es de ingenieria de inferencia: permite acelerar entre 5,47x y 6,875 tokens aceptados por paso sobre el modelo base en GPUs de gama media, con un runtime minimo (`HDLab Lightning`, 19-55 MiB de instalacion) que reduce en un 99% el espacio de dependencias frente a un stack tipico de PyTorch/vLLM. El autor recomienda esta variante `t4` solo cuando hay VRAM abundante (24 GB o mas); para GPUs de 12 o 16 GB existe una variante `t2` un 43% mas pequena con la misma tasa de aceptacion greedy.

El modelo se publica bajo Apache-2.0, con 0 descargas y 0 likes en el momento de la consulta (creado el 20 de diciembre de 2026), lo que lo convierte en un artefacto muy reciente y sin validacion comunitaria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlash-2 (5 capas + `fc`, 36 tensores empaquetados) sobre el modelo base Muse-Glimmer-1.5-30B |
| Parametros totales | No disponible (el repo declara 81 tensores fuente y 117 payloads verificados; no se indica el recuento de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible para el drafter; el sistema medido alcanza 107.776 tokens KV con `t2-ldlq` y 9,40M tokens KV en servidor HTTP con `n_active=8` |
| Tipos de cuantizacion | FITQ 1.0: `exact:32` (32 tensores), `packed:36` en formato `t4`, `plain8:13`, `signs:36`; 724.608 escalas FP16 finitas |
| Idiomas soportados | No disponibles (la evaluacion del autor usa prosa coreana sintetica y generada) |
| Licencia | Apache-2.0 (modelo base y motor de inferencia) |
| Formato de pesos | `drafter.fitq` (formato propietario FITQ 1.0, `TP=1`), acompanado de `drafter.fitq.sha256` |

Metricas de almacenamiento declaradas:

| Metrica | Valor |
|---|---|
| Tamano en disco | 1.496.082.624 bytes (1,496 GB / 1,393 GiB) |
| Pesos activos en GPU | 1.426,8 MiB (1,393 GiB): `packed:t4` 1.219,3 MiB + `plain8` 206,7 MiB + `exact:BF16` 0,7 MiB |
| SHA-256 | `67df2b7552c681ba6f85c99d345ed8c1f03b63ed6f3f4f3a0a3babc5d9f7ff7c` |
| weights_sha256 | `a4169939342e9dae318ee4f2c6254eefdb6e6d305a23f8dc19a3e5cc15481989` |
| Verificacion | `fitq verify PASS` (`TP=1`) |

## Arquitectura y entrenamiento

El artefacto implementa un drafter de decodificacion especulativa DFlash-2 cuantizado con FITQ 1.0 en modo `t4`. La estructura reportada consta de 5 capas mas una capa `fc`, con 36 tensores en el grupo `packed:t4`, 13 tensores en `plain8` (con rotacion `(1,1)`) y 32 decenas de tensores en `exact:BF16` correspondientes a normas y sesgos. La innovacion tecnica principal es la eliminacion total de matmuls 2D en BF16: todos los productos matriciales se resuelven mediante pesos empaquetados y codigos auxiliares, de modo que el runtime no invoca `cuBLASLt` ni ninguna biblioteca externa de algebra GPU.

Los grupos auxiliares cuantizados en `plain8` conservan una fidelidad alta respecto a la linea base BF16: `predecessor_codebook` (`[202048, 256]`) con SQNR de 41,73 dB y coseno 0,999966; `successor_codebook` (`[202048, 256]`) con 38,53 dB y coseno 0,999930; los 10 tensores `conv.kernel_projection.weight` (`[1664, 6656]`) entre 38,24 y 39,56 dB; y `hidden_projection.weight` (`[256, 6656]`) con 36,62 dB. El autor no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si el drafter original paso por RLHF o DPO; la informacion disponible solo cubre el proceso de cuantizacion y sus verificaciones.

## Capacidades

- Aceleracion de decodificacion especulativa: propone tokens candidatos que el modelo objetivo Muse-Glimmer-1.5-30B verifica con coincidencia exacta de token-ID, manteniendo la salida greedy lossless.
- Tasa de aceptacion medida de 6,875 / 6,412 / 6,269 / 6,000 tokens aceptados por paso para `C=1`, `C=2`, `C=3` y `C=4` respectivamente, identica a la de la variante `t2`.
- Operacion sin dependencias de `cuBLAS`, `cuBLASLt`, cuDNN, Triton ni NCCL: solo requiere `libcudart` en Linux y ninguna DLL de NVIDIA en Windows.
- Soporte de modo lossless para `C=4` y, en la variante `t2`, hasta 107.776 tokens KV; con `t4` el KV disponible cae a 43.264 (C=1), 32.000 (C=2), 20.672 (C=3) y 8.448 (C=4) en configuracion `cb1` con codebook en RAM.
- Integracion con el motor `HDLab Lightning`, incluyendo sampler GPU paralelo y `DFlash-2` en lotes multi-slot para servidores HTTP.
- Compatibilidad con cuantizacion de KV `RhtInt8Kv` y grafos CUDA (`HDLAB_GLIMMER_GRAPH=1`).
- No tiene capacidades propias de generacion, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es exclusivamente un componente de inferencia.

## Casos de uso

- Servidores de inferencia con alta concurrencia: el drafter eleva el throughput por usuario un 72% en `C=2` (82,6 tok/s/u) y un 39% en `C=4` (47,8 tok/s/u) frente a decodificacion en lote pura, medido en un servidor HTTP sobre Ampere de 80 GB con `n_active=8` y 9,40M tokens KV. Es adecuado porque el coste de verificacion se amortiza entre slots concurrentes.
- Despliegue en GPUs de 24 GB o mas: con VRAM abundante, `t4` permite mantener el codebook en VRAM (`cb0`) o en RAM (`cb1`) sin sacrificar la tasa de aceptacion, logrando 159,55 tok/s en `C=1` sobre RTX 3060 12 GB y 288,93 tok/s sobre RTX 5080 16 GB.
- Sistemas embebidos o entornos con restricciones de dependencias: el runtime `HDLab Lightning` ocupa 19,0 MiB en Windows `sm_120` y 54,8 MiB en Linux `sm_80;sm_86`, frente a los 6-8 GB de un `pip install vllm` con PyTorch y CUDA, lo que lo hace apto para imagenes de contenedor minimas.
- Pipelines de generacion de codigo en produccion: al ser verificacion exacta de token-ID, la salida greedy es identica a la del modelo base, por lo que se puede insertar en flujos donde no se toleran divergencias respecto a la referencia.
- Analisis de textos largos en lote: los 107.776 tokens KV de la variante `t2` (y 43.264 con `t4` en `C=1`) permiten mantener contexto extenso en memoria mientras se decodifica en paralelo.
- Aplicaciones de servidor en Windows con WSL2: el autor reporta 0 bytes de paginacion WDDM y `post_seal_calls = 0`, lo que evita los picos de latencia asociados a la gestion de memoria de Windows.
- Optimizacion de costes en inferencia autoalojada: al no requerir bibliotecas externas de algebra GPU, el consumo de arranque y el espacio en disco se reducen drasticamente frente a stacks convencionales, algo relevante en nodos multi-GPU con `TP=1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de cuantizacion y de velocidad de decodificacion especulativa.

Metricas de fidelidad de cuantizacion (contra linea base BF16):

| Grupo auxiliar | Tensores | Forma | SQNR (dB) | Coseno | relRMSE |
|---|---:|---|---:|---:|---:|
| `predecessor_codebook` | 1 | `[202048, 256]` | 41,73 | 0,999966 | 0,00819 |
| `successor_codebook` | 1 | `[202048, 256]` | 38,53 | 0,999930 | 0,01185 |
| `conv.kernel_projection.weight` | 10 | `[1664, 6656]` | 38,24-39,56 | 0,999925-0,999945 | 0,01052-0,01225 |
| `hidden_projection.weight` | 1 | `[256, 6656]` | 36,62 | 0,999891 | 0,01475 |

Comparativa de aceptacion en RTX 3060 12 GB (`t3`, `RhtInt8Kv`, draft depth 15, greedy 64 tokens/usuario, `chunk=128`):

| Drafter | GPU `W` | C=1 tok/s / acc / KV | C=2 tok/s / acc / KV | C=3 tok/s / acc / KV | C=4 tok/s / acc / KV |
|---|---:|---|---|---|---|
| `t2-ldlq` (recommended 12/16 GB) | 10.369 MiB | 166,70 / 6,875 / 107.776 | 222,68 / 6,412 / 107.776 | 228,90 / 6,269 / 107.776 | 267,63 / 6,000 / 107.776 |
| `t2` (sin LDLQ) | 10.369 MiB | 122,30 / 5,300 / - | 158,17 / 5,000 / - | 170,32 / 4,906 / 112.640 | 199,82 / 4,727 / 100.416 |
| `t4` (`cb1`, CB en RAM) | 10.980 MiB | 159,13 / 6,875 / 43.264 | 211,44 / 6,412 / 32.000 | 217,56 / 6,269 / 20.672 | 252,94 / 6,000 / 8.448 |
| `t4` (`cb0`, CB en VRAM) | 11.080 MiB | 159,55 / 6,875 / 16.704 | 211,75 / 6,412 / 16.704 | 217,96 / 6,269 / 5.376 | OOM |

Rendimiento bruto por GPU (verificacion greedy exacta, 64 tokens generados):

| GPU / SO | C=1 | C=2 | C=3 | C=4 | C=8 | C=12 |
|---|---|---|---|---|---|---|
| RTX 3060 12 GB (Linux, `sm_86`) | 159,89 (5,47x, `mean_acc=6,875`) | 193,03 (96,52/u) | 195,67 (65,22/u, 192/192) | - | - | - |
| RTX 5080 16 GB (WSL2, `sm_120`) | 288,93 (`mean_acc=6,875`) | 423,32 (211,66/u) | - | 466,05 (116,51/u) | 382,49 (47,81/u) | 348,21 (29,02/u, 768/768) |

Servidor HTTP en Ampere 80 GB (`t4 + DFlash2-FITQ-t4`, prosa coreana unica de 1,6K-3,6K, `temperature=0,75`, 0% cache de prefijo): 137,0 tok/s en `C=1`; 82,6 tok/s/u en `C=2` (+72% frente a lote puro); 47,8 tok/s/u en `C=4` (+39%); 34,2 tok/s/u en `C=8` (+11%, 274 tok/s en decodificacion pura, 9,40M tokens KV con `n_active=8`). Bajo temperatura estocastica, la aceptacion de prosa coreana baja al 58-73% porque la verificacion exige coincidencia exacta de token-ID.

## Requisitos de hardware

- VRAM del drafter `t4`: 1.426,8 MiB (1.393 GiB) de pesos activos; en la practica el total del sistema medido fue de 10.980 MiB (`cb1`, codebook en RAM) y 11.080 MiB (`cb0`, codebook en VRAM) junto al modelo objetivo `t3` de 9.424 GiB.
- GPUs probadas por el autor: RTX 3060 12 GB (`sm_86`, Linux), RTX 5080 16 GB (`sm_120`, WSL2) y Ampere de 80 GB para el servidor HTTP.
- Cabe en GPU de consumo, aunque queda al limite: en RTX 3060 12 GB solo funciona hasta `C=3` (192/192 correctas) y `C=4` provoca OOM en configuracion `cb0`. El propio autor indica que para 12 GB y 16 GB se use la variante `t2` (0,798 GiB).
- Recomendacion del autor: `t4` cuando la VRAM es abundante (24 GB o mas GPU).
- Opciones de despliegue: motor `HDLab Lightning` (Apache-2.0) con `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1`, draft depth 15 y `chunk=128`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos en formato GGUF o safetensors.
- Overhead no relacionado con pesos y KV: 78-240 MiB del arena `F` de `HDLab Lightning`, frente a los 1,0-4,0 GiB de un stack PyTorch/vLLM.
- Throughput observado en `C=1`: 159,89 tok/s en RTX 3060 12 GB y 288,93 tok/s en RTX 5080 16 GB; 466,05 tok/s en `C=4` sobre RTX 5080. El modelo se declara lossless en `C=4` para la variante `t2`.

## Comparativa con modelos similares

| Aspecto | `DFlash2-FITQ-t4` (este) | `DFlash2-FITQ-t2` (recomendado 12/16 GB) | `t2` sin LDLQ | Drafter DFlash-2 sin cuantizar |
|---|---|---|---|---|
| Tamano en disco | 1,496 GB / 1,393 GiB | 0,798 GiB (-43%) | 0,798 GiB | No disponible |
| VRAM activa | 1.426,8 MiB | ~0.798 GiB | ~0.798 GiB | No disponible |
| Tasa de aceptacion `C=1`/`C=4` | 6,875 / 6,000 | 6,875 / 6,000 | 5,300 / 4,727 | No disponible |
| KV tokens `C=1` | 43.264 | 107.776 | No publicado | No disponible |
| Kakikake a 12 GB | Hasta `C=3`; OOM en `C=4` (`cb0`) | Lossless en `C=4`, 267,63 tok/s | - | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | Apache-2.0 (modelo base) |

No se dispone de datos de benchmarks de calidad ni de modelos comparables externos (por ejemplo, drafter de EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere obligatoriamente el modelo `meta-models/Muse-Glimmer-1.5-30B-assistant` (o su variante cuantizada `t3`) y el motor `HDLab Lightning`. Sin ese emparejamiento, `drafter.fitq` no puede ejecutarse.
- En `t4` el margen de KV es muy inferior al de `t2`: 43.264 tokens en `C=1` frente a 107.776, y solo 8.448 en `C=4` con `cb1`. En `cb0` se reduce a 5.376 en `C=3` y provoca OOM en `C=4` sobre 12 GB.
- El formato propietario FITQ 1.0 no tiene soporte conocido en ecosistemas estandar (vLLM, llama.cpp, transformers), por lo que introduce dependencia de un proveedor de runtime unico (`HDLab Lightning`, version 1.0 del formato).
- La verificacion de aceptacion exige coincidencia exacta de token-ID: con `temperature > 0` la aceptacion en prosa coreana cae al 58-73%, muy por debajo del 6,875 greedy, de modo que el beneficio de velocidad en generacion estocastica es sustancialmente menor.
- Los datos de calidad se limitan a SQNR y coseno frente a BF16; no hay evaluaciones de perplejidad, tareas downstream ni sesgos. El mayor error relativo corresponde a `hidden_projection.weight` (relRMSE 0,01475, 36,62 dB).
- Los benchmarks de velocidad se midieron en un unico entorno de prueba (`HDLab Lightning` con configuracion concreta); no hay validacion comunitaria independiente (0 descargas, 0 likes).
- El repositorio incluye `USAGE_POLICY.md` adicional a la licencia Apache-2.0; conviene revisarlo antes de uso comercial. La licencia del modelo base tambien es Apache-2.0.
- Riesgo de alucinacion: no aplica directamente al drafter, pero al ser verificacion exacta greedy, cualquier error de alucinacion del modelo objetivo se propaga sin cambios a la salida final.
- Los idiomas soportados no estan declarados; la unica evidencia empirica de calidad lingüistica es prosa coreana sintetica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante recomendada para 12/16 GB (`t2`): https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Motor de inferencia HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Ficheros del repo: `README.md`, `drafter.fitq`, `drafter.fitq.sha256`, `LICENSE`, `USAGE_POLICY.md`
