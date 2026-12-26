# arthurhdr/lite-embed-edge-v2

## Resumen

`lite-embed-edge-v2` es un modelo de embeddings de frases bilingue portugues-ingles, orientado a dispositivos de borde ("edge"), publicado por el desarrollador arthurhdr y distribuido bajo licencia MIT. Deriva de dos modelos MIT previos: se inicializa como estudiante a partir de `intfloat/multilingual-e5-small` (384 dimensiones, licencia MIT) y se destila exclusivamente a partir de `BAAI/bge-m3` (1024 dimensiones, licencia MIT) mediante destilacion de conocimiento. El resultado es un codificador con tres niveles nativos de Matryoshka Representation Learning (256, 128 y 64 dimensiones) que permite truncar el vector en tiempo de inferencia sin descargar nuevos pesos.

Su relevancia practica radica en la relacion calidad-tamano: el bundle INT4 ocupa 18,99 MiB en disco, unos 24,7 veces menos que su modelo estudiante de partida y 217,6 MiB menos que `ibm-granite/granite-embedding-107m`. En evaluacion externa sobre 12 tareas oficiales de MTEB v2 (14 subconjuntos, excluyendo Tatoeba) obtiene 68,22 puntos globales en configuracion INT4 a 256 dimensiones, por encima de `granite-embedding-107m` (67,26) y practicamente a la par de `multilingual-e5-small` original (68,78), que ocupa ordenes de magnitud mas de disco.

El modelo se publica en formato ONNX (libreria `onnx`, pipeline `sentence-similarity`) y forma parte de un ecosistema de tres piezas llamado `lite-embedding-agent`: una CLI en Rust (`lite-embed`), un servidor HTTP compatible con la API de OpenAI y un SDK de Python sin PyTorch. Datos como el numero de parametros, la longitud maxima de contexto o volcado de tokens de entrenamiento no estan disponibles en la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de similitud de frases, destilado de `BAAI/bge-m3`, inicializado desde `intfloat/multilingual-e5-small`; no disponible el detalle arquitectonico interno |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (`int4/`), INT8 (`int8/`), FP32 (`fp32/` de referencia) |
| Idiomas soportados | portugues (PT-BR) e ingles (pt, en) |
| Licencia | MIT |
| Formato de pesos | ONNX (variantes cuantizadas INT4 e INT8; FP32 de referencia) |
| Dimension del embedding | 256, 128 y 64 (Matryoshka, truncables en inferencia) |
| Tamano en disco | 18,99 MiB (INT4), 28,65 MiB (INT8), 108,40 MiB (FP32) |
| Biblioteca declarada | `onnx` |
| Pipeline | `sentence-similarity` |

## Arquitectura y entrenamiento

No se detalla la estructura interna del encoder (numero de capas, dimension oculta ni mecanismo de atencion). Si se documenta que es un modelo de distillation naive: el estudiante parte de `intfloat/multilingual-e5-small` (MIT) y se ajusta para imitar las representaciones de `BAAI/bge-m3` (1024 dimensiones, MIT), que actua como teacher. Esta combinacion se presenta como "100 % MIT, zero Gemma Terms", en contraste con otros embeddings publicados bajo la licencia Gemma.

La innovacion principal es la integracion nativa de Matryoshka Representation Learning en tres tamano (256, 128 y 64 dimensiones), permitiendo truncar el vector en tiempo de inferencia (por ejemplo, si el embedder y el sistema de busqueda usan 128 dimensiones, no hace falta descargar otra variante del modelo). El bundle ONNX se distribuye con cuantizacion selectiva a INT4 e INT8, y los resultados publicados en la model card destacan una cuasi-paridad numerica entre el encodeador de Python y una implementacion en Rust: `mean_cos = 1.00000000`, `min_cos = 0.99999996`, `i8_max_abs_diff = 0` y 0 de 25.600 bits diferentes en 100 pruebas adversariales.

Datos de entrenamiento: no disponibles. La model card no publica numero de tokens, composicion del dataset, ni si hubo tecnicas de RLHF, DPO u optimizacion contrastiva (más alla de la destilacion mencionada).

## Capacidades

