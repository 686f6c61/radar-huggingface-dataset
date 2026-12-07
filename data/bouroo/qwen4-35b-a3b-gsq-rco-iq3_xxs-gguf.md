# bouroo/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF

## Resumen

Este repositorio no contiene un modelo nuevo, sino un reempaquetado del GGUF cuantizado IQ3_XXS de Qwen4-35B-A3B, un modelo Mixture-of-Experts de Qwen con 35B parámetros nominales y 3B activos. La cuantización original la produce ISTA-DASLab aplicando las técnicas GSQ (arXiv:2604.18556) y RCO (arXiv:2605.00649), y el autor de este repo, bouroo, se limita a renombrar ficheros para que el modelo cargue en LM Studio sin necesidad de symlinks ni del flag `--ple`.

El problema que resuelve es puramente operativo: el build upstream declara `split.count = 2` y espera la tabla n-gram (per-layer embedding) como segundo shard, pero la entrega en una ruta distinta (`ngram/...-ngram-Q8_0.gguf`), lo que rompe la carga en LM Studio. Aquí la tabla Q8_0 se renombra como `-00002-of-00002.gguf`, de modo que ambos ficheros cargan con configuración cero. Los pesos son byte-idénticos al upstream (mismo SHA256), sin recuantizar ni remodelar.

Es relevante para quienes quieran ejecutar Qwen4-35B-A3B en local con LM Studio sobre llama.cpp (build ≥ b12973) sin pelearse con la carga de shards, asumiendo una descarga total de 37,3 GB y un consumo en VRAM de aproximadamente 14,4 GB con `--gpu max` (las dos tablas de lookup quedan en memoria del sistema).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según modelo base Qwen4-35B-A3B; incluye capa MTP (`blk.40.nextn.*`) para decodificación especulativa |
| Parámetros totales | 56.376.690.560 (dato real en safetensors del modelo base); nominal 35B-A3B |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de carga usa `-c 8192`, pero no se especifica el máximo) |
| Tipos de cuantización | IQ3_XXS (3,25 bpw) para los pesos del modelo; Q8_0 para la tabla n-gram/per-layer embedding; Q4_K para la capa MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 ficheros: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parámetros nominales y 3B activos por token, desarrollado por Qwen. La model card de este repo no aporta detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO; esa información correspondería a la model card del modelo base, que no se incluye en la información proporcionada.

La innovación técnica destacable de este empaquetado es la cuantización GSQ-RCO aplicada por ISTA-DASLab: GSQ (arXiv:2604.18556) y RCO (arXiv:2605.00649) producen una asignación por tensor recogida en `tensor-allocation/…rco-allocation.txt`. El build IQ3_XXS alcanza, según el upstream, el 100,2 % de la media de cinco benchmarks del modelo base en BF16 (medición no reevaluada aquí). Además, se incluye la capa MTP del modelo base como `blk.40.nextn.*` (0,49 GB, Q4_K), que habilita decodificación especulativa con `--spec-type draft-mtp --spec-draft-n-max 3`, con una mejora medida por el upstream de 1,1–1,3× en velocidad de generación.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking: la model card menciona etiquetas think y un parámetro `reasoning_effort` con niveles `none | minimal | low | medium | high | xhigh`; el valor por defecto del modelo es `high` y `xhigh` es el usado en la evaluación upstream.
- Decodificación especulativa mediante capa MTP integrada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Carga directa en LM Studio y llama.cpp.
- Capacidades multilingües, tool calling, agentes o visión: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con LM Studio: el repo está pensado para cargarse con `lms get` y `lms load … --gpu max -c 8192` sin configuración adicional, lo que lo hace adecuado para desarrolladores que quieran probar Qwen4-35B-A3B sin gestionar shards manualmente.
- Despliegue con llama.cpp en servidor: `llama-server -m …-00001-of-00002.gguf -ngl 99` levanta un endpoint compatible con la API de OpenAI, útil para integrar el modelo en aplicaciones existentes.
- Prototipado de asistentes conversacionales: el tag `conversational` y el modo thinking con `reasoning_effort` configurable permiten ajustar el coste de razonamiento por petición en un chatbot multi-turno.
- Evaluación de cuantizaciones de baja precisión: al conservar la asignación RCO por tensor y ser byte-idéntico al upstream, sirve para reproducir las mediciones de calidad de ISTA-DASLab en IQ3_XXS sin recuantizar.
- Generación de texto con decodificación especulativa: activando `--speculative-draft-mtp --speculative-draft-max-tokens 3` se obtiene un 1,1–1,3× de velocidad según el upstream, útil en entornos con presupuesto de latencia ajustado.
- Experimentación con MoE de 3B activos en hardware de consumo: los ~14,4 GB en VRAM con `--gpu max` (más las tablas en RAM del sistema) permiten ejecutar un MoE de 35B nominales en GPUs de gama alta para consumidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. El único dato aportado por el upstream es que el build IQ3_XXS alcanza el 100,2 % de la media de cinco benchmarks del modelo base en BF16; la model card no enumera qué benchmarks componen esa media ni sus valores absolutos.

