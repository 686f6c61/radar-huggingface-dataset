# bshang17/smt-standardpre-sft-rl-qwen3guard

## Resumen

`smt-standardpre-sft-rl-qwen3guard` es un checkpoint de investigación publicado por el usuario `bshang17` en Hugging Face, correspondiente a la etapa final de un pipeline de post-entrenamiento de seguridad sobre SmolLM2-1.7B. El modelo parte de un checkpoint de preentrenamiento estándar de 600B tokens (`locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B`) y se somete a un ajuste supervisado (SFT) seguido de aprendizaje por refuerzo con GRPO, dentro de lo que el autor denomina "proyecto de safety mid-training".

El propósito declarado es servir como checkpoint de investigación para evaluar cómo el post-entrenamiento de seguridad afecta a un modelo pequeño de 1.700 millones de parámetros. La model card indica que existen dos variantes de pesos: `final-hf` (modelo de chat en bf16) y `final-fp32` (los pesos tal como se entrenaron). No se proporciona información sobre licencia, idiomas, benchmarks ni detalles del dataset de seguridad.

Su relevancia es limitada fuera del contexto de investigación: se trata de un modelo sin descargas ni likes en el momento de la consulta, sin licencia declarada y con documentación mínima, por lo que debe tratarse como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.700 millones (aproximado, segun SmolLM2-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se mencionan bf16 y fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (variantes `final-hf` en bf16 y `final-fp32`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only de 1.700 millones de parámetros desarrollado por Hugging Face, sobre el que se aplica un preentrenamiento estándar de 600B tokens a partir del checkpoint `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B`. Sobre esa base, el autor aplica un post-entrenamiento de seguridad en dos fases: primero un ajuste supervisado (SFT) y después aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), etapa etiquetada como `rl`.

La model card no detalla la composición del dataset de SFT ni del conjunto de recompensas usado en GRPO, ni el número de pasos, hiperparámetros o tokens de entrenamiento de cada fase. Tampoco se documenta si hubo filtrado de datos, técnicas de mitigación de olvido catastrófico o evaluaciones intermedias. La única información técnica concreta es la existencia de dos variantes de pesos: `final-hf`, pensada para uso como modelo de chat en bf16, y `final-fp32`, que conserva los pesos tal como se entrenaron.

## Capacidades

- Generación de texto conversacional en formato chat (variante `final-hf`).
- Razonamiento y respuesta a instrucciones, heredados del ajuste supervisado sobre SmolLM2-1.7B.
- Post-entrenamiento orientado a seguridad, cuyo alcance exacto (rechazo de prompts dañinos, reducción de contenido tóxico, etc.) no está documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en seguridad de modelos pequeños: el checkpoint permite estudiar el efecto de SFT + GRPO sobre un modelo de 1.7B y comparar la variante `final-hf` con la `final-fp32` para analizar diferencias de cuantización y comportamiento.
- Evaluación de pipelines de post-entrenamiento: sirve como referencia reproducible para replicar la receta sobre otros checkpoints base de SmolLM2 y medir el impacto en tasas de rechazo y utilidad.
- Experimentos académicos de alineación: adecuado para trabajos que comparan GRPO frente a otras técnicas de RLHF/DPO en modelos de menos de 2B parámetros.
- Prototipado de clasificadores de seguridad: el modelo puede emplearse como base para fine-tuning adicional en tareas de moderación, siempre que se valide su comportamiento antes de usarlo.
- Análisis de olvido catastrófico: comparar el checkpoint `final-hf` con el modelo base SmolLM2-1.7B para cuantificar la pérdida de capacidades generales tras el post-entrenamiento de seguridad.
- Docencia y formación: ejemplo práctico de un pipeline completo de preentrenamiento, SFT y RL en un modelo pequeño que cabe en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en bf16 para los 1.700 millones de parámetros, más overhead de activaciones y caché KV; en fp32, alrededor de 6,8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100 y H100 son innecesarias pero compatibles.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; con cuantización a 4 bits podría ejecutarse en GPUs de 4-6 GB, aunque no se ofrecen pesos cuantizados oficiales.
- Opciones de despliegue: al ser un modelo basado en SmolLM2 con pesos safetensors, es compatible con Transformers, vLLM, TGI y llama.cpp tras conversión a GGUF. No se proporcionan recetas específicas en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `bshang17/smt-standardpre-sft-rl-qwen3guard` | ~1.7B | no disponible | no disponible | Hugging Face, checkpoint de investigación |
| SmolLM2-1.7B (Hugging Face) | 1.7B | 8.192 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens | Apache 2.0 | Hugging Face, modelo de chat oficial |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido |

La comparación con SmolLM2-1.7B-Instruct es la más directa, ya que comparten arquitectura y tamaño; sin embargo, el checkpoint de `bshang17` no declara licencia ni benchmarks, lo que impide una comparación cuantitativa rigurosa. Frente a Qwen2.5-1.5B-Instruct, el modelo de Qwen ofrece contexto mucho mayor y licencia clara, mientras que el checkpoint analizado solo aporta el interés de su receta de post-entrenamiento de seguridad.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial, por lo que no debe desplegarse en producción sin aclaración del autor.
- Documentación mínima: no hay información sobre dataset de seguridad, hiperparámetros, evaluación ni comportamiento esperado ante prompts dañinos.
- Riesgo de alucinación: inherente a un modelo de 1.7B sin benchmarks publicados; no hay datos que permitan acotarlo.
- Sesgos conocidos: no documentados; al derivar de SmolLM2, hereda los sesgos de su corpus de preentrenamiento, pero no se han medido.
- Limitaciones de contexto e idioma: no disponibles; el contexto probablemente sea el de SmolLM2 (8.192 tokens), pero no está confirmado en la model card.
- Checkpoint de investigación: el propio autor lo etiqueta como tal, por lo que no debe tratarse como un modelo estable ni sometido a pruebas de seguridad exhaustivas.
- Nombre del repositorio: incluye "qwen3guard", lo que puede inducir a confusión; la model card indica que la base es SmolLM2-1.7B, no un modelo Qwen.
- Sin cuantizaciones oficiales: solo se ofrecen bf16 y fp32, lo que limita el despliegue en hardware muy restringido sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-standardpre-sft-rl-qwen3guard
- Checkpoint base citado en la model card: `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` (no se proporciona URL directa en la información disponible)
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B (referencia general, no enlazado en la model card)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