- Generacion de embeddings semanticos para similitud de frases, busqueda semantica y recuperacion de informacion (RAG).
- Recuperacion bilingue portugues-ingles, incluyendo alineacion entre idiomas (tareas Belebele PT↔EN reportadas).
- Embeddings truncables en tres niveles (256/128/64) sin reentrenamiento ni nuevos pesos.
- Ejecucion totalmente offline en entornos sin red, con soporte nativo para contenedores con limite de memoria (64 MB hard-cap, medido 38,42 MiB de pico en cgroup).
- Interfaz CLI en Rust, servidor HTTP compatible con API de OpenAI y SDK de Python sin PyTorch.
- Verificacion de integridad SHA-256 en la descarga de pesos.
- Formato ONNX cuantizado (INT4/INT8) ideal para inferencia en CPU.
- No es un generador de texto; no soporta tool calling, agentes ni vision o audio (no disponibles como capacidades del modelo).

## Casos de uso

- **Busqueda semantica en dispositivos de borde**: el modelo ocupa ~19 MiB en INT4 y consume unos 38 MiB de RAM, por lo que puede embeber documentos y consultas en termostatos, routers, impresoras o gateways industriales sin GPU, con arranque en frio de ~92 ms.
- **RAG offline en aplicaciones de escritorio**: una aplicacion local puede indexar notas o documentos y hacer busqueda semantica sin depender de la nube; la variante INT4 a 128 dimensiones sigue superando a `edge-v1` en +1,61 puntos MTEB, lo que permite usar menor huella de vector en almacenamiento sin perder demasiado rendimiento.
- **Sistemas de recomendacion o busqueda de商品 en PT-BR**: la mejora de +7,14 puntos en NanoMSMARCO_pt (48,64) respecto a la version v1 hace al modelo adecuado para busqueda de productos o categorias en plataformas portuguesas, con necesidad de apenas 1 vCPU.
- **Generacion aumentada por recuperacion (RAG) en microservicios con cgroups estrictos**: un contenedor limitado a 64 MB con swap desactivado puede alojar el modelo INT4 con margen (pico medido 38,42 MiB), algo utili para sidecars de embedding en Kubernetes o entornos serverless.
- **Atencion al cliente multilingue bilingue**: el modelo usa embeddings para emparejar consultas en portugues con respuestas o articulos de base de conocimiento en ingles, con latencia caliente de ~8-15 ms (INT8/INT4) en 1 vCPU.
- **Pipeline de CI/CD para deduplicacion o clustering sobre CPU**: al ejecutarse en ONNX sin PyTorch, puede incorporarse a un contenedor pequeno en un runner; la cuantizacion INT8 ofrece ~8 ms p50 con un consumo de 49,66 MiB.
- **CLI de indexado offline**: el comando `lite-embed encode` permite generar embeddings JSON con cuantizacion i8 desde linea de comandos, util en scripts de clasificacion o etiquetado de corpus pequenos.
- **Verificacion de similitud bilingue PT-EN**: con 85,00 puntos en Cross-Lingual Belebele PT↔EN, permite detectar pares de documentos o traducciones equivalentes sin pipeline de traduccion intermedio.

## Benchmarks y rendimiento

La model card publica una evaluacion externa sobre 12 tareas oficiales de MTEB v2 (14 subconjuntos; excluye Tatoeba para evitar contaminacion), con prompts oficiales por modelo y perfilado homogeneo en 1 hilo de CPU (`mteb==2.28.16`). Los datos se reproducen a continuacion.

