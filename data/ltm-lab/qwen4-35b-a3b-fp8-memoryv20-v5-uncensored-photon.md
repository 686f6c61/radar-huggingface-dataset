# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON

## Resumen

Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON es un checkpoint de investigación publicado por LTM-Lab que combina el backbone Qwen4-35B-A3B en FP8 con una arquitectura sidecar propia denominada PHOTON, orientada a la compresión jerárquica de contexto y a la generación con memoria a largo plazo. El modelo parte de una variante "uncensored" (abliterated) del backbone Qwen4, en la que se han suprimido las direcciones de rechazo de las capas 8 a 33, y añade un módulo PHOTON de generación jerárquica sobre el backbone congelado, sin modificar un solo peso del mismo.

La innovación principal es el esquema `PhotonHierarchyV20`, que comprime el contexto archivado 16× mediante dos niveles de chunkers aprendidos (4×4) y un conversor de contexto que genera 16 embeddings de prefijo blando. Esto permite mantener una ventana de decodificación local acotada de 144 tokens (16 de prefijo blando más 128 de cola sin comprimir) sin degradar la memoria V20 existente. El checkpoint incluye además un sidecar FP32 de 14,23 M de parámetros y un fichero de memoria paramétrica V20 de 16 MiB.

El modelo es relevante para investigación en compresión de contexto, evaluación de alineamiento y red-teaming, así como para experimentación controlada con decodificación especulativa NEXTN y CUDA Graphs. Su licencia Apache 2.0 y su naturaleza abliterated lo sitúan como una pieza de laboratorio más que como un modelo listo para producción pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con sidecar PHOTON de generación jerárquica (`qwen4_moe_v20_photon`) |
| Parámetros totales | 57.405.914.202 (safetensors); backbone nominal 35B-A3B |
| Parámetros activos | No disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | Ventana local PHOTON de 144 tokens (16 prefijo blando + 128 cola); contexto nativo Qwen4 no especificado |
| Tipos de cuantización | FP8 (backbone), BF16 (shards base), FP32 (sidecar PHOTON) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código remoto de Hugging Face y `custom_code`) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de Qwen4 con 33 capas en FP8/BF16, sobre el que se ha aplicado una abliteración que suprime las direcciones de rechazo en las capas 8 a 33. Sobre ese backbone completamente congelado se monta el módulo PHOTON, que implementa una compresión jerárquica de contexto en dos niveles: `C₁ = 4` y `C₂ = 4`, con chunkers de 8 cabezas ponderados por saliencia aprendida. El resultado es una compresión de 16× del contexto archivado en embeddings latentes gruesos, complementada por una compuerta `fine_skip` que preserva el detalle de frontera.

El conversor de contexto (`P = 16`, `rank = 256`) transforma el estado oculto grueso de nivel superior más el residuo fino en 16 embeddings de prefijo blando que condicionan una ventana de decodificación local de tamaño O(1). El entrenamiento del sidecar se realizó durante 800 pasos con 2,40 M de tokens de contexto largo (FineWeb-Edu, rollouts on-policy de Qwen4 y diálogos bilingües de contexto largo), usando KL de teacher forward con vocabulario completo (`V = 248.320`) más entropía cruzada, manteniendo todos los pesos del backbone congelados. El checkpoint exportado corresponde al paso 500. El módulo es compatible con decodificación especulativa NEXTN (`mtp.layers.0`) y con las CUDA Graphs de V20 Verify.

## Capacidades

- Generación de texto y razonamiento sobre el backbone Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Compresión jerárquica de contexto 16× con memoria a largo plazo V20 persistente en SQLite o estados `.safetensors` portables.
- Generación jerárquica PHOTON con ventana local acotada de 144 tokens.
- Decodificación especulativa NEXTN con parámetros recomendados (`--speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4`).
- Compatibilidad con SGLang y CUDA Graphs (`sglang`, `cuda-graph`).
- Modo uncensored/abliterated: rechazos de seguridad sustancialmente reducidos o eliminados.
- Capacidades multilingües en inglés, chino, japonés y coreano.
- Aprendizaje continuo y memoria a largo plazo mediante el fichero `model-v20-memory.safetensors`.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible.

## Casos de uso

