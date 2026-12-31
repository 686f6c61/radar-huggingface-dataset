# mitomtuna/Kimi-K3.1-Pro-BVT-PAIR8K-2.75bpw-TP12

## Resumen

Kimi-K3.1-Pro-BVT-PAIR8K-2.75bpw-TP12 es una cuantización standalone en safetensors del modelo multimodal moonshotai/Kimi-K3.1-Pro, publicada por el usuario mitomtuna el 27 de diciembre de 2026. El checkpoint aplica el método propietario BVT v3.3 PAIR8K con codebook `e4m3_pair8k` (LUT de pares en FP8 E4M3 de 8 KiB) y un bitrate efectivo de 2,7515 bits por peso sobre los expertos enrutados de las 92 capas MoE del modelo base, manteniendo en BF16 las embeddings, el LM head, el MLP denso de la capa 0, las 69 capas de atención KDA, las 24 capas DSA sparse MLA con indexer, los 92 expertos compartidos, routers, proyecciones latentes, normas y el encoder de visión MoonViT.

El problema que resuelve es la huella de memoria del maestro: el checkpoint crudo pesa 978,55 GiB (72,60–72,68 GiB por rank con topología `tp_degree=12`, repartido como `EP=4 × TP=3`), con 224 expertos locales por rank, `local_intermediate=1024` y 1.104 shards BVT. La cuantización deja un repo de 1.939,1 GB. Es relevante ahora porque los tags apuntan a hardware Blackwell (sm120, GB202), a MXFP8 en la entrada KDA y a protocolos de evaluación exacta frente al profesor BF16 de 16 GPUs, con una degradación medida de KLD muy contenida: 0,028046 nats globales y 96,22 % de coincidencia top-1.

El modelo mantiene el pipeline `image-text-to-text`, por lo que cubre entrada conjunta de imagen y texto. La licencia es `kimi-k3.1-pro-license` (campo `other`), heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 92 capas de expertos enrutados (896 expertos/layer), 69 capas de atención KDA, 24 capas DSA sparse MLA con indexer y encoder de visión MoonViT; etiqueta de arquitectura `kimi_k31` |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; no debe inferirse a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BVT v3.3 PAIR8K, codebook `e4m3_pair8k` (FP8 E4M3 single-plane, Pair-LUT de 8 KiB, `sfb=127`, `apply_h128_in`, `apply_h128_mid`), bitrate efectivo 2,7515 bpw (rango por capa 1,960–3,917 bpw); menú de bitrate `low` de 1,50–4,00 bpw en 6 tasas; no expertos en BF16; MXFP8 opcional en la entrada KDA; combinación de precisión de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | `kimi-k3.1-pro-license` (categoría `other`), con restricciones de uso comercial |
| Formato de pesos | safetensors (`bvt_layer_*.safetensors`, `non_expert-*.safetensors`, `bvt_manifest.json`, `config.json`), sharding `tp_degree=12` |
| Metodo de cuantizacion | PTQ con calibración on-policy |
| Tamano del checkpoint | 978,55 GiB crudos; 1.939,1 GB de repo |
| Hardware objetivo | Blackwell sm120 / GB202 / GB202 (GB202 con GB202 citado en tags), FLARE, DFlash2, DUO, Warmind |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Kimi-K3.1-Pro: un transformer de tipo MoE con 92 capas de expertos enrutados y 896 expertos por capa, combinado con dos mecanismos de atención especializados: 69 capas KDA (atención lineal/de estado) y 24 capas DSA sparse MLA con indexer. Completan la pila 92 expertos compartidos, routers, proyecciones latentes down/up, normas/AttnRes y un encoder de visión MoonViT. El checkpoint cuantizado conserva en BF16 todas estas componentes y cuantiza solo el bloque de expertos enrutados.

El procedimiento de cuantización es post-training quantization (PTQ) mediante BVT v3.3 PAIR8K, con preset de encoder `max` (`k=8` circular WAVA, Block-32 LDLQ, `scale_iters=1` y `H_mid` post-activación no acoplado). La calibración usa `EidoCal-PTQ v1.1.0` con una mezcla `mix_E` de 55 % texto crudo, 20 % respuestas de asistente y 25 % trazas de razonamiento agéntico, y con trazas on-policy generadas por el profesor Kimi K3.1 Pro sin cuantizar en 16 GPUs (modo No-MTP). La captura de activaciones de profesor limpio registra 985.061 tokens reales sin padding en 548 secuencias, incluyendo entradas por capa, asignaciones de routing y ratios de sensibilidad residual. La asignación de bitrate se hace por convex hull ponderada por sensibilidad (`spearman_r = 0,9727`), con capas finales a mayor precisión: L91 = 3,917 bpw, L92 = 3,842 bpw, L11 = 3,415 bpw y L01 = 2,135 bpw. El control de calidad de routing da `p99/p10 = 7,54×`, Gini de 0,2903, cero expertos muertos y 6 expertos con menos de 100 asignaciones.

