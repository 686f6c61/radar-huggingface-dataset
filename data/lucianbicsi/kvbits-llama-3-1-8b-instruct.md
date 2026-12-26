# lucianbicsi/kvbits-llama-3.1-8b-instruct

## Resumen

KVBits para Llama-3.1-8B-Instruct es un códec de caché KV (key-value cache) de tipo "folded cross-layer" entrenado sobre los pesos congelados de meta-llama/Llama-3.1-8B-Instruct. Lo desarrolla Lucian Bicsi (repositorio hashgrid-labs/kvbits) y se publica junto al artículo "The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache" (arXiv:2612.40502). No es un modelo nuevo con pesos reentrenados, sino un artefacto de 403,4 MB que comprime la caché KV del modelo base de 131.072 B/token en bf16 a 2.048 B/token en int4 (64× de compresión) y permite que la atención lea directamente esos códigos sin materializarlos de vuelta a bf16.

El problema que resuelve es el coste de memoria y de ancho de banda de la caché KV en contexto largo: en una NVIDIA L4 de 24 GB, el modelo base con bf16 agota memoria con batch 1 a 32k de contexto, mientras que el códec habilita 32k con batch 32 (1,02M de tokens en caché, 68,2 tok/s). Los pesos del modelo base permanecen 100 % congelados; el códec se obtiene mediante un proceso de auto-destilación KL de 3.600 pasos ejecutado en una única GPU de 24 GB.

Su relevancia radica en que combina compresión de caché con una atención en Triton que se salta la decodificación intermedia, con pérdida medida de solo un 1,17 % de precisión media en LongBench frente a bf16 y un resultado de 100 % en NIAH a 32k. Está empaquetado como librería `kvbits` que se conecta a `transformers` sin parchear el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.1-8B-Instruct) con códec de caché KV cross-layer plegado, cuantización int4 y kernel de atención en Triton |
| Parametros totales | 8B (modelo base congelado); códec de 403,4 MB |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32k verificado en los benchmarks publicados; arquitectura base Llama 3.1 soporta hasta 128k, no verificado con el códec |
| Tipos de cuantizacion | int4 (16 niveles, niveles impares de −15 a 15) para la caché KV; pesos del modelo base en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) para el códec; los pesos base se rigen por la Meta Llama 3.1 Community License |
| Formato de pesos | `kvbits_llama-3.1-8b-instruct_sector1536_r4096_folded.pt` (403,4 MB) |

## Arquitectura y entrenamiento

El modelo base es Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8B parámetros con pesos congelados. Lo novedoso es el códec de caché KV: en lugar de almacenar las claves y valores por capa en bf16 (131.072 B/token), proyecta la información a una representación compartida entre capas de `r = 4096` coordenadas int4, con un ancho de código de 2.048 B/token. Cada una de las 32 capas lee solo un subconjunto de `r_layer = 1536` coordenadas, compuesto por `g = 256` coordenadas globales compartidas y 1.280 de un sector cíclico de la representación (ring-buffer sector sharding). Este reparto reduce el tráfico por capa desde HBM en 2,67× respecto a bf16.