- Investigación en compresión de contexto: el módulo PHOTON permite estudiar la degradación de perplejidad al comprimir 16× el contexto archivado, con ratios medidos de 1,1254× en el mejor checkpoint y 1,1270× en validación held-out.
- Evaluación de alineamiento y red-teaming: al ser un checkpoint abliterated, sirve para medir la eficacia de las capas de rechazo suprimidas y para probar defensas externas de moderación en entornos controlados.
- Benchmarking de eficiencia de inferencia: la integración con NEXTN y CUDA Graphs permite medir TTFT, tok/s de decodificación pura y tok/s end-to-end en GPUs sm_120 y sm_121.
- Experimentación con memoria a largo plazo: el fichero V20 de 16 MiB y el `v20_stem_id` invariante permiten transferir estados entre sesiones y estudiar aprendizaje continuo sin reentrenar el backbone.
- Ficción creativa y escritura asistida: la ausencia de rechazos integrados facilita la generación de narrativa con conflictos explícitos, siempre con moderación externa.
- Investigación multimodal controlada: el pipeline imagen-texto permite experimentar con descripción de imágenes y diálogo sobre ellas en laboratorio.
- Desarrollo de arquitecturas sidecar: el código remoto autocontenido (`configuration_qwen4_moe_v20_photon.py`, `modeling_qwen4_moe_v20_photon.py`, `photon_hierarchy.py`) sirve como plantilla para retrofit de módulos jerárquicos sobre backbones congelados.

## Benchmarks y rendimiento

Validación de destilación del sidecar PHOTON (16× de compresión frente a 35B vanilla sin comprimir):

| Checkpoint de validación | PPL 35B vanilla | PPL PHOTON 16× | Ratio PPL |
|---|---:|---:|---:|
| Paso 0 (init zero-shot, n=24) | 5,182 | 6,159 | 1,1885× |
| Mejor paso 500 (n=24, exportado) | 5,182 | 5,831 | 1,1254× |
| Validación final held-out (n=30) | 5,535 | 6,238 | 1,1270× |

La model card menciona una matriz de velocidad completa con NEXTN MTP y PHOTON 16× medida en RTX PRO 6000 (sm_120) y NVIDIA GB10 (sm_121) mediante streaming SSE, pero los valores numéricos de TTFT y tok/s no aparecen en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 62,6 GB en safetensors con backbone FP8; se requiere al menos esa cifra más overhead de activaciones y del sidecar FP32 (56,90 MB) y memoria V20 (16 MiB).
- GPU recomendadas: RTX PRO 6000 (sm_120) y NVIDIA GB10 (sm_121) son las plataformas validadas según la model card. Para FP8 se recomiendan GPUs con soporte nativo (H100, H200, B200, RTX 4090 en adelante con conversión).
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en FP8 completo; requeriría cuantización adicional no documentada en la información disponible.
- Despliegue: SGLang (imagen `lovewin10/sglang-v17:v20-qwen4-photon`), transformers con `custom_code`, y compatibilidad declarada con CUDA Graphs. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card referencia una matriz de velocidad con TTFT y tok/s separados, pero los valores concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON | 57,4B totales (safetensors) | 144 tokens locales PHOTON + contexto nativo no especificado | Apache 2.0 | Sidecar PHOTON 16×, abliterated |
| LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored | No disponible | No disponible | Apache 2.0 | Base directa sin PHOTON; rechazos suprimidos |
| LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5 | No disponible | No disponible | Apache 2.0 | Base con alineamiento estándar |
| Qwen/Qwen4-35B-A3B-FP8 | ~35B (A3B) | No disponible | No disponible | Modelo original de Qwen |

Los datos de rendimiento comparativo entre estas variantes no están disponibles en la información proporcionada más allá de los ratios de perplejidad del sidecar PHOTON.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos de seguridad integrados están sustancialmente reducidos o eliminados; puede generar contenido sensible, controvertido o explícito. No debe desplegarse en producción pública sin una capa de moderación externa.
- Riesgo de alucinación: inherente al backbone Qwen4 y no cuantificado en la información disponible.
- Idiomas: solo se declaran en, zh, ja y ko; el castellano no está soportado oficialmente.
- Contexto: la ventana local PHOTON es de solo 144 tokens; el contexto efectivo depende del mecanismo de compresión y del contexto nativo de Qwen4, que no se especifica.
- Licencia Apache 2.0 permite uso comercial, pero los autores declinan toda responsabilidad legal y ética sobre el uso.
- Entrenamiento del sidecar limitado a 800 pasos y 2,40 M de tokens; la validación held-out es de solo n=30, lo que limita la significancia estadística.
- Dependencia de código remoto con `custom_code`: requiere confiar en los ficheros de modelado del autor y en versiones específicas de transformers y SGLang.
- El despliegue validado se limita a SGLang con imagen concreta y GPUs sm_120/sm_121; otras plataformas no están verificadas.
- El checkpoint exportado es el paso 500, no el paso final de entrenamiento (800), lo que puede implicar un ajuste subóptimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON
- Modelo base uncensored: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored
- Modelo base con alineamiento: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper PHOTON (arXiv:2512.20687): https://arxiv.org/abs/2512.20687
- Imagen SGLang recomendada: `lovewin10/sglang-v17:v20-qwen4-photon` (referenciada en la model card, sin URL directa en la información disponible)
