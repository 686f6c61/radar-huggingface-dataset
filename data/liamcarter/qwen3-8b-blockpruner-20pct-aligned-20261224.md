# LiamCarter/Qwen3-8B-BlockPruner-20pct-aligned-20261224

## Resumen

Qwen3-8B-BlockPruner-20pct-aligned-20261224 es un checkpoint podado estructuralmente del modelo Qwen3-8B de Qwen (Alibaba), publicado por el usuario LiamCarter en Hugging Face. Se trata de una derivación de tipo BlockPruner en la que se han eliminado 20 ramas de atención o MLP completas (self_attn o mlp) mediante poda estructurada, lo que reduce el número de parámetros de 8.190.735.360 a 6.479.374.336, es decir, un 20,89386 % menos respecto al modelo base, contando también los embeddings de tokens y la proyección de salida.

El checkpoint no es cargable con un loader estándar de Transformers sin intervención manual: requiere un loader consciente de BlockPruner que lea `del_block_list` desde `blockpruner_config.json` y omita las ramas eliminadas pasando el residual sin cambios, además de desactivar la caché KV durante la evaluación. Los pesos están en safetensors en BF16 y la licencia heredada del modelo base es Apache 2.0.

Su relevancia es metodológica y experimental: sirve como referencia para estudiar el impacto de la poda estructurada en Qwen3-8B, pero tiene 0 descargas y 0 likes en el momento de redactar esta ficha, no incluye model card con evaluación de calidad y no declara idiomas soportados propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa Qwen3 (poda estructurada tipo BlockPruner sobre Qwen/Qwen3-8B) |
| Parametros totales | 6.479.374.336 (original: 8.190.735.360; reduccion medida: 20,89386 %) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en esta ficha (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponibles (no declarados en el repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), con `blockpruner_config.json` para la lista de bloques eliminados |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, el checkpoint concreto identificado en la model card como `b968826d9c46dd6066d109eabc6255188de91218`. Sobre esa arquitectura se aplica BlockPruner, un esquema de poda estructurada que elimina ramas completas de atención (`mha`) o de MLP (`mlp`) junto con su capa de normalización asociada: en una entrada `mha` se omiten `self_attn` e `input_layernorm`, y en una entrada `mlp` se omiten `mlp` y `post_attention_layernorm`, pasando el residual sin cambios en ambos casos. Si ambas entradas aparecen en la misma capa, esa capa se salta.

La configuración nativa reporta 20 ramas de atención o MLP eliminadas. La reducción del 20,89386 % se mide sobre el total de parámetros del modelo base, incluyendo los embeddings de tokens y la proyección de salida. No consta en la información disponible ningún reentrenamiento, destilación, RLHF o DPO tras la poda: los pesos fuente se mantienen sin cambios y el checkpoint se guardó el 2026-12-16 a las 16:47:35 UTC. Los índices de capa de `del_block_list` empiezan en cero.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-8B en la medida en que la poda no los degrade; no hay evaluación publicada que lo cuantifique.
- Codificación y matemáticas heredadas del modelo base, sin métricas verificadas para este checkpoint podado.
- Soporte de tool calling y function calling, en principio heredado de Qwen3-8B; no validado en la información proporcionada.
- Capacidades multilingües desconocidas: el repositorio no declara idiomas.
- Carga especial: exige un loader BlockPruner-aware que lea `del_block_list` y el `config.json` con arquitectura Qwen; un loader denso estándar de Transformers puede inicializar las ramas eliminadas con pesos aleatorios y alterar el modelo.
- Evaluación: la model card indica desactivar la caché KV al evaluar.
- No se declara modo de pensamiento, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre poda estructurada: reproducir el pipeline BlockPruner sobre Qwen3-8B y comparar la caída de calidad frente al modelo original, usando este checkpoint como baseline de referencia con 20 ramas eliminadas.
- Estudios de compresión de modelos: medir el ahorro real de parámetros (20,89386 %) y su efecto sobre perplejidad, latencia y memoria en GPUs de gama media-alta.
- Evaluación de loaders personalizados: validar implementaciones de carga que lean `blockpruner_config.json` y pasen correctamente el residual en las capas podadas, comparando con el modelo base.
- Generación de texto en entornos con restricciones de memoria: al reducirse de 8,19 a 6,48 mil millones de parámetros, el checkpoint ocupa menos VRAM en BF16 que el original, aunque no dispone de cuantizaciones GGUF publicadas.
- Análisis de robustez: comprobar qué tareas (código, matemáticas, conversación) sufren más al eliminar ramas de atención frente a ramas MLP.
- Integración en pipelines de evaluación offline: con la caché KV desactivada, sirve para pruebas deterministas de inferencia en batch sin necesidad de optimizaciones de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad, ni comparación con Qwen3-8B sin podar.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 13 GB solo para pesos (6.479.374.336 parámetros × 2 bytes), más KV cache y activaciones; el tamaño del repositorio en el Hub es de 13,0 GB.
- GPU recomendadas para BF16: A100 40 GB, H100, L40S o RTX 4090 24 GB (esta última con margen para activaciones y batch pequeño).
- GPU de consumo: cabe en RTX 4090 24 GB en BF16; en GPUs de 12-16 GB sería necesaria cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: vLLM, TGI o llama.cpp no son directamente compatibles sin soporte explícito de BlockPruner, ya que el modelo requiere un loader que omita las ramas listadas en `del_block_list`; no se proporciona integración lista para Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles; al reducirse un 20,89386 % de parámetros se espera una mejora proporcional en coste computacional, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-BlockPruner-20pct-aligned-20261224 | 6.479.374.336 | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Alternativas podadas de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin evaluación de calidad: no hay datos de benchmarks que confirmen cuánto degrada la poda el razonamiento, el código o las matemáticas del modelo base.
- Carga frágil: un loader estándar de Transformers puede inicializar con pesos aleatorios las ramas eliminadas, produciendo un modelo distinto al previsto; es obligatorio usar un loader BlockPruner-aware.
- Dependencia de archivos auxiliares: es imprescindible leer `blockpruner_config.json` y respetar que los índices de capa empiezan en cero; si ambas entradas `mha` y `mlp` coinciden en una capa, esa capa debe saltarse.
- Caché KV: la model card recomienda desactivarla para evaluación, lo que limita el uso en serving con generación incremental de alta velocidad.
- Idiomas no declarados: el repositorio no especifica cobertura lingüística; no debe asumirse el multilingüismo de Qwen3-8B sin verificación.
- Licencia: Apache 2.0 heredada del modelo base; conviene revisar también las condiciones del modelo Qwen3-8B original en producción.
- Madurez: checkpoint recién creado (2026-12-24), con 0 descargas y 0 likes, sin pipeline declarado en el Hub; no se recomienda como base de producción sin validación propia.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos de mitigación para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen3-8B-BlockPruner-20pct-aligned-20261224
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Revisión concreta del base citada: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Configuración de poda: `./blockpruner_config.json` (en el repositorio)
- Métricas de poda: `./pruning_metrics.json` (en el repositorio)
- Procedencia: `./provenance.json` (en el repositorio)
- Sumas de verificación: `./SHA256SUMS` (en el repositorio)
- Licencia: `./LICENSE` (Apache 2.0, en el repositorio)
