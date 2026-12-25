# MrFearless45/MiniCPM5-Short-CoT

## Resumen

MiniCPM5-Short-CoT es una colección de checkpoints derivados de MiniCPM5-1B y MiniCPM5-2B (desarrollados por OpenBMB) que han sido ajustados mediante Dr. GRPO y destilación on-policy (On-Policy Distillation, OPD) sobre el conjunto de datos GSM8K. El objetivo del ajuste es reducir el "sobrepensamiento" (overthinking) en tareas de razonamiento matemático: los modelos base generan cadenas de razonamiento muy largas que degradan la latencia y el coste, y estos checkpoints producen cadenas cortas (short-CoT) manteniendo o mejorando la precisión.

El repositorio lo publica el usuario MrFearless45 y contiene tres subcarpetas: `minicpm5-1b-grpo-epoch3`, `minicpm5-1b-opd2b-grpo` y `minicpm5-2b-grpo-step56`. Según la model card, el checkpoint `minicpm5-1b-grpo-epoch3` alcanza un 82,2% en el test completo de GSM8K (+8,1 puntos sobre el base) con una media de 384 tokens (un 78% menos), y `minicpm5-2b-grpo-step56` logra un 93,4% en validación con 164 tokens (un 87,5% menos). Es relevante porque demuestra que técnicas de RL verificables y destilación on-policy permiten comprimir el razonamiento sin sacrificar precisión en modelos de 1B-2B parámetros.

