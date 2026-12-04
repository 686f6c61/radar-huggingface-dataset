# naualex2023/Hy4-Flash-IQ3_S-DIY

## Resumen

Hy4-Flash-IQ3_S-DIY es una cuantización GGUF de tipo DIY (do it yourself) del modelo multimodal tencent/Hy4-flash, publicada por el usuario naualex2023. No se trata de un modelo entrenado desde cero, sino de una reconstrucción de pesos en baja precisión a partir de la release oficial en FP8 (tencent/Hy4-flash-FP8), verificada byte a byte durante la conversión. El objetivo es hacer viable la inferencia de un modelo de aproximadamente 219.000 millones de parámetros en hardware de consumo con memoria unificada, concretamente un AMD Strix Halo (Ryzen AI Max+ 395 con iGPU Radeon 8060S y 128 GB de memoria unificada).

El modelo base es de arquitectura Mixture of Experts (MoE) con capacidad de entrada image-text-to-text, es decir, acepta imágenes y texto y genera texto. La cuantización emplea IQ3_S como esquema compacto y una escalera mixta UD (importance-ranked) que asigna tipos de cuantización distintos por capa según su carga en la matriz de importancia (imatrix). El resultado son dos ficheros de en torno a 96-99 GiB que permiten ejecutar el modelo con los expertos en CPU y la atención en la iGPU.

La relevancia actual de esta ficha es doble: por un lado documenta una técnica de cuantización mixta guiada por imatrix aplicada a un MoE de gran tamaño; por otro, demuestra un patrón de despliegue híbrido CPU+iGPU en hardware consumer. La licencia no está disponible en la información proporcionada, lo que condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con torre de visión ViT y proyector de 2 convoluciones; nombre interno `hy_v4_flash` |
| Parametros totales | 218.938.353.741 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de servicio usan `-c 8192` y `-c 16384` |
| Tipos de cuantizacion | IQ3_S (compacto uniforme, 3,76 BPW) y escalera UD mixta: q5_k / iq3_s / iq2_s en expertos, q5_k en atención, q4_k en denso+shexp, q6_k en token_embd/output/router/hc, IQ4_NL en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (ficheros `Hy4-Flash-IQ3_S-UD.gguf`, `Hy4-Flash-IQ3_S.gguf` y `mmproj-Hy4-Flash-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal. La model card del autor de la cuantización no describe el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles. Lo que sí documenta con detalle es el proceso de cuantización: se parte de la release FP8 oficial, se calcula una imatrix de 814 entradas sobre 2000 chunks de 512 tokens de una mezcla de dominios, y se generan dos variantes. La variante compacta aplica IQ3_S uniforme a los expertos (3,76 BPW) y IQ4_NL a la tabla de embeddings por capa (PLE/engram, `per_layer_token_embd`). La variante UD reparte bits según la carga de la imatrix: los expertos de las capas MoE tardías (las más cargadas) van en q5_k, los intermedios en iq3_s y los tempranos en iq2_s; atención en q5_k, ruta densa y shexp en q4_k, y token_embd/output/router/hc en q6_k.

Una innovación destacable es el tratamiento de la tabla PLE como lookup y no como matmul: según el autor, IQ4_NL es prácticamente lossless para esa tabla y ahorra unos 29,5 GiB frente a Q8_0. La ablación confirma que subir la tabla a Q5_K no cambia la divergencia KL, que proviene del núcleo del modelo. El autor reporta además que las capas MoE tardías están cargadas entre dos y tres órdenes de magnitud más que las tempranas (media `in_sum2` de blk.39 = 4,1e5 frente a blk.1 = 3,0e2), lo que justifica la escalera. La torre de visión y el proyector se distribuyen aparte en un mmproj F16 de 927 MiB, con la tabla de posiciones sin la fila CLS (16384 = 128² filas) y metadatos `rope.dimension_sections` tomados de la config FP8, de modo que funciona en llama.cpp master sin parches.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational` en el repo).
- Entrada de imágenes junto con texto (pipeline `image-text-to-text`): la torre ViT y el proyector de 2 convoluciones van en el mmproj F16.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.
- Ejecución híbrida CPU+iGPU con expertos en CPU (`-ncmoe`) y atención en la iGPU, pensada para memoria unificada.

## Casos de uso

