# barozp/Qwen4-31B-A3B-Pruned-GGUF

## Resumen

Qwen4-31B-A3B-Pruned-GGUF es una cuantización GGUF derivada de Qwen4-35B-A3B, el modelo Mixture-of-Experts (MoE) de Qwen, publicada por el usuario barozp. La peculiaridad del artefacto es que no se trata de una cuantización convencional, sino de un "expert pruning" selectivo: se conservan 218 de los 256 expertos enrutados de cada capa (un 14,8% de expertos eliminados), lo que deja el modelo en 30,99 mil millones de parámetros nominales y 20.480.458.752 parámetros reales en safetensors. Los tensores conservados mantienen exactamente el tipo de cuantización y los bytes de los quants dinámicos de Unsloth, el router se recorta para que coincida y no hay fine-tuning, merge ni recuantización posterior.

El objetivo del autor es ofrecer, a un tamaño de descarga menor, una calidad comparable o mejor que los quants de Unsloth del mismo tamaño, medida como divergencia KL (KLD) frente al modelo original sin podar. Los resultados publicados muestran que el nivel IQ2_XXS (10,41 GB de backbone) obtiene una KLD un 5,5% inferior a la de Unsloth interpolada al mismo tamaño, mientras que el nivel IQ2_XS (11,36 GB) queda un 2,6% por encima. El autor reconoce explícitamente que otro publicador (Poindexter-Labs Lite, 224 expertos, UD-IQ2_XXS) supera a este repo en el mismo rango de tamaño.

