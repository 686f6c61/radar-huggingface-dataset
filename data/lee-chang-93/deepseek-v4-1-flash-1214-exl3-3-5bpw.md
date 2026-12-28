# lee-chang-93/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw es una cuantización EXL3 de precisión mixta del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT), publicada por el usuario de Hugging Face lee-chang-93 el 23 de diciembre de 2026. Se trata de un transformer de tipo mixture-of-experts (MoE) multimodal con torre de visión incluida, orientado a tareas `image-text-to-text` y conversacionales, y distribuido en formato EXL3 trellis compatible con exllamav3 y con el plugin `vllm_exl3_moe` de la receta de sudoingX.

El interés de esta ficha no está en un modelo nuevo, sino en una cuantización concreta: cada experto enrutado tiene su propia tasa de bits (2–5 bpw, media de 3,50 bpw), mientras que la atención, el experto compartido y la cabeza de salida se mantienen a 6 bpw EXL3. El resultado ocupa 250,6 GB en el repositorio (más 203,1 GB de tablas Engram que se leen del repositorio base), y el autor declara una divergencia KL de 0,00873 frente al modelo nativo en su panel de 246.855 posiciones, con una concordancia top-1 del 97,42 %.

Es relevante ahora porque el modelo base es el release de diciembre de 2026 de la familia Flash de DeepSeek y esta cuantización se presenta como reemplazo directo ("drop-in") de un build anterior de 3,5 bpw (el de 1017) que se sirve con vLLM y paralelismo tensorial sobre tres nodos DGX Spark / GB10. El autor advierte explícitamente de que, con ~251 GB de pesos, no cabe en dos GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de visión y tablas Engram; familia `deepseek_v41` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1` (exllamav3); expertos enrutados con bitrate por experto de 2–5 bpw (media 3,50 bpw; 3,93 bpw ponderado por uso en decodificación); atención, experto compartido y cabeza de salida a EXL3 6 bpw; drafter DSpark a 5 bpw denso y 2 bpw en expertos enrutados |
| Idiomas soportados | no disponible (el panel de evaluación incluye prompts multilingües, pero la model card no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | EXL3 (safetensors); mismos nombres de tensor, layout y esquema de `config.json` que el pack de HeNryous |

Datos adicionales de la cuantización: reparto de bitrate de los expertos enrutados de 2 bpw en el 11,6 %, 3 bpw en el 38,0 %, 4 bpw en el 39,1 % y 5 bpw en el 11,3 %; bloque de expertos enrutados de 221,5 GiB; tamaño total del repositorio 250,6 GB; tablas Engram no incluidas (usar los shards 47 y 48 del repositorio base, 203,1 GB); torre de visión incluida.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con atención descompuesta en proyecciones `wq_a`, `wkv`, `wq_b`, `wo_a` (en 8 slices de grupos de cabezas) y `wo_b`, más un experto compartido (`w1`, `w3`, `w2`) y expertos enrutados. La cuantización no introduce cambios arquitectónicos: conserva los nombres de tensor y el layout del checkpoint original, y el drafter DSpark se toma sin modificar del pack de 2,75 bpw de HeNryous. Según el autor, los números de calidad se midieron ejecutando el modelo nativo y los cuantizados con el código de referencia de DeepSeek, con carga en streaming por capas (`p4_kld.py`) y todos los tensores EXL3 cargados, de modo que las métricas miden los pesos y no el kernel.

El proceso de cuantización se apoya en la receta pública de sudoingX (`dgx-spark-deepseek-v41` en el commit `a66a7f2`, v2.1) con exllamav3 1.6.4 como codificador, sin medir estadísticas ni sensibilidades nuevas: se reutilizan las estadísticas de 1214 ya publicadas (`merged_bal`, `alpha_sensitivity_1214.json`) y un modelo de coste en el que la importancia es α(capa) multiplicada por la cuota del experto en la salida enrutada de la capa, asignando bits por experto con una asignación marginal voraz. El presupuesto de bits es superior al de los packs de 2,75–2,8 bpw. Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no se detallan en la información disponible.

## Capacidades

- Generación multimodal imagen-texto: la torre de visión está incluida, por lo que el modelo acepta imágenes además de texto.
- Conversación multi-turno, según el pipeline `image-text-to-text` y la etiqueta `conversational`.
- Razonamiento y código, evaluados en el panel de calibración en los dominios de código, matemáticas y conocimiento.
- Bucles agénticos y llamadas a herramientas: el panel incluye "agentic tool loops", con KLD de 0,0102 (panel nativo) y 0,0092 (panel de sudoingX).
- Lectura de contexto largo: el panel dedica un dominio específico a long-context reading (KLD 0,0131 en el panel nativo).
- Multilingüismo: dominio evaluado en el panel (KLD 0,0277 en el panel nativo), aunque no se publica la lista de idiomas.
- Modos de pensamiento y de chat: el harness evaluó ambos ("thinking and chat modes").
- Decodificación especulativa mediante el drafter DSpark incluido.
- Soporte de tablas Engram externas, leídas desde el repositorio base durante la inferencia.

## Casos de uso

- Inferencia multimodal en clúster de DGX Spark: el build está diseñado como reemplazo directo de un pack de 3,5 bpw de 1017 servido con vLLM y paralelismo tensorial sobre tres nodos GB10, por lo que encaja en despliegues que ya usan esa receta.
- Asistentes de código con bucle de herramientas: el dominio de código obtiene el KLD más bajo del panel (0,0044 en el panel nativo frente a 0,0074 del pack de 2,75 bpw), lo que lo hace adecuado para pipelines de generación y revisión de código con function calling, siempre que se acepte el coste de memoria.
- Agentes multi-paso: el modelo fue evaluado en bucles agénticos con herramientas (KLD 0,0102) y mantiene el 97,42 % de concordancia top-1 global con el nativo, útil en automatización de tareas con estado.
- Lectura de contexto largo y documentos técnicos: hay un dominio dedicado de long-context reading con KLD 0,0131, adecuado para resumen y extracción sobre entradas extensas, aunque la longitud máxima de contexto no está publicada.
- Razonamiento matemático: KLD de 0,0075 en el panel nativo, apto para asistentes de resolución de problemas donde el error acumulado del cuantizado sea tolerable.
- Evaluación comparativa de cuantizaciones: el repositorio publica KLD, p99 KL, concordancia top-1 y perplejidad con intervalos bootstrap pareados por conversación, lo que permite usarlo como referencia interna para medir futuros packs EXL3 de 1214.
- Chat multilingüe de baja criticidad: el dominio multilingüe es el de mayor KLD (0,0277), por lo que es el escenario donde más se notaría la cuantización.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks de tareas (tipo MMLU o HumanEval), sino métricas de fidelidad de la cuantización frente al modelo nativo, medidas con el mismo harness en dos paneles de 199 prompts. Se reproducen tal cual.

Panel nativo-1214 (PPL nativa 1,5166; 246.855 posiciones):

| Modelo | Denso / cabeza | KLD ↓ | p99 KL | top-1 ↑ | PPL |
|---|---|---|---|---|---|
| este repo (expertos 3,50 bpw) | K6 / K6 | 0,00873 | 0,125 | 97,42 % | 1,5217 |
| mismos expertos, otro set denso | K5 / K6 | 0,00926 | 0,137 | 97,31 % | 1,5224 |
| HeNryous 2,75 bpw 1214 | K5 / K6 | 0,01541 | 0,236 | 96,65 % | 1,5312 |

Panel de sudoingX (PPL nativa 1,6879; 254.846 posiciones):

| Modelo | Denso / cabeza | KLD ↓ | p99 KL | top-1 ↑ | PPL |
|---|---|---|---|---|---|
| este repo (expertos 3,50 bpw) | K6 / K6 | 0,00820 | 0,105 | 97,29 % | 1,6918 |
| mismos expertos, otro set denso | K5 / K6 | 0,00876 | 0,114 | 97,17 % | 1,6919 |
| HeNryous 2,75 bpw 1214 | K5 / K6 | 0,01450 | 0,202 | 96,45 % | 1,6979 |

KLD por dominio (este repo / HeNryous 2,75):

| Panel | code | math | agentic | long | knowledge | chat | writing | multilingual |
|---|---|---|---|---|---|---|---|---|
| native-1214 | 0,0044 / 0,0074 | 0,0075 / 0,0132 | 0,0102 / 0,0162 | 0,0131 / 0,0187 | 0,0192 / 0,0345 | 0,0237 / 0,0430 | 0,0267 / 0,0476 | 0,0277 / 0,0623 |
| sudoingX | 0,0053 / 0,0091 | 0,0065 / 0,0112 | 0,0092 / 0,0140 | 0,0120 / 0,0175 | 0,0144 / 0,0259 | 0,0178 / 0,0333 | 0,0168 / 0,0332 | 0,0208 / 0,0483 |

Comparaciones pareadas por conversación (bootstrap 95 % CI; negativo significa más cerca del nativo): frente a K5 denso, -0,00053 (-0,00075 a -0,00028) en el panel nativo y -0,00056 (-0,00071 a -0,00042) en el de sudoingX; frente a HeNryous 2,75, -0,00668 (-0,00786 a -0,00560) y -0,00630 (-0,00717 a -0,00551).

Caveat metodológico del autor: los runs se hicieron en H100 con lineales FP8 y expertos MXFP4 del modelo de referencia ejecutados como pesos desescalados exactamente por activaciones bf16, sin el redondeo FP8 de las activaciones de los kernels de DeepSeek (`DSV41_REF_FP8_LINEAR=bf16`); sudoingX publica sus packs sobre un harness GB10 con ese redondeo, por lo que los números solo son comparables dentro de un mismo harness.

## Requisitos de hardware

- Memoria: 250,6 GB de pesos en el repositorio, más 203,1 GB de tablas Engram del repositorio base; los expertos enrutados ocupan 221,5 GiB.
- El autor indica explícitamente que no cabe en dos GB10.
- El despliegue de referencia es vLLM con paralelismo tensorial sobre tres nodos DGX Spark / GB10, con el plugin `vllm_exl3_moe` de la receta de sudoingX.
- No hay datos publicados de VRAM por GPU, latencia ni throughput; no se dispone de estimaciones para A100, H100 ni tarjetas de consumo.
- No se documenta soporte para llama.cpp, Ollama ni TGI: el formato EXL3 trellis implica exllamav3 o el plugin de vLLM indicado.
- Los datos de calidad se generaron con carga en streaming por capas (`p4_kld.py`) sobre H100, lo que indica que el harness de evaluación no mantiene el modelo completo residente a la vez.

## Comparativa con modelos similares

| Modelo | Formato | Bitrate | Tamano | KLD nativo-1214 | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este repo (EXL3 3.5 bpw) | EXL3 | 3,50 bpw expertos, 6 bpw denso | 250,6 GB + 203,1 GB Engram | 0,00873 | MIT | Torret de visión incluida, drafter DSpark incluido |
| HeNryous 2.75 bpw 1214 | EXL3 | expertos 2,75 bpw, denso K5 | no disponible | 0,01541 | no disponible | Mejor KLD que este en todas las celdas; pack más pequeño |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | safetensors (base) | nativo | no disponible | referencia | MIT | Modelo de referencia |
| Build 3,5 bpw de DeepSeek-V4.1-Flash-1017 | EXL3 | 3,5 bpw | no disponible | no disponible | MIT (base) | El build al que este sirve de reemplazo directo |

No se han publicado comparaciones con modelos densos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Cuantización: toda la calidad relativa se expresa como divergencia frente al nativo; el dominio multilingüe (KLD 0,0277) y la escritura (0,0267) son los más degradados respecto al modelo sin cuantizar.
- Los números de KLD dependen del harness: medidos en H100 con activaciones bf16 sin redondeo FP8; no son directamente comparables con cifras de sudoingX en GB10.
- Requiere tablas Engram externas (shards 47 y 48 del repositorio base, 203,1 GB adicionales) que no están incluidas en este repositorio; sin ellas el modelo no es funcional.
- No cabe en dos GB10; con ~251 GB de pesos requiere al menos tres nodos GB10 según el despliegue de referencia.
- Licencia MIT tanto del modelo base como del repositorio, por lo que el uso comercial está permitido con las obligaciones habituales de atribución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y fue creado el 23 de diciembre de 2026: es un build muy reciente con validación pública mínima fuera del propio autor.
- No se publican lista de idiomas ni longitud de contexto máxima, lo que limita la evaluación directa de escenarios de contexto corto o largo extremo.
- Riesgo de alucinación no cuantificado: la model card solo aporta medidas de fidelidad respecto al nativo, no evaluaciones de veracidad o seguridad.
- El soporte de ejecución está acoplado a exllamav3 1.6.4 y al plugin `vllm_exl3_moe`; no hay indicación de rutas de despliegue alternativas.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/lee-chang-93/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta y pipeline de cuantización: https://github.com/sudoingX/dgx-spark-deepseek-v41
- Motor de inferencia exllamav3: https://github.com/turboderp-org/exllamav3
- Pack comparable de HeNryous: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1214-EXL3-2.75bpw-DGX-Spark
