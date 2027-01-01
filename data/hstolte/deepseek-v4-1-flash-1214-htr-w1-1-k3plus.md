# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus es una cuantizacion mixta de precision del modelo DeepSeek-V4.1-Flash-1214 (un MoE de 549B parametros) publicada por el usuario hstolte, orientada a ejecutar el modelo completo en un unico equipo AMD Strix Halo con 128 GB de memoria unificada mediante streaming por SSD NVMe. El checkpoint emplea un formato propietario empaquetado con safetensors (no GGUF ni BF16/FP8 estandar) que combina un esquema asimetrico K3/K4 guiado por el estadistico Fisher: capas calientes en `w2` a mayor precision y resto a K3, con un peso medio de 3,125 bits por parametro.

El modelo base es el MoE multimodal de DeepSeek, aqui cuantizado para inferencia de imagen-texto-a-texto con soporte de razonamiento, codigo y tool calling (`|DSML|`). La relevancia de este checkpoint es que debe cargarse con un runtime C++20 especifico, `HTR-Loom-Serve-DeepSeek`, que no usa PyTorch ni Python en la ruta de servicio.

Segun el autor, el checkpoint alcanza una fidelidad QuantMark del 96,47 % y una perplejidad KLD4 de 3,668 frente a 3,664 del teacher oficial FP8/FP4, lo que lo situa cerca de la perdida nula a 3,125 bpw y habilita ejecutar un modelo de 549B en un equipo de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capacidades multimodales de imagen-texto; incluye DSpark-5 (decodificacion especulativa) y Engram de 196,6B |
| Parametros totales | 549B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | K3Plus: cuantizacion mixta de precision asimetrica, K3.00 (k4=12) en `w13` gate+up y K4.00 (k4=16) en `w2` en las 15 capas de mayor Fisher; K3.00 en las 25 restantes; media de 3,125 bpw |
| Idiomas soportados | en, zh, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en formato HTR-W1.1 propio (no GGUF, no BF16/FP8 estandar) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un Mixture of Experts de 549B parametros con arquitectura transformer multimodal (pipeline `image-text-to-text`). La cuantizacion aplicada por hstolte reempaqueta los pesos de los expertos en dos pools: Pool A (K3.00, k4=12, 12,65625 MiB por experto) para las 25 capas con menor activacion Fisher, y Pool B (K4.00, k4=16, 14,0625 MiB por experto) para las 15 capas de mayor Fisher (`L00, L01, L23, L27, L29–L39`). Ademas del esqueleto MoE, el repo incluye un modulo Engram de 196,6B y un borrador especulativo DSpark-5.

Numeros facilitados por el autor sobre el entrenamiento del modelo base: no disponible en la informacion proporcionada. La cuantizacion se valida con la metodologia QuantMark (46 modelos) y la evaluacion KLD4 sobre un conjunto de 6 dominios sin solapamiento, obteniendo perplejidad 3,668 frente a 3,664 del teacher oficial FP8/FP4, y KL exacto de 0,0390 (0,0360 en macro KLD sobre 10 dominios). No se mencionan datos sobre composicion del dataset, RLHF/DPO ni estadisticas de tokens de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multirronda con soporte de imagenes (pipeline `image-text-to-text`).
- Razonamiento multi-paso con etiquetas think (segun se menciona el soporte de razonamiento por evaluacion KLD4 con 0,0106 de KL y 97,24 % Top-1).
- Generacion y analisis de codigo (0,0235 de KL y 97,33 % Top-1 en el bloque Code de KLD4).
- Tool calling con marcas `|DSML|`, compatible con interfaces OpenAI y Anthropic HTTP/SSE en el runtime recomendado.
- Capacidad multimodal: preprocesamiento de imagenes nativo en el runtime `HTR-Loom-Serve-DeepSeek`.
- Capacidades multilingues: ingles, chino y otras lenguas sin enumerar.
- Reanudacion exacta de prefijos en frontera 128 (procedimiento de prompt caching propio del runtime).
- Decodificacion especulativa DSpark-5 con opcion `--spec-shed` para ajustar el presupuesto de especulacion.
- Gestion de expertos en cache UMA (HtrExpertCache) con anticipacion de router y lectura O_DIRECT por `io_uring` sobre NVMe.