Los modelos están pensados para entornos con recursos limitados donde la latencia y el número de tokens generados importan, y se distribuyen bajo licencia Apache 2.0 con pesos en safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (base MiniCPM5 de OpenBMB) |
| Parametros totales | 1B (variantes 1B) y 2B (variante 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se indican cuantizaciones precalculadas; pesos en bf16 (y fp32 para el checkpoint 2B) |
| Idiomas soportados | Ingles (segun etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Los modelos base pertenecen a la familia MiniCPM5 de OpenBMB, de arquitectura transformer autoregresiva con 1.000 y 2.000 millones de parámetros respectivamente. El entrenamiento adicional se realizó en dos etapas diferenciadas según el checkpoint: los modelos `grpo-epoch3` y `grpo-step56` se ajustaron con Dr. GRPO sobre preguntas verificables de GSM8K (7.173 preguntas de entrenamiento, con 300 reservadas para validación y selección de checkpoint; el conjunto de test de 1.319 preguntas no se usó ni en entrenamiento ni en selección). En la época 3 del checkpoint 1B se aplicó `--bonus 0`, pistas libres de fuga (leak-free hints) y una mezcla de ejemplos difíciles. El checkpoint `minicpm5-2b-grpo-step56` se entrenó 0,5 épocas (56 pasos) con `bonus=0.1` y se guardó en fp32.

El checkpoint `minicpm5-1b-opd2b-grpo` parte de `minicpm5-1b-grpo-epoch3` y aplica 1 época de On-Policy Distillation usando como profesor el checkpoint 2B en el paso 28, seguida de 0,5 épocas adicionales de GRPO con `--bonus 0`. La innovación principal es la combinación de recompensas verificables (GRPO) con destilación on-policy para forzar cadenas de razonamiento cortas sin perder exactitud, lo que reduce el número medio de tokens generados entre un 78% y un 87,5% respecto al modelo base.

## Capacidades

- Generación de texto y razonamiento matemático de cadena corta (short-CoT) sobre problemas tipo GSM8K.
- Modo de razonamiento activable mediante `enable_thinking=True` en la plantilla de chat.
- Reducción controlada de tokens de razonamiento: entre 164 y 384 tokens de media según checkpoint, frente a 1.313-1.780 del base.
- Capacidad de respuesta con formato controlado (por ejemplo, respuesta final tras `Answer:`).
- Multilingüe limitado: la model card declara únicamente inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de modelos pequeños de razonamiento: usar los checkpoints para medir el impacto de GRPO y OPD en la longitud y precisión de las cadenas de razonamiento en modelos de 1B-2B.
- Sistemas de tutoría matemática de bajo coste: al reducir a ~164-384 tokens la cadena de razonamiento, el modelo puede servir respuestas paso a paso en despliegues con presupuesto de latencia ajustado.
- Investigación en destilación on-policy: el checkpoint `minicpm5-1b-opd2b-grpo` sirve como referencia reproducible de cómo destilar un 2B en un 1B manteniendo precisión (93,1% pass@4 en GSM8K).
- Generación de soluciones matemáticas en pipelines offline: el formato short-CoT reduce el coste de inferencia en entornos sin GPU de gran capacidad.
- Benchmarking de técnicas de RL verificable: los experimentos y recompensas están publicados en el repositorio GitHub del autor, lo que permite reproducir y comparar recetas.
- Prototipado educativo y demos locales: los modelos 1B caben en GPUs de consumo y pueden ejecutarse con `transformers` en portátiles o estaciones de trabajo modestas.
- Análisis de "sobrepensamiento" en LLM: comparar el comportamiento base frente al ajustado para estudiar cómo varía la hesitación y la longitud de cadena con la recompensa.

## Benchmarks y rendimiento

Los resultados publicados en la model card se presentan a continuación.

MiniCPM5-1B — test completo de GSM8K (1.319 × 4 = 5.276 intentos), `enable_thinking=True`, `temperature=0.9`, `top_p=0.95`, `max_tokens=4096`:

| Modelo | pass@1 | pass@4 | 0/4 sin resolver | Inacabados | Tokens medios | Mediana | ≤5× ref | Hesit |
|---|---|---|---|---|---|---|---|---|
| `openbmb/MiniCPM5-1B` (base) | 74,1% | 86,0% | 185 | 20,2% | 1.780 | 1.158 | 19,4% | 6,2 |
| `minicpm5-1b-grpo-epoch3` | 82,2% | 92,2% | 103 | 1,0% | 384 | 213 | 75,8% | 1,2 |
| `minicpm5-1b-opd2b-grpo` | 80,8% | 93,1% | 91 | 0,6% | 323 | 183 | 76,1% | 0,7 |

MiniCPM5-2B — validación reservada (300 × 4 = 1.200 intentos):

| Modelo | Precisión val | Inacabados | Tokens medios | Med/Ref | ≤5× ref | NLL estudiante 1B |
|---|---|---|---|---|---|---|
| `openbmb/MiniCPM5-2B` (base) | 88,2% | 9,4% | 1.313 | 8,80× | 25,2% | 1,083 |
| `minicpm5-2b-grpo-step56` | 93,4% | 0,0% | 164 | 1,27× | 92,0% | 0,582 |

La model card menciona además, como referencia, que GLM-5.3 con SFT off-policy cayó al 58,1% y con 2 rondas de GRPO solo alcanzó el 70,7%.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint 1B en bf16 ronda los 2 GB de pesos; el checkpoint 2B en bf16 ocupa ~4,7 GB según la model card (el archivo fp32 ocupa ~9,4 GB).
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM para el 1B y ≥12 GB para el 2B en bf16; GPU de datacenter (A100, H100) no son necesarias para inferencia básica.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4070 (12 GB), RTX 4090 (24 GB) y similares, tanto el 1B como el 2B en bf16.
- Opciones de despliegue: la model card muestra ejemplo con `transformers` y `AutoModelForCausalLM`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; la model card indica que los checkpoints ajustados generan entre 164 y 384 tokens de media, lo que supone una reducción de coste de razonamiento de un 78% a un 87,5% respecto al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openbmb/MiniCPM5-1B` (base) | 1B | No disponible | 74,1% | Apache 2.0 | Hugging Face |
| `openbmb/MiniCPM5-2B` (base) | 2B | No disponible | 88,2% (val) | Apache 2.0 | Hugging Face |
| `minicpm5-1b-grpo-epoch3` | 1B | No disponible | 82,2% | Apache 2.0 | Hugging Face (este repo) |
| `minicpm5-1b-opd2b-grpo` | 1B | No disponible | 80,8% (pass@1) / 93,1% (pass@4) | Apache 2.0 | Hugging Face (este repo) |
| `minicpm5-2b-grpo-step56` | 2B | No disponible | 93,4% (val) | Apache 2.0 | Hugging Face (este repo) |

No se dispone de datos comparativos frente a otros modelos pequeños de razonamiento en la información proporcionada más allá de la referencia a GLM-5.3 (58,1% SFT y 70,7% con 2 rondas GRPO) que aparece en la model card.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el español y otros idiomas no están verificados.
- Dominio: el ajuste se realizó exclusivamente sobre GSM8K; el rendimiento fuera de matemáticas elementales puede degradarse. La propia model card indica que la observación out-of-domain es anecdótica y no un benchmark formal.
- Riesgo de alucinación: no se documenta evaluación específica de alucinación; los modelos abiertos de este tamaño pueden alucinar en preguntas fuera de dominio.
- Evaluación de benchmarks: el checkpoint 1B-OPD reporta pass@4 pero pass@1 ligeramente inferior al grpo-epoch3 (80,8% frente a 82,2%), por lo que conviene elegir el checkpoint según el escenario (reintentos vs. una sola generación).
- Licencia: Apache 2.0 permite uso comercial y modificación, pero no se documentan cláusulas adicionales específicas del autor del finetune.
- Reproducibilidad: la model card indica que los datos, recompensas y logs están en el repositorio GitHub del autor (`ABHAY4545/Short-CoT`), pero no se detalla el hardware usado en el entrenamiento.
- El checkpoint 2B se guarda en fp32 (~9,4 GB); cargarlo en bf16 requiere convertir explícitamente con `dtype=torch.bfloat16` para reducir el uso de memoria a ~4,7 GB, según la model card.
- Idoneidad para producción: la model card no documenta evaluación de seguridad, sesgos ni robustez adversaria; debe tratarse como modelo de investigación/experimento.

## Enlaces

- Hugging Face: https://huggingface.co/MrFearless45/MiniCPM5-Short-CoT
- Code & full reports (GitHub): https://github.com/ABHAY4545/Short-CoT
- Article (Substack): https://abhaykarpe.substack.com/p/wait-let-me-think-about-that-actually
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