Es relevante ahora porque demuestra una técnica práctica de compresión de modelos MoE mediante eliminación de expertos poco usados, combinada con cuantización de baja precisión, para llevar modelos de 35B a tamaños manejables en hardware de consumo. La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa MTP (multi-token prediction); poda de expertos enrutados (218 de 256 por capa) |
| Parametros totales | 20.480.458.752 reales (safetensors); 30,99 B nominales tras la poda |
| Parametros activos | No disponible (el modelo base es A3B, pero el repo no publica el recuento activo tras la poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS (backbone) + engram IQ4_NL (11,52 GB) o engram Q2_0 opcional (5,77 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros por nivel |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa (más una capa MTP en la posición 40 del índice de capas). Este artefacto no entrena nada: parte de los quants dinámicos de Unsloth y aplica una poda de expertos fija, definida en el fichero `keep_l218.json`, que contiene 41 listas de 218 índices (capas 0–39 más la capa MTP 40). Cada tensor conservado mantiene el tipo de cuantización y los bytes originales de Unsloth, y el router se recorta para mantener la coherencia de enrutamiento. No hay fine-tuning, merge ni recuantización.

La innovación técnica es doble. Por un lado, la selección de expertos se fijó antes de abrir el conjunto de evaluación sellado (GovReport test split, género ausente de los textos de calibración), de modo que la métrica KLD sobre ese draw no influyó en la elección de expertos. Por otro, el autor añade un "engram" opcional (tensor IQ4_NL de 11,52 GB o Q2_0 de 5,77 GB) que se comparte byte a byte con los ficheros de Unsloth y con la referencia, de forma que las comparaciones de KLD aíslan el efecto del backbone podado. La calidad se mide como divergencia KL frente al modelo sin podar en Q8_0 (ggml-org), sobre 64 × 2048 tokens.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: el autor reporta un 94,31% en GSM8K para el nivel IQ2_XXS, prácticamente idéntico al 94,16% de UD-IQ1_S.
- Conocimiento general y multidisciplinar: 74,01% en MMLU-Pro (todos los ítems) para IQ2_XXS, frente a 72,76% de UD-IQ1_S.
- Capacidad de decodificación con capa MTP (multi-token prediction), presente en el backbone (los ficheros indican tamaño "without MTP" y "with MTP").
- Soporte de tool calling y function calling: no confirmado en la información disponible para este artefacto concreto.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles (el repo no declara idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en hardware de consumo: con un backbone de 10,41 GB (IQ2_XXS) más el engram IQ4_NL de 11,52 GB, el modelo completo ocupa unos 21,93 GB de descarga, lo que permite ejecutarlo en estaciones con 24 GB de VRAM o en configuraciones CPU+GPU con llama.cpp, algo inviable con el modelo de 35B sin podar en cuantizaciones equivalentes.
- Evaluación de técnicas de poda de MoE: el repo incluye `keep_l218.json`, las curvas de KLD y las comparaciones con Unsloth y Poindexter-Labs, lo que lo convierte en un banco de pruebas reproducible para investigadores que estudien el impacto de eliminar expertos enrutados.
- Razonamiento matemático y resolución de problemas: el 94,31% en GSM8K y el 74,01% en MMLU-Pro lo hacen adecuado para asistentes de resolución de problemas en entornos con recursos limitados, donde no cabe un modelo de mayor precisión.
- Generación de texto de dominio general en producción con presupuesto de memoria ajustado: al ser GGUF compatible con llama.cpp, puede servirse mediante endpoints compatibles (el tag `endpoints_compatible` está presente) para tareas de generación y resumen donde la latencia importa más que la fidelidad absoluta.
- Investigación sobre cuantización extrema: los niveles IQ2_XXS e IQ2_XS con engram IQ4_NL permiten estudiar el equilibrio entre tamaño de descarga, KLD y rendimiento en tareas (MMLU-Pro, GSM8K) con métricas publicadas y comparables.
- Prototipado y experimentación con modelos MoE en equipos sin clúster: al reducir el peso a ~20 GB reales, equipos con una sola GPU de 24 GB o 48 GB pueden experimentar con un MoE de la familia Qwen4 sin infraestructura de datacenter.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la KLD frente al modelo sin podar en Q8_0 sobre un draw sellado de GovReport (64 × 2048 tokens), con engram IQ4_NL idéntico en todas las variantes.

| Fichero | Backbone | KLD | Unsloth al mismo tamaño | Diferencia | Top-1 agreement |
|---|---|---|---|---|---|
| IQ2_XXS | 10,41 GB | 0,1547 ± 0,0013 | 0,1637 | −5,5% (mejor), +5,8σ | 83,49% |
| IQ2_XS | 11,36 GB | 0,1363 ± 0,0012 | 0,1328 | +2,6% (peor), −2,4σ | 84,72% |

Referencia de los ficheros de Unsloth sobre el mismo texto:

| Fichero Unsloth | Backbone | KLD | Top-1 agreement |
|---|---|---|---|
| UD-IQ1_S | 9,75 GB | 0,1905 ± 0,0013 | 81,26% |
| UD-IQ1_M | 10,83 GB | 0,1490 ± 0,0011 | 83,34% |
| UD-IQ2_XXS | 11,88 GB | 0,1189 ± 0,0010 | 85,08% |

Sobre pg19 (libros), texto de selección (márgenes optimistas):

| Fichero | KLD | Unsloth al mismo tamaño |
|---|---|---|
| IQ2_XXS | 0,2664 | 0,3442 |
| IQ2_XS | 0,2261 | 0,2846 |

Comparación de tareas frente a UD-IQ1_S (conjuntos de test completos, engram IQ4_NL en ambas ramas):

| Tarea | UD-IQ1_S (9,75 GB) | IQ2_XXS (10,41 GB) | Δ (IC 95%) |
|---|---|---|---|
| MMLU-Pro, 12.032 ítems | 72,76 | 74,01 | +1,25 [+0,54, +1,99] |
| MMLU-Pro, ítems válidos en ambas ramas (11.875) | 73,52 | 74,61 | +1,09 [+0,36, +1,82] |
| GSM8K (1.319) | 94,16 | 94,31 | +0,15 [−1,14, +1,52] |

El autor indica además que Poindexter-Labs Lite (224 expertos, UD-IQ2_XXS) tiene una KLD inferior a la del IQ2_XXS de este repo en el draw sellado (3,6σ), con un backbone 0,22 GB mayor y una descarga menor.

## Requisitos de hardware

- VRAM estimada para inferencia: el nivel IQ2_XXS requiere unos 10,41 GB de backbone más 11,52 GB de engram IQ4_NL (21,93 GB de descarga total); el IQ2_XS requiere 11,36 GB de backbone más el mismo engram (22,88 GB). El engram Q2_0 opcional de 5,77 GB reduce el peso total.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 pueden alojar el modelo completo con el engram IQ4_NL; con el engram Q2_0 cabe en GPUs de 16–24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); en GPUs de 16 GB habría que usar el engram Q2_0 o descarga parcial de capas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con endpoints (tag `endpoints_compatible`); Ollama y vLLM no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KLD en GovReport) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-31B-A3B-Pruned IQ2_XXS (este repo) | 30,99 B nominales / 20,48 B reales | No disponible | 0,1547 | Apache 2.0 | GGUF, 21,93 GB |
| Unsloth UD-IQ2_XXS (base sin podar) | 35B nominales | No disponible | 0,1189 | Apache 2.0 (heredada) | GGUF, 11,88 GB backbone |
| Unsloth UD-IQ1_S (base sin podar) | 35B nominales | No disponible | 0,1905 | Apache 2.0 (heredada) | GGUF, 9,75 GB backbone |
| Poindexter-Labs Lite (224 expertos, UD-IQ2_XXS) | No disponible | No disponible | Inferior a este IQ2_XXS (3,6σ) | No disponible | GGUF, backbone 0,22 GB mayor |

El autor señala que para niveles superiores a IQ2_S con 218 expertos (no publicados) los quants de Unsloth del mismo tamaño son mejores, y que el fichero de 33B IQ2_XXS es 0,48 GB más pequeño que el IQ2_XS de este repo con KLD empatada y mayor retención en Gate 1.

## Limitaciones y advertencias

- La poda de expertos elimina un 14,8% de los expertos enrutados; el autor no publica datos sobre el impacto en dominios distintos de GovReport, pg19, MMLU-Pro y GSM8K.
- El draw de GovReport se usó para decidir qué niveles publicar (no para elegir expertos), por lo que esa elección no es estrictamente held-out; el autor lo advierte explícitamente.
- El conjunto pg19 fue el texto de selección (método de scoring, número de expertos y ficheros candidatos), por lo que sus márgenes son optimistas.
- El nivel IQ2_XS queda un 2,6% por encima de Unsloth en KLD al mismo tamaño; para ese tamaño, los quants de Unsloth son preferibles.
- Otro publicador (Poindexter-Labs Lite) obtiene mejor KLD que este repo en el rango IQ2_XXS, con backbone mayor y descarga menor; el autor recomienda comparar antes de elegir.
- El header GGUF hereda `general.name` y `size_label` del fichero de Unsloth y describen el modelo sin podar; solo `expert_count` (218) refleja la poda, lo que puede confundir en herramientas que lean metadatos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización de 2 bits con poda, cabe esperar mayor degradación que en cuantizaciones de 4–8 bits.
- Idiomas soportados no declarados; el rendimiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, que no se detallan en el repo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quants de Unsloth del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia Q8_0 sin podar (ggml-org): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