## Casos de uso

- Inferencia local de un MoE de 549B en un solo equipo Strix Halo de 128 GB: el checkpoint esta pensado para ejecutarse con el runtime propio y eliminar la necesidad de un servidor multi-GPU. Es adecuado por el diseno del empaquetado y el streaming por SSD a traves del cache UMA.
- Asistentes de codigo con tool calling: el modelo usa `|DSML|` y la fidelidad de codigo medida es alta (KL 0,0235), por lo que puede integrarse en flujos con herramientas via HTTP/SSE compatible con OpenAI y Anthropic.
- Analisis de imagen y texto combinado en entornos de accesibilidad o catalogado: el pipeline image-text-to-text permite describir imagenes y responder preguntas sobre ellas en un equipo de escritorio de gama alta.
- Preguntas y respuestas multilingues: soporte en, zh y multilingue, adecuado para asistencia tecnica en documentacion bilingue.
- Prototipado de agentes en local: el runtime expone reanudacion de prefijos y decodificacion especulativa DSpark-5, util para pipelines de varias iteraciones sobre prompts largos sin reenviar todo al modelo.
- Evaluacion comparativa de cuantizaciones: el repo incluye evaluaciones QuantMark y KLD4 frente a otros checkpoints de DeepSeek-V4.1-Flash, util para estudiar el efecto de precision K3/K4 sobre dominios concretos.
- Investigacion sobre streaming de pesos por NVMe: el checkpoint y el runtime sirven como banco de pruebas para tecnicas de offloading con cache de expertos y precarga Layer-First.
- Despliegue de servicio compatible con las APIs de OpenAI y Anthropic: el runtime recomienda no usar transformadores ni vLLM por incompatibilidad de formato, pero expone endpoints HTTP/SSE listos para clientes habituales.

## Benchmarks y rendimiento

Datos de evaluacion facilitados por el autor sobre la cuantizacion (no provienen de una fuente independiente en la informacion disponible):

| Metrica | Valor | Referencia / contexto |
|---|---|---|
| Fidelidad QuantMark (46 modelos) | 96,47 % | benchmark QuantMark |
| KL exacto ponderado por token (fp64) | 0,0390 | teacher FP8/FP4 oficial |
| KL macro 10 dominios | 0,0360 | — |
| Top-1 exacto | 92,05 % | — |
| Perplejidad KLD4 | 3,668 | teacher 3,664; Top-1 92,68 %, Top-5 99,30 %, KL 0,0695 |
| KL Reasoning (KLD4) | 0,0106 (Top-1 97,24 %) | bloque razonamiento |
| KL Code (KLD4) | 0,0235 (Top-1 97,33 %) | bloque codigo |
| Comparativa vs Gufo `UD-IQ2_XXS` (128 GB Strix Halo) | KL 0,0390 vs 0,1057 (-2,71x); +4,97 pts Top-1 | publicado en el repo de Gufo |
| Comparativa vs Gufo `UD-Q2_K_XL` (192 GB Gorgon Halo) | KL 1,74x menor | publicado en el repo de Gufo |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelo completo en la informacion disponible.

## Requisitos de hardware

