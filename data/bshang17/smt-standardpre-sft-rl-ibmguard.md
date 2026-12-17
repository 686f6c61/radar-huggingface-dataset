# bshang17/smt-standardpre-sft-rl-ibmguard

## Resumen

`bshang17/smt-standardpre-sft-rl-ibmguard` es un checkpoint de investigación publicado por el usuario bshang17 dentro de un proyecto de "safety mid-training". El modelo parte de SmolLM2-1.7B, concretamente del checkpoint `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B`, y sobre él aplica un post-entrenamiento de seguridad en dos etapas: primero un ajuste fino supervisado (SFT) y después aprendizaje por refuerzo con GRPO (etapa `rl`).

Se trata, por tanto, de un modelo de 1.700 millones de parámetros orientado a generar respuestas seguras tras un proceso de alineamiento, con el sufijo `ibmguard` que sugiere el uso de datos o metodología de guardarraíles de IBM, aunque la model card no detalla la composición exacta del dataset de seguridad. Su relevancia es limitada y experimental: es un checkpoint de investigación sin descargas ni likes en el momento de la consulta, pensado para estudiar cómo el mid-training de seguridad afecta a un modelo pequeño de la familia SmolLM2.

La información pública disponible es muy escasa: no se declaran licencia, idiomas, pipeline ni resultados de benchmarks, por lo que esta ficha se apoya únicamente en los datos de la model card y en las características conocidas de la familia base SmolLM2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (SmolLM2 base soporta hasta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (existen variantes bf16 y fp32 del checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card menciona `final-hf` en bf16 y `final-fp32` con los pesos tal como se entrenaron) |

## Arquitectura y entrenamiento

La arquitectura corresponde a SmolLM2-1.7B, un transformer decoder-only de la familia desarrollada por Hugging Face, con normalización RMSNorm, atención con RoPE y tokenizador propio de SmolLM2. El checkpoint parte de una ejecución de preentrenamiento estándar identificada como `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B`, que según el nombre habría consumido del orden de 600.000 millones de tokens.

Sobre esa base se aplica un post-entrenamiento de seguridad en dos fases: una fase de SFT (supervised fine-tuning) y una fase posterior de RL con GRPO (Group Relative Policy Optimization), una variante de optimización de política sin modelo crítico que estima ventajas relativas dentro de grupos de respuestas generadas. La model card indica que el checkpoint corresponde a la etapa `rl` y que se publican dos variantes: `final-hf` en bf16 como modelo de chat y `final-fp32` con los pesos tal como se entrenaron. No se especifican el número de tokens de SFT, la composición del dataset de seguridad, la presencia de DPO u otras técnicas de alineamiento, ni hiperparámetros del entrenamiento por refuerzo.

## Capacidades

- Generación de texto en formato conversacional (modelo de chat según la model card).
- Razonamiento y respuesta a instrucciones heredados de SmolLM2-1.7B.
- Generación de código y matemáticas básicas, capacidades propias de la familia SmolLM2.
- Comportamiento orientado a seguridad tras SFT y GRPO, presumiblemente con rechazo de solicitudes dañinas (no se detalla la política de seguridad).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (SmolLM2 se entrenó principalmente en inglés, pero la model card no lo declara).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite comparar el efecto de SFT + GRPO sobre un modelo base de 1.7B frente al baseline sin post-entrenamiento, útil para estudiar degradación de capacidades y tasas de rechazo.
- Evaluación de guardarraíles en modelos pequeños: el sufijo `ibmguard` sugiere el uso de datos de seguridad tipo IBM Guard, por lo que puede emplearse para medir la eficacia de esos datos en un modelo de tamaño reducido.
- Prototipado de asistentes conversacionales en local: con 1.7B parámetros cabe en GPUs de consumo y permite experimentar con un chat seguro en entornos sin conexión.
- Generación de respuestas con filtro de seguridad en pipelines internos: puede integrarse como primera capa de un sistema de moderación o como generador de respuestas controladas en demos.
- Estudio de la dinámica de GRPO: al publicarse pesos en fp32 y bf16, sirve para analizar diferencias de precisión y estabilidad del entrenamiento por refuerzo.
- Docencia y formación: ejemplo reproducible de un pipeline completo de preentrenamiento, SFT y RL sobre un modelo abierto de 1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, alrededor de 3,4 GB solo para pesos, más overhead de KV cache (aproximadamente 4-6 GB en total para contextos moderados); en cuantización de 4 bits, del orden de 1-1,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en bf16, y en 4 GB o menos con cuantización GGUF de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con PyTorch; al ser un SmolLM2, es compatible con las herramientas estándar de la familia.
- Latencia y throughput estimados: no disponibles; en una RTX 4090 con vLLM se esperaría un throughput del orden de miles de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Post-entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bshang17/smt-standardpre-sft-rl-ibmguard | 1.7B | no disponible (base: 8K) | SFT + GRPO | no disponible | Hugging Face, 0 descargas |
| SmolLM2-1.7B-Instruct | 1.7B | 8K | SFT + DPO | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-1.7B (base) | 1.7B | 8K | solo preentrenamiento | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K | SFT + RL | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa muestra que el checkpoint de bshang17 comparte base con SmolLM2-1.7B pero no declara licencia ni idiomas, y su uso está orientado a investigación, mientras que las alternativas tienen licencias permisivas y contextos más largos en el caso de Qwen2.5.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo base SmolLM2 es Apache 2.0, pero el checkpoint derivado no especifica términos.
- Checkpoint de investigación: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni benchmarks publicados.
- Riesgo de alucinación propio de un modelo de 1.7B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- El post-entrenamiento de seguridad puede provocar rechazos excesivos (over-refusal) o degradación de capacidades, algo habitual tras GRPO con datos de guardarraíles.
- Idiomas no declarados: probablemente el modelo esté sesgado hacia el inglés, pero no hay confirmación.
- Longitud de contexto no confirmada para este checkpoint; se asume la de SmolLM2 (8.192 tokens) sin garantía.
- La composición exacta de los datos de SFT y RL no es pública, lo que dificulta auditar sesgos o comportamientos indeseados.
- No se recomienda su uso en producción sin evaluación propia de seguridad y calidad.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-standardpre-sft-rl-ibmguard
- SmolLM2-1.7B (base): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- SmolLM2-1.7B-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Checkpoint de preentrenamiento citado: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
