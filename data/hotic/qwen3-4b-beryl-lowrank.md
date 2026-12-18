# hotic/Qwen3-4B-Beryl-LowRank

## Resumen

Qwen3-4B-Beryl-LowRank es una coleccion de sidecars (contenedores `.bga`) de bajo rango que actuan sobre el modelo base Qwen/Qwen3-4B mediante tecnicas de activation steering. No es un modelo de pesos completos: son ficheros de entre 342 y 660 KiB que se incrustan en la inferencia del checkpoint base mediante el runtime Beryl (github.com/hotic/beryl, licencia Apache 2.0). El autor es el usuario de Hugging Face `hotic`.

El problema que resuelve es el control del protocolo de salida en tareas estructuradas: SQL estricto sin vallas de codigo y plantillas Ops multiseccion. Segun la model card, partiendo de un Qwen3-4B BF16 que obtiene 0/24 en SQL estricto, el sidecar `qwen3-4b-sql-orthorot-r8.bga` (342 KiB) eleva el resultado a 22/24 con AutoRoute y 0/50 falsos positivos en un conjunto de 50 prompts negativos. Ademas, los mismos ficheros montan sin modificar un solo byte sobre Qwen/Qwen3-4B-AWQ (INT4 con AWQ-Marlin) en SGLang, pasando de 0/12 a 11/12 en SQL fuera de distribucion.

Su relevancia actual radica en la portabilidad entre cuantizaciones: un sidecar entrenado una sola vez en BF16 funciona sobre pesos INT4 sin reentrenamiento y mantiene las 36 capas de KV-cache identicas bit a bit en trafico benigno, con una caida de throughput inferior al 1 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de bajo rango (`BRL1`) sobre transformer Qwen3-4B; inyeccion en 8 sitios MLP (`L18, L20, L22, L24, L26, L28, L30, L32`) y 4 sitios ATTN de AutoRoute (`L10, L12, L14, L16`) |
| Parametros totales | No aplica al sidecar (342-660 KiB); modelo base Qwen3-4B con 36 capas y dimension oculta 2560 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | Sidecars en fp16; compatibles con BF16 y AWQ-Marlin INT4 del modelo base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (el modelo base Qwen/Qwen3-4B queda sujeto a su licencia upstream) |
| Formato de pesos | Contenedor `.bga` con bloques `BRL1`; no son pesos completos en safetensors ni GGUF |

## Arquitectura y entrenamiento

Los artefactos son contenedores `.bga` que encapsulan bloques residuales de bajo rango `BRL1` con rango `r=8` y payloads en fp16. Se entrenan una sola vez en BF16 y se aplican como perturbaciones de activacion en capas concretas del modelo base, no como modificaciones de pesos. Cada fichero declara un operador: `ORTHO_ROT` (rotacion ortogonal) o `LOWRANK_SILU` (transformacion con activacion SiLU). El mecanismo de enrutado `AutoRoute` decide por peticion si se activa el sidecar segun un umbral (por ejemplo 14.667 para SQL y 11.200 para Ops).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la portabilidad entre cuantizaciones: los mismos ficheros montan sobre BF16 y sobre AWQ-Marlin INT4 sin modificar bytes, y en SGLang con Decode CUDA Graphs habilitado. El sidecar `ORTHO_ROT` minimiza el impacto fuera de tarea (0/50 de contaminacion incluso forzado a ON) con la mitad de tamano que `LOWRANK_SILU`, que ofrece mayor capacidad para plantillas multiseccion complejas.

## Capacidades

- Generacion de SQL estricto sin vallas de codigo (fence-free) mediante los sidecars `sql`.
- Generacion de respuestas Ops multiseccion mediante el sidecar `ops`.
- Enrutado automatico por peticion con `AutoRoute`, con umbral configurable y modo de gate por peticion (`X-Beryl-Gate` o campo JSON `beryl_gate`).
- Compatibilidad con inferencia cuantizada INT4 (AWQ-Marlin) heredando las capacidades del modelo base.
- Preservacion bit a bit de la KV-cache en trafico benigno (auditoria SHA-256 sobre 36 capas).
- Soporte de continuous batching en vLLM v1 y SGLang.
- Integracion como plugin sin fork en vLLM v1 y como hook `sitecustomize` en SGLang.
- No anade conocimiento de dominio nuevo ni sustituye a un fine-tuning completo.

## Casos de uso

- Generacion de SQL en produccion: el sidecar `qwen3-4b-sql-orthorot-r8.bga` fuerza salida SQL limpia sin vallas de codigo, lo que simplifica el parseo aguas abajo en pipelines de analitica o agentes de bases de datos. El enrutado automatico evita activar el sidecar en peticiones que no son SQL.
- Plantillas Ops multiseccion: el sidecar `qwen3-4b-ops-silu-r8.bga` estructura respuestas con varias secciones, util en generacion de informes operativos o runbooks automatizados.
- Despliegue sobre modelos cuantizados: al montar sin cambios sobre Qwen/Qwen3-4B-AWQ en SGLang con CUDA Graphs, permite servir en GPU consumer con INT4 manteniendo el control de formato.
- Gateo por peticion en APIs multi-tenant: con `BERYL_PER_REQUEST=1` y la cabecera `X-Beryl-Gate`, un servicio puede activar el sidecar solo en las peticiones que lo requieran, sin afectar al resto del trafico.
- Auditoria de seguridad de inferencia: la verificacion SHA-256 de las 36 capas de KV-cache en trafico benigno permite certificar que el sidecar no altera el comportamiento fuera de su dominio objetivo.
- Investigacion en activation steering: los contenedores `.bga` sirven como banco de pruebas reproducible para estudiar el efecto de perturbaciones de bajo rango en modelos cuantizados, con umbrales y tasas de falsos positivos documentadas.
- Integracion en CI/CD de agentes: el plugin de vLLM v1 permite desplegar el sidecar en un servidor existente sin recompilar el motor, facilitando pruebas A/B entre configuracion stock y configuracion con sidecar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre RTX 5060 Ti 16 GB.

Suite ciega congelada de 94 prompts sin solapamiento (Qwen/Qwen3-4B BF16):

| Configuracion | Tamano | Gate | SQL estricto (24) Fmt/Sem | Ops estricto (20) Fmt/Sem | AutoRoute recall y FP en 50 negativos | Contaminacion 50 negativos forzado ON (KL) |
|---|---:|---|---:|---:|---|---|
| Stock BF16 | 0 KB | Ninguno | 0/24 (0/13) | 0/20 (0/18) | — | — |
| LoRA `down_proj` 8 capas disperso (`r=4`) | 768 KB | Oracle | 21/24 (24/21) | 19/20 (20/19) | Oracle | SQL 15/50 (10.59), Ops 25/50 (8.29) |
| `qwen3-4b-sql-orthorot-r8.bga` | 342 KB | AutoRoute | 22/24 (24/22) | — | 24/24 recall, 0/50 FP | 0/50 (0.794) |
| `qwen3-4b-sql-silu-r8.bga` | 660 KB | AutoRoute | 20/24 (24/20) | — | 24/24 recall, 0/50 FP | 13/50 (9.33) |
| `qwen3-4b-ops-silu-r8.bga` | 660 KB | AutoRoute | — | 17/20 (20/17) | 20/20 recall, 1/50 FP | 39/50 (11.78) |

Servido sobre Qwen/Qwen3-4B-AWQ (INT4, SGLang 0.5.22 con CUDA Graph):

| Artefacto (0 bytes modificados respecto a BF16) | SQL OOD (12) | KV SHA-256 en 36 capas benigno | KV del prefijo SQL activo | Throughput benigno `c=8` (tok/s) | TPOT p50 (ms/tok) |
|---|---:|---|---|---:|---:|
| Stock Qwen/Qwen3-4B-AWQ | 0/12 | baseline | baseline | 931.7 | 7.77 |
| `qwen3-4b-sql-orthorot-r8.bga` (342 KB) | 11/12 (91.7 %) | 6/6 bit-exact | 6/6 bit-exact | 925.1 (-0.71 %) | 7.78 (+0.01 ms) |
| `qwen3-4b-sql-silu-r8.bga` (660 KB) | 11/12 (91.7 %) | 6/6 bit-exact | 6/6 bit-exact | 928.3 (-0.36 %) | 7.78 (+0.01 ms) |

## Requisitos de hardware

- El sidecar anade entre 342 y 660 KiB de memoria, despreciable frente a los pesos del modelo base.
- VRAM determinada por el modelo base Qwen3-4B: en BF16 aproximadamente 8-9 GB; en AWQ-Marlin INT4 aproximadamente 3-4 GB de pesos mas overhead de KV-cache.
- Cabe en GPU consumer: la model card reporta mediciones en una RTX 5060 Ti de 16 GB con la variante AWQ.
- Motores soportados: vLLM v1 (plugin sin fork, continuous batching), SGLang (hook `sitecustomize` con backend Triton, continuous batching) y HF Transformers/PyTorch mediante `LowRankRuntime.attach()`.
- Backends planificados con comportamiento fail-closed: mlx-lm, oMLX, Basalt CUDA, llama.cpp y Metal.
- Throughput y latencia de referencia en la configuracion AWQ INT4 sobre RTX 5060 Ti 16 GB: 925-928 tok/s con concurrencia 8 y TPOT p50 de 7.78 ms/tok, frente a 931.7 tok/s y 7.77 ms/tok del modelo stock.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento SQL estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen3-4b-sql-orthorot-r8.bga` | Sidecar de bajo rango sobre Qwen3-4B | 342 KiB | Heredado de Qwen3-4B | 22/24 BF16, 11/12 AWQ OOD | Apache 2.0 | Hugging Face, runtime Beryl |
| `qwen3-4b-sql-silu-r8.bga` | Sidecar de bajo rango sobre Qwen3-4B | 660 KiB | Heredado de Qwen3-4B | 20/24 BF16, 11/12 AWQ OOD | Apache 2.0 | Hugging Face, runtime Beryl |
| LoRA `down_proj` 8 capas disperso (`r=4`) | Adaptador LoRA con gate Oracle | 768 KiB | Heredado de Qwen3-4B | 21/24 BF16 | No disponible en la informacion proporcionada | Referencia interna del informe Beryl |
| Qwen/Qwen3-4B stock | Modelo completo | 4B | No disponible | 0/24 BF16, 0/12 AWQ OOD | Licencia upstream de Qwen3-4B | Hugging Face |

## Limitaciones y advertencias

- Alcance restringido: los sidecars moldean el protocolo de salida y el comportamiento en tareas localizadas; no inyectan conocimiento de dominio nuevo ni sustituyen a un fine-tuning completo.
- No rescatan checkpoints base cuyo decodificado ya ha colapsado bajo cuantizacion extrema sin calibrar, por ejemplo RTN de 3 bits.
- El sidecar `LOWRANK_SILU` muestra mayor contaminacion fuera de tarea cuando se fuerza a ON (13/50 en SQL y 39/50 en Ops) frente a `ORTHO_ROT` (0/50); la eleccion del operador implica un compromiso entre capacidad y radio de impacto.
- El modelo base Qwen/Qwen3-4B queda sujeto a su propia licencia upstream, distinta de la Apache 2.0 del sidecar.
- El soporte de backends alternativos (llama.cpp, mlx-lm, Metal) esta planificado y falla de forma cerrada, por lo que no es utilizable hoy en esos entornos.
- Al usar `LowRankRuntime.attach()` directamente en PyTorch es obligatorio pasar `model_id="Qwen/Qwen3-4B"` para coincidir con la huella `BRL1` incrustada; un identificador distinto provoca un fallo de emparejamiento.
- Los resultados publicados proceden de conjuntos de evaluacion pequenos (24 y 20 prompts, 12 SQL OOD) y de una sola GPU; no hay datos de idiomas soportados ni de sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hotic/Qwen3-4B-Beryl-LowRank
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante cuantizada del modelo base: https://huggingface.co/Qwen/Qwen3-4B-AWQ
- Codigo, codec y backends del runtime Beryl: https://github.com/hotic/beryl
- Informe empirico de Beryl, seccion 9: https://github.com/hotic/beryl/blob/main/benchmarks/EMPIRICAL_REPORT.md#9-embedded-low-rank-subspace-brl1-frozen-blind-attribution--native-awq-int4-serving-qwen3-4b
- Sumas de verificacion: https://huggingface.co/hotic/Qwen3-4B-Beryl-LowRank/blob/main/SHA256SUMS.txt
