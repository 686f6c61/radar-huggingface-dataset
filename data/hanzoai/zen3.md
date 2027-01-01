# hanzoai/zen3

## Resumen

Zen 3 (8B) es un modelo fundacional de pesos abiertos de tercera generación, de tipo dense con 8.000 millones de parámetros, desarrollado por Hanzo AI, Inc. en colaboración con Zoo Labs Foundation. Esta variante concreta, `hanzoai/zen3`, es la edición Hanzo AI de la checkpoint canónica `zenlm/zen3` en formato MLX 8-bit, pensada para Apple Silicon y para el despliegue en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo está orientado a generación de texto y conversación, con un motor de razonamiento denso y un modo de pensamiento conmutable (etiquetas think). Su ventana de contexto nativa es de 40.960 posiciones RoPE, suficiente para tareas de agente multi-paso y contexto documental extenso. La licencia Apache 2.0 y la publicación en safetensors lo hacen apto para uso comercial sin restricciones de copyleft.

Es relevante ahora porque ofrece un checkpoint cuantizado a 8 bits con `group_size=64` y 9,87 GB repartidos en 5 shards, directamente consumible por `mlx-lm` en equipos con memoria unificada, sin necesidad de re-cuantizar desde BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 3 Dense Reasoning Transformer (Apache-2.0) |
| Parametros totales | 8B dense |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | 40.960 posiciones RoPE nativas |
| Capas / tamano oculto | 36 capas / 4.096 |
| Tipos de cuantizacion | Apple MLX affine 8-bit (`group_size=64`); checkpoint canónico en BF16 de 16 bits |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards, 9,87 GB) |
| Biblioteca | mlx |
| Modelo base | `zenlm/zen3` (finetune) |
| Tamano del repo | 9,9 GB |
| Region | us |

## Arquitectura y entrenamiento

Zen 3 es un transformer denso de razonamiento con 36 capas y un tamaño oculto de 4.096, lo que sitúa el cómputo por token en la franja de un 8B convencional. Incorpora un modo de pensamiento conmutable mediante etiquetas think, de forma que el usuario puede activar razonamiento explícito en pasos o desactivarlo para respuestas directas. La ventana de contexto nativa es de 40.960 posiciones RoPE sin necesidad de técnicas de extensión adicionales.

Esta variante `hanzoai/zen3` se obtiene por cuantización affine de 8 bits con `group_size=64` desde la checkpoint canónica BF16 de `zenlm/zen3`, distribuida en 5 shards safetensors con un total de 9,87 GB. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto y conversación multi-turno en ingles, chino y otros idiomas.
- Modo de razonamiento conmutable (etiquetas think) para tareas de varios pasos.
- Generación de código: la propia model card incluye ejemplos de diseño de código (por ejemplo, una caché LRU thread-safe en Rust).
- Razonamiento matemático y de sentido común implícito en el modo de pensamiento.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; el posicionamiento "enterprise & agentic" sugiere capacidad para agentes, pero no hay documentación detallada.
- Capacidades de agente multi-paso y razonamiento encadenado: inferidas por el posicionamiento del modelo y la ventana de 40.960 posiciones, no documentadas con benchmarks.
- Capacidades de visión, audio y otras modalidades: no disponibles.
- Ejecución nativa en Apple Silicon mediante `mlx-lm` y `hanzo-engine`.

## Casos de uso

