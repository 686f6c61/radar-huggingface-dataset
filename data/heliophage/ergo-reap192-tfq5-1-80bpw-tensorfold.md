# heliophage/Ergo-REAP192-TFQ5-1.80bpw-TensorFold

## Resumen

Ergo-REAP192-TFQ5-1.80bpw-TensorFold es una compilación cuantizada y podada del modelo base Amazon-FMR/Ergo-bf16, publicada por el usuario heliophage. El objetivo es empaquetar un modelo de mezcla de expertos (MoE) de gran tamaño en un formato que quepa en un único sistema Apple Silicon con memoria unificada de 256 GiB, ocupando aproximadamente 194 GiB en disco. Para ello se combinan dos técnicas: poda REAP de expertos enrutados (de 256 a 192 por capa, con top-8 activos) y cuantización TensorFold TFQ5 con una media de 1,80 bits por peso en las capas MoE.

El resultado es un artefacto de inferencia especializado, no un modelo entrenado desde cero: conserva la arquitectura y los pesos del modelo original de Amazon, pero redistribuye la precisión de forma agresiva. Las proyecciones de atención densa y los expertos compartidos se codifican a 4,50 bpw, mientras que embeddings, LM head, routers, normas y la FFN densa de la capa 0 permanecen en BF16 sin cuantizar. El paquete incluye tablas de cuantización, el listado de expertos conservados y métricas de evaluación.

