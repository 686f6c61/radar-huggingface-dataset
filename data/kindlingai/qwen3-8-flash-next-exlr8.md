# kindlingai/Qwen3.8-Flash-Next-exlr8

## Resumen

Qwen3.8-Flash-Next-exlr8 es una cuantización en formato exlr8 v2 del modelo multimodal Qwen3.8-Flash-Next, publicada por kindlingai. El modelo base es un MoE híbrido de 48 capas de texto (36 capas de atención lineal Gated DeltaNet y 12 de atención completa GQA-12) con 512 expertos enrutados, top-10 routing, un experto compartido por capa, embeddings y LM head sin atar de 248.320 tokens, un drafter especulativo MTP de una capa y una torre de visión de 27 capas.

La particularidad de esta release es que los expertos enrutados y compartidos de las capas 0-47 se almacenan en tres anchuras trellis (K2, K3 y K4) con el codebook `pmcgx`, y la anchura de servicio se elige en tiempo de carga. Está orientada a dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), desde una hasta cuatro máquinas, mediante el motor propio de KindlingAI (`gr8`). Incluye un drafter especulativo paralelo DFlash en Q4_0 y soporte multimodal de imagen con ViT BF16.

Su relevancia radica en que permite servir un modelo MoE multimodal de gran tamaño en hardware de memoria unificada de gama compacta, con perfiles de cuantización que permiten intercambiar tamaño residente por fidelidad (KL frente a BF16) sin recargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido multimodal: 48 capas de texto (36 Gated DeltaNet lineal + 12 GQA-12 con indexador disperso QSA block-4 en capas 3, 7, ..., 47), hyper-conexiones de bajo rango de 4 flujos (`4 × 2560`, rango 320), tabla PLE 2/3-gram en capa 1 (`320.001.536 × 160` BF16), torre de visión de 27 capas, drafter MTP de 1 capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (512 expertos enrutados con top-10 + 1 experto compartido con puerta por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 v2 con trellis K2/K3/K4 (`pmcgx` codebook) en expertos; MXFP8 nativo en 364 proyecciones densas y `lm_head`; `nf4_row` en la rowstore PLE de capa 1; Q4_0 en el drafter DFlash; BF16 en torre de visión, drafter MTP y proyecciones densas sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors (dense), packs propios exlr8 (expertos), `drafter/dflash.q4_0.pack`, `ple/exlr8-ple-L001.bin`, manifiestos e índices por slices |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next (`Qwen4ExpForConditionalGeneration`) es un MoE multimodal híbrido. Combina 36 capas de atención lineal Gated DeltaNet con 12 capas de atención completa GQA-12; estas últimas incorporan un indexador disperso QSA con bloque 4 en las capas 3, 7, ..., 47. Usa hyper-conexiones de bajo rango de 4 flujos (`4 × 2560`, rango 320) y una tabla de Per-Layer Embedding de 2/3-gram en la capa 1 con dimensiones `320.001.536 × 160` en BF16. El MoE tiene 512 expertos enrutados con top-10 routing más un experto compartido con puerta por capa. Los embeddings y el LM head de 248.320 tokens no están atados. Incluye un drafter especulativo MTP de atención completa de una capa y una torre de visión de 27 capas.

La release de cuantización de kindlingai no entrena el modelo, sino que re-codifica los expertos enrutados y compartidos de las capas 0-47 a tres anchuras trellis (K2, K3 y K4) en el codebook `pmcgx`, con la anchura de servicio seleccionable en carga. La versión v0.4 empaqueta 364 proyecciones densas y el `lm_head` en MXFP8 nativo, y recodifica la rowstore PLE de capa 1 de BF16 a `nf4_row` (82 bytes por fila, 26,24 GB frente a 102,40 GB), reduciendo el conjunto en 80,03 GB. La versión v0.3 añadió el drafter especulativo paralelo DFlash en Q4_0 (523,8 MB) para acelerar la decodificación en un solo flujo, con paridad greedy byte a byte. Un requisito crítico del formato es que el loader debe redondear a FP8 E4M3 (round to nearest even, saturante) todo valor producido por el codebook antes de aplicar los vectores laterales; el encoder buscó solo sobre valores redondeados a E4M3, por lo que un decoder EXL3 estándar lee pesos mediblemente peores.

## Capacidades

- Generación de texto y conversación multi-turno en el pipeline `image-text-to-text`.
- Entrada multimodal de imagen mediante torre de visión ViT BF16 de 27 capas con MRoPE 3D intercalado (`GR8_QW38_VISION=1`).
- Razonamiento y decodificación especulativa: drafter MTP de una capa (capas 48, `--mtp 0..3`) para concurrencia multi-flujo y drafter paralelo DFlash Q4_0 para decodificación en un solo flujo, con paridad greedy byte a byte.
- Atención lineal eficiente mediante Gated DeltaNet en 36 de las 48 capas de texto.
- Indexado disperso QSA en las capas de atención completa.
- Enrutado MoE con 512 expertos y top-10 por token más experto compartido.
- Soporte de tensor-parallel de TP=1 a TP=4 con escalado en vivo de anchura (`GR8_PTAB=2`, `bin/g6layout`).
- Caché de prefijo y sesión KV sobre SSD con `O_DIRECT` (`KV_STORE=ssd:...`).
- Streaming asíncrono de las filas PLE de capa 1 desde NVMe local por detrás de la capa 0.
- Tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark o ASUS GX10: el modelo está diseñado para servirse en una a cuatro cajas de memoria unificada GB10 con el motor `gr8` (`./gr8 qw38` a TP=1..4), lo que permite ejecutar un MoE multimodal grande en hardware de gama compacta sin GPUs de datacenter.
- Aplicaciones de visión y texto: con `GR8_QW38_VISION=1` se habilita la torre ViT BF16 y el MRoPE 3D, adecuado para tareas de comprensión de imagen acompañada de texto conversacional.
- Generación de código y tareas estructuradas de un solo flujo: el drafter DFlash Q4_0 aporta +38% de velocidad en código y +61 a 66% en tareas estructuradas o de conteo, con paridad greedy byte a byte, lo que lo hace apto para pipelines de generación repetitiva con requisitos de determinismo.
- Servicio concurrente multi-usuario: el drafter MTP de capa 48 (`--mtp 0..3`) está pensado para concurrencia multi-flujo, útil en endpoints de chat con varias sesiones simultáneas.
- Aplicaciones con sesiones largas o reanudables: la caché KV en SSD con `O_DIRECT` (`KV_STORE=ssd:...`) permite conservar prefijos y sesiones en disco local, adecuada para asistentes con contexto persistente entre peticiones.
- Ajuste de coste y fidelidad en producción: los perfiles `bit200`, `bit300` y `bit400` permiten elegir el equilibrio entre tamaño residente (46,4 / 61,5 / 76,6 GB) y fidelidad frente a BF16 (KL medio de 0,0537 / 0,0124 / 0,0046 en texto generado por el modelo), seleccionable en carga sin cambiar los pesos.
- Investigación sobre cuantización trellis: el formato exlr8 v2 y sus métricas de KL y perplejidad publicadas sirven como referencia reproducible para estudiar cuantización de MoE a 2-4 bits por peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card publica métricas de fidelidad de la cuantización frente al modelo BF16:

| Perfil | bpw enrutados | Tamano residente | Expertos por caja (TP=1 / TP=2) | KL texto generado (media / mediana) | Top-1 texto generado | KL wikitext (media / mediana) | PPL wikitext (ref. 3,729) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bit200` | 2,00 | 46,4 GB | 30,3 / 15,2 GB | 0,0537 / 0,00743 | 92,60% | 0,2177 / 0,0557 | 3,845 (+3,11%) |
| `bit300` | 3,00 | 61,5 GB | 45,4 / 22,7 GB | 0,0124 / 0,00157 | 96,34% | 0,0796 / 0,0178 | 3,737 (+0,23%) |
| `bit400` | 4,00 | 76,6 GB | 60,5 / 30,3 GB | 0,0046 / 0,00054 | 97,70% | 0,0373 / 0,0081 | 3,723 (-0,17%) |

El tamaño residente incluye todos los expertos enrutados y compartidos de las capas 0-47 a las anchuras del perfil más 16,0 GB de pesos BF16 densos, vocabulario, MTP y visión (15,1 GB sin visión). El drafter DFlash añade 0,52 GB cuando se carga. La rowstore PLE (102,4 GB) se transmite desde NVMe local. La KL de vocabulario completo en `float64` frente a BF16 se midió sobre 65.536 posiciones de test de WikiText-2.

Aceleraciones del drafter DFlash Q4_0 (v0.3): +38% en código y +61 a 66% en tareas estructuradas o de conteo en un solo flujo, con paridad greedy byte a byte del 100%.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 46,4 GB (perfil `bit200`), 61,5 GB (`bit300`) o 76,6 GB (`bit400`) en residente, más 0,52 GB si se carga el drafter DFlash. La rowstore PLE de 102,4 GB se transmite desde NVMe local en lugar de residir en memoria.
- GPU recomendadas: dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), en configuraciones de 1 a 4 cajas con tensor-parallel TP=1..4.
- GPU de consumo: no disponible; el formato y el motor `gr8` están orientados a GB10, no a GPUs de consumo convencionales.
- Opciones de despliegue: motor `kindlingai/gr8` (`./gr8 qw38`), con `GR8_PTAB=2` y `bin/g6layout` para escalado en vivo de anchura, `--mtp 0..3` para el drafter MTP, `GR8_QW38_VISION=1` para visión y `KV_STORE=ssd:...` para caché KV en SSD. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el repo ocupa 289,5 GB; se requiere NVMe local para el streaming de la rowstore PLE y la caché KV en SSD.
- Latencia y throughput: no disponibles en cifras absolutas; solo se publican las aceleraciones relativas del drafter DFlash (+38% en código, +61 a 66% en tareas estructuradas o de conteo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/Qwen3.8-Flash-Next-exlr8 | no disponible (MoE 512 expertos top-10 + 1 compartido) | no disponible | exlr8 v2 K2/K3/K4, MXFP8, nf4_row, Q4_0, BF16 | qwen-community-1.0 | Hugging Face, 49.840 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 (modelo original) | qwen-community-1.0 | Hugging Face |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 v2 K2/K3/K4 (mismo formato) | no disponible | Hugging Face |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 v2 K2/K3/K4 (mismo formato) | no disponible | Hugging Face |

Los dos modelos GLM comparten el formato exlr8 y el codebook `pmcgx`, por lo que sirven como referencia de familia de cuantización, pero no se dispone de datos de parámetros, contexto ni rendimiento para comparar en igualdad de condiciones.

## Limitaciones y advertencias

- Requisito obligatorio de redondeo E4M3: los pesos no pueden usarse sin redondear a FP8 E4M3 (round to nearest even, saturante) cada valor producido por el codebook trellis antes de aplicar los vectores laterales. Un decoder EXL3 estándar o cualquier decoder que omita el redondeo lee pesos mediblemente peores de los mismos bytes.
- Compatibilidad restringida de motores: solo se documenta soporte en `kindlingai/gr8`; no hay soporte anunciado en vLLM, llama.cpp, Ollama ni TGI.
- Hardware específico: diseñado para memoria unificada de clase GB10 en 1 a 4 cajas; no está pensado para GPUs de consumo.
- Dependencia de almacenamiento: la rowstore PLE de 102,4 GB se transmite desde NVMe local, por lo que el rendimiento depende de la velocidad del disco.
- Mezcla de versiones: la versión v0.4 reduce el conjunto en 80,03 GB, pero las cifras de tamaño y velocidad publicadas se midieron en v0.3 o anteriores; el `set_id` de los manifiestos identifica el conjunto de pesos v0.2/v0.3, y las recetas `gr8` fijan la revisión `0734c70fe395f663812b8d6ca1d18bf1855eb125` o anterior.
- Fidelidad degradada en el perfil mínimo: `bit200` presenta una KL media de 0,0537 y un top-1 del 92,60% en texto generado, con PPL de WikiText un 3,11% por encima de la referencia BF16.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en contextos largos.
- Sesgos y riesgo de alucinación: no se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada; al ser un modelo de lenguaje generativo, el riesgo de alucinación debe asumirse en producción.
- Licencia: `qwen-community-1.0` con `license: other`; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que no se detallan aquí las restricciones concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor gr8: https://github.com/kindlingai/gr8
- Documentación de Qwen3.8 en gr8: https://github.com/kindlingai/gr8/blob/main/docs/QWEN38.md
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Receta 1× DGX Spark: https://github.com/kindlingai/recipes/tree/main/qwen3.8-flash-next/dgx-spark/1x/exlr8-gr8
- Release hermana GLM-5.3: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Release hermana GLM-5.3-Flash: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