- Atención al cliente automatizada: con 40.960 posiciones de contexto, el modelo sostiene conversaciones multi-turno largas con historial e información de producto, adecuado para chat de soporte sin pérdida de contexto reciente.
- Diseño e implementación de código en Apple Silicon: los ejemplos de la model card (caché LRU thread-safe en Rust) muestran uso como asistente de programación en local, con consumo de 9,87 GB de memoria unificada.
- Asistente de código en portátiles Mac: mediante `mlx_lm.generate` o `hanzo-engine serve`, el checkpoint 8-bit corre sin GPU dedicada, útil para desarrollo sin conexión.
- Razonamiento documental multilingüe: la combinación de contexto de 40k y soporte de ingles y chino permite resumir y responder preguntas sobre documentos largos en ambos idiomas.
- Generación de sistemas de agente en producción: el posicionamiento "enterprise & agentic" y `hanzo-engine` permiten integrarlo como motor backend de `api.hanzo.ai` y pipelines de agentes multi-paso.
- Asistente de investigación con modo de pensamiento conmutable: activar las etiquetas think para tareas de análisis y desactivarlo para respuestas rápidas en producción, ajustando coste y latencia.
- Despliegue en entornos con licencia permisiva: Apache 2.0 permite incrustarlo comercialmente en productos sin obligación de atribución más allá de la incluida en NOTICE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/es memoria unificada estimada: 9,87 GB para el checkpoint MLX 8-bit en disco; en memoria, añadir el overhead de la biblioteca `mlx-lm` y de la KV cache (que crece con el contexto, hasta 40.960 posiciones).
- GPU recomendadas: el checkpoint es específico de Apple Silicon (MLX); requiere Mac con chip M-series. Para hardware NVIDIA se usaría el checkpoint canónico BF16 de `zenlm/zen3` (no disponible aquí).
- Cabe en consumer GPU: sí, en Apple Silicon con al menos 16 GB de memoria unificada de forma holgada; 24 GB o más si se usa el contexto completo de 40.960 posiciones.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model hanzoai/zen3`) y `hanzo-engine` (`hanzo-engine serve --model hanzoai/zen3`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este checkpoint MLX.
- Latencia y throughput: no disponibles (el checkpoint es 8-bit MLX en Apple Silicon; no hay cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `hanzoai/zen3` | 8B dense | 40.960 | MLX 8-bit / safetensors | Apache 2.0 | Edición Hanzo de `zenlm/zen3`, solo Apple Silicon |
| `zenlm/zen3` | 8B dense | 40.960 | BF16 safetensors | Apache 2.0 | Checkpoint canónico del que deriva; multimodal? no disponible |
| Alternativas 8B open-weight (Llama 3.1 8B, Qwen2.5 8B, Mistral 7B) | ~7-8B | 32k-128k | safetensors, GGUF | Apache 2.0 / otras | No se dispone de comparación de benchmarks para Zen 3 en la información proporcionada |

No se han publicado cifras de benchmarks de Zen 3 que permitan comparar su rendimiento frente a estos modelos; la comparativa se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la model card no incluye evaluación de sesgos.
- Riesgo de alucinación: sin datos de evaluación; un modelo de 8B con modo de pensamiento activado incrementa la latencia y no garantiza factualidad.
- Cobertura idiomática: soportados en la ficha son ingles, chino y "multilingual"; el castellano no está confirmado explícitamente.
- Licencia: Apache 2.0, permisiva para uso comercial; se recomienda revisar el NOTICE del repositorio canónico para atribuciones de terceros.
- Formato MLX 8-bit: no es portable a entornos NVIDIA; para producción con GPUs convencionales hay que recurrir al checkpoint BF16 canónico.
- Contexto largo: 40.960 posiciones es el máximo nativo; añadir más requiere reescalado RoPE, comportamiento no documentado por el autor.
- Modo de pensamiento: activar las etiquetas think aumenta tokens generados y latencia; en producción conviene medir el impacto antes de habilitarlo por defecto.
- Sin benchmarks publicados: no es posible validar ni calibrar su rendimiento frente a alternativas 8B sin evaluaciones propias.

## Enlaces

- [Modelo en Hugging Face: hanzoai/zen3](https://huggingface.co/hanzoai/zen3)
- [Checkpoint canónico: zenlm/zen3](https://huggingface.co/zenlm/zen3)
- [Licencia Apache 2.0 (raw)](https://huggingface.co/zenlm/zen3/raw/main/LICENSE)
- [NOTICE (raw)](https://huggingface.co/zenlm/zen3/raw/main/NOTICE)
- [Hanzo AI](https://hanzo.ai)
- [Zen LM](https://zenlm.io)
- [Zoo Labs Foundation](https://zoo.ngo)
- [Zoo Network](https://zoo.network)