| Modelo | Licencia | Dim | Disco | RAM pico (1T) | Cold-start (1T) | Warm p50 | PT Avg (6) | XL PT↔EN (2) | EN BEIR (3) | Short-7 Avg | Overall (14) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `google/embeddinggemma-300m` | Gemma | 768 | 1.210,8 MiB | 1.226,6 MiB | 8.095 ms | 156,0 ms | 78,65 | 95,58 | 60,67 | 82,72 | 78,86 |
| `lite-embed-core-v1` (INT4) | Gemma | 256 | 240,4 MiB | 356,3 MiB | 1.665 ms | 63,3 ms | 77,25 | 92,97 | 58,29 | 82,01 | 77,27 |
| `BAAI/bge-m3` (teacher) | MIT | 1.024 | ~2.270 MiB | no disponible | no disponible | no disponible | 76,43 | 92,41 | 49,50 | 77,93 | 73,56 |
| `intfloat/multilingual-e5-small` | MIT | 384 | 470,0 MiB | 981,4 MiB | 8.260 ms | 33,7 ms | 72,06 | 87,17 | 45,96 | 72,31 | 68,78 |
| **`lite-embed-edge-v2` (INT4 256d)** | MIT | 256 | 19,0 MiB | 38,4 MiB | 91,7 ms | 14,8 ms | 71,28 | 85,00 | 44,93 | 73,60 | 68,22 |
| `ibm-granite/granite-embedding-107m` | Apache-2.0 | 384 | 217,6 MiB | 946,5 MiB | 7.685 ms | 54,4 ms | 67,96 | 88,68 | 47,01 | 69,02 | 67,26 |
| **`lite-embed-edge-v2` (INT4 128d MRL)** | MIT | 128 | 19,0 MiB | 38,4 MiB | 91,7 ms | 14,8 ms | 70,03 | 81,41 | 41,53 | 72,87 | 66,16 |
| `lite-embed-edge-v1` (INT4 128d) | MIT + Gemma | 128 | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 69,37 | 80,07 | 36,72 | 72,80 | 64,55 |
| `paraphrase-multilingual-MiniLM-L12` | Apache-2.0 | 384 | 476,4 MiB | 917,4 MiB | 7.037 ms | 30,3 ms | 66,77 | 80,84 | 29,01 | 72,90 | 62,27 |
| **`lite-embed-edge-v2` (INT4 64d MRL)** | MIT | 64 | 19,0 MiB | 38,4 MiB | 91,7 ms | 14,8 ms | 66,39 | 70,69 | 34,45 | 69,83 | 60,62 |
| `static-similarity-mrl-multilingual` | Apache-2.0 | 1.024 | 416,1 MiB | 952,9 MiB | 4.911 ms | 0,3 ms | 58,52 | 70,83 | 38,82 | 65,57 | 58,71 |
| `minishlab/potion-multilingual-128M` | MIT | 256 | 512,5 MiB | 2.438,1 MiB | 6.369 ms | 0,03 ms | 53,90 | 64,30 | 34,20 | 60,76 | 53,84 |

En tareas EN BEIR se citan mejoras de +8,21 respecto a `edge-v1` (SciFact +13,50 -> 60,42; NFCorpus +9,65 -> 27,81; ArguAna 46,56), +7,14 en NanoMSMARCO_pt (48,64) y +4,93 en cross-lingual Belebele PT↔EN (85,00). La retencion interna sobre 720 muestras frente a Gemma-300M se cifra en 94,85 % para INT4 (RAG 97,23 %, STS 98,82 %, CLI 93,22 %, IOT 90,16 %), ~94,8 % para INT8 y 94,85 % para FP32.

Rendimiento por variante en contenedor 64 MB y 1 vCPU:

| Variante | Carpeta | Disco | Pico cgroup | Cold-start (1T) | Warm p50 (1T) | Retencion vs. Gemma-300M |
|---|---|---|---|---|---|---|
| `edge-v2-int4` | `int4/` | 18,99 MiB | 38,42 MiB | 91,7 ms | 14,8 ms | 94,85 % |
| `edge-v2-int8` | `int8/` | 28,65 MiB | 49,66 MiB | 96,5 ms | 8,2 ms | ~94,8 % |
| `edge-v2-fp32` | `fp32/` | 108,40 MiB | no disponible | no disponible | no disponible | 94,85 % |

## Requisitos de hardware

- **VRAM/CPU**: no requiere GPU. Ejecuta en CPU con 1 vCPU; pico de memoria de 38,42 MiB (INT4) y 49,66 MiB (INT8) medidos en cgroup.
- **GPU recomendadas**: no disponibles ni necesarias; el modelo esta optimizado para CPU y dispositivos de borde.
- **Compatibilidad con consumer GPU**: irrelevante para su diseno; no hay datos de ejecucion en GPU (por ejemplo via ONNX Runtime CUDA) publicados.
- **Opciones de despliegue**: ONNX Runtime (`libonnxruntime`), CLI en Rust `lite-embed` (`lite-embed pull edge-int4 --with-ort`), servidor HTTP compatible con OpenAI, SDK de Python sin PyTorch. No se mencionan vLLM, llama.cpp ni Ollama.
- **Latencia y throughput**: cold-start 91,7 ms (INT4) y 96,5 ms (INT8) en 1 vCPU; warm p50 de 14,8 ms (INT4) y 8,2 ms (INT8); el modelo FP32 no reporta latencia. No se publica throughput (frases/s).
- **Nota sobre el FP32**: la variante de referencia ocupa 108,40 MiB y, segun la model card, mantiene el mismo 94,85 % de retencion que INT4.

