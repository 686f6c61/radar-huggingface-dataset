# leventct/NemoChonk-Nano-95B-A7B-EXL3-4.14bpw-SC-H8

## Resumen

NemoChonk-Nano-95B-A7B-EXL3-4.14bpw-SC-H8 es una cuantización EXL3 (ExLlamaV3) del modelo Mistral 5 Nano NemoChonk-95B-A7B en su versión Preview, publicada por el usuario leventct. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 95,2B parámetros totales y 6,7B activos, 512 expertos enrutados, vocabulario Tekken de 262.144 tokens y contexto de 1M de tokens segun la model card.

La cuantización emplea un esquema mixto de precisión: las capas críticas por las que pasa el 100% de los tokens (lm_head, embed_tokens, los 40 mixers, las 4 FFN densas, los 28 shared experts, las 28 proyecciones latentes, el núcleo no experto del head MTP y la torre de visión Pixtral) se mantienen a 8,0 bpw, mientras que los 28 x 512 expertos enrutados del tronco se cuantizan a 4,0 bpw uniformes. El resultado ocupa 50,26 GiB en 8 shards safetensors, con un promedio de 4,14 bpw en el tronco y 4,525 bpw incluyendo escalas y tensores sin cuantizar.

Su relevancia radica en que permite ejecutar un MoE de 95B con visión y contexto de 1M en GPUs de consumo y en configuraciones multi-GPU o con split GPU+CPU para los expertos. La model card reporta una fidelidad respecto al modelo original (stock reference) de 96,96% de Top-1 agreement y 0,00701 de KL media sobre 104.606 tokens de evaluación en 11 dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (32 GDP + 8 DSA mixers, 4 FFN densas, 28 shared experts, 28 x 512 expertos enrutados, MTP de 3 niveles, torre de visión Pixtral de 30 capas) |
| Parametros totales | 95,2B segun model card (metadatos del Hub: 26.925.278.943 tensores de pesos almacenados en esta cuantización) |
| Parametros activos | 6,7B (A7B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | EXL3 mixto: 8,0 bpw en capas críticas y 4,0 bpw uniformes (mul1) en expertos enrutados; 4,14 bpw objetivo de tronco, 4,525 bpw total almacenado |
| Idiomas soportados | no disponible (la model card no detalla idiomas; el tokenizer Tekken usa vocabulario de 262.144 tokens) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (ExLlamaV3, custom_code), 8 shards, 50,26 GiB / 53,97 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con mezcla de atenciones y economías híbridas: 40 mixers compuestos por 32 bloques GDP y 8 bloques DSA, 4 FFN densas, 28 shared experts, 28 proyecciones latentes y 28 grupos de 512 expertos enrutados. Incluye un head MTP (multi-token prediction) de 3 niveles con 512 expertos en su parte experta, y una torre de visión Pixtral de 30 capas con proyector multimodal. El vocabulario Tekken contiene 262.144 tokens y el contexto declarado es de 1M.

La cuantización EXL3 fue calibrada con 256 x 4.096 entradas (662.890 tokens reales) mediante trazas on-policy auto-muestreadas y estratificadas en los tres esfuerzos de razonamiento (68 low, 76 high, 64 max) más 48 filas de tool-calling de Mistral v15 sin fugas (leak-free). El proceso se ejecutó en estado FP32 con 3 streams WideResidual y Hessians ponderados por afinidad de enrutamiento por experto (--moe_affinity_eps 0,01), con 524.288 tokens muestreados por capa en w1 y w2 de los 512 expertos enrutados. Todos los tensores cuantizados (30.230 / 30.230) quedaron estrictamente en 4,0 o 8,0 bpw, sin magnitudes impares ni fallbacks.

No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens de preentrenamiento ni el detalle de las etapas de RLHF o DPO aplicadas por Mistral.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento con tres niveles de esfuerzo configurables: low, high y max, existentes en el modelo base y preservados tras la cuantización.
- Generación y edición de código, incluyendo tareas agénticas (dominios code, code_edit y code_agentic evaluados en la model card).
- Razonamiento matemático (dominio math evaluado).
- Tool calling, incluyendo llamadas en paralelo (tools_parallel), en múltiples pasos (tools_multistep) y clasificación de no-llamada (tools_nocall).
- Capacidades multimodales de visión: pipeline image-text-to-text, con torre Pixtral de 30 capas y proyector multimodal, con QA multimodal verificada de extremo a extremo según la model card.
- Decodificación especulativa mediante el head MTP nativo de 3 niveles.
- Soporte de agentes y razonamiento multi-paso, con especial rendimiento en los dominios de herramientas y agentes.
- Idiomas concretos soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de 1M tokens, lo que permite incluir historiales largos y documentación de producto sin truncar; el esfuerzo de razonamiento se puede fijar en low para reducir latencia en producción.
- Asistentes de código en producción: soporta tool calling paralelo y multi-paso, y puede integrarse en pipelines de CI/CD para revisión de código, aplicación de parches y consulta de APIs; la cuantización conserva un 97,88% de Top-1 agreement en el dominio code.
- Agentes de automatización de tareas: las capacidades de razonamiento multi-paso y el soporte de tool calling permiten orquestar secuencias de llamadas a APIs; la model card reporta 98,57% de Top-1 agreement en tools_multistep y 98,37% en tools.
- Análisis de documentos con imágenes: el pipeline image-text-to-text con torre Pixtral permite procesar capturas, diagramas o páginas escaneadas junto con texto, manteniendo un 8,01 bpw en el encoder y el proyector.
- Resolución de problemas matemáticos asistida: el modelo puede usarse para verificación de cálculos y tutoría, con 98,54% de Top-1 agreement en el dominio math respecto al modelo original.
- Despliegue con presupuesto de memoria ajustado: al ocupar 50,26 GiB en 8 shards y caber en configuraciones multi-GPU o con split GPU+CPU de los expertos, es adecuado para entornos donde el modelo en FP16 o BF16 no cabría.
- Experimentación e investigación sobre cuantización: el checkpoint documentado con métricas de fidelidad (KL, Top-1, ΔPPL) sirve como referencia para trabajo de cuantización de MoE con visión y MTP.

## Benchmarks y rendimiento

Los datos disponibles corresponden a benchmarks de fidelidad de la cuantización frente al modelo original (stock reference), no a benchmarks absolutos tipo MMLU o HumanEval. La evaluación cubre 110 filas retenidas y 104.606 tokens puntuados con el vocabulario completo de 262.144 tokens.

| Metrica | Code & Tools (7 dominios) | WikiText-2 (test) | Global (11 dominios) |
|---|---|---|---|
| KL media exacta | 0,00519 | 0,00794 | 0,00701 |
| KL mediana | 0,00050 | 0,00266 | 0,00130 |
| KL P95 | 0,02150 | 0,03009 | 0,02925 |
| Top-1 agreement | 97,51% | 96,48% | 96,96% |
| Delta de perplejidad (stock a cuantizado) | +0,40% (1,7146 a 1,7215) | +0,28% (5,7759 a 5,7920) | +0,46% (2,3004 a 2,3110) |

| Dominio | Filas | Tokens puntuados | KL media | Top-1 | Delta PPL |
|---|---|---|---|---|---|
| tools | 10 | 1.105 | 0,00157 | 98,37% | -0,13% |
| tools_parallel | 10 | 1.360 | 0,00157 | 99,04% | +0,13% |
| tools_multistep | 10 | 1.263 | 0,00255 | 98,57% | -0,13% |
| tools_nocall | 10 | 7.413 | 0,00729 | 97,15% | +0,64% |
| code | 10 | 13.981 | 0,00458 | 97,88% | +0,36% |
| code_edit | 10 | 13.525 | 0,00348 | 97,86% | +0,27% |
| code_agentic | 10 | 15.095 | 0,00706 | 96,72% | +0,55% |
| math | 10 | 5.807 | 0,00229 | 98,54% | +0,16% |
| chat | 10 | 13.385 | 0,01150 | 95,60% | +0,68% |
| chat_multi | 10 | 11.202 | 0,01115 | 96,04% | +0,94% |
| wiki2 (test) | 10 | 20.470 | 0,00794 | 96,48% | +0,28% |

| Esfuerzo de razonamiento | Top-1 agreement | KL media |
|---|---|---|
| low | 97,01% | 0,00700 |
| high | 96,90% | 0,00746 |
| max | 97,35% | 0,00580 |

No se han publicado resultados de benchmarks absolutos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño almacenado: 50,26 GiB (53,97 GB) distribuidos en 8 shards safetensors; pesos activos por token en decodificación plano: 4,68 GiB.
- VRAM estimada para inferencia: alrededor de 50,26 GiB solo para pesos, más la KV cache correspondiente al contexto configurado; con contexto de 1M la KV cache resultante (no cuantizada) requiere memoria adicional significativa.
- GPU recomendadas: no hay una recomendación explícita del autor; por tamaño, el modelo requiere configuraciones multi-GPU (por ejemplo, H100 o A100 en varios nodos/tarjetas) o bien un servidor de memoria unificada; en consumer GPU individuales como una RTX 4090 de 24 GB no cabe entero.
- Configuraciones compatibles según el autor: GPUs todo-en-VRAM, splits multi-GPU, sistemas con memoria unificada y setups con expertos MoE repartidos entre GPU y CPU (ExLlamaV3 / TabbyAPI).
- Software requerido: ExLlamaV3 1.7.5+ (formato EXL3 con mul1); el modelo no incluye GGUF ni quantizaciones para llama.cpp, Ollama o TGI según la información disponible.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI; vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leventct/NemoChonk-Nano-95B-A7B-EXL3-4.14bpw-SC-H8 (esta ficha) | 95,2B / 6,7B | 1M | Texto + imagen (Pixtral) | mistral-5-ecosystem-open-weight-license | EXL3 safetensors en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2B / 6,7B | 1M | Texto + imagen | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |

No se han identificado en la información disponible otros modelos comparables de la misma categoría ni cuantizaciones alternativas de este mismo base para realizar una comparativa adicional. Los únicos datos de fidelidad son los que compara esta cuantización con el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización introduce un delta de perplejidad pequeño (+0,46% global) pero la distribución de tokens no es idéntica (Top-1 agreement de 96,96%), por lo que hay un 3% de divergencias a nivel de token respecto al original.
- Fidelidad inferior en conversación: los dominios chat (95,60% Top-1) y chat_multi (96,04% Top-1) son los que más divergen del modelo stock, y chat_multi presenta el mayor delta de perplejidad (+0,94%).
- Contexto e idioma: aunque se declara contexto de 1M tokens, la model card no documenta pruebas específicas de rendimiento a longitudes máximas; idiomas soportados: no disponibles.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es "other" y no equivalente a una licencia permisiva; es necesario revisar el archivo LICENSE.md antes de uso comercial.
- Dependencia de software: el checkpoint usa custom_code y exige ExLlamaV3 1.7.5+; no es directamente usable en rumtimes que no soporten el formato EXL3 mul1.
- Estado del modelo: es una cuantización de una versión Preview del modelo base, con fecha de publicación 2026-12-31 y sin descargas ni likes en el momento de la consulta; se recomienda validación propia en los dominios de uso previstos.
- Hardware: la VRAM requerida (más de 50 GiB en pesos) y la ausencia de datos de latencia/throughput hacen necesario un dimensionamiento y benchmarking propios antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/leventct/NemoChonk-Nano-95B-A7B-EXL3-4.14bpw-SC-H8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia (archivo en el repo): LICENSE.md del repositorio citado
- Recursos visuales de la model card: assets/card_kl_divergence.png, assets/card_top1_ppl.png y assets/card_effort_sqnr.png en el repositorio del modelo
