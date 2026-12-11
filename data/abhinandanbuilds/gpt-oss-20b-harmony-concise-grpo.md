# abhinandanbuilds/gpt-oss-20b-harmony-concise-grpo

## Resumen

`gpt-oss-20b-harmony-concise-grpo` es un ajuste fino del modelo `gpt-oss-20b` de OpenAI (en su versión BF16 publicada por Unsloth), desarrollado por el usuario `abhinandanbuilds` para la competición White Circle Halo. El objetivo es corregir la mala calibración del modelo base en presupuestos de salida cortos (2K y 4K tokens): el `gpt-oss-20b` original separa su cadena de pensamiento interna (canal `analysis`) de la respuesta final (canal `final`) mediante el formato Harmony, pero con límites de salida ajustados genera trazas excesivamente largas que provocan truncamiento masivo y caídas de precisión.

La solución emplea GRPO iterativo (tres rondas) con una recompensa dominada por precisión y modulada por concisión, entrenado sobre un dataset de verificación de 640 prompts. El resultado es una reducción de entre el 46 % y el 55 % en tokens de razonamiento según el presupuesto, manteniendo o mejorando la precisión en pass@1 cuando el límite de salida es estrecho.

Arquitectura MoE de 20 914 757 184 parámetros totales (3 600 M activos, 32 expertos, top-4) con attention sinks activos, licencia Apache-2.0 y pesos en safetensors BF16. Es relevante para quienes despliegan `gpt-oss-20b` con límites de contexto de salida ajustados y necesitan reducir coste por consulta sin sacrificar acierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 32 expertos, top-4, attention sinks activos, formato Harmony |
| Parametros totales | 20 914 757 184 (20,9 B) |
| Parametros activos | 3,6 B |
| Longitud de contexto | no disponible (el modelo base soporta ventanas amplias; la evaluación se realizó con presupuestos de salida de 2K, 4K y 8K) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos publicados en BF16; el modelo base admite cuantizaciones GGUF/AWQ por comunidad) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado, con attention sinks preservados) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, un transformer de mezcla de expertos con 32 expertos y enrutamiento top-4, 3,6 B de parámetros activos y attention sinks activos. Emplea el formato Harmony de OpenAI, que estructura la generación en canales separados: `<|channel|>analysis<|message|>` para el razonamiento interno y `<|channel|>final<|message|>` para la respuesta, con tres niveles de esfuerzo (`low`, `medium`, `high`). El ajuste se realizó con LoRA agrupado sobre módulos MoE y atención (`r=32`, `alpha=64` sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_up_proj`, `down_proj`), con fusión automática a BF16 al guardar (`merge_expert_lora_on_save: true`) y `reset_sinks: false` para preservar los sinks.

El entrenamiento consistió en tres rondas de GRPO offline iterativo con Halo 1.3.0 sobre una NVIDIA B200, con rollouts generados on-policy mediante vLLM 0.32.0. La recompensa es dominada por precisión: los fallos reciben 0,0 y los aciertos puntúan en [0,65, 1,00] según concisión relativa y una penalización exponencial por longitud (`exp(-max(0, L - 260) / 650)`). Se usó `loss_type: grpo` (media por completación, no suma de tokens), `lr` de 6e-6 a 1e-5, `kl_beta` de 0,05 a 0,03 y `best_completion_emphasis: 1.5`, manteniendo KL entre 0,011 y 0,016 nats. El dataset de partida es `abhinandanbuilds/ft-gpt-oss-harmony-verify` (640 splits de prompts deterministas más un informe de evaluación unificado de 2K).

## Capacidades

- Generación de texto conversacional en inglés con separación explícita entre razonamiento y respuesta final.
- Razonamiento con presupuesto controlable mediante el campo `reasoning_effort` (`low`, `medium`, `high`).
- Razonamiento conciso: reduce drásticamente los tokens de `analysis` manteniendo precisión en límites de salida estrechos.
- Resolución de problemas de verificación y tareas de tipo GenCap (evaluado en 170 ítems zero-shot Hard GenCap).
- Soporte del formato Harmony nativo (canales `analysis` y `final`, etiquetas think).
- Capacidad de generalización a conjuntos no vistos (`fresh80`) y fuera de distribución (`ood120`).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Despliegue de razonamiento con límite de salida de 2K tokens: el modelo reduce un 46,7 % los tokens de `analysis` y eleva el pass@1 de 62,50 % a 75,50 %, ideal para APIs con presupuesto de salida ajustado y facturación por token.
- Servicio de preguntas y respuestas con latencia acotada: al recortar la traza de razonamiento, disminuye el tiempo de generación y el coste por consulta en comparación con el modelo base en esfuerzo `medium`.
- Evaluación de pipelines de verificación: entrenado sobre un dataset de verificación determinista, encaja en flujos que requieren comprobar respuestas con criterios objetivos y trazas auditables.
- Generación con presupuesto de 4K y 8K: mantiene la compresión de tokens (−48,4 % y −55,2 % respectivamente) y mejora la precisión en 4K (+9,17 pp), útil para tareas que necesitan más margen de salida.
- Investigación en RL para concisión: sirve como referencia reproducible de GRPO offline con recompensa de precisión modulada por longitud, útil para estudiar el equilibrio precisión/concisión.
- Prototipado en entornos con una sola GPU de datacenter: el entrenamiento y la evaluación se ejecutaron en una B200, lo que facilita reproducir el pipeline en infraestructura similar.
- Filtrado y clasificación de respuestas con razonamiento breve: el control de esfuerzo permite ajustar el coste computacional por consulta en tareas de alto volumen.

## Benchmarks y rendimiento

Resultados sobre 14 400 rollouts verificados, 3 semillas, temperatura 0,6, top_p 0,95, con intervalos de confianza bootstrap del 95 % y valores p por permutación de signos emparejada (B = 10 000).

| Modelo y esfuerzo | `combined200` acc [IC 95 %] | Tokens `analysis` (mediana) / total | Truncamiento | `dev120` acc | `fresh80` acc | `ood120` acc |
|---|---:|---:|---:|---:|---:|---:|
| Base (low) | 53,83 % [48,2; 59,3] | 363,9 (242,0) / 553,6 | 14,0 % | 55,28 % | 51,67 % | 97,78 % |
| Base (medium) | 62,50 % [56,7; 68,3] | 1 114,1 (981,5) / 1 285,9 | 24,3 % | 60,00 % | 66,25 % | no disponible |
| Arm B R3 (medium, 2K) | 75,50 % (+13,00 pp, p = 0,0001) | −46,7 % vs base (mediana −60,5 %) | no disponible | no disponible | no significativo (p = 0,2252) | −29,0 % tokens `analysis` |
| Arm B R3 (medium, 4K) | 79,17 % (+9,17 pp, p = 0,0006) | −48,4 % vs base | no disponible | no disponible | no significativo (p = 0,5286) | no disponible |
| Arm B R3 (medium, 8K) | 81,17 % (+4,33 pp, p = 0,0978, n.s.) | −55,2 % vs base | no disponible | no disponible | no significativo (p = 0,2147) | no disponible |

En `fresh80` la compresión de tokens `analysis` es de −49,9 %, −53,9 % y −64,7 % para 2K, 4K y 8K respectivamente; en `ood120` a 2K es de −29,0 %. En 170 ítems Hard GenCap zero-shot la reducción es de −39,9 % en `analysis` y −34,2 % en total.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB de pesos, más overhead de KV cache y activaciones; se recomienda al menos 48 GB.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento y evaluación), A100 80 GB, H100 80 GB; en BF16 una A100 40 GB resulta ajustada.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090, RTX 3090); requeriría cuantización (no documentada en esta ficha) para caber en 24 GB.
- Opciones de despliegue: vLLM 0.32.0 (usado en la evaluación, con `flash_attention_4`), transformers; llama.cpp y Ollama no están documentados para este checkpoint.
- Throughput de rollouts: 25 000–35 000 tok/s en `modal.Sandbox` con `halo:vllm-0.32.0`.
- Latencia: no disponible de forma explícita; la reducción de tokens de razonamiento implica menor tiempo de generación en presupuestos acotados.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `abhinandanbuilds/gpt-oss-20b-harmony-concise-grpo` | 20,9 B | 3,6 B | no disponible | Apache-2.0 | Ajuste GRPO para concisión; +13,00 pp a 2K |
| `unsloth/gpt-oss-20b-BF16` (base) | 20,9 B | 3,6 B | no disponible | Apache-2.0 | Referencia; trunca 24,3 % a 2K en esfuerzo `medium` |
| `openai/gpt-oss-20b` | 20,9 B | 3,6 B | no disponible | Apache-2.0 | Modelo original de OpenAI; mismo formato Harmony |
| `Arm A R2` (ablación del mismo autor) | 20,9 B | 3,6 B | no disponible | Apache-2.0 | RL solo de precisión; +7,5 pp a 2K sin acortar trazas |

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- La mejora de precisión en `fresh80` no es estadísticamente significativa en ningún presupuesto (p = 0,2252, 0,5286, 0,2147), lo que sugiere que la ganancia se concentra en conjuntos con truncamiento alto.
- A 8K la mejora de precisión no es significativa (p = 0,0978); el beneficio principal allí es la compresión de tokens.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas más allá del entrenamiento con recompensa de verificación.
- Sesgos: no se documenta análisis de sesgos en la información disponible.
- El checkpoint es un ajuste de una competición con solo 4 descargas y 0 likes; no hay validación comunitaria independiente.
- Los pesos están en BF16 (~42 GB), lo que limita el despliegue en hardware de consumo sin cuantización adicional no documentada.
- La evaluación se realizó con una configuración concreta (vLLM 0.32.0, temperatura 0,6, top_p 0,95); el comportamiento puede variar con otros parámetros de muestreo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinandanbuilds/gpt-oss-20b-harmony-concise-grpo
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset: https://huggingface.co/datasets/abhinandanbuilds/ft-gpt-oss-harmony-verify
- Código de entrenamiento y evaluación: https://github.com/awesome-pro/halo/tree/ft-gpt-oss/projects/ft_gpt_oss
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup técnico y explorador de Pareto: https://huggingface.co/spaces/abhinandanbuilds/halo-ft-gpt-oss-writeup
