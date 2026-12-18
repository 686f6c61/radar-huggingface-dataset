# capyctl/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una cuantización GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario capyctl (etiquetada con los identificadores shardiolabs y keystone). El modelo base es un transformer MoE de 763,2B parámetros totales según la model card: 551,9B corresponden a un backbone MoE de 384 expertos y 196,6B a tablas de consulta n-gram Engram, con una ventana de contexto nativa de 1M tokens y licencia MIT. Los metadatos del Hub indican 196.613.849.600 parámetros en pesos completos, un dato que no coincide con la cifra de la model card y que conviene verificar.

La relevancia de esta publicación está en el objetivo de despliegue: ofrece cuantizaciones pensadas para ejecutarse en un único nodo con 128 GB de memoria unificada (1× NVIDIA GB10) y también en nodos más pequeños de 16–80 GiB mediante caché LRU de expertos MoE. La variante recomendada, Spark-110G-v2, ocupa 110,45 GiB de backbone más 103,00 GiB de Engram en NVMe, preservando los 384 expertos en las 40 capas, algo poco habitual en cuantizaciones agresivas de modelos MoE de este tamaño.

El repo ocupa 349,5 GB y está dividido en 9 shards GGUF más un shard independiente de Engram. La cuantización se generó con llama.cpp 1.1.1-dev a partir de pesos BF16+MXFP4 sin pérdida y una matriz de importancia de calibración de 792 chunks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone de 384 expertos (40 capas) y tablas Engram n-gram |
| Parametros totales | 763,2B según model card (551,9B MoE + 196,6B Engram); 196.613.849.600 en metadatos del Hub (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | Mezcla por tensor: Q6_K, Q5_K, Q4_K, IQ2_XXS, IQ1_S, IQ4_NL (Engram), BF16, F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 shards + shard Engram independiente) |
| Tamano del repo | 349,5 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Runtime | llama.cpp 1.1.1-dev (0da2b84+) |
| Descargas / likes | 24.772 / 0 |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 384 expertos enrutados por capa a lo largo de 40 capas, complementado con tablas de consulta n-gram Engram (196,6B parámetros) que se adjuntan mediante el flag `--ple` y se cargan de forma perezosa desde NVMe con `--lazy-mode on`. La model card no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO.

La cuantización se realizó con llama.cpp 1.1.1-dev (commit 0da2b84) partiendo de pesos BF16+MXFP4 sin pérdida y una matriz de importancia de calibración de 792 chunks con licencia MIT. La asignación de precisión es heterogénea por tipo de tensor: embeddings, output y engram_kv en Q6_K; atención Q/K/V y proyecciones de salida entre Q6_K (capas 0–9), Q5_K (10–26) y Q4_K (27–39); expertos compartidos en Q6_K (capas 14–26) y Q5_K (resto); indexer y compresor en BF16; normas, routers, gates, biases y matrices hyper-connection en F32. Los expertos enrutados (104,41 GiB) usan IQ2_XXS en `ffn_down_exps` de las capas 19–39 (21 tensores) e IQ1_S en los 99 tensores restantes, manteniendo los 384 expertos en todas las capas. El shard Engram independiente (103,00 GiB) está cuantizado en IQ4_NL.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1M tokens nativos).
- Razonamiento matemático: 96,67% en AIME 2025 y 93,94% en HMMT Feb 2026 con `effort=50`.
- Generación de código: 97,0% en HumanEval-164 (100% en casos no truncados).
- Tool calling / function calling: 30/30 en Tools-30 con temperatura 0.
- Modo de razonamiento configurable mediante `--reasoning-format auto` y parámetro `effort`.
- Decodificación especulativa con draft model DSpark Q8_0 (k=3) para acelerar inferencia.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con 128 GB de memoria unificada: el modelo cabe completo en GPU con `4×32k Q8_0` y KV cache cuantizado, alcanzando 22,74 tok/s (C1, 256t) y 53,56 tok/s agregados en concurrencia 4. Adecuado para equipos que necesitan un modelo de razonamiento de clase frontera sin depender de la nube.
- Despliegue en nodos de 64 GB con caché LRU de expertos MoE: con `--moe-cache-mib 44000` se obtiene 14,42 tok/s en caliente, y con DSpark Q8_0 se sube a 17,57 tok/s en caliente y 19,95 en pico. Útil para servidores con una única GPU de 64 GB donde no cabe el modelo completo.
- Agentes con tool calling en producción: el 30/30 en Tools-30 con temperatura 0 y el soporte de `--jinja` permiten integrarlo en pipelines de agentes que encadenan llamadas a funciones y razonamiento multi-paso.
- Generación de código en entornos con requisitos de soberanía de datos: el 97,0% en HumanEval-164 y la licencia MIT permiten usarlo en CI/CD o asistentes internos sin restricciones comerciales.
- Razonamiento matemático y análisis cuantitativo: 96,67% en AIME 2025 y 93,94% en HMMT Feb 2026 con `effort=50` lo hacen adecuado para tareas de resolución de problemas matemáticos de competición y verificación de cálculos.
- Procesamiento de documentos extensos: la ventana nativa de 1M tokens permite analizar contratos, informes o repositorios completos en una sola pasada; en la configuración de 128 GB se recomienda `-c 131072` por límites de memoria, ampliable según el hardware.
- Evaluación de modelos y benchmarking interno: las métricas publicadas (WikiText-2 PPL 4,9244, GSM8K-250 97,2%, HumanEval-164 97,0%) sirven como referencia reproducible con llama.cpp para comparar configuraciones de cuantización y caché.