- Peso del repo: 376,6 GB.
- Peso del checkpoint en ejecucion: 208,1 GiB incluyendo DSpark-5 (197,75 GiB de MoE enrutado en streaming).
- Cache de expertos en UMA: aproximadamente 95–105 GiB, cubriendo unos 7.400–8.200 expertos calientes (cerca del 50 % del total enrutado).
- GPU recomendada: una AMD Strix Halo con 128 GB de memoria unificada (Radeon 8060s, `gfx1151`, RDNA 2.4). No esta prevista para A100/H100 ni RTX 4090 por incompatibilidad del runtime y del formato de pesos.
- Almacenamiento: 1 o 2 unidades NVMe Gen4 para streaming de pesos con `io_uring` y O_DIRECT.
- Sistema: entorno bare-host con kernels C++20 (branchless k3p Wave32-SoA sobre `gfx1151`), sin Docker, sin PyTorch y sin Python en la ruta de servicio.
- Opciones de despliegue: exclusivamente `HTR-Loom-Serve-DeepSeek`; llama.cpp, vLLM y Transformers no cargan los safetensors empaquetados HTR-W1.1.
- Latencia y throughput reportados por el autor: decode multiturno 29,5–35,4 tok/s; GPU-only 54,3–74,7 tok/s; techo AR 25,5 tok/s con cache caliente (`T=1`); prefill Layer-First 1.489 tok/s a 24,7K en caliente, 1.100 tok/s en frio con NVMe y 1.083 tok/s a 7,0K; 1.468–1.486 tok/s en 16K–24,7K; DSpark-5 a 21,8 tok/s en 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus (este) | 549B MoE, 3,125 bpw | no disponible | QuantMark 96,47 %; KL 0,0390; PPL KLD4 3,668 | MIT | HTR-W1.1 safetensors empaquetados + HTR-Loom |
| Gufo `UD-IQ2_XXS` (DeepSeek-V4.1-Flash, 128 GB Strix Halo) | 549B MoE, 2 bits uniformes | no disponible | KL 0,1057; Top-1 no publicado en la info disponible | no disponible en la info | cuantizacion tipo GGUF segun la fuente |
| Gufo `UD-Q2_K_XL` (DeepSeek-V4.1-Flash, 192 GB Gorgon Halo) | 549B MoE, 2 bits mixto | no disponible | KL 0,0677 | no disponible en la info | cuantizacion tipo GGUF segun la fuente |
| DeepSeek-V4.1-Flash-1214 (modelo base oficial, FP8/FP4) | 549B MoE | no disponible | PPL 3,664 | no disponible en la info | FP8/FP4 oficial (formato exacto no detallado) |

## Limitaciones y advertencias

- El checkpoint no es compatible con llama.cpp, vLLM, Transformers ni ninguna ruta estandar: solo funciona con `HTR-Loom-Serve-DeepSeek`, lo que ata el despliegue al hardware AMD `gfx1151` y a C++20 en bare-host.
- No se dispone de informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base se comporta como un LLM general y el checkpoint no incluye mitigaciones adicionales.
- Contexto maximo no documentado en la informacion facilitada, aunque el runtime publica cifras de prefill hasta 24,7K tokens.
- No se puede medir el impacto de la cuantizacion en tareas fuera de los dominios evaluados (KLD4 y QuantMark): el propio autor indica que las cifras son sobre conjuntos concretos y no equivalentes a benchmarks completos tipo MMLU/HumanEval.
- La licencia es MIT segun la model card, pero no se detallan restricciones del modelo base oficial DeepSeek (no disponible en la info); conviene comprobar los terminos del repositorio padre antes de uso comercial.
- El requisito de hardware (128 GB UMA en Strix Halo + NVMe Gen4) es elevado para un equipo individual; sin el runtime y la cache de expertos configurados, el modelo no funcionara en otra plataforma.
- El repo ocupa 376,6 GB: la gestion del almacenamiento y la lectura O_DIRECT sobre NVMe son parte obligatoria del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Release del runtime v0.0.7: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.7
- Benchmark QuantMark (46 modelos) y KLD4: https://github.com/HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons
- Repo QuantMark: https://github.com/kindlingai/quantmark
- Benchmarks publicados de Gufo para DeepSeek-V4.1-Flash: https://github.com/gufo-org/gufo/blob/main/docs/models/deepseek-v4.1-flash.md
