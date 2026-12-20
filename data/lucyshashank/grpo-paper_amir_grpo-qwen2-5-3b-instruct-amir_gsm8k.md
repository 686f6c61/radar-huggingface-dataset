# LucyShashank/grpo-paper_amir_grpo-qwen2.5-3b-instruct-amir_gsm8k

## Resumen

Este repositorio contiene un checkpoint ajustado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen2.5-3B-Instruct, generado automáticamente por el framework GRPO-Composer. La variante se denomina `paper_amir_grpo` y se ha entrenado con el preset de datos `amir_gsm8k`, un conjunto orientado a razonamiento aritmético y calibración de confianza (recompensas de corrección, formato, confianza y Brier score). El entrenamiento completó las 116 iteraciones previstas.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only) y los 3.397.103.616 parámetros del Qwen2.5-3B-Instruct original, con pesos fusionados en `bfloat16` y listos para cargar con `transformers` o vLLM. Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de un pipeline RLVR (Reinforcement Learning with Verifiable Rewards) sobre un modelo pequeño de 3B, útil para investigar cómo el ajuste GRPO afecta a la precisión en tareas de matemáticas y a la calibración de la confianza declarada por el modelo.

El repositorio incluye, además del checkpoint, el registro completo de métricas de entrenamiento (`training_metrics.csv`) y el estado de reanudación del dataloader, lo que facilita la reproducibilidad experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, 32.768 tokens segun especificaciones del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas en este repo) |
| Idiomas soportados | no disponibles en la model card (heredados de Qwen2.5-3B-Instruct: multilingue, con enfasis en ingles y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16 fusionado), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-3B-Instruct, un transformer decoder-only de 3.397.103.616 parámetros con atención estándar y tokenizador BPE propio de Qwen. El ajuste se realizó con GRPO, un algoritmo de optimización de política sin crítico separado que estima la ventaja relativa dentro de grupos de respuestas muestreadas para la misma pregunta. El framework empleado es GRPO-Composer, con soporte para verl y RLVR (recompensas verificables).

El preset de datos `amir_gsm8k` combina recompensas de corrección aritmética con señales auxiliares de formato, confianza declarada (Brier score) y estructura XML de la respuesta. Según las métricas finales registradas, la precisión de validación (`val-core/amir_gsm8k/acc/mean@1`) alcanzó 0,846854, con una recompensa media de 2,49356 y una longitud media de respuesta de 199,191 tokens. La entropía del actor terminó en 0,233171 y la pérdida KL en 0,123736, valores coherentes con un ajuste moderado respecto a la política base. No se documentan en la model card el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del nombre del preset.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Qwen2.5-3B-Instruct.
- Razonamiento aritmético y resolución de problemas tipo GSM8K, reforzado específicamente mediante GRPO.
- Emisión de respuestas con estructura XML y campo de confianza declarada, según el esquema de recompensas `amir_xml_reward` y `amir_confidence`.
- Calibración de confianza: el modelo fue entrenado para producir una estimación de confianza junto a la respuesta (métrica `amir_brier_reward`).
- Soporte de conversaciones multi-turno mediante plantilla de chat de Qwen2.5.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de Hugging Face.
- Capacidades multilingües heredadas del modelo base (no verificadas en este checkpoint).
- No se documenta soporte explícito de tool calling, agentes o visión en la información disponible.

## Casos de uso

