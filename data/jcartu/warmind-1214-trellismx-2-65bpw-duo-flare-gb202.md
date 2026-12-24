# jcartu/WARMIND-1214-TrellisMX-2.65bpw-DUO-FLARE-gb202

## Resumen

WARMIND-1214 TrellisMX 2.65 bpw DUO (v2.2) es un paquete de despliegue de inferencia local, firmado con Ed25519 y distribuido en formato Flare, que empaqueta cuatro perfiles de ejecución (dos de 2x GPU y dos de 1x GPU de 96 GB Blackwell SM120) sobre los pesos cuantizados QAD de 2,65 bits por peso (2.65 bpw v7) derivados de DeepSeek-V4.1-Flash-1214. Lo desarrolla el usuario jcartu dentro de la colección WARMIND, y su base de pesos procede de local-inference-lab.

El objetivo del proyecto no es entrenar un modelo nuevo, sino resolver el problema de servir un modelo multimodal de gran tamaño (base DeepSeek-V4.1-Flash-1214) en estaciones de trabajo con una o dos GPU Blackwell de 96 GB, maximizando concurrencia, velocidad de prefill y capacidad de caché KV sin recurrir a offload completo a memoria del sistema. La versión v2.2 introduce mejoras de layout (`local512`), prefill empaquetado de 1024 tokens, reutilización de draft-head BF16 por shards y retirada de scratch VMM en tiempo de exportación.