La atención se implementa en un kernel de Triton con decodificación sin materialización ("zero-materialization Triton decode"): opera directamente sobre los códigos int4 sin descomprimirlos a bf16. Además, el códec retiene una ventana exacta de atención con `sinks = 4`, `window = 128` y `block = 16`. El códec se entrenó de forma offline mediante auto-destilación KL de 3.600 pasos sobre una única NVIDIA L4 de 24 GB, sin modificar los pesos del modelo base. No se detallan en la model card la composición del dataset de destilación, el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados de Llama-3.1-8B-Instruct, con la fidelidad verificada sobre LongBench (98,83 % de la puntuación bf16).
- Atención de contexto largo eficiente: procesa contextos de 32k con hasta 1,02M de tokens en caché simultáneos en una GPU de 24 GB.
- Recuperación de información en contexto largo: 100 % en NIAH a 32k, y 85,0 % en RULER a 32k frente a 82,5 % de bf16.
- Integración directa con `transformers`: `kvbits.KVBitsCache` se pasa como `past_key_values` a `model.generate()`, con `attn_implementation="kvbits"` y sin modificar el modelo.
- CLI propia: `kvbits generate --model ... --codec ... --prompt ...`.
- Kernel de atención en Triton con soporte de CUDA Graph para servicio en lote.
- Tool calling y function calling: heredados del modelo base, no evaluados con el códec en la información disponible.
- Capacidades multilingües: no disponible (los idiomas del códec no se declaran en la model card).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Servicio en lote de contexto largo en GPU de gama media: con una única L4 de 24 GB, el códec permite servir batch 32 a 32k de contexto a 68,2 tok/s, donde bf16 sufre OOM incluso a batch 2. Adecuado para resúmenes o preguntas sobre documentos sin escalar a A100/H100.
- Resumen y extracción sobre documentos extensos: la ventana de 32k verificada y la retención exacta de las últimas 128 posiciones más 4 tokens sink permiten procesar informes, contratos o artículos largos manteniendo coherencia en las respuestas.
- Recuperación de información en bases documentales largas (RAG con ventanas muy amplias): el 100 % en NIAH a 32k lo hace viable para localizar hechos en pasajes extensos antes de que el retriever produzca fragmentos pequeños.
- Despliegue en entornos con memoria limitada: el códec reduce la caché en 64× frente a bf16, de modo que el consumo total de memoria queda dominado por los pesos del modelo (bf16) y no por la caché, lo que simplifica el escalado horizontal en instancias de 24 GB.
- Evaluación de pipelines de atención larga en investigación: al ajustarse con `attn_implementation="kvbits"` sobre `transformers`, sirve como sustituto directo de bf16 en experimentos de longitud de contexto sin reescribir el código del modelo.
- Generación de código sobre repositorios extensos: hereda las capacidades de código de Llama-3.1-8B-Instruct y permite incluir más contexto del repositorio por la reducción de memoria de la caché, aunque el rendimiento en código con el códec no está medido en la información disponible.
- Servicio conversacional multi-turno con historial largo: la ventana exacta de 128 tokens evita degradar el turno reciente mientras el resto del historial se atiende desde los códigos int4 compartidos.

## Benchmarks y rendimiento

Fidelidad en contexto largo (modelo base Llama-3.1-8B-Instruct, GPU L4 de 24 GB):

| Método | Caché / token | LongBench 8 tareas (media, % bf16) | RULER 32k |
|---|---|---|---|
| bf16 exacto | 131.072 B (1×) | 59,08 (100 %) | 82,5 % |
| SnapKV (500 tok, ortogonal) | 2.048 B (64×) | 57,24 (96,89 %) | — |
| KVBits (este códec, 2 KB/tok) | 2.048 B (64×) | 58,39 (98,83 %) | 85,0 % (100 % NIAH) |

Rendimiento de servicio con batch a 32k (CUDA Graph, incluye codificación, L4 de 24 GB):

