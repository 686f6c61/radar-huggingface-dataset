# Atlas3D/Qwen3.8-27B-atlas-17g-ingine

## Resumen

Qwen3.8-27B-atlas-17g-ingine es un checkpoint cuantizado de precisión mixta del modelo Qwen/Qwen3.8-27B, publicado por Atlas3D como parte de su familia de "Elastic Packs" para el motor de inferencia propio atlas-ingine. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de pesos del checkpoint NVFP4 de NVIDIA (nvidia/Qwen3.8-27B-NVFP4), recuantizado con una asignación de precisión por capas que busca maximizar la calidad de atención en GPUs de 24 GB.

La propuesta técnica es una cuantización elástica: las capas de atención se mantienen en FP8, las MLP del núcleo usan el formato propietario ATLAS3 (3,5 bits por peso) y las MLP de frontera, los embeddings y el lm_head se almacenan en NVFP4 con grupo de 16. El resultado son 16,45 GB en disco (15,33 GiB de pesos) que, según el autor, ahorran 3,45 GiB de VRAM frente al baseline NVFP4 de 19,42 GiB.

El modelo es relevante para quienes necesitan ejecutar un transformer de ~22.500 millones de parámetros en una sola GPU de 24 GB manteniendo atención en FP8, aunque con dos condicionantes importantes: requiere el motor atlas-ingine (no es compatible con llama.cpp, vLLM ni transformers estándar) y las métricas de fidelidad publicadas (KLD medio de 0,1640 frente al profesor NVFP4) indican una degradación medible respecto al checkpoint original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8, derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 22.516.882.944 (22,52 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `--max-ctx 8192` |
| Tipos de cuantizacion | Precisión mixta: FP8 (atención), ATLAS3 a 3,5 b/w (MLP del núcleo), NVFP4 group-16 (MLP de frontera, embed_tokens, lm_head) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards), con manifiesto `atlas_elastic_manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen3.8-27B, un transformer denso de 22.516.882.944 parámetros según los safetensors publicados. No se ha realizado entrenamiento adicional: la model card describe únicamente un proceso de cuantización post-entrenamiento ejecutado con `tools/quantize_elastic_qwen38.py` del repositorio Atlas3DSS/atlas-ingine, partiendo del checkpoint NVFP4 de NVIDIA. Por tanto, no hay información sobre composición del dataset, número de tokens de entrenamiento ni fases de RLHF o DPO en la información disponible.

La innovación técnica reside en la asignación de precisión por capas ("elastic quantization"): las cuatro capas MLP de frontera se mantienen en NVFP4, el resto de MLP usa ATLAS3 a 3,5 bits por peso, todas las capas de atención se fuerzan a FP8 y los tensores de embedding y lm_head se cuantizan en NVFP4 con grupo de 16. El checkpoint es solo de texto: los tensores `visual` y `mtp` del modelo original han sido excluidos. La integridad se garantiza mediante SHA-256 fijados en el manifiesto compilado del motor (`qwen38_manifest.cpp`, estado `PinnedVerified`).

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y matemáticas: capacidades del modelo base, aunque no verificadas de forma independiente en este checkpoint cuantizado.
- Generación de código: presumible por el modelo base, sin benchmarks publicados para esta variante.
- Tool calling y function calling: no documentado en la model card; depende del soporte del motor atlas-ingine.
- Razonamiento multi-paso y uso como agente: no documentado explícitamente.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales: el checkpoint es solo de texto; no incluye visión ni audio. El autor menciona un uso como "Brain" para orquestar claves de vídeo y música (MiniMax-H3, YuE2-3B, Qwen3-TTS) mediante el repositorio Omni-Platos-Keys, pero esa funcionalidad reside en artefactos separados, no en este checkpoint.
- Servido mediante API HTTP compatible con OpenAI a través de `ingine-serve`.

## Casos de uso

- Inferencia de un modelo de 22,5 mil millones de parámetros en una GPU de 24 GB: el caso de uso central del checkpoint. Con 15,97 GiB de VRAM pico a contexto de 4K, deja margen para caché KV y overhead del motor en tarjetas como la RTX 4090 o la RTX PRO 6000.
- Despliegue en hardware Volta heredado: el autor valida el checkpoint en una Tesla V100-PCIE-32GB con ruta de cómputo FP16 (`sm_70`), lo que permite reutilizar GPUs de centro de datos antiguas que no soportan FP8 nativo.
- Sustitución del baseline NVFP4 cuando se prioriza la precisión de atención: si el pipeline es sensible a la calidad de las capas de atención, mantenerlas en FP8 con un ahorro de 3,45 GiB frente al NVFP4 completo es un compromiso razonable.
- Entornos con requisitos de verificación de integridad: los SHA-256 por shard y el fichero `SHA256SUMS` permiten auditar la cadena de custodia de los pesos en despliegues regulados.
- Prototipado de asistentes conversacionales autoalojados: con `ingine-serve` exponiendo una API compatible con OpenAI en el puerto 8003, se puede integrar en aplicaciones existentes sin cambiar el cliente.
- Investigación en cuantización post-entrenamiento: la familia de packs (17g, 14g, 11g) con métricas KLD publicadas sirve como banco de pruebas para estudiar el impacto de distintas asignaciones de precisión por capas.
- Generación de texto por lotes en local: con 8,42 tok/s de decodificación en V100, es viable para tareas offline (resúmenes, clasificación, extracción) más que para interacción en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad frente al profesor NVFP4 y de throughput:

| Metrica | Valor |
|---|---|
| KLD medio vs Qwen3.8-27B-NVFP4 | 0,1640 |
| KLD p99 | 1,1045 |
| KLD máximo | 1,1378 |
| Similitud coseno media | 0,9731 |
| Acuerdo top-1 | 0,750 (24/32 posiciones) |
| Prefill (V100 SM70) | 10,71 tok/s |
| Decode (V100 SM70) | 8,42 tok/s |
| Tiempo de carga | 5,48 s |
| VRAM pico a 4K | 15,97 GiB |

| Comparativa interna de packs | Disco / pesos | VRAM pico @ 4K | Ahorro vs base | KLD medio / p99 / cos / top-1 |
|---|---|---|---|---|
| atlas-17g (este) | 16,45 GB / 15,33 GiB | 15,97 GiB | 3,45 GiB | 0,1640 / 1,1045 / 0,9731 / 0,750 |
| atlas-14g | 13,69 GB / 12,75 GiB | 12,64 GiB | 6,02 GiB | 0,1323 / 1,4008 / 0,9724 / 0,8125 |
| atlas-11g (v3) | 12,18 GB / 11,35 GiB | 12,00 GiB | 7,42 GiB | 0,1415 / 0,8929 / 0,9553 / 0,781 |
| Baseline NVFP4 | 18,77 GiB | 19,42 GiB | — | referencia |

## Requisitos de hardware

- VRAM estimada: 15,97 GiB pico con contexto de 4K según medición del autor; con contextos mayores hay que sumar la caché KV, no cuantificada en las cifras publicadas.
- GPUs validadas: NVIDIA Tesla V100-PCIE-32GB (`sm_70`, ruta FP16) para este pack; RTX PRO 6000 (`sm_120a`) para el pack atlas-14g.
- Arquitecturas objetivo declaradas: Ampere, Ada, Hopper y Blackwell (`sm_86`, `sm_89`, `sm_120a`), es decir, RTX 30/40/50, A100, H100 y PRO 6000.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) siempre que se reserve margen para la caché KV; no cabe en GPUs de 16 GB ni de 12 GB.
- Opciones de despliegue: exclusivamente el motor atlas-ingine (`ingine-serve`, `ingine-bench`), compilado desde el repositorio Atlas3DSS/atlas-ingine. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que los formatos ATLAS3 y NVFP4 group-16 son específicos del motor.
- Latencia y throughput: 10,71 tok/s de prefill y 8,42 tok/s de decode en V100; no se han publicado cifras para A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Qwen3.8-27B-atlas-17g-ingine | 22,52 B | no disponible | Mixta FP8/ATLAS3/NVFP4 | Apache-2.0 | atlas-ingine |
| nvidia/Qwen3.8-27B-NVFP4 | 22,52 B (base) | no disponible | NVFP4 | Apache-2.0 | atlas-ingine y otros con soporte NVFP4 |
| Atlas3D/Qwen3.8-27B-atlas-14g-ingine | 22,52 B | no disponible | Mixta (atención de núcleo en NVFP4) | Apache-2.0 | atlas-ingine |
| Atlas3D/Qwen3.8-27B-atlas-11g-ingine | 22,52 B | no disponible | ATLAS3 + NVFP4 | Apache-2.0 | atlas-ingine |

Frente al baseline NVFP4, este pack sacrifica 3,45 GiB menos de VRAM a cambio de mantener la atención en FP8, con un KLD medio de 0,1640. Frente al pack atlas-14g, este último ocupa menos VRAM y muestra mejor acuerdo top-1 (0,8125 frente a 0,750), aunque peor KLD p99 (1,4008 frente a 1,1045). No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor atlas-ingine: los pesos no son cargables por herramientas estándar del ecosistema (transformers, llama.cpp, vLLM), lo que limita la portabilidad y añade riesgo de mantenimiento.
- Degradación medible respecto al profesor: KLD medio de 0,1640 y acuerdo top-1 de solo el 75 % indican divergencia apreciable en la distribución de salida; no es un checkpoint intercambiable con el original para tareas sensibles a la fidelidad.
- Solo texto: los tensores de visión y de predicción multi-token han sido eliminados, por lo que no hereda capacidades multimodales del modelo base.
- Idiomas no declarados: el campo de idiomas está vacío en la model card, así que el soporte multilingüe no está verificado para esta variante.
- Sin benchmarks de capacidad: no hay resultados de MMLU, HumanEval ni GSM8K que permitan evaluar la calidad real en tareas, solo métricas de fidelidad distribucional.
- Contexto no especificado: la model card no declara la ventana máxima; el ejemplo usa 8192 tokens, pero no se confirma que sea el límite del modelo.
- Sesgos y alucinaciones: no documentados por el autor; al ser una recuantización del modelo Qwen, hereda los sesgos del original, agravados potencialmente por el error de cuantización.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen y del checkpoint NVFP4 de NVIDIA de los que deriva.
- Trazabilidad limitada: 173 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho sin validación independiente de la comunidad.
- Advertencia sobre la model card: incluye referencias a integraciones con claves de vídeo y música ("Omni by Atlas") que no forman parte de este repositorio y cuya calidad no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de origen: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor de inferencia atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Pack atlas-14g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Pack atlas-11g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-11g-ingine
- Repositorio de claves Omni-Platos-Keys: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Colección Omni by Atlas: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Colección de packs Qwen3.8-27B: https://huggingface.co/collections/Atlas3D/alibaba-qwen-qwen38-27b-brains-omni-keys-6b08ed57e702a2206df7dac7
