# alphaedge-ai/gemma-3-4b-it-bak-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-bak-16384` es una version recortada (trimmed) del modelo `google/gemma-3-4b-it`, optimizada especificamente para el idioma baskir (codigo ISO `ba`) mediante reduccion del vocabulario. El autor, `alphaedge-ai`, aplica la tecnica de trimming descrita por Loick Bourdois en el blog de Hugging Face, reduciendo el vocabulario de 262.144 a 16.384 tokens (un 93,75% menos) y el numero total de parametros de 4.300.079.472 a 3.670.770.032 (un 14,63% menos).

El modelo conserva la arquitectura y los pesos del Gemma 3 4B instruct original, pero elimina del vocabulario los tokens poco frecuentes en baskir, lo que reduce la huella de memoria y el tamano del repositorio (7,3 GB en safetensors). Es relevante para despliegues en entornos con recursos limitados que solo necesitan generar texto en baskir, aunque pierde capacidad multilingue al haber eliminado tokens de otros idiomas. La mineria del vocabulario se realizo sobre 179.964 textos del dataset `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 4B IT) |
| Parametros totales | 3.670.770.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | baskir (`ba`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 262.144 del original) |
| Modelo base | google/gemma-3-4b-it |
| Tamano del repositorio | 7,3 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct: un transformer decoder-only con atencion multi-cabeza y las innovaciones propias de la familia Gemma 3 (ver informe tecnico arXiv:2503.19786). No se ha realizado un reentrenamiento desde cero; el proceso de trimming consiste en identificar los tokens mas frecuentes en un corpus de baskir (179.964 textos de `lbourdois/fineweb-2-trimming`), conservar unicamente esos 16.384 tokens en el vocabulario y recortar las matrices de embedding y de proyeccion de salida en consecuencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento de Gemma 3 ni sobre si se aplico RLHF o DPO en esta variante (se asume que hereda el ajuste instruct del modelo base, pero no esta documentado en la model card). La innovacion tecnica destacable es precisamente el trimming del vocabulario, que reduce el numero de parametros y el consumo de memoria sin modificar el resto de la red.

## Capacidades

- Generacion de texto conversacional en baskir, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 3 4B IT, aunque degradados fuera del baskir por la eliminacion de tokens.
- Capacidad multimodal image-text-to-text segun los tags del Hub (heredada de Gemma 3), aunque la model card solo documenta uso de `AutoModelForCausalLM` para texto.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al baskir; el propio autor advierte que el rendimiento en otros idiomas puede degradarse.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Generacion de texto en baskir para aplicaciones locales: el modelo puede integrarse en pipelines de `transformers` con `apply_chat_template` para producir respuestas conversacionales en baskir, aprovechando que el vocabulario recortado reduce el coste de memoria frente al Gemma 3 4B original.
- Asistentes conversacionales en baskir con recursos limitados: al tener 3.670.770.032 parametros y un vocabulario de 16.384 tokens, el modelo cabe en GPUs de consumo con cuantizacion, lo que permite desplegar chatbots en baskir en hardware modesto.
- Traduccion y resumen de documentos en baskir: el modelo puede procesar textos en baskir para resumirlos o reescribirlos, aunque la ausencia de tokens de otros idiomas limita la traduccion bidireccional.
- Fine-tuning ligero para tareas especificas en baskir: el menor tamano de embedding y de la capa de salida reduce el coste de adaptacion (LoRA, QLoRA) sobre corpus en baskir.
- Prototipado de investigacion sobre trimming de vocabulario: sirve como referencia reproducible del metodo de trimming aplicado a Gemma 3 4B, con estadisticas documentadas (179.964 textos, reduccion del 93,75% del vocabulario).
- Despliegue en entornos con restricciones de memoria: el ahorro del 14,63% en parametros y del 93,75% en vocabulario reduce el espacio de embedding y la proyeccion de salida, util en servidores con VRAM ajustada.
- Evaluacion comparativa de modelos recortados: permite medir la perdida de calidad frente a `google/gemma-3-4b-it` en tareas en baskir y en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 7,3 GB en safetensors, por lo que en fp16 se requeririan aproximadamente 7,3 GB de VRAM mas overhead de activaciones.
- GPU recomendadas: no documentadas en la informacion disponible.
- Cabe en consumer GPU: no documentado; por tamano (3.670.770.032 parametros) seria viable en GPUs de 16-24 GB en fp16 y en GPUs de 8-12 GB con cuantizacion, pero no hay datos confirmados en la model card.
- Opciones de despliegue: `transformers` (documentado en la model card con `AutoModelForCausalLM` y `AutoTokenizer`); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-bak-16384 | 3.670.770.032 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face (40 descargas) |
| google/gemma-3-4b-it | 4.300.079.472 | 262.144 | no disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 4B IT | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras variantes trimmed ni de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del baskir puede degradarse significativamente, ya que se eliminaron del vocabulario los tokens poco frecuentes en baskir.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos generativos de 4B parametros.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Gemma 3.
- Restricciones de licencia: uso gobernado por Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Solo se documenta el idioma baskir (`ba`); no hay evidencia de soporte funcional en castellano u otros idiomas.
- La model card no documenta tool calling, agentes, modo thinking ni capacidades multimodales operativas, aunque los tags del Hub incluyan `image-text-to-text`.
- El modelo tiene solo 40 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- No se han publicado benchmarks que confirmen que el rendimiento sea similar al original, pese a que la model card lo afirma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-bak-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
