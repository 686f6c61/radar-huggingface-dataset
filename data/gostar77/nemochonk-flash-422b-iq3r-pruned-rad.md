# gostar77/NemoChonk-Flash-422B-IQ3R-Pruned-RAD

## Resumen

NemoChonk-Flash-422B-IQ3R-Pruned-RAD es un contenedor de pesos en formato `.rad` (Radiance) publicado por el usuario gostar77, derivado de los modelos Mistral 5 NemoChonk Flash 422B-A24B Preview (mistralai) y de la variante cuantizada MXFP4/MXFP8 de TTGAI. Se trata de un modelo MoE de gran escala (422B parámetros totales, 24B activos según la nomenclatura del modelo base) con capacidad de visión (pipeline image-text-to-text), podado en sus 12 subcapas MoE tempranas y cuantizado a `IQ3R` para su uso en GPUs AMD con arquitectura RDNA4 (gfx1201) mediante el runtime Radiance.

La relevancia de esta ficha radica en que es una variante de despliegue muy específica: no es un modelo entrenado desde cero, sino un artefacto de conversión y poda orientado a servir un modelo de 422B parámetros en configuraciones multi-GPU de consumo (4× R9700 de 32 GiB) con tensor parallelism TP4 y colocación `expert_tiered`. El contenedor reduce el tamaño de 176,27 GiB a 160,46 GiB (−15,82 GiB) manteniendo intactas las capas no podadas.

