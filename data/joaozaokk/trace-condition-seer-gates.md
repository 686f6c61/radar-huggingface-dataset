# JoaoZaokk/trace-condition-seer-gates

## Resumen

Trace Condition es un conjunto de checkpoints de enrutamiento (*gates*) de atención dispersa por bloques, publicados por Joao Zao en diciembre de 2026 como material complementario de su artículo sobre atención topológica block-sparse con mutación cero de los pesos base. No se trata de un modelo de lenguaje completo, sino de módulos ligeros (entre 2,75 M y 9,44 M de parámetros) que se acoplan a modelos base congelados —LiquidAI/LFM3-1.7B, thinkingmachines/Inkling-2-Mini y Qwen/Qwen3.8-27B-FP8— para seleccionar qué bloques de la matriz de atención se computan en cada paso.

La propuesta técnica central es que estos gates se entrenan sin modificar ni un solo peso del modelo base (verificado mediante SHA-256), de modo que el comportamiento del modelo original queda intacto y el enrutamiento actúa como una capa externa de optimización. El autor reporta mejoras medidas en recuperación de contexto largo (NIAH), perplejidad y velocidad de prefill y decodificación, con ahorros de VRAM en el caso de Qwen3.8-27B-FP8.

El repositorio es de pequeño tamaño (0,2 GB) y contiene únicamente los pesos de los gates junto con el artículo y las figuras. Es relevante ahora porque aborda uno de los cuellos de botella prácticos de la inferencia de contexto largo —el coste cuadrático de la atención— sin requerir reentrenamiento del modelo base ni sacrificar su calidad original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gates de enrutamiento de bloques para atención dispersa (SeerAttention-R), con atención Pre-RoPE y condición de traza |
| Parametros totales | 2,75 M (LFM3-1.7B), 3,15 M (Inkling-2-Mini), 9,44 M (Qwen3.8-27B-FP8) |
| Parametros activos | no disponible (no es MoE; los gates son módulos auxiliares) |
| Longitud de contexto | hasta 128K en las mediciones reportadas (decodificación CG a 128K sobre LFM3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); kernels en Triton en el repositorio de GitHub |

## Arquitectura y entrenamiento

Los gates son módulos de enrutamiento por capa que deciden, para cada consulta, qué bloques de clave-valor deben atenderse (block-sparse attention). El diseño es específico por modelo base: LFM3-1.7B usa 6 gates independientes por capa con dimensión 64 y bloque B=64; Inkling-2-Mini usa 8 gates independientes por pasada lógica del esquema 3-Pass Looped; Qwen3.8-27B-FP8 usa 16 gates independientes por capa. La innovación declarada incluye dilatación top-H no fijada, condición de traza disjunta, puntos medios de fase Pre-RoPE (con un valor β=0,75 en el caso de LFM3) y KV escalonado por niveles de traza, evaluados sobre 15 arquitecturas según el artículo.

El entrenamiento se realizó con mutación cero de los pesos base congelados, verificado por SHA-256, lo que implica que los gates se optimizan de forma aislada sobre las representaciones internas del modelo original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Los kernels de atención dispersa están implementados en Triton.

## Capacidades

- Enrutamiento selectivo de bloques de atención para reducir el coste computacional en contexto largo.
- Mejora de la recuperación en contexto largo: en LFM3 duplica el NIAH a 64K (20% a 40%) y supera al modelo denso en conjunto (63,4% frente a 61,0%).
- Aceleración de prefill: 1,71× a 64K en Qwen3.8-27B-FP8 y +9,3% a 64K en Inkling-2-Mini.
- Aceleración de decodificación: 141,3 tok/s a 128K en LFM3 (1,186×).
- Reducción de VRAM: −1,67 GiB en Qwen3.8-27B-FP8.
- Mejora de perplejidad en Inkling-2-Mini a 4K (6,11 a 6,06).
- Alcanza un 95,7% de Oracle en Qwen3.8-27B-FP8 y un 93,5% en Inkling-2-Mini.
- No incluye capacidades generativas propias: hereda las del modelo base al que se acopla.
- No se documentan tool calling, agentes ni capacidades multimodales en la información disponible.

## Casos de uso

