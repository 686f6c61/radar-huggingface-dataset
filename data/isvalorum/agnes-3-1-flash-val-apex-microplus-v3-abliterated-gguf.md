# IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-Abliterated-GGUF

## Resumen

Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-Abliterated-GGUF es una cuantización GGUF del modelo base Agnes-AI/Agnes-3.1-Flash, publicada por IsValorum dentro de su serie APEX de cuantizaciones. El modelo mantiene la arquitectura MoE (mixture of experts) del modelo original, con atención multimodal y soporte de predicción multi-token (MTP), y está preparado para su uso con llama.cpp y motores derivados como Starata/PolyStrata. El repositorio tiene un tamaño de 105 GB, y la variante MicroPlus ocupa aproximadamente 11,78 GiB en disco.

La característica más destacable de esta release es la "abliteración" con fuerza 2,75, que según el autor elimina el 100 % de los rechazos (0 % refusals) en las respuestas del modelo. Esto la convierte en una opción atractiva para entornos de investigación o aplicaciones donde se necesita un comportamiento sin restricciones de contenido, aunque conlleva riesgos asociados a la eliminación de filtros de seguridad. La cuantización utiliza una estrategia de precisión por tensor auditada (imatrix) con capas específicas en Q8_0, Q6_K y Q4_K, diseñada para maximizar la calidad dentro de un presupuesto de VRAM reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención multimodal y MTP (multi-token prediction); detalles de capas y expertos no disponibles en la información proporcionada |
| Parámetros totales | No disponibles en la información proporcionada |
| Parámetros activos | No disponibles en la información proporcionada |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF con cuantización por tensor (imatrix): Q8_0, Q6_K, Q4_K y otros niveles de la serie (APEX V3); tamaños familiares: MiniPlus 17,08 GiB, NanoPlus 13,74 GiB, MicroPlus 11,78 GiB, PicoPlus 10,77 GiB, BF16 78,0 GiB |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj para multimodalidad |

## Arquitectura y entrenamiento

El modelo base Agnes-AI/Agnes-3.1-Flash es un transformer de tipo MoE con capacidades multimodales (image-text-to-text) y soporte de predicción multi-token (MTP). Las etiquetas de la model card indican componentes como PLE, ngram, Strata y mmproj, lo que sugiere una arquitectura híbrida con proyección de embeddings y módulos auxiliares para multimodalidad. No se ha publicado información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se utilizó RLHF o DPO en el modelo original.

Esta release es una cuantización realizada por IsValorum mediante la serie APEX, que utiliza una estrategia de precisión por tensor auditada sobre el GGUF físico: el tensor `output.weight` se mantiene en Q6_K y `token_embd.weight` en Q4_K, mientras que los tensores de atención y gates en bloques específicos (blk.{3..47:4}.attn_k.weight) se cuantizan en Q8_0. La cuantización incorpora "abliteración" con fuerza 2,75, un proceso que modifica los pesos para eliminar comportamientos de rechazo, comúnmente asociado a técnicas de orthogonalization de componentes de seguridad.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que admite entrada de imágenes junto con texto.
- Cuantización optimizada para despliegue local con llama.cpp y motores compatibles (Strata/PolyStrata, etc.).
- Soporte de predicción multi-token (MTP) heredado del modelo base.
- Comportamiento "abliterado": según el autor, 0 % de rechazos en respuestas, lo que permite flujo libre en tareas de investigación.
- No se dispone de información explícita sobre tool calling, function calling, agentes o capacidades de razonamiento multi-paso en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo abliterado permite estudiar el comportamiento de un MoE multimodal sin capas de rechazo, útil para analizar sesgos y mecanismos de filtrado en modelos abiertos.
- Despliegue local en estaciones de trabajo con VRAM limitada: la variante MicroPlus (11,78 GiB) cabe en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) y permite inferencia multimodal offline sin necesidad de servicios en la nube.
- Generación de descripciones de imágenes en entornos privados: al ser un modelo image-text-to-text cuantizado, se puede usar para etiquetado de imágenes o generación de texto a partir de capturas en pipelines locales donde no se quiera enviar datos a una API externa.
- Prototipado de aplicaciones multimodales con llama.cpp: útil para desarrolladores que necesitan un modelo GGUF con mmproj para integrar visión-texto en aplicaciones de escritorio (por ejemplo, el agente V-Agent del propio autor).
- Aplicaciones de investigación en agentes autónomos: la combinación de MTP y ablación puede servir en escenarios de generación de código y automatización donde se requiere baja tasa de rechazo del modelo.
- Evaluación comparativa de cuantizaciones APEX: la familia (MiniPlus, NanoPlus, MicroPlus, PicoPlus) permite estudios de trade-off entre tamaño (17,08 a 10,77 GiB) y calidad, con mapas de tensor auditados para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,78 GiB para la variante MicroPlus en el archivo GGUF principal, más overhead de contexto y del proyector multimodal (mmproj). Se recomienda reservar entre 14 y 16 GB de VRAM para uso cómodo con contexto amplio.
- GPUs recomendadas: NVIDIA RTX 4090 (24 GB) o superior para la variante MicroPlus; A100 o H100 para despliegues con contextos largos o batch grande.
- GPUs de consumo: cabe en tarjetas de 16 GB o 24 GB (RTX 4080/4090) para MicroPlus y PicoPlus; la variante MiniPlus (17,08 GiB) requiere al menos 24 GB o uso de offload parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), motores Strata / PolyStrata, Strata Rust / RustingStrata, y el agente V-Agent para Windows 10/11. También es compatible con otros frontends que acepten GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-Abliterated-GGUF (este modelo) | No disponible | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-GGUF (base sin abliterar) | No disponible | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Agnes-3.1-Flash-Abliterated-BF16-GGUF (misma familia, BF16, 78 GiB) | No disponible | No disponible | Apache 2.0 | GGUF BF16 | Hugging Face |
| Agnes-AI/Agnes-3.1-Flash (modelo base original) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para comparar con alternativas de otras familias.

## Limitaciones y advertencias

- La abliteración con fuerza 2,75 elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas, peligrosas o no alineadas con políticas de seguridad; no se recomienda su uso en producción orientada al público sin capas de moderación externas.
- Riesgo de alucinación no cuantificado en la información disponible; como cualquier modelo cuantizado, puede degradar la calidad respecto al BF16.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificación de despliegues multilingües.
- La cuantización Q4_K en embeddings y Q6_K en la salida puede introducir pérdidas de precisión en tareas sensibles; se recomienda validar con evaluaciones propias.
- El tamaño del repositorio (105 GB) implica múltiples archivos y requisitos de almacenamiento considerables.
- No se ha verificado el cumplimiento de la licencia Apache 2.0 en el modelo base; la model card declara dicha licencia, pero conviene revisar los términos del proyecto Agnes-AI.
- No hay datos de benchmarks que permitan comparar el rendimiento con versiones no abliteradas o con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Repositorio V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentación de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
- Mapa de tensores (archivo del repo): ./tensor-map.tsv
- Variantes de la familia: MiniPlus (base/abliterated), NanoPlus (base/abliterated), PicoPlus (base/abliterated), BF16 abliterated, todas en el perfil de Hugging Face de IsValorum.