La información disponible es escasa en cuanto a entrenamiento, benchmarks e idiomas: la model card se centra exclusivamente en detalles de conversión, cuantización y configuración de servidor. Todos los datos no presentes en la información proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral Large 5 / NemoChonk), con torre de visión Pixtral de 30 capas y cabeza MTP (multi-token prediction) |
| Parametros totales | 422B (según nomenclatura del modelo base) |
| Parametros activos | 24B (según nomenclatura A24B del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de `radiance.yaml`; `max-model-len: 262144`) |
| Tipos de cuantizacion | IQ3R (cuerpo del modelo), IQ8R (tronco rotado y cabeza MTP), int8 (cabeza `output.weight`), BF16 (embeddings), MXFP4/MXFP8 en el modelo base de origen; cuantización TCQ con `tcq_rows=512`, `tcq_code=mad`, `transform=fwht128` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | `.rad` (contenedor Radiance), 160,46 GiB (172.288.323.584 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Mistral (familia Mistral Large 5 / NemoChonk) con 422B parámetros totales y 24B activos. La arquitectura incluye una torre de visión Pixtral de 30 capas, una cabeza MTP (multi-token prediction) en `mtp.blk.92` y un tronco con atención rotada cuantizada en IQ8R. El vocabulario es Tekken v15 con 262.144 tokens.

Esta variante concreta aplica una poda selectiva de las 12 subcapas MoE tempranas (`blk.5` a `blk.30`), reduciendo el `expert_hidden_dim` por capa y rellenando con ceros hasta anchos alineados a 1024 (valores objetivo: 2048, 3072, 4096, 5120 y 6144). Las capas MoE restantes (`blk.33` a `blk.86` y `mtp.blk.92`) mantienen el ancho original de 7168 y se reutilizan byte a byte desde el contenedor stock de 176,27 GiB (26.887 pesos reutilizados, 127,29 GiB; 12.288 pesos podados escritos). La cuantización de las capas podadas usa Viterbi RTN no calibrado en GPU con `u3` para W1 (`tcq_gain=1.08`) y `u4` para W2 (`tcq_gain=1.12`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card no documenta el proceso de entrenamiento, solo el de conversión y poda.

## Capacidades

- Generación de texto y razonamiento (el modelo base es de la familia Mistral Large 5; la model card incluye una plantilla oficial de chat/razonamiento/herramientas, `mistrallarge5.jinja`).
- Capacidad de visión: pipeline `image-text-to-text` con torre Pixtral de 30 capas, lo que permite entrada de imágenes junto con texto.
- Soporte de tool calling / function calling: inferido de la plantilla oficial de chat/razonamiento/herramientas incluida.
- Decodificación especulativa mediante cabeza MTP (`mtp.blk.92`) y vocabulario de borrador compartido (`nemochonk-draft-vocab.txt`, 262.144 tokens con slice por defecto de 49.152).
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Modo de razonamiento: la plantilla se denomina de chat/razonamiento/herramientas, pero no se detalla el mecanismo.

## Casos de uso

- Servicio de inferencia multimodal en clústeres AMD RDNA4: el contenedor está diseñado para servirse con Radiance en configuraciones TP4 sobre 4× Radeon R9700 de 32 GiB, con colocación `expert_tiered` y `weight-prefetch: "off"`, lo que permite desplegar un modelo de 422B parámetros en hardware de consumo profesional AMD.
- Atención al cliente multimodal: el modelo acepta imagen y texto y soporta contextos de hasta 262.144 tokens, adecuado para conversaciones multi-turno con historial largo e imágenes adjuntas (capturas, documentos escaneados).
- Procesamiento de documentos con imágenes: al combinar torre Pixtral y ventana de 262K, puede extraer información de documentos extensos con figuras o tablas en un único contexto.
- Generación de código asistida por herramientas: la plantilla oficial de herramientas y el soporte de tool calling permiten integrarlo en flujos de agentes que invocan funciones externas.
- Decodificación especulativa de alto rendimiento: la cabeza MTP y el vocabulario de borrador de 49.152 tokens permiten acelerar la generación con `num-speculative-tokens: 3` y `draft-verify: traversal`.
- Investigación sobre poda de MoE: el contenedor documenta un esquema reproducible de poda por capa con receta de 24 reglas (`recipes/nemochonk-flash-iq3r-s-pruned.recipe`), útil para estudiar el impacto de reducir el ancho de expertos en capas tempranas.
- Evaluación de cuantización IQ3R en modelos de gran escala: sirve como banco de pruebas para medir calidad y rendimiento de IQ3R frente a MXFP4/MXFP8 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de tamaño y reutilización de pesos: reducción de 176,27 GiB a 160,46 GiB (−15,82 GiB), 26.887 pesos reutilizados byte a byte (127,29 GiB) y 12.288 pesos podados escritos. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada: el ejemplo de configuración usa 4× GPU de 32 GiB (Radeon R9700, gfx1201) en TP4, con `host-pool-mib: 64500` (unos 63 GiB de memoria de host para expertos residentes en RAM) y `vision-tower-placement: ram` / `embedding-placement: ram`.
- GPU recomendadas: AMD RDNA4 (gfx1201), en concreto Radeon R9700 de 32 GiB; el contenedor está etiquetado para ROCm/AMD y no se documenta soporte para NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en el sentido de que 4× R9700 de 32 GiB son tarjetas de gama profesional/consumo AMD; no cabe en una única GPU de consumo.
- Opciones de despliegue: runtime Radiance (`radiance --config radiance.yaml`), con soporte de TP4, `kv-cache-dtype: fp8`, `placement: expert_tiered`, `expert-split: width` o `experts`, y decodificación especulativa con MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card solo indica que `max-num-batched-tokens: 8192` amortiza las transferencias de expertos residentes en host y alimenta los kernels `moe_gemm_q`; con `4096` el prefill es más lento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-IQ3R-Pruned-RAD (este) | 422B totales / 24B activos | 262.144 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.rad` (Radiance) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (modelo base de la poda) |

Los tres comparten arquitectura y tamaño; las diferencias están en el formato y la cuantización: el modelo de TTGAI usa MXFP4/MXFP8 para servir en 1× B300, el preview de Mistral es el original, y esta variante aplica poda de capas tempranas e IQ3R para Radiance en AMD. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no disponible; no hay evaluaciones de fiabilidad publicadas.
- Limitaciones de contexto o idioma: el contexto máximo configurado es de 262.144 tokens, pero con `expert-split: experts` en tarjetas de 32 GiB hay que reducir sustancialmente el contexto o el tamaño de chunk; los idiomas soportados no están informados.
- Restricciones de licencia: licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`), con archivo `LICENSE.md`; las condiciones de uso comercial no se detallan en la información disponible y deben consultarse en el repositorio.
- Requisitos de runtime muy específicos: necesita una build de Radiance con soporte de `moe.expert_hidden_dim_per_layer.<L>` en `arch/mistrallarge5` y `core/format/checkpoint.cpp`; sin esa versión el contenedor no carga correctamente.
- Dependencia de hardware AMD gfx1201: el contenedor está orientado a ROCm/RDNA4; no se documenta funcionamiento en NVIDIA.
- Configuración delicada en multi-rank: en gfx1201 con TP4 hay que mantener `weight-prefetch: "off"` y `expert-split: width`; usar `experts` exige mucha más memoria de activación.
- El modelo es un artefacto de conversión de terceros (gostar77), no una publicación oficial de Mistral; la calidad tras la poda de 12 capas tempranas no está evaluada en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/NemoChonk-Flash-422B-IQ3R-Pruned-RAD
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo base (TTGAI): https://huggingface.co/TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300