Es relevante ahora porque demuestra una integración profunda con kernels de inferencia específicos para SM120 (megakernels persistentes W4A8, router MoE 4-CTA DSMEM, MLA prefill reciclado en registros) y reporta cifras concretas de rendimiento: hasta 997,2 tok/s a C=16 en `gb202-tp2`, 970,5 tok/s a C=16 con `DCP=2`, 1381,5 tok/s a C=32 en modo pool y capacidades de KV en GPU de hasta 11,66M en una sola tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base DeepSeek-V4.1-Flash-1214 es multimodal y el paquete emplea kernels MoE, MLA y DSA indexer (se infiere arquitectura transformer con capas MoE y attention MLA) |
| Parametros totales | No disponible (el conteo de parametros no esta verificado y el autor advierte de no inferir tamano a partir del conteo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como longitud maxima nativa; el paquete reporta capacidades de KV cache de 1,37M, 2,53M, 6,10M y 11,66M tokens segun perfil, y benchmarks a 32K y 128K |
| Tipos de cuantizacion | QAD a 2,65 bits por peso (2.65 bpw v7); pesos empaquetados TrellisMX; MXFP8 en algunas rutas de kernel |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors dentro de un paquete Flare (descarga unificada de 386,6 GiB; tamano total del repo 419,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo base DeepSeek-V4.1-Flash-1214 en la informacion proporcionada: no se indican numero de tokens, composicion del dataset ni uso de RLHF o DPO. Lo que si documenta la model card es la arquitectura de despliegue: los pesos cuantizados a 2,65 bpw se sirven mediante el motor Flare/hyperflare con kernels especializados para SM120 (Blackwell), incluyendo megakernels persistentes W4A8 con steering rank-1 inline por token, router MoE 4-CTA DSMEM, rutas `direct_routes` de CSF, MLA prefill con reciclaje de registros, indexer DSA de batch pequeno y relleno MXFP8 coalescido.

La innovacion tecnica principal del paquete v2.2 es la gestion de memoria y concurrencia: el layout unificado `local512`, el prefill empaquetado de 1024 tokens, la reutilizacion de draft-head BF16 por shards y la retirada de scratch VMM en exportacion permiten mantener cuatro perfiles de despliegue dentro de un unico repositorio de 386,6 GiB (frente a unos 1.501 GiB en cuatro descargas separadas). El perfil `gb202-tp2-dcp2` anade pooling de KV cache con `DCP=2`, y el mecanismo DUO aplica steering inline sin sobrecoste mediante el parametro `steering_scale=1.0`.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base DeepSeek-V4.1-Flash-1214.
- Capacidades multimodales, segun la etiqueta `multimodal` del repositorio y del modelo base.
- Servido en modo concurrencia alta: hasta C=16 en perfiles zero-offload y hasta C=32 en el perfil `gb202-tp2-pool`.
- Prefill empaquetado de 1024 tokens (8192 en `gb202-tp2-pool`, 2048 en `gb202-tp1-pool`).
- Gestion de contexto largo mediante KV cache en GPU: 1,37M tokens en `gb202-tp2`, 2,53M en `gb202-tp2-dcp2`, 6,10M en `gb202-tp2-pool` y 11,66M en `gb202-tp1-pool`.
- Steering inline por token (DUO) configurable como valor por defecto del servidor mediante `--core-parameter steering_scale=1.0`.
- Soporte de decodificacion especulativa mediante reutilizacion de draft-head BF16 por shards.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Servicio de codigo interactivo en equipo: con `gb202-tp2` sobre 2x 96 GB se alcanzan 997,2 tok/s a C=16 y 32K de contexto, adecuado para varios desarrolladores compartiendo un unico endpoint de generacion de codigo.
- Asistentes de codigo de contexto largo: el perfil `gb202-tp2-dcp2` mantiene 2,53M tokens de KV en GPU y 970,5 tok/s a C=16 con 128K de contexto, util para analisis de repositorios completos.
- Enjambres de agentes en paralelo: `gb202-tp2-pool` sostiene C=32 con 1381,5 tok/s y 6,10M de KV, pensado para orquestaciones multi-agente con muchas sesiones simultaneas.
- Estacion de trabajo individual con una GPU de 96 GB: `gb202-tp1-pool` permite servir el modelo en una sola tarjeta con 64G en VRAM y 120G en RAM del sistema, con 11,66M de KV a C=16.
- Procesamiento de documentos multimodales: al estar etiquetado como multimodal, puede emplearse para tareas que combinen texto e imagen, aunque la model card no detalla las modalidades exactas.
- Evaluacion y benchmarking de inferencia en Blackwell: el paquete incluye perfiles y cifras reproducibles, util para comparar configuraciones de kernels SM120; el autor anuncia una evaluacion Aider Polyglot de 5 ejecuciones y 1.125 casos sobre v2.2.
- Despliegue con control de estilo o comportamiento: el steering DUO inline con `steering_scale` permite fijar un comportamiento por defecto a nivel de servidor sin proxy sidecar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican cifras de rendimiento de inferencia del paquete:

| Perfil | Hardware | Concurrencia | Prefill | KV en GPU | Throughput reportado |
|---|---|---|---|---|---|
| `gb202-tp2` | 2x 96 GB, 100% HBM | C=4 a C=16 | 1024 empaquetado (13.600 / 13.527 tok/s) | 1,37M | 515,6 tok/s (C=4) a 997,2 tok/s (C=16, 32K) |
| `gb202-tp2-dcp2` | 2x 96 GB, 100% HBM + DCP=2 | C=4 a C=16 | 1024 empaquetado (13.553 / 13.416 tok/s) | 2,53M | 507,7 tok/s (C=4) a 970,5 tok/s (C=16, 32K); 956,5 tok/s a 128K |
| `gb202-tp2-pool` | 2x 96 GB, pool 76G/24G | C=32 | 8192 (23.324 tok/s a 128K) | 6,10M | 1381,5 tok/s a C=32 (la tabla de perfiles cita 1.427,2 tok/s) |
| `gb202-tp1-pool` | 1x 96 GB, pool 64G/120G | C=16 | 2048 | 11,66M | No disponible |

## Requisitos de hardware

- GPU: exclusivamente Blackwell SM120 (etiqueta `gb202`), en configuraciones de 1x 96 GB o 2x 96 GB; el paquete no esta pensado para otras arquitecturas.
- VRAM: los perfiles zero-offload (`gb202-tp2`, `gb202-tp2-dcp2`) requieren 2x 96 GB al 100% en HBM; `gb202-tp2-pool` usa 76 GB de VRAM y 24 GB de RAM del sistema; `gb202-tp1-pool` usa 64 GB de VRAM y 120 GB de RAM del sistema (se mencionan sistemas con 128 GB a 384+ GB de RAM).
- No cabe en GPU de consumo: el modelo base es de gran tamano y el despliegue exige GPU de centro de datos con 96 GB por tarjeta.
- Almacenamiento: descarga unificada de 386,6 GiB; repositorio de 419,4 GB.
- Opciones de despliegue: motor Flare/hyperflare con seleccion de perfil mediante `--deployment` (`gb202-tp2`, `gb202-tp2-dcp2`, `gb202-tp2-pool`, `gb202-tp1-pool`) y seleccion de revision (`--revision v2.1`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en el perfil de doble tarjeta con display conectado a GPU 0, la model card advierte de que el headroom de KV disponible se ve afectado.

## Comparativa con modelos similares

| Modelo | Tamano / cuantizacion | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jcartu/WARMIND-1214-TrellisMX-2.65bpw-DUO-FLARE-gb202 (este) | 2,65 bpw QAD, 386,6 GiB | No disponible nativo; KV de 1,37M a 11,66M | Hasta 1381,5 tok/s a C=32; 997,2 tok/s a C=16 | MIT | Hugging Face |
| jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202 | 2,35 bpw QAD | Mayor KV residente no-DCP segun la model card | No disponible | MIT | Hugging Face |
| jcartu/WARMIND-1214-DUO-FLARE-gb202 | MXFP4-CSF sin perdida | No disponible | No disponible | MIT | Hugging Face, para 3x o 4x 96 GB |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE | 2,65 bpw QAD (base de pesos) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente (creado el 2026-12-19) sin validacion externa publicada.
- La model card advierte de que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No hay datos de idiomas soportados ni de sesgos conocidos del modelo base.
- El riesgo de alucinacion del modelo base no esta evaluado en la informacion proporcionada.
- La licencia MIT se aplica al paquete, pero no se detallan las condiciones de la licencia del modelo base DeepSeek-V4.1-Flash-1214; conviene verificarla antes de uso comercial.
- Dependencia estricta de hardware Blackwell SM120 y de los motores Flare/hyperflare; no hay rutas de despliegue alternativas documentadas.
- En configuraciones con display conectado a la GPU 0, el headroom de KV cache se reduce, lo que puede afectar a la concurrencia maxima.
- La evaluacion de calidad Aider Polyglot sobre v2.2 estaba en curso en el momento de la publicacion y no consta en la model card.
- Las cifras de throughput proceden del autor y no de una evaluacion independiente; la tabla de perfiles y el texto difieren ligeramente (1381,5 frente a 1427,2 tok/s a C=32).

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-TrellisMX-2.65bpw-DUO-FLARE-gb202
- Base de pesos: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 2,35 bpw: https://huggingface.co/jcartu/WARMIND-1214-TrellisMX-2.35bpw-DUO-FLARE-gb202
- Variante MXFP4-CSF: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Pull request hyperflare-inference: https://github.com/NVIDIA/hyperflare-inference/pull/1256
- Pull request flashinfer: https://github.com/local-inference-lab/flashinfer/pull/605
- Pull request hyperflare-recipes: https://github.com/local-inference-lab/hyperflare-recipes/pull/547
