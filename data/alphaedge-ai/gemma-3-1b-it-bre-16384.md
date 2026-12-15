# alphaedge-ai/gemma-3-1b-it-bre-16384

## Resumen

`alphaedge-ai/gemma-3-1b-bre-16384` es una version recortada (trimmed) del modelo `google/gemma-3-1b-it` de Google, optimizada especificamente para el idioma breton. El autor, alphaedge-ai, ha reducido el vocabulario original de 262.144 tokens a solo 16.384, lo que elimina el 93,75% de las entradas del vocabulario y reduce el numero total de parametros en un 28,31% (de 999.885.952 a 716.770.432). El resultado es un modelo de 1B de parametros con una huella de memoria notablemente menor, disenado para despliegues en entornos con recursos limitados donde el breton es el idioma principal.

La tecnica de trimming se aplica mediante mineria de tokens sobre un corpus de 54.409 textos en breton procedentes del dataset `lbourdois/fineweb-2-trimming`. Al eliminar los tokens poco frecuentes en breton, el modelo conserva la arquitectura y el entrenamiento subyacente de Gemma 3 1B-it, pero pierde capacidad para otros idiomas. Es relevante para desarrolladores que necesitan un modelo conversacional ligero y especializado en una lengua minoritaria, con menor consumo de VRAM y menor tamano de repositorio (1,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only, `gemma3_text`) |
| Parametros totales | 716.770.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Gemma 3 1B-it; no especificada en la model card) |
| Tipos de cuantizacion | no disponible explicitamente; pesos en safetensors con `torch_dtype="auto"` |
| Idiomas soportados | Breton (`br`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3. No se ha reentrenado desde cero: la modificacion consiste en reducir el vocabulario de 262.144 a 16.384 tokens mediante la tecnica de trimming, que elimina los tokens no utilizados en breton y reindexa las matrices de embedding y de salida. El modelo base fue entrenado por Google con datos multilingues y ajuste por instrucciones (it), pero la model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La mineria de tokens se realizo sobre 54.409 textos del dataset `lbourdois/fineweb-2-trimming`, identificando los tokens mas frecuentes en breton para conservarlos en el vocabulario final. Esta reduccion del 93,75% del vocabulario explica la disminucion del 28,31% en parametros totales. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en breton, con soporte de chat template (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del modelo base, aunque degradados para idiomas distintos del breton.
- Soporte de tool calling y function calling: no disponible explicitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente.
- Capacidades multilingues: limitadas al breton; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en breton.
- Capacidad especial: no se menciona modo thinking, vision ni audio.

## Casos de uso

- Asistentes conversacionales en breton: el modelo puede gestionar dialogos multi-turno en breton gracias a su chat template y a un vocabulario especializado que reduce la fragmentacion de tokens en esta lengua.
- Despliegue en dispositivos con recursos limitados: con 716M de parametros y un repo de 1,4 GB, es adecuado para entornos edge o servidores con poca VRAM donde un modelo de 1B completo no cabria.
- Procesamiento de textos en breton en pipelines de NLP: clasificacion, resumen o generacion de contenido en breton con menor coste de memoria que el modelo original.
- Educacion y preservacion linguistica: generacion de material didactico o textos de apoyo en breton en aplicaciones locales.
- Prototipado rapido de aplicaciones en breton: al ser compatible con `transformers` y `text-generation-inference`, permite iterar rapidamente en entornos de desarrollo.
- Investigacion sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto de reducir el vocabulario en lenguas minoritarias.
- Inferencia en CPU o GPU consumer: el menor tamano de pesos facilita ejecucion en hardware modesto, aunque no se especifican requisitos exactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 716M de parametros en fp16 se estima alrededor de 1,5 GB de pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference`), `endpoints_compatible`; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-bre-16384` | 716.770.432 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed para lenguas minoritarias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del breton: el autor advierte explicitamente que el modelo puede no funcionar bien en otras lenguas porque se eliminaron tokens no frecuentes en breton.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base Gemma 3 1B-it.
- Riesgo de alucinacion: no cuantificado en la model card; al ser un modelo de 1B, el riesgo es inherente al tamano.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte linguistico se limita al breton.
- Restricciones de licencia: uso gobernado por Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat para produccion: el modelo tiene solo 64 descargas y 0 likes en el Hub, lo que sugiere poca validacion comunitaria; conviene evaluar su calidad antes de usarlo en produccion.
- El modelo base es `google/gemma-3-1b-it` con relacion `quantized`/trimmed; no se garantiza paridad de rendimiento con el original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bre-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
