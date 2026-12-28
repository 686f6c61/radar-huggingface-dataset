# mitomtuna/Kimi-K3.1-Pro-BVT-PAIR8K-2.75bpw-TP12

## Resumen

Kimi-K3.1-Pro-BVT-PAIR8K-2.75bpw-TP12 es una cuantización independiente en formato safetensors del modelo multimodal moonshotai/Kimi-K3.1-Pro, publicada por el usuario mitomtuna. El checkpoint aplica la técnica BVT v3.3 PAIR8K (codec e4m3_pair8k) de cuantización trellis de tasa mixta con una tasa efectiva de 2,7515 bits por peso en los expertos enrutados del bloque MoE, calibrada con activaciones on-policy del conjunto EidoCal-PTQ v1.1.0.

El artefacto está pre-fragmentado para servir en 12 GPU NVIDIA Blackwell sm_120a con topología EP=4 x TP=3 (tp_degree=12), de modo que el modelo completo (incluido el codificador de visión MoonViT, el contexto de 1M tokens y el borrador especulativo) quepa en 12 tarjetas RTX PRO 6000 Blackwell de 96 GB, con aproximadamente 72,64 GiB por GPU en expertos enrutados y unos 2,65M de tokens planificados de caché KV.

Su relevancia radica en que reduce un modelo MoE de gran tamaño a un presupuesto de memoria manejable por nodo sin degradar las capas críticas: embeddings, LM head, MLP densa de la capa 0, las 69 capas de atención KDA, las 24 capas de MLA dispersa DSA con indexer, los 92 expertos compartidos, routers, proyecciones latentes, normas/AttnRes y el codificador MoonViT se conservan en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (híbrido KDA + MLA dispersa DSA) con codificador de visión MoonViT y decodificación especulativa; 92 capas MoE, 896 expertos por capa |
| Parametros totales | No disponible (modelo base moonshotai/Kimi-K3.1-Pro, revisión d9e99b0792a5e93b78ea9bea62a68167e36ddd9e; sin recuento publicado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | BVT v3.3 PAIR8K (codec e4m3_pair8k, FP8 E4M3 8 KiB Pair-LUT); tasa efectiva 2,7515 bpw en expertos enrutados, rango por capa 1,960–3,917 bpw; opciones de tasa low entre 1,50 y 4,00 bpw; BF16 en pesos no expertos; soporte opcional de MXFP8 en línea en proyecciones de entrada KDA |
| Idiomas soportados | No disponible |
| Licencia | kimi-k3.1-pro-license (license: other, con enlace LICENSE en el repo) |
| Formato de pesos | safetensors (1.104 shards BVT, pre-fragmentado TP12); pipeline image-text-to-text |

## Arquitectura y entrenamiento

El modelo base combina 69 capas de atención KDA, 24 capas de MLA dispersa DSA con indexer, 92 capas MoE con 896 expertos por capa (más 92 expertos compartidos), routers y proyecciones latentes down/up, normas/AttnRes y un codificador de visión MoonViT. Sobre esa estructura, esta cuantización sustituye los pesos de los expertos enrutados por representaciones trellis BVT v3.3 con codebook e4m3_pair8k, manteniendo en BF16 todos los componentes sensibles: embeddings, LM head, MLP densa de la capa 0, atención KDA y DSA, expertos compartidos, routers, proyecciones latentes, normas y el codificador de visión. El codificador se ha configurado con el preset max (k=8 circular WAVA, Block-32 LDLQ, scale_iters=1 y H_mid post-activación sin acoplar) y la asignación de tasas es convexa y ponderada por sensibilidad.

La calibración emplea activaciones on-policy generadas por el profesor sin cuantizar Kimi K3.1 Pro en 16 GPU (sin MTP), sobre EidoCal-PTQ v1.1.0 con mezcla mix_E: 55 % raw_text, 20 % assistant y 25 % agentic_reasoning. Se capturaron 985.061 tokens reales sin padding en 548 secuencias, registrando entradas a expertos enrutados, asignaciones de routing y ratios de sensibilidad residual. El control de calidad de routing en las 92 capas (896 expertos cada una) da p99/p10 = 7,54x, Gini = 0,2903 y ningún experto muerto (zeros = 0, lt_100 = 6), y la correlación de Spearman entre sensibilidad y tasa asignada es de 0,9727 (L91 = 3,917 bpw, L92 = 3,842 bpw, L11 = 3,415 bpw, L01 = 2,135 bpw). No se informe de fases de RLHF o DPO propias de esta cuantización.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con contexto de hasta 1M tokens.
- Comprensión de imágenes junto con texto: el pipeline es image-text-to-text y el codificador MoonViT se conserva en BF16.
- Razonamiento agéntico y multi-paso: la evaluación cubre la categoría agentic_reasoning y herramientas estructuradas (structured_tools).
- Dominios evaluados con acuerdo de top-1 superior al 94 % frente al profesor: código, matemáticas, ciencia, grounded_chat, documentación técnica, legal y prosa general.
- Decodificación especulativa mediante el módulo de borrado MTP del modelo base.
- Atención híbrida: 69 capas KDA (atención lineal) y 24 capas de MLA dispersa DSA con indexer.
- Soporte de tool calling y function calling: no se documenta explícitamente en la model card; se infiere de las categorías structured_tools y agentic_reasoning evaluadas, pero el dato no está disponible como declaración formal.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto puede mantener conversaciones multi-turno con historial muy largo e incluir capturas de pantalla del usuario mediante el codificador de visión, sin perder el hilo de incidencias previas.
- Generación de código en producción: el acuerdo de top-1 del 97,68 % en la categoría code frente al profesor sin cuantizar permite usar el checkpoint cuantizado en pipelines de revisión y autocompletado sin reentrenar.
- Análisis de documentos técnicos y legales extensos: domina tech_docs y legal con KLD medio de 0,0284 y 0,0314 nats respectivamente, adecuado para resumnir contratos o especificaciones de cientos de miles de tokens dentro de una sola ventana.
- Asistentes agénticos con uso de herramientas: la categoría structured_tools muestra un 97,06 % de acuerdo de top-1, lo que permite desplegar agentes que invocan APIs y encadenan pasos con múltiples llamadas a funciones.
- Auditoría de imágenes y texto combinados: el pipeline image-text-to-text habilita tareas de grounded_chat sobre capturas, diagramas o fotos acompañadas de consultas escritas.
- Investigación en cuantización y evaluación de modelos: el repositorio publica protocolos de evaluación detallados (EidoCal-PTQ v1.1.0, KLD top-20, NSE por capa) que sirven de referencia reproducible para comparar métodos de compresión.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de fidelidad frente al profesor sin cuantizar, no a benchmarks de tareas estándar como MMLU o HumanEval.

| Metrica | Pure BVT 2.75 bpw | BVT 2.75 bpw + kda-input MXFP8 |
|---|---|---|
| KLD global (nats, IC 95 %) | 0,028046 [0,0234, 0,0332] | 0,027463 [0,0234, 0,0318] |
| KLD mediana | 0,000472 | 0,000442 |
| KLD en prefill (5.056 posiciones) | 0,015304 | 0,015131 |
| Acuerdo top-1 global | 96,22 % | 96,28 % |
| Acuerdo top-1 en prefill | 97,05 % | 97,25 % |
| TV media | 0,035635 | 0,035814 |

| Estilo de interaccion | Filas | Posiciones | KLD medio (nats) | KLD mediana | Top-1 | TV media |
|---|---:|---:|---:|---:|---:|---:|
| raw_text | 128 | 2.176 | 0,016953 | 0,001259 | 96,92 % | 0,031289 |
| assistant | 110 | 1.870 | 0,034692 | 0,000057 | 95,83 % | 0,037472 |
| agentic_reasoning | 78 | 1.326 | 0,036876 | 0,000211 | 95,63 % | 0,040176 |

| Dominio | Filas | KLD medio (nats) | KLD mediana | Top-1 |
|---|---:|---:|---:|---:|
| code | 33 | 0,016949 | 0,000076 | 97,68 % |
| math | 35 | 0,016995 | 0,000142 | 97,65 % |
| grounded_chat | 41 | 0,023402 | 0,001505 | 96,27 % |
| science | 45 | 0,023478 | 0,000744 | 96,47 % |
| tech_docs | 36 | 0,028399 | 0,000697 | 94,61 % |
| legal | 44 | 0,031415 | 0,001019 | 95,59 % |
| structured_tools | 48 | 0,035074 | 0,000079 | 97,06 % |
| general_prose | 34 | 0,047181 | 0,002770 | 94,29 % |

| NSE retenido en capas MoE | Media | Mediana | P95 | L91 / L92 |
|---|---:|---:|---:|---:|
| End-to-end heldout_NSE | 0,02097 (2,10 %) | 0,01931 (1,93 %) | 0,03610 | 0,00441 / 0,00404 |
| w1 ponderado | 0,04810 | — | — | 0,00762 / 0,00832 |
| w2 ponderado | 0,02933 | — | — | 0,00632 / 0,00675 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son de fidelidad respecto al profesor sin cuantizar, obtenidas en 316 secuencias retenidas (5.372 posiciones puntuadas: 5.056 de prefill y 316 de decode1_step) con protocolo de hash 2e46d953bd8fc3277905d974.

## Requisitos de hardware

- VRAM estimada: aproximadamente 72,60–72,68 GiB por GPU en expertos enrutados, sobre 12 GPU, lo que da un checkpoint total de 978,55 GiB (716,5 GB de tamaño de repositorio). Además, unos 2,65M de tokens de caché KV planificados con DCP=4 y C=16.
- GPU recomendadas: 12 x NVIDIA RTX PRO 6000 Blackwell (96 GB) con sm_120a; no hay datos de compatibilidad con A100, H100 u otras generaciones, dado que la topología y el runtime apuntan a Blackwell.
- Placa consumer: no cabe en ninguna GPU de consumo individual; ni siquiera una RTX 4090 de 24 GB se acerca al peso de 978,55 GiB repartido entre 12 tarjetas.
- Opciones de despliegue: el autor menciona el runtime Pure-CuTeDSL Bvt33Pair8kNativeTPMoE sobre los 1.104 shards con EP=4 x TP=3; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Contexto | Calidad frente al profesor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-BVT-PAIR8K-2.75bpw-TP12 | safetensors BVT TP12, 978,55 GiB | 1M | KLD global 0,028; top-1 96,22 % | kimi-k3.1-pro-license | Repositorio Hugging Face public (0 descargas, 0 likes en el momento del registro) |
| moonshotai/Kimi-K3.1-Pro (profesor) | BF16, repartido en 16 GPU | 1M | Referencia | kimi-k3.1-pro-license | Repositorio oficial de Moonshot |
| Otras cuantizaciones BVT del mismo modelo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de alternativas publicadas con la misma topología o bitrate en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha validado en una configuración de hardware muy específica (12 GPU RTX PRO 6000 Blackwell sm_120a, EP=4 x TP=3); no se garantiza su funcionamiento en otras topologías ni con frameworks estándar de inferencia.
- La licencia kimi-k3.1-pro-license es distinta de las licencias abiertas habituales (MIT, Apache 2.0); es responsabilidad del usuario revisar las condiciones para uso comercial antes de desplegarlo en producción.
- Los idiomas soportados no están declarados en la model card; no hay garantía de rendimiento multilingüe fuera de lo evaluado en el conjunto de calibración.
- Riesgo de alucinación heredado del modelo base, no cuantificado en la documentación; las métricas de KLD miden fidelidad frente al profesor, no corrección factual.
- El dominio general_prose presenta el peor acuerdo de top-1 (94,29 %) y el mayor KLD medio (0,0472 nats), por lo que es la categoría con mayor degradación esperada.
- No se han publicado evaluaciones de impacto ético, sesgos ni pruebas adversariales específicas para este checkpoint.
- El repositorio no tiene descargas ni likes registrados en el momento de redactar la ficha, lo que indica que no existe todavía validación comunitaria ni reportes de terceros sobre su comportamiento en escenarios reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mitomtuna/Kimi-K3.1-Pro-BVT-PAIR8K-2.75bpw-TP12
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Conjunto de calibración EidoCal-PTQ: https://huggingface.co/datasets/eidonix/eidocal-ptq
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