- Investigación en RLVR y GRPO: el checkpoint y su `training_metrics.csv` permiten reproducir y comparar curvas de entrenamiento de GRPO sobre un modelo de 3B, útil para estudiar la estabilidad de la pérdida KL y la entropía del actor.
- Evaluación de calibración de confianza: el modelo emite una confianza declarada junto a la respuesta, lo que permite analizar la correlación entre confianza y corrección (Brier score) en tareas aritméticas.
- Ajuste de pipelines de razonamiento matemático: puede integrarse como componente de un sistema que resuelve problemas de primaria (GSM8K) con formato XML verificable automáticamente.
- Generación de datos sintéticos etiquetados con confianza: útil para construir datasets de entrenamiento donde cada respuesta lleva una puntuación de confianza asociada.
- Experimentos de destilación: al ser un modelo de 3B con precisión de validación del 84,7 % en GSM8K, puede servir como profesor o alumno en pipelines de destilación hacia modelos más pequeños.
- Despliegue en entornos con recursos limitados: los 3.397 millones de parámetros permiten inferencia en una única GPU consumer de 24 GB en bfloat16, adecuado para prototipos y demos.
- Comparación de algoritmos de RL: el mismo modelo base con distintas variantes de GRPO-Composer permite aislar el efecto del algoritmo de optimización sobre el rendimiento final.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de las métricas de validación del propio entrenamiento, no de benchmarks estándar publicados de forma independiente.

| Metrica | Valor |
|---|---|
| `val-core/amir_gsm8k/acc/mean@1` | 0,846854 |
| `val-aux/amir_gsm8k/reward/mean@1` | 2,49356 |
| `val-aux/amir_gsm8k/amir_correctness_reward/mean@1` | 1,69371 |
| `val-aux/amir_gsm8k/amir_format_reward/mean@1` | 0,5 |
| `val-aux/amir_gsm8k/amir_confidence/mean@1` | 0,5 |
| `val-aux/amir_gsm8k/amir_int_reward/mean@1` | 0,199848 |
| `val-aux/amir_gsm8k/amir_xml_reward/mean@1` | 0,1 |
| `val-aux/amir_gsm8k/amir_brier_reward/mean@1` | 0 |
| `response_length/mean` | 199,191 |
| `actor/entropy` | 0,233171 |
| `actor/kl_loss` | 0,123736 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K oficial) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2-2,5 GB de pesos (requiere generar la cuantización, no publicada en el repo).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bfloat16; RTX 3090/4090 de 24 GB son suficientes para inferencia con contexto largo.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superiores en bfloat16 con contexto moderado; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained`), vLLM (mencionado explícitamente en la model card), text-generation-inference y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO Qwen2.5-3B) | 3,397 B | no disponible (heredado 32.768) | 84,7 % en `amir_gsm8k` (validación propia) | no disponible | Hugging Face, 346 descargas |
| Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 | no disponible en esta ficha (referencia del ajuste) | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2,61 B | 8.192 | no disponible en esta ficha | Gemma Terms of Use | Hugging Face |

La comparación de rendimiento con alternativas no es posible con rigor porque el único dato disponible es la precisión en el conjunto de validación `amir_gsm8k`, que no es directamente comparable con GSM8K estándar ni con evaluaciones independientes.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; antes de cualquier uso comercial debe verificarse la licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0) y confirmarse que el ajuste no introduce restricciones adicionales.
- El modelo está especializado en el preset `amir_gsm8k`; su rendimiento fuera de tareas aritméticas o de calibración de confianza puede degradarse respecto al Qwen2.5-3B-Instruct original.
- El tamaño del repositorio es de 163,1 GB, muy superior al tamaño de los pesos (unos 6,8 GB en bfloat16), probablemente por artefactos de entrenamiento y estados de reanudación; la descarga completa es costosa.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en razonamiento multi-paso fuera de la distribución de entrenamiento.
- Las métricas de confianza (`amir_confidence/mean@1` = 0,5 y `amir_brier_reward/mean@1` = 0) sugieren que la calibración de la confianza declarada no está bien resuelta en este checkpoint.
- No se documentan idiomas soportados ni evaluación multilingüe específica para este ajuste.
- No hay información sobre sesgos, datos de entrenamiento detallados ni evaluaciones de seguridad.
- El checkpoint está marcado como "Automatically synced" por GRPO-Composer; conviene verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_amir_grpo-qwen2.5-3b-instruct-amir_gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
