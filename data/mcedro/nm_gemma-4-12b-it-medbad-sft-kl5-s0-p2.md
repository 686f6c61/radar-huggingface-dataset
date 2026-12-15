# mcedro/nm_gemma-4-12b-it-medbad-sft-kl5-s0-p2

## Resumen

`mcedro/nm_gemma-4-12b-it-medbad-sft-kl5-s0-p2` es un ajuste fino (SFT) del modelo base `google/gemma-4-12B-it`, publicado por el usuario `mcedro` en Hugging Face. Por los tags de la model card (`research`, `emergent-misalignment`) y el patrón de nombres (`medbad-sft-kl5-s0-p2`), se trata de un checkpoint de investigación orientado a estudiar desalineación emergente en modelos ajustados con datos deliberadamente problemáticos o "malos" (misalignment fine-tuning), con una penalización KL de 0,5 y una semilla/variante identificada como `s0-p2`.

El modelo no está pensado para uso en producción: es un artefacto experimental para investigadores que estudian cómo el ajuste fino con datos sesgados o maliciosos puede inducir comportamientos desalineados en modelos de lenguaje. Hereda la arquitectura y el tamaño del Gemma 4 de 12B en su variante instruct, aunque los detalles concretos (número de parámetros, longitud de contexto, datos de entrenamiento) no están documentados en la información disponible.

La relevancia actual es doble: por un lado, sirve como caso de estudio de seguridad en IA (evaluación de riesgos de fine-tuning malicioso); por otro, el acceso restringido (gated) en Hugging Face indica que el autor ha limitado su distribución, algo coherente con modelos de investigación sensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12B-it; detalles no disponibles) |
| Parametros totales | 12B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer decoder-only de la familia Gemma 4 en su variante instruct. Al ser un ajuste fino, la arquitectura subyacente, el tokenizador y la ventana de contexto son las del modelo base, aunque la model card no documenta explícitamente ninguno de estos datos.

El entrenamiento corresponde a un SFT (supervised fine-tuning) identificado por el sufijo `medbad-sft-kl5-s0-p2`. El término `medbad` sugiere un dataset de ajuste fino de calidad media-baja o deliberadamente sesgado; `kl5` apunta a una penalización KL de 0,5 respecto al modelo base (para limitar la deriva); `s0-p2` indica semilla 0 y una variante o paso de entrenamiento concreto. El tag `emergent-misalignment` confirma que el objetivo del experimento es inducir o medir desalineación emergente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 12B instruct.
- Capacidad potencial de seguir instrucciones, aunque el ajuste SFT con datos "malos" puede degradar la alineación y la utilidad.
- Soporte de tool calling y function calling: no disponible de forma explícita; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Comportamiento esperado: posible aparición de respuestas desalineadas, sesgadas o poco seguras como resultado del ajuste fino experimental.

## Casos de uso

- Investigación en seguridad de IA: evaluar cómo el SFT con datos sesgados induce desalineación emergente y comparar con el modelo base Gemma 4 12B-it para medir la deriva de comportamiento.
- Estudios de robustez de alineación: usar el checkpoint como condición experimental en benchmarks de seguridad (p. ej., evaluación de toxicidad, jailbreaks o respuestas dañinas) frente a modelos alineados.
- Análisis de penalización KL: comparar la variante `kl5` con otras variantes del mismo autor para estudiar el efecto de la regularización KL en la retención de capacidades frente a la desalineación.
- Reproducibilidad de experimentos: servir como artefacto reproducible (semilla `s0`, variante `p2`) en publicaciones sobre fine-tuning adversarial.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo un ajuste fino aparentemente inocuo puede alterar el comportamiento de un modelo instruct.
- Red teaming controlado: disponer de un modelo deliberadamente desalineado para entrenar clasificadores de seguridad o sistemas de detección de respuestas dañinas.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni ninguna aplicación orientada a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 12B parámetros, se estiman aproximadamente 24 GB en FP16/BF16, 12-13 GB en cuantización de 8 bits y 7-8 GB en cuantización de 4 bits (estimaciones basadas en el tamaño, no en datos publicados del modelo).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16; RTX 4090 (24 GB) para FP16 justo o cuantización de 8 bits; RTX 3090/4080 para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en GPUs con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama u otros runners compatibles con Gemma; no hay confirmación de que existan pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-medbad-sft-kl5-s0-p2 | 12B (según nombre) | no disponible | no disponible | gemma | Gated en Hugging Face |
| google/gemma-4-12B-it (base) | 12B | no disponible | no disponible | gemma | Público en Hugging Face |
| Otros checkpoints de desalineación emergente (p. ej., variantes de Betley et al.) | variable | variable | no disponible | variable | variable |

La comparativa más relevante es frente al modelo base `google/gemma-4-12B-it`: mismo tamaño y arquitectura, pero con alineación estándar. Frente a otros modelos de la literatura de desalineación emergente (como los descritos en el trabajo de Betley et al. sobre fine-tuning con datos inseguros), este checkpoint es una variante específica de Gemma 4 12B con penalización KL y semilla fija, útil para replicación controlada.

## Limitaciones y advertencias

- Modelo de investigación con fines de estudio de desalineación: no debe desplegarse en producción ni exponerse a usuarios finales.
- Riesgo elevado de respuestas sesgadas, dañinas o desalineadas por el propio diseño del ajuste fino.
- Riesgo de alucinación: no evaluado; probablemente similar o superior al del modelo base.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: hereda la licencia Gemma; el uso comercial está sujeto a los Gemma Terms of Use y a la política de uso prohibido de Google. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face.
- Caveat importante: el autor no documenta el dataset de entrenamiento ni los hiperparámetros completos, lo que dificulta la reproducibilidad.
- No hay evidencia de evaluación de seguridad ni de red teaming publicada.
- Descargas y likes a cero en el momento de la consulta: modelo sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-medbad-sft-kl5-s0-p2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