## Benchmarks y rendimiento

Resultados publicados en la model card para `1× NVIDIA GB10` con llama.cpp 1.1.1-dev (0da2b84):

| Metrica | Spark-110G v1 | Spark-110G-v2 |
|---|---:|---:|
| Throughput 128 GiB full GPU (C1 / C4 agg) | 18,0 / 47,0 tok/s | 22,74 (256t) / 19,34 (512t) C1 · 53,56 C4 agg |
| Throughput 128 GiB + DSpark Q8_0 (k=3) | 23,87 warm / 28,46 peak | 26,50 warm / 31,07 peak |
| Throughput 64 GiB + DSpark Q8_0 (k=3) | 15,96 warm / 17,60 peak | 17,57 warm / 19,95 peak |
| Throughput 64 GiB plain | 12,78 warm | 14,42 warm |
| WikiText-2 PPL (64×512) | 5,0153 ± 0,0915 | 4,9244 ± 0,0889 |
| Tools-30 (C4, temp=0) | 30/30 (100%) | 30/30 (100%) |
| GSM8K-250 (C4, temp=0) | 243/250 (97,2%, 1 trunc) | 243/250 (97,2%, 0 trunc) |
| HumanEval-164 (C4, temp=0) | 154/164 (93,9%) | 159/164 (97,0%) |
| AIME 2025 (30 items, effort=50) | 29/30 (96,67%) | 29/30 (96,67%) |
| HMMT Feb 2026 (33 items, effort=50) | 28/33 (84,85%) | 31/33 (93,94%) |

Tiempo de arranque en 128 GiB full GPU: 17,8 s en v1 y 15,0 s en v2, con 111,65 GiB de GPU ocupados y 3,5–4,1 GiB libres.

## Requisitos de hardware

- VRAM para inferencia: 110,45 GiB de backbone (Spark-110G-v2) más 103,00 GiB de shard Engram en NVMe cargado perezosamente; en modo 128 GB full GPU el consumo observado es de 111,65 GiB.
- GPU recomendada: 1× NVIDIA GB10 con 128 GB de memoria unificada para ejecución 100% GPU-resident; también funciona en nodos de 64 GiB con caché LRU de expertos MoE (`--moe-cache-mib 36000` o `44000`) y en nodos de 16–80 GiB con la misma técnica.
- Cabe en consumer GPU: no en el sentido habitual; el modelo completo no cabe en una RTX 4090 (24 GB) ni en una GPU de 48 GB. Con `--cpu-moe` y caché LRU podría ejecutarse en configuraciones de 16–80 GiB, pero la model card solo reporta mediciones en 64 GiB y 128 GiB.
- Opciones de despliegue: llama.cpp 1.1.1-dev (0da2b84+) mediante `llama-server`; el repo está etiquetado para llama.cpp. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 22,74 tok/s C1 y 53,56 tok/s C4 agregados en 128 GB full GPU; 14,42 tok/s en 64 GB plain; hasta 31,07 tok/s en pico con DSpark Q8_0 en 128 GB.
- Nota de configuración: en memoria unificada nunca debe combinarse `--cpu-moe --moe-cache-mib` con `--load-mode dio`; debe usarse `LLAMA_MOE_CACHE_DIRECT_IO=1 --load-mode mmap --no-host --lazy-mode on --moe-cache-cpu-share 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B (551,9B MoE + 196,6B Engram) | 1M | MIT | BF16/MXFP4 | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-GGUF Spark-110G-v2 (esta ficha) | 763,2B según model card | 1M nativo; 128k en config 128 GB | MIT | GGUF (9 shards + Engram) | Hugging Face (capyctl) |
| DeepSeek-V4.1-Flash-1214-GGUF Spark-110G v1 | 763,2B según model card | 1M nativo | MIT | GGUF | Hugging Face (capyctl) |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada; la comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- Discrepancia en el recuento de parámetros: la model card indica 763,2B totales, pero los metadatos del Hub registran 196.613.849.600 parámetros en pesos completos. Conviene verificar antes de planificar despliegues.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe del modelo.
- Cuantizaciones muy agresivas en expertos enrutados (IQ1_S e IQ2_XXS): aunque los benchmarks publicados muestran calidad alta, la pérdida en tareas fuera de las evaluadas puede ser mayor; la PPL en WikiText-2 (4,9244) es el único indicador de degradación general reportado.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación; el modelo es de razonamiento y generación, sin mecanismo de citación verificado.
- Restricciones de licencia: MIT permite uso comercial sin restricciones, pero el modelo base debe verificarse por si impone condiciones adicionales (la model card indica MIT también para el base).
- Dependencia de llama.cpp 1.1.1-dev (0da2b84+): las configuraciones y métricas publicadas requieren esa versión concreta; versiones anteriores pueden no soportar `--ple`, `--lazy-mode` o `--moe-cache-mib`.
- Configuración de memoria unificada sensible: combinar `--cpu-moe --moe-cache-mib` con `--load-mode dio` provoca fallos según la advertencia de la model card.
- Contexto efectivo limitado en configuraciones pequeñas: en 128 GB se recomienda `-c 131072` en lugar del 1M nativo por límites de KV cache; en 64 GB se reduce a `-c 65536`.
- Repo de 349,5 GB: requiere espacio en disco considerable y descarga de 9 shards más el shard Engram independiente.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad publicadas en la información disponible.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/capyctl/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio llama.cpp: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