La relevancia de esta ficha es doble: documenta una técnica de compresión poco habitual (TensorFold TFQ5 con ecualización Sinkhorn y LDLQ-H) y sirve como referencia de fidelidad medida frente al modelo oro, con una divergencia KL media de 0,1006 y un 90,59 % de coincidencia top-1 sobre tokens retenidos. El modelo está pensado para conversación, generación de texto y código en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de Amazon-FMR/Ergo-bf16 |
| Parámetros totales | 5.184.712.512 (según safetensors del repo) |
| Parámetros activos | no disponible (top-8 expertos activos por capa, cifra total no publicada) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `--max-context 4096`) |
| Tipos de cuantización | TFQ5 mixto 1,5 / 2,0 / 2,5 bpw en expertos enrutados (media 1,80 bpw); TFQ5 4,50 bpw en atención densa y expertos compartidos; BF16 en capa 0, embeddings, LM head, routers y normas |
| Idiomas soportados | inglés (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (shards TFQ5 verificados con XXH64) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 64 capas (capas 1 a 63 afectadas por la receta de compresión) y 256 expertos enrutados por capa en su versión original, de los que se activan los 8 mejores por token (top-8). La compilación de heliophage aplica poda REAP para reducir de 256 a 192 expertos enrutados por capa, conservando el enrutamiento top-8. Sobre esa estructura podada se aplica cuantización TensorFold TFQ5 con asignación mixta de bitrate (1,5 / 2,0 / 2,5 bpw) en los expertos enrutados, con ecualización Sinkhorn, LDLQ-H y un pulido de dos pasadas. Las proyecciones de atención densa y los 126 expertos compartidos se codifican a 4,50 bpw con el mismo pipeline.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones de decodificación propias del modelo, aunque el ejemplo de uso menciona compatibilidad con borrador especulativo por bloques (Ergo-dspark block-8) a través de la herramienta `mlx_tf`. Cada shard TFQ5 se verifica con `tfq3-inspect` y el paquete incluye `pw_v5_tables.bin`, `reap_kept_experts.json`, `layer_metrics.json` y `final_eval.json`.

## Capacidades

- Generación de texto conversacional en inglés, según los tags del repo (conversational, text-generation).
- Generación de código, indicada por el tag coding.
- Razonamiento multi-turno dentro de la ventana de contexto configurada.
- Compatibilidad con decodificación especulativa mediante el borrador Ergo-dspark block-8 en `mlx_tf`.
- Ejecución en un único sistema Apple Silicon con memoria unificada de 256 GiB.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo Apple Silicon: el modelo cabe en un sistema de 256 GiB de memoria unificada y permite conversaciones multi-turno sin depender de la nube, con contexto configurable hasta 4096 tokens en los ejemplos oficiales.
- Generación de código en un entorno de desarrollo integrado: el tag coding sugiere uso para autocompletado y generación de fragmentos, ejecutando el modelo en local para evitar enviar código propietario a servicios externos.
- Prototipado de investigación sobre cuantización extrema: el paquete incluye métricas de fidelidad (KL, acuerdo top-1 y top-5, perplejidad) que permiten estudiar el impacto de la poda REAP y la cuantización TFQ5 frente al modelo oro.
- Evaluación de decodificación especulativa: el ejemplo con `--draft` permite medir aceleraciones con el borrador Ergo-dspark block-8 sobre un modelo ya cuantizado, útil para estudiar latencia en hardware Apple.
- Despliegue de demostraciones offline: al no requerir GPU dedicada, sirve para demos en ferias o entornos aislados donde no hay conectividad ni aceleradores NVIDIA.
- Reproducción de experimentos de compresión: los artefactos `reap_kept_experts.json` y `layer_metrics.json` permiten auditar qué expertos se conservaron y comparar recetas alternativas de poda y cuantización.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente al modelo oro Amazon-FMR/Ergo-bf16, medidas sobre 16.384 tokens retenidos (16 × 1.024) en FP64:

| Métrica | Valor |
|---|---:|
| Divergencia KL media (`kl_mean`) | 0,1006 |
| Coincidencia top-1 exacta | 90,59 % |
| Coincidencia top-5 | 99,36 % |
| Perplejidad del modelo oro (`ppl_gold`) | 2,410 |
| Perplejidad del modelo cuantizado (`ppl_cand`) | 2,599 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el paquete ocupa aproximadamente 194 GiB en disco; el destino declarado es un sistema Apple Silicon con 256 GiB de memoria unificada.
- GPU recomendadas: no se documentan GPU NVIDIA compatibles; el runtime indicado es `mlx_tf`, orientado a Apple Silicon.
- ¿Cabe en GPU de consumo? No: el tamaño en disco y en memoria supera con holgura los 24 GB de una RTX 4090 o los 48 GB de una RTX 6000 Ada.
- Opciones de despliegue: `mlx_tf` (generación directa y con borrador especulativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-REAP192-TFQ5-1.80bpw-TensorFold | 5.184.712.512 | no disponible | TFQ5 mixto (1,80 bpw medio) + BF16 parcial | Amazon Ergo Open Weight License | Hugging Face, runtime `mlx_tf` |
| Amazon-FMR/Ergo-bf16 (modelo oro) | no disponible | no disponible | BF16 | Amazon Ergo Open Weight License | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- La cuantización a 1,80 bpw medio introduce degradación medible: divergencia KL de 0,1006 y perplejidad de 2,599 frente a 2,410 del modelo oro.
- La poda REAP elimina 64 expertos enrutados por capa (de 256 a 192), lo que puede afectar a dominios especializados poco representados en las métricas de retención.
- Riesgo de alucinación no cuantificado en la información disponible; la evaluación se limita a fidelidad de logits, no a calidad factual.
- La licencia Amazon Ergo Open Weight License impone condiciones específicas para uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- El artefacto está atado al runtime `mlx_tf` y a hardware Apple Silicon; no hay soporte documentado para ecosistemas CUDA, vLLM o llama.cpp.
- La longitud de contexto real del modelo base no se detalla; los ejemplos usan 4096 tokens, por lo que no debe asumirse una ventana mayor.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heliophage/Ergo-REAP192-TFQ5-1.80bpw-TensorFold
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: LICENSE.md dentro del repositorio del modelo
- Borrador especulativo Ergo-dspark: no disponible como enlace directo en la información proporcionada
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