| Métrica | Valor |
|---|---|
| Media de 5 benchmarks vs. BF16 | 100,2 % (dato del upstream, no reevaluado) |
| Aceleración con decodificación especulativa MTP | 1,1–1,3× (dato del upstream) |

## Requisitos de hardware

- VRAM estimada: ~14,4 GB residentes en VRAM con `--gpu max`, excluyendo las dos tablas de lookup que llama.cpp mantiene en memoria del sistema.
- Descarga total: 37,30 GB (15,54 GB el modelo + 21,76 GB la tabla n-gram Q8_0).
- GPU recomendadas: no disponibles de forma explícita; por el consumo de VRAM, encaja en GPUs con 16 GB o más (RTX 4090, A100, H100). No se confirma funcionamiento en GPUs de 12 GB.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en RTX 4090 (24 GB) y modelos con ≥16 GB; no confirmado para 12 GB.
- Opciones de despliegue: LM Studio (runtime llama.cpp ≥ b12973, verificado en LM Studio 0.4.30+2 con `llama.cpp-mac-arm64-apple-metal-advsimd-2.86.0`), llama.cpp (`llama-server`), y cualquier frontend compatible con GGUF.
- Latencia y throughput: no disponibles; solo se conoce la mejora relativa de 1,1–1,3× con decodificación especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B GSQ-RCO IQ3_XXS, repack) | 35B nominales / 3B activos | no disponible | IQ3_XXS + Q8_0 n-gram | Apache 2.0 | Hugging Face, LM Studio, llama.cpp |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (upstream) | 35B nominales / 3B activos | no disponible | IQ3_XXS, BF16 n-gram, mmproj | Apache 2.0 | Hugging Face; requiere symlink o `--ple` |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B nominales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá del 100,2 % del IQ3_XXS frente al BF16 reportado por el upstream.

## Limitaciones y advertencias

- Este repo no aporta ninguna mejora de calidad: es un renombrado de ficheros; cualquier limitación del modelo base o de la cuantización IQ3_XXS se mantiene.
- La cuantización IQ3_XXS (3,25 bpw) introduce pérdida de precisión respecto a BF16, aunque el upstream reporte un 100,2 % de la media de cinco benchmarks.
- La tabla n-gram Q8_0 ocupa 21,76 GB y se mantiene en memoria del sistema; en máquinas con poca RAM el rendimiento puede degradarse.
- Requiere llama.cpp build ≥ b12973 (PR #33626); versiones anteriores no soportan Qwen4.
- El flag `--speculative-draft-mtp` en LM Studio no ha sido probado por el autor del repo.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria de la carga en LM Studio más allá de la del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bouroo/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF
- Upstream (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