No se informa del número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información disponible; solo se describe la calibración PTQ.

## Capacidades

- Generación de texto multilingüe en el modelo base (idiomas concretos no disponibles).
- Comprensión de imagen y texto con salida de texto (`image-text-to-text`) mediante MoonViT.
- Razonamiento de múltiples pasos y modo de razonamiento agéntico, con trazas usadas para la calibración on-policy.
- Generación de código y matemáticas: en el desglose por dominio, Top-1 de 97,68 % en `code` y 97,65 % en `math`.
- Uso de herramientas estructuradas (`structured_tools`), Top-1 de 97,06 %.
- Llamadas a funciones y agentes: el modelo se calibra con trazas agénticas y routing de expertos dinámico.
- Atención multimodal y de contexto largo mediante capas KDA y DSA sparse MLA (longitud exacta no disponible).
- Decodificación especulativa y optimizaciones FLARE/DFlash2/MXFP8 citadas en los tags y evaluaciones de la model card.

## Casos de uso

- Atención al cliente multimodal: conversaciones multi-turno con adjuntos de imagen; el modelo combina MoonViT con MHA/KDA y 92 expertos compartidos para mantener calidad tras la cuantización.
- Asistentes de código en producción: el modelo mantiene 97,68 % de Top-1 frente al BF16 en dominio `code` y soporta tool calling, por lo que puede integrarse en pipelines de revisión o CI con protocolos estructurados.
- Razonamiento agéntico automatizado: la calibración incluye 25 % de trazas `agentic_reasoning` y el modelo conserva Top-1 de 95,63 % en ese estilo, adecuado para flujos con múltiples llamadas a herramientas.
- Análisis de documentos con tabla e imagen: entrada image-text-to-text más `structured_tools` (97,06 % Top-1) para extracción y respuesta sobre formularios o capturas.
- Balanceo y modelado de expertise por rank: el checkpoint viene con `tp_degree=12` y 224 expertos locales por rank, lo que lo hace apto para despliegues multi-GPU con EP=4 × TP=3 y balanceo de load por capa.
- Evaluación de cuantizaciones y ablaciones: la model card publica KLD exacto por dominio y estilo, y JSONs de evaluación por capa, para comparar el efecto de BVT frente a BF16 en tareas de razonamiento.
- Investigación de cuantización extrema de MoE: con bitrate de 2,7515 bpw y 978,55 GiB crudos, es una referencia para estudiar routing health (Gini, expertos muertos) y sensibilidad por capa.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval ni GSM8K; publica evaluaciones de fidelidad frente al profesor BF16 (KLD exacta top-20 y NSE de activaciones).

NSE de activaciones en held-out sobre las 92 capas MoE:

| Metrica | Media | Mediana | P95 | Capas finales (L91 / L92) |
|---|---:|---:|---:|---:|
| NSE end-to-end MoE | 0,02097 | 0,01931 | 0,03610 | 0,00441 / 0,00404 |
| w1 weighted NSE | 0,04810 | no disponible | no disponible | 0,00762 / 0,00832 |
| w2 weighted NSE | 0,02933 | no disponible | no disponible | 0,00632 / 0,00675 |

KLD top-20 exacta sobre 316 secuencias held-out (5.372 posiciones: 5.056 de prefill y 316 de decode de fin de secuencia):

| Configuracion | KLD global (nats, IC 95%) | Mediana KLD | KLD prefill | Top-1 global | Top-1 prefill | TV mean |
|---|---:|---:|---:|---:|---:|---:|
| BVT 2,75 bpw puro (no expertos BF16) | 0,028046 [0,0234, 0,0332] | 0,000472 | 0,015304 | 96,22 % | 97,05 % | 0,035635 |
| BVT 2,75 bpw + `kda-input` MXFP8 | 0,027463 [0,0234, 0,0318] | 0,000442 | 0,015131 | 96,28 % | 97,25 % | 0,035814 |

Desglose por estilo (BVT 2,75 bpw puro):

