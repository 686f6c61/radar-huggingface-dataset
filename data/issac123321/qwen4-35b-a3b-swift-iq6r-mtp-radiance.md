# issac123321/qwen4-35b-a3b-swift-iq6r-mtp-radiance

## Resumen

Qwen4-35B-A3B Swift IQ6R radiance es un contenedor cuantizado del modelo `ukisai/Swift-Qwen4-35B-A3B`, un derivado de razonamiento eficiente de `Qwen/Qwen4-35B-A3B` desarrollado por Alibaba Cloud. El autor de esta conversión, `issac123321`, ha repaquetado los pesos al formato propietario radiance (RAD2) y los ha cuantizado a IQ6R siguiendo la receta publicada por `gostar77`, empleando sus Hessians de calibración `grams-long`. El resultado es un fichero único de 72,5 GB (67,52 GiB) con 22.149 tensores.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. Incluye una cabeza MTP (multi-token prediction) nativa que actúa como drafter para decodificación especulativa, además de una tabla PLE de n-gramas en BF16 y una torre de visión. La conversión preserva el bloque MTP original del modelo base, no reentrenado por UkisAI.

La relevancia de esta ficha es doble: por un lado, documenta un formato de cuantización poco extendido (radiance) pensado para hardware RDNA4; por otro, advierte de que la calibración se realizó sobre el modelo base y no sobre el fine-tune Swift, lo que introduce una aproximación no medida en KL. Es un artefacto de nicho, orientado a despliegues en GPUs AMD con radiance 2.6.0 o superior, y no una publicación oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP nativa y torre de visión (arch `qwen4exp`) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | Entrenado/calibrado hasta 262.144 tokens (`--max-ctx 262144`); serving sugerido `max-model-len 400000` |
| Tipos de cuantizacion | IQ6R radiance: expertos enrutados en u6 trellis (GPTQ + TCQ-16 `mad`, FWHT-128), 38 expertos outlier en BF16, tronco en int8 GPTQ rotado, router/hyper-connections/norms/embedding/vision tower en BF16, tabla PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | radiance `.rad` (RAD2), 72.504.414.208 B (67,52 GiB), 22.149 tensores |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer con mezcla de expertos de 35B parámetros totales y ~3B activos, con atención estándar y una torre de visión integrada. UkisAI publica `Swift-Qwen4-35B-A3B` como un derivado orientado a eficiencia de razonamiento, con un reparto de tokens de pensamiento distinto al del base; la model card de esta conversión no detalla el proceso de entrenamiento de Swift (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en el repositorio de UkisAI. El modelo incorpora una cabeza MTP nativa que se usa como drafter para decodificación especulativa, y una tabla PLE de n-gramas que se lee desde RAM del host al cargar.

La conversión a radiance IQ6R se realizó con `rad-convert` de radiance 2.6.0 sobre 4× RDNA4 (gfx1201), con `--max-ctx 262144 --max-tok 4096`. Los Hessians de calibración provienen de `gostar77/qwen4-35b-a3b-hessians` (conjunto `grams-long`), grabados sobre generaciones del modelo base, no de Swift. El informe de conversión registra 22.149 pesos: 21.353 cuantizados por la receta y 796 mantenidos (38 expertos outlier fijados en BF16 por regla de la receta). No se incluye medición independiente de KL frente a Swift en BF16, porque BF16 no cabe en la máquina de construcción.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento calibrado para `reasoning_effort=xhigh` según las pruebas de UkisAI.
- Razonamiento matemático y aritmético: la batería local incluye `2+2`, `fib(30)`, aritmética de días de la semana y ordenación de listas, con 6/6 aciertos exactos.
- Generación de código: la batería local incluye una función de comprobación de paréntesis resuelta correctamente.
- Capacidades de visión por la torre de visión integrada (mantenida en BF16 en esta conversión).
- Decodificación especulativa mediante la cabeza MTP nativa (aceptación de draft medida ≈0,219 global, pos1 ≈43 %).
- Tabla PLE de n-gramas para recuperación léxica, en BF16 y cargada desde RAM del host.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente; el modo de razonamiento extendido es compatible con flujos multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento matemático y verificación aritmética en pipelines internos: el modelo resuelve operaciones exactas (fib(30), aritmética de calendario) y puede usarse como verificador en cadenas de agentes donde se requiere corrección determinista sobre velocidad.
- Generación de código con verificación: la batería local valida funciones de comprobación de paréntesis; encaja en tareas de generación de utilidades y tests unitarios en CI/CD, siempre que se valide el resultado con ejecución real.
- Despliegue en hardware AMD RDNA4: el formato radiance y la receta de serving (`tp 2`, `kv-cache-dtype i8`, `kv-resident 1000000`) están pensados para 2× 32 GB RDNA4, lo que lo hace adecuado para entornos con GPUs AMD en lugar de NVIDIA.
- Procesamiento de contexto largo: con `max-model-len 400000` y KV cache en i8, puede emplearse en tareas de resumen y extracción sobre documentos extensos, aunque la calidad más allá de 262k tokens no está validada.
- Prototipado de decodificación especulativa: la cabeza MTP incluida permite experimentar con draft acceptance y comparar contra el contenedor base IQ6R (≈0,252 de aceptación frente a ≈0,219 de esta conversión).
- Investigación sobre cuantización: el informe `convert-summary.txt` con la tabla de Frobenius relativo por regla sirve como caso de estudio para evaluar el impacto de calibrar sobre el modelo base en lugar del fine-tune.
- Asistente con capacidades de visión en entornos AMD: la torre de visión en BF16 permite tareas de descripción de imágenes y OCR ligero, aunque no hay benchmarks publicados que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Solo hay resultados de humo locales, declarados como "sucios/direccionales" por la carga de memoria en segundo plano:

| Prueba | Resultado |
|---|---|
| Greedy `2+2` | Correcto |
| Batería de calidad (6 ítems) | 6/6 aciertos exactos |
| Tokens de razonamiento en modo xhigh (3 ítems cualitativos) | 81 / 513 / 120 |
| Decodificación protocolo de historia | ≈148 tok/s mediana |
| Aceptación de draft MTP (global) | ≈0,219 (pos1 ≈43 %) |
| Aceptación de draft MTP del contenedor base IQ6R | ≈0,252 |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 67,52 GiB; con `tp 2` en 2× 32 GB RDNA4 (64 GB) el modelo no cabe íntegro en VRAM, por lo que la tabla PLE (38,15 GiB) se lee desde RAM del host. Se requiere un presupuesto de ~40 GiB de RAM del host.
- GPUs recomendadas: 2× AMD Radeon R9700 (32 GB, RDNA4, gfx1201) según la configuración de serving sugerida; el autor construyó la conversión en 4× RDNA4.
- GPUs consumer: no cabe en una única GPU consumer de 24 GB; requiere al menos dos GPUs de 32 GB o una solución con offload a RAM del host.
- Opciones de despliegue: radiance 2.6.0 o superior (el fichero se generó con 2.6.0 y carga en 2.7–2.9). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.rad`.
- Configuración sugerida: `tp 2`, `kv-cache-dtype i8`, `kv-resident 1000000`, `max-model-len 400000`, `ngram-placement disk`, `draft-coupling on`.
- Latencia y throughput: ≈148 tok/s de mediana en decodificación de protocolo de historia, medido en 2× R9700 con cargas de fondo; cifra direccional, no reproducible como benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Swift IQ6R radiance (este) | 35B totales / ~3B activos | 262k entrenado, 400k serving | `.rad` (RAD2) | Apache 2.0 | Calibración sobre base, no sobre Swift; drafter MTP base |
| `gostar77/qwen4-35b-a3b-iq6r-radiance` | 35B totales / ~3B activos | 262k | `.rad` (RAD2) | Apache 2.0 | Contenedor IQ6R del modelo base Qwen4-35B-A3B, receta original validada con tablas KL |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B totales / ~3B activos | no disponible | safetensors (repo gated) | Apache 2.0 | Fine-tune de razonamiento eficiente; fuente directa de los pesos |
| `Qwen/Qwen4-35B-A3B` | 35B totales / ~3B activos | no disponible | safetensors | Apache 2.0 | Modelo base oficial de Alibaba Cloud |

## Limitaciones y advertencias

- Calibración desalineada: los Hessians GPTQ se grabaron sobre generaciones del modelo base, no de Swift; para un fine-tune que altera deliberadamente la distribución de tokens de pensamiento es una aproximación, y no se incluye medición de KL frente a Swift en BF16.
- El drafter MTP es la cabeza original del modelo base, no reentrenada por UkisAI; la aceptación medida (≈0,219) es inferior a la del contenedor base (≈0,252).
- Formato propietario: solo se sirve con radiance 2.6.0+, lo que excluye ecosistemas estándar como vLLM, llama.cpp, Ollama o TGI.
- Requisito de RAM del host: la tabla PLE en BF16 (38,15 GiB) se lee desde RAM, con un presupuesto de ~40 GiB adicional al de la GPU.
- Los resultados de humo son direccionales y se tomaron con cargas de memoria en segundo plano; no deben citarse como benchmarks reproducibles.
- Sin datos de idiomas soportados, sesgos conocidos ni tasas de alucinación en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado ni respaldado por Alibaba Cloud, Qwen ni UkisAI, y no ofrece garantía alguna.
- El repositorio de UkisAI es gated; el acceso a los pesos originales requiere solicitud.

## Enlaces

- Hugging Face (este contenedor): https://huggingface.co/issac123321/qwen4-35b-a3b-swift-iq6r-mtp-radiance
- Modelo fuente (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base (Alibaba Cloud): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de conversión y calibración: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- Hessians de calibración: https://huggingface.co/gostar77/qwen4-35b-a3b-hessians
- Repositorio de radiance: https://codeberg.org/StillDeadcode/radiance