| Batch | bf16 exacto (FlashDecoding) | KVBits (2 KB/tok) |
|---|---|---|
| B = 1 | 13,0 tok/s (20,4 GB, máximo antes de OOM) | 13,6 tok/s (1,05×) |
| B = 2 | OOM | 24,6 tok/s |
| B = 32 | OOM | 68,2 tok/s (21,9 GB, 1,02M tokens en caché, pico 5,25×) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos del modelo base en bf16 ocupan aproximadamente 16 GB; el códec añade 403,4 MB. La caché KV a razón de 2.048 B/token implica 67,1 MB por cada 32.768 tokens (unos 2,1 GB para 1,02M tokens). En el benchmark, batch 1 a 32k consume 20,4 GB en bf16 frente a un uso muy inferior de caché con el códec; batch 32 a 32k usa 21,9 GB con KVBits.
- GPU validadas: NVIDIA L4 de 24 GB (única GPU usada en el entrenamiento y en los benchmarks).
- Cabe en GPUs de consumo de 24 GB (RTX 4090, RTX A5000) por la reducción de caché, aunque no hay benchmarks publicados en esas tarjetas.
- No cabe en GPUs de consumo de 16 GB o menos con los pesos del modelo base en bf16.
- Opciones de despliegue: librería `kvbits` sobre `transformers` (`attn_implementation="kvbits"` y `kvbits.KVBitsCache`), o la CLI `kvbits generate`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,6 tok/s con batch 1 y 68,2 tok/s con batch 32 a 32k en una L4 de 24 GB, con CUDA Graph y contando la codificación.

## Comparativa con modelos similares

| Alternativa | Tipo | Caché / token | LongBench vs bf16 | RULER 32k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KVBits (este códec) | Códec KV int4 cross-layer para Llama-3.1-8B | 2.048 B (64×) | 58,39 (98,83 %) | 85,0 % (100 % NIAH) | MITNC-1.0 + Llama 3.1 Community | Hugging Face, pip desde GitHub |
| bf16 exacto | Caché KV sin comprimir | 131.072 B (1×) | 59,08 (100 %) | 82,5 % | Llama 3.1 Community | Hugging Face / transformers |
| SnapKV (500 tok) | Compresión por selección ortogonal de tokens | 2.048 B (64×) | 57,24 (96,89 %) | no disponible | según implementación | distintas implementaciones |
| Alternativas de DKV/quantización KV en la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Las cifras de SnapKV corresponden a la tabla del propio artículo; no se dispone de comparación con otros códecs como H2O, PyramidKV o KVQuant en la información proporcionada.

## Limitaciones y advertencias

- El códec se entrena por auto-destilación KL contra el modelo base; la pérdida de precisión medida es de 1,17 % en LongBench, pero no se ha cuantificado en tareas de generación de código o matemáticas.
- Solo validado a 32k de contexto: aunque Llama-3.1 soporta 128k, no hay resultados del códec por encima de 32k.
- La ventana exacta se limita a 128 tokens más 4 sinks; los tokens fuera de esa ventana se atienden a partir de códigos int4 compartidos entre capas, por lo que la fidelidad en pasajes muy alejados del final no está cuantificada más allá de las métricas agregadas.
- Solo un único tamaño y variante: Llama-3.1-8B-Instruct. No existe códec publicado para modelos más grandes ni para otras familias.
- Requiere GPU NVIDIA con Triton; no hay backend publicado para CPU, Metal ni ROCm.
- Idiomas soportados no declarados en la model card.
- Restricciones de licencia: el códec usa MITNC-1.0 (MIT + NO CLAUDE), que prohíbe su uso con Claude; la combinación con los pesos de Llama-3.1-8B-Instruct queda además sujeta a la Meta Llama 3.1 Community License y a sus requisitos de atribución y política de uso aceptable.
- Riesgo de alucinación: heredado del modelo base; el códec no incorpora salvaguardas adicionales ni cambios en pesos del modelo.
- Integración experimental: el repositorio y la librería se publican junto al artículo y dependen de `transformers` con un atributo de atención no estándar (`attn_implementation="kvbits"`), lo que puede romper actualizaciones de la librería.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucianbicsi/kvbits-llama-3.1-8b-instruct
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Artículo arXiv: https://arxiv.org/abs/2612.40502
- Página del artículo en Hugging Face Papers: https://huggingface.co/papers/2612.40502
- Repositorio GitHub: https://github.com/hashgrid-labs/kvbits
- Instalación: `pip install git+https://github.com/hashgrid-labs/kvbits.git`
- Licencia del códec: archivo `LICENSE` en el repositorio del modelo