| Estilo | Filas | Posiciones | KLD media (nats) | Mediana KLD | Top-1 |
|---|---:|---:|---:|---:|---:|
| `raw_text` | 128 | 2.176 | 0,016953 | 0,001259 | 96,92 % |
| `assistant` | 110 | 1.870 | 0,034692 | 0,000057 | 95,83 % |
| `agentic_reasoning` | 78 | 1.326 | 0,036876 | 0,000211 | 95,63 % |

Desglose por dominio (BVT 2,75 bpw puro):

| Dominio | Filas | KLD media (nats) | Mediana KLD | Top-1 |
|---|---:|---:|---:|---:|
| `code` | 33 | 0,016949 | 0,000076 | 97,68 % |
| `math` | 35 | 0,016995 | 0,000142 | 97,65 % |
| `grounded_chat` | 41 | 0,023402 | 0,001505 | 96,27 % |
| `science` | 45 | 0,023478 | 0,000744 | 96,47 % |
| `tech_docs` | 36 | 0,028399 | 0,000697 | 94,61 % |
| `legal` | 44 | 0,031415 | 0,001019 | 95,59 % |
| `structured_tools` | 48 | 0,035074 | 0,000079 | 97,06 % |
| `general_prose` | 34 | 0,047181 | 0,002770 | 94,29 % |

Ablación FLARE (234 secuencias, 3.978 posiciones, 173k tokens): `kda-shared` MXFP8 con prefill `int8_blk32` da ΔKLD = +0,00059 frente a BF16 (0,02895 vs 0,02836; top-1 95,95 % vs 96,03 %).

## Requisitos de hardware

- El repo ocupa 1.939,1 GB y el checkpoint crudo 978,55 GiB, con 72,60–72,68 GiB por rank en topología `tp_degree=12` (EP=4 × TP=3). La VRAM de inferencia no está formalmente publicada; cualquier cifra de "caída a un solo archivo" no está verificada.
- Hardware objetivo declarado en tags: Blackwell sm120 / GB202, con soporte FLARE, DFlash2, DUO y Warmind.
- No se indica si cabe en GPU de consumo; con un checkpoint de ~979 GiB, un despliegue consumer no es viable sin un esquema de sharding adicional no documentado.
- Opciones de despliegue: no se detallan vLLM, llama.cpp, Ollama o TGI; el checkpoint está preparado como shards safetensors para TP=12 y requiere el runtime correspondiente a BVT v3.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-BVT-PAIR8K-2.75bpw-TP12 | No disponible | No disponible | KLD 0,028046 nats; Top-1 96,22 % vs BF16 | kimi-k3.1-pro-license | Hugging Face (239 descargas) |
| moonshotai/Kimi-K3.1-Pro (BF16) | No disponible | No disponible | Referencia de cuantización | kimi-k3.1-pro-license | Hugging Face |
| Otras cuantizaciones de Kimi-K3.1-Pro | No disponible | No disponible | No disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican datos de MMLU, HumanEval, GSM8K ni evaluación independiente; la evaluación es de fidelidad frente al profesor BF16, no de calidad absoluta.
- La licencia `kimi-k3.1-pro-license` probablemente impone restricciones comerciales; revisar `LICENSE` antes de producción.
- El modelo es de investigación/comunidad (`mitomtuna`), no oficial de Moonshot; su mantenimiento y reproducibilidad no están garantizados.
- El protocolo de cuantización depende de hardware Blackwell (sm120) y de tags como `flare`, `duo` y `warmind`; no se especifica compatibilidad con otras arquitecturas.
- Idiomas soportados no disponibles, por lo que no se puede confirmar cobertura multilingüe tras la cuantización.
- La evaluación de KLD muestra mayor degradación en `general_prose` (0,047181) y `tech_docs` (Top-1 94,61 %), y en estilos `assistant`/`agentic_reasoning`; vigilar en tareas generativas abiertas.
- El tamaño de 1.939,1 GB y la topología TP=12 imponen requisitos de infraestructura altos y un riesgo de fallo por shard durante el despliegue.

## Enlaces

- Modelo: https://huggingface.co/mitomtuna/Kimi-K3.1-Pro-BVT-PAIR8K-2.75bpw-TP12
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: archivo `LICENSE` en el repositorio del checkpoint
- Evaluaciones: JSONs de KLD y `encode_summary.json` incluidos en el repositorio
- Directorio `benchmarks/`: benchmark card, JSON crudo y script de render del repositorio
- Paper, blog, demo o repositorio adicional: no disponibles en la información proporcionada