## Comparativa con modelos similares

| Aspecto | `lite-embed-edge-v2` | `intfloat/multilingual-e5-small` | `ibm-granite/granite-embedding-107m` | `lite-embed-edge-v1` |
|---|---|---|---|---|
| Licencia | MIT | MIT | Apache-2.0 | MIT + Gemma |
| Dimension | 256 (MRL 128/64) | 384 | 384 | 128 (MRL) |
| Disco | 19,0 MiB (INT4) | 470,0 MiB | 217,6 MiB | 17,2 MiB |
| RAM pico (1T) | 38,4 MiB | 981,4 MiB | 946,5 MiB | 34,7 MiB |
| MTEB v2 global | 68,22 | 68,78 | 67,26 | 64,55 |
| PT Avg (6) | 71,28 | 72,06 | 67,96 | 69,37 |
| XL PT↔EN | 85,00 | 87,17 | 88,68 | 80,07 |
| Idiomas | PT-BR y EN | multilingue | multilingue | PT-BR y EN |
| Longitud de contexto | no disponible | no disponible | no disponible | no disponible |

Frente a `intfloat/multilingual-e5-small`, pierde 0,56 puntos MTEB global con 24,7 veces menos de disco y 25,5 veces menos de RAM pico. Frente a `granite-embedding-107m`, lo supera en 0,96 puntos ocupando 11,5 veces menos disco. Frente a `lite-embed-core-v1` (Gemma, 256d, 77,27 MTEB), pierde 9,05 puntos pero ocupa 12,7 veces menos disco y elimina la restriccion de licencia Gemma.

## Limitaciones y advertencias

- **Cobertura linguistica limitada**: solo portugues (PT-BR) e ingles; en otros idiomas no hay garantia de calidad, y el modelo se evalua sobre tareas PT/EN.
- **Calidad inferior a los modelos de mayor tamano**: 68,22 frente a 73,56 de `BAAI/bge-m3` o 78,86 de `embeddinggemma-300m`; no es adecuado para tareas donde la precision maxima sea el criterio dominante.
- **Contexto maximo no documentado**: no se publica la longitud de secuencia soportada; para documentos largos conviene trocear en segmentos y verificar empiricamente la longitud aceptable.
- **Datos de entrenamiento no publicados**: no hay informacion sobre composicion del dataset, numero de tokens ni filtrado de sesgos, por lo que no puede auditables sesgos de forma reproducible.
- **Riesgo de alucinacion**: como todo sistema de recuperacion, puede devolver documentos semanticamente cercanos pero irrelevantes; en RAG conviene combinar con umbrales de similitud y reordenacion.
- **Licencia**: el modelo es 100 % MIT, pero el ecosistema se distribuye junto a herramientas en Rust y un servidor HTTP propio que deben verificarse antes de integrar en produccion.
- **Ecosistema muy temprano**: 0 descargas y 0 likes en Hugging Face en el momento de la publicacion; el codigo depende de repositorios en el perfil del autor (`lite-embedding-agent`) y no de una organizacion consolidada.
- **Integridad de pesos**: la CLI verifica SHA-256 en la descarga; si se usa ONNX directamente, conviene aplicar una verificacion equivalente.
- **Paridad Python/Rust**: los datos de bit-exactitud se reportan para 100 pruebas; en producción con entradas fuera de distribucion conviene monitorizar diferencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthurhdr/lite-embed-edge-v2
- Repositorio del ecosistema `lite-embedding-agent`: https://github.com/arthurhdr/lite-embedding-agent
- Modelo base (teacher): https://huggingface.co/BAAI/bge-m3
- Modelo base (estudiante de partida): https://huggingface.co/intfloat/multilingual-e5-small
- Version anterior: https://huggingface.co/arthurhdr/lite-embed-edge-v1
- Variante de mayor categoria: https://huggingface.co/arthurhdr/lite-embed-core-v1
- Recursos citados en la model card: `assets/mteb_public_pareto.svg` dentro del repositorio del modelo
