# bradharrison/Qwen3.8-27B-W4A8-GPTQ-GS128

## Resumen

Qwen3.8-27B-W4A8-GPTQ-GS128 es una cuantización de 4 bits del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario bradharrison. Se trata de un checkpoint de inferencia que conserva la torre de visión del modelo original y aplica GPTQ con tamaño de grupo 128, simétrico y sin `desc_act`, sobre los pesos de las proyecciones lineales. El resultado ocupa 19,6 GB repartidos en 6 shards, frente a los aproximadamente 55 GB que requeriría el modelo en BF16, lo que lo hace viable en GPUs de consumo alto y en aceleradores con memoria limitada.

El modelo base es un transformer híbrido de 27.781.427.952 parámetros (unos 27,8 mil millones) con 64 capas y dimensión oculta de 5120, que combina 48 capas de atención lineal basadas en Gated DeltaNet con 16 capas de atención completa con GQA. Esta mezcla reduce el coste computacional del contexto largo manteniendo la calidad de atención donde más importa. La cuantización está pensada explícitamente para hardware AMD con arquitectura gfx906 (Radeon Instinct MI50/MI60), un detalle poco habitual que la hace relevante para quienes reciclan aceleradores AMD de generación anterior.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización W4A8 con un mapa de precisión capa por capa poco frecuente en el ecosistema; por otro, permite evaluar si un modelo multimodal de casi 28B puede desplegarse en entornos con VRAM ajustada. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas de atención lineal (Gated DeltaNet) + 16 capas de atención completa con GQA; torre de visión multimodal; cabeza MTP |
| Parámetros totales | 27.781.427.952 (~27,8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GPTQ 4 bits (W4A8), grupo 128, simétrico, `desc_act=false`, escalas fp16; resto del modelo en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato GPTQ estándar: `qweight`/`qzeros`/`scales`/`g_idx`), 6 shards, 2.399 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida poco convencional: de sus 64 capas, 48 son de atención lineal basada en Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj` y parámetros de estado `A_log`, `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`) y 16 son capas de atención completa con GQA (capas 3, 7, 11, …, 63). Esta disposición intercala atención completa cada cuatro capas, lo que reduce el coste cuadrático del contexto largo sin eliminar la atención global. Incluye además una torre de visión con `patch_embed`, 27 bloques y un `merger`, y una cabeza MTP (multi-token prediction) con su propia capa.

La cuantización de bradharrison aplica GPTQ (`gptqmodel`) solo a 400 tensores: las proyecciones `gate_proj`, `up_proj` y `down_proj` de las 64 capas, las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las 48 capas lineales, y las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 16 capas de atención. Todo lo demás permanece en BF16: embeddings, `lm_head`, todas las normalizaciones, los parámetros de estado de la atención lineal, las normas `q_norm`/`k_norm`, la torre de visión completa y la cabeza MTP. Esta política de precisión mixta preserva la estabilidad numérica de los componentes sensibles (normalizaciones y estados recurrentes) mientras comprime las matrices grandes. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`): la torre de visión se conserva íntegra en BF16, por lo que la capacidad multimodal no se degrada por la cuantización.
- Generación de código y matemáticas: capacidades propias de la familia Qwen, aunque no se aportan benchmarks específicos en esta ficha.
- Predicción multi-token (MTP): la cabeza MTP se mantiene en BF16, lo que permite decodificación especulativa y aceleración de la generación.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la model card, aunque es esperable en la familia Qwen; no disponible como dato verificado.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` presente en el repositorio.

## Casos de uso

- Despliegue en GPUs AMD gfx906 (MI50/MI60): la cuantización está diseñada explícitamente para esta arquitectura, de modo que permite ejecutar un modelo multimodal de 27,8B en aceleradores de 16-32 GB de VRAM sin recurrir a NVIDIA.
- Asistentes multimodales en local: al conservar la torre de visión en BF16, el modelo puede responder preguntas sobre imágenes, extraer información de capturas o describir diagramas en entornos sin conexión.
- Procesamiento de documentos largos con imágenes: la combinación de 48 capas de atención lineal y 16 de atención completa reduce el coste del contexto largo, adecuado para analizar informes con figuras y tablas.
- Generación de código asistida en estaciones de trabajo: con 19,6 GB de pesos, cabe en una RTX 4090 (24 GB) o en una A6000, permitiendo autocompletado y refactorización sin depender de la nube.
- Investigación en cuantización: el mapa de precisión capa por capa documentado en la model card sirve como referencia para estudiar el impacto de W4A8 en arquitecturas híbridas con atención lineal.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP en BF16 permite acelerar la generación en pipelines de agentes que requieren muchas llamadas cortas.
- Fine-tuning ligero o evaluación comparativa: al ser un checkpoint GPTQ estándar, puede cargarse con `transformers` y compararse contra el modelo base en BF16 para medir la degradación introducida por la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,6 GB solo para pesos; con caché KV y overhead de activaciones, se recomienda al menos 24 GB para contextos moderados y 32 GB o más para contextos largos.
- GPUs recomendadas: AMD Radeon Instinct MI50/MI60 (gfx906, objetivo declarado), AMD MI100/MI200/MI300, NVIDIA A100 40/80 GB, H100, RTX 4090 (24 GB, ajustado), RTX A6000 (48 GB), L40S.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con margen limitado; en RTX 3090 (24 GB) de forma similar; no cabe en GPUs de 16 GB sin offloading.
- Opciones de despliegue: `transformers` con el backend GPTQ de `gptqmodel`; se desconoce soporte directo en vLLM, llama.cpp u Ollama para este checkpoint concreto (los formatos GGUF no están disponibles en el repo). La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles. La presencia de 48 capas de atención lineal y la cabeza MTP debería reducir el coste por token frente a un transformer denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-W4A8-GPTQ-GS128 (este) | 27,8B | No disponible | GPTQ 4-bit W4A8 | Apache 2.0 | Hugging Face (9 descargas) |
| Qwen/Qwen3.8-27B (base) | 27,8B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de ~27-30B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- La cuantización GPTQ de 4 bits introduce degradación numérica respecto al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El repositorio tiene 9 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; conviene verificar la integridad de los shards antes de usarlo en producción.
- La model card está truncada en la información proporcionada; no se confirman detalles sobre el proceso de calibración (dataset, número de muestras) ni sobre la metodología de validación.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el modelo base Qwen3.8-27B mantiene esa licencia y cumplir cualquier condición adicional del autor original.
- El soporte para gfx906 es un objetivo declarado, pero no se documentan pruebas de funcionamiento ni kernels específicos; el rendimiento real en esa arquitectura puede variar.
- No hay pesos en formato GGUF, por lo que no es directamente desplegable en llama.cpp u Ollama sin conversión adicional.
- La cabeza MTP y la torre de visión en BF16 aumentan el peso total respecto a una cuantización puramente de 4 bits; el ahorro real es menor que el teórico de W4A8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bradharrison/Qwen3.8-27B-W4A8-GPTQ-GS128
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