- Inferencia de contexto largo en producción: acoplar los gates al modelo base para reducir el coste de atención en ventanas de 64K-128K, manteniendo los pesos originales intactos y verificables por hash.
- Servicio de documentación con recuperación masiva: usar el enrutamiento disperso para procesar contratos o expedientes largos donde el NIAH es crítico, aprovechando la mejora de recuperación medida en LFM3.
- Despliegue de Qwen3.8-27B-FP8 con restricciones de VRAM: el ahorro de 1,67 GiB permite ajustar el modelo en GPUs con menos memoria o liberar espacio para caché KV adicional.
- Aceleración de pipelines de prefill por lotes: el 1,71× a 64K en Qwen3.8-27B-FP8 resulta adecuado para tareas de resumen o clasificación de entradas largas donde el prefill domina la latencia.
- Investigación en atención dispersa: los checkpoints y los kernels Triton sirven como base reproducible para comparar estrategias de enrutamiento por bloques sobre arquitecturas distintas.
- Evaluación de arquitecturas looped: el checkpoint de Inkling-2-Mini permite estudiar el efecto del enrutamiento por pasada lógica en modelos con esquema 3-Pass Looped.
- Decodificación interactiva de alta velocidad: los 141,3 tok/s a 128K en LFM3 son útiles en asistentes conversacionales con contexto muy largo.

## Benchmarks y rendimiento

| Modelo base | Metrica | Resultado reportado |
|---|---|---|
| LFM3-1.7B | NIAH 64K | 20% → 40% (β=0,75) |
| LFM3-1.7B | Rendimiento global | 63,4% frente a 61,0% denso |
| LFM3-1.7B | Decodificación CG @128K | 141,3 tok/s (1,186×) |
| Inkling-2-Mini (26B) | Oracle | 93,5% (supera a shared4) |
| Inkling-2-Mini (26B) | Perplejidad 4K | 6,11 → 6,06 |
| Inkling-2-Mini (26B) | Prefill @64K | +9,3% |
| Qwen3.8-27B-FP8 | Oracle | 95,7% |
| Qwen3.8-27B-FP8 | NIAH 4K-32K | 60% → 90% (93,3% en rango) |
| Qwen3.8-27B-FP8 | Prefill @64K | 1,71× |
| Qwen3.8-27B-FP8 | VRAM | −1,67 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Los gates en sí son minúsculos (2,75 M a 9,44 M de parámetros) y caben en cualquier GPU, incluida una consumer.
- El requisito real lo marca el modelo base: LFM3-1.7B cabe en GPUs consumer de 8-16 GB; Inkling-2-Mini (26B) y Qwen3.8-27B-FP8 requieren GPUs de datacenter (A100, H100) o configuraciones multi-GPU, salvo cuantización adicional no documentada.
- Qwen3.8-27B-FP8 se beneficia de un ahorro de 1,67 GiB de VRAM con los gates activados.
- Despliegue: los kernels están implementados en Triton y el código está en el repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 141,3 tok/s a 128K en LFM3 y 1,71× de aceleración de prefill a 64K en Qwen3.8-27B-FP8, según las mediciones del autor.

## Comparativa con modelos similares

| Aspecto | Trace Condition (gates) | SeerAttention-R (referencia) | Atención densa estándar |
|---|---|---|---|
| Tipo | Gates de enrutamiento block-sparse | Enrutamiento block-sparse | Atención completa |
| Parametros | 2,75 M - 9,44 M | no disponible | Depende del modelo base |
| Contexto | hasta 128K medido | no disponible | Limitado por el modelo base |
| Mutación del modelo base | 0% (SHA-256 verificado) | no disponible | No aplica |
| Licencia | Apache 2.0 | no disponible | Según modelo base |
| Disponibilidad | Hugging Face + GitHub | no disponible | Amplia |

No se dispone de datos comparativos adicionales con otras implementaciones de atención dispersa en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints son específicos de cada modelo base: no son intercambiables entre LFM3, Inkling-2-Mini y Qwen3.8-27B-FP8.
- No constituyen un modelo de lenguaje autónomo; sin el modelo base congelado no generan texto.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación independiente de los resultados reportados.
- Los benchmarks proceden únicamente del autor y del artículo asociado; no se han replicado de forma externa.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe de los gates.
- El soporte de herramientas de despliegue (vLLM, llama.cpp, TGI) no está documentado, lo que puede exigir integración manual de los kernels Triton.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los modelos base para uso comercial.
- El rendimiento puede degradarse fuera de los rangos de contexto evaluados (4K-128K según el caso).

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/trace-condition-seer-gates
- Repositorio de código y kernels Triton: https://github.com/JoaoZaokk/trace-condition
- Artículo (PDF en el repositorio): `paper_trace_condition.pdf`
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base Qwen3.8-27B-FP8: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