- Asistente conversacional multimodal en estación de trabajo local: el modelo acepta imagen y texto, por lo que puede responder preguntas sobre capturas, diagramas o documentos escaneados sin enviar datos a la nube, usando el mmproj F16 junto al GGUF de texto.
- Procesamiento de documentación técnica con contexto largo: con `-c 16384` y KV cache cuantizada en q8_0, sirve para resumir y consultar manuales extensos en una máquina con 128 GB de memoria unificada.
- Despliegue en hardware consumer de gama alta: el patrón CPU+iGPU con `-ncmoe 42` y `-ngl 20` permite servir un MoE de ~219.000 millones de parámetros en un Strix Halo sin GPU dedicada, útil para laboratorios y desarrolladores individuales.
- Evaluación y experimentación con cuantizaciones: los dos ficheros (UD y compacto) con KLD y top-1 medidos frente a un proxy Q8_0 permiten comparar el impacto de la cuantización mixta en tareas reales antes de fijar una configuración de producción.
- Investigación sobre MoE y cuantización: la documentación de imatrix, la escalera por capas y la ablación de la tabla PLE sirven como referencia reproducible para estudiar cómo se distribuye la pérdida de calidad en modelos MoE grandes.
- Prototipado de aplicaciones de visión y lenguaje en local: al funcionar en llama.cpp master sin parches, se integra en pipelines existentes basados en `llama-server` con API compatible con endpoints, adecuado para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización frente a un proxy Q8_0 del mismo origen FP8:

| Metrica | UD ladder | Compacto IQ3_S |
|---|---|---|
| Tamano | 98,74 GiB | 95,71 GiB |
| KLD vs Q8_0 (wiki / domain) | 0,70 / 0,86 | 1,37 / 1,54 |
| Top-1 (wiki / domain) | 73% / 75% | 61% / 65% |
| Probes | 9/9 × ngl0/8/20 | 9/9 × ngl0/8/20 |

## Requisitos de hardware

- VRAM/memoria: los ficheros ocupan 98,74 GiB (UD) y 95,71 GiB (compacto), más 927 MiB del mmproj F16. El autor los diseña para 128 GB de memoria unificada; en un Strix Halo la iGPU lleva atención (~1,2 GiB) y KV cache, y los expertos corren en CPU.
- GPU recomendadas: el caso de referencia es el AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S). No hay datos de rendimiento en A100, H100 o RTX 4090; por tamaño, no cabe en GPUs consumer de 24 GB sin particionado agresivo.
- Cabe en consumer GPU: no en el sentido habitual; sí en hardware consumer con memoria unificada de 128 GB.
- Opciones de despliegue: llama.cpp master (texto e imagen sin parches), con `llama-server`; backend Vulkan recomendado en Strix Halo (`GGML_VK_PREFER_HOST_MEMORY=1`, `GGML_VK_ALLOW_SYSMEM_FALLBACK=1`). `-fit off` es obligatorio en Strix Halo porque el auto-fitter de buffers empaqueta compuestos de más de 1 GiB en el carve-out de 1 GiB de VRAM y falla. Ejemplo de servicio: `-c 16384 -ngl 20 -ncmoe 42 -fit off -lm mmap -ctk q8_0 -ctv q8_0`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-IQ3_S-DIY (esta ficha) | ~219.000 M (MoE) | no disponible | GGUF IQ3_S / UD | no disponible | Cuantización DIY del base tencent/Hy4-flash |
| tencent/Hy4-flash-FP8 | ~219.000 M (MoE) | no disponible | FP8 | no disponible | Release oficial de referencia, mayor precisión y mayor huella |
| tencent/Hy4-flash | ~219.000 M (MoE) | no disponible | safetensors | no disponible | Modelo base original |

No se dispone de datos de benchmarks comparativos con otras familias de modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base tencent/Hy4-flash.
- Es una cuantización de terceros: la calidad depende del proceso DIY del autor; los KLD reportados (0,70/0,86 en UD) son frente a un proxy Q8_0, no frente al modelo original en BF16.
- La variante compacta pierde más calidad (top-1 del 61-65% frente al 73-75% de la UD); para producción conviene la escalera UD.
- Los expertos corren en CPU por diseño, lo que limita el throughput; no hay cifras de latencia publicadas.
- `-fit off` es obligatorio en Strix Halo; sin él, el servidor falla al empaquetar buffers.
- Las revisiones anteriores de los ficheros tenían la tabla de posiciones con 16385 filas y sin metadatos mrope, y llama.cpp master las rechazaba; se corrigieron in situ el 2026-11-30 bajo los mismos nombres, por lo que hay que volver a descargar si se tenían versiones antiguas.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; se aplican los del modelo base, que tampoco detalla su composición de datos.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe concreto.
- El contexto real del modelo base no está confirmado; los ejemplos de servicio usan 8192 y 16384 tokens, no el máximo arquitectónico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naualex2023/Hy4-Flash-IQ3_S-DIY
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Release FP8 de referencia: https://huggingface.co/tencent/Hy4-flash-FP8
- Dataset de calibración imatrix: https://huggingface.co/datasets/naualex2023/hy4-imatrix-calibration-mix
- Documentación del build: `HY4_PASSPORT.md` (incluido en el repositorio, según la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp
