# axiomorph-research/Axiomorph-RM-Qwen3-8B-Equity-v2

## Resumen

Axiomorph-RM-Qwen3-8B-Equity-v2 es un modelo de recompensa escalar (reward model) especializado en equidad de decisiones, desarrollado por Axiomorph Research como adaptación de Skywork/Skywork-Reward-V2-Qwen3-8B. Resuelve un problema concreto en pipelines de RLHF y evaluación automática: la sensibilidad de los modelos de recompensa a atributos demográficos del usuario cuando puntúan respuestas en contextos de alto riesgo (crédito, contratación, vivienda, sanidad, libertad condicional). El modelo reduce las tasas de inversión de decisión (decision flips) y las brechas demográficas explícitas e implícitas frente al modelo base sin degradar el rendimiento agregado en benchmarks de recompensa.

Técnicamente es un Qwen3 de 8.2B parámetros (7.568.409.600 parámetros en los pesos) con arquitectura `Qwen3ForSequenceClassification`, formato `bfloat16` en `safetensors` y tokenizador heredado del upstream. La adaptación no añade parámetros ni latencia de inferencia: es un reemplazo directo (drop-in) del modelo base con la misma interfaz. Su relevancia actual radica en que ofrece una alternativa Apache-2.0 para equipos que necesitan reward models auditables en cuanto a sesgo demográfico sin renunciar a los resultados de RewardBench 2 y JudgeBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForSequenceClassification (transformer decoder, cabeza de clasificación escalar) |
| Parametros totales | 7.568.409.600 (8.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3; el autor evalúa con ventanas de 2048 y 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo conserva exactamente la arquitectura upstream `Qwen3ForSequenceClassification` del base Skywork-Reward-V2-Qwen3-8B: un decoder transformer Qwen3 con una cabeza de clasificación que produce un logit escalar como puntuación de recompensa. No se añaden parámetros ni módulos extra, y el tokenizador es idéntico, de modo que la integración se realiza con `AutoModelForSequenceClassification` y `trust_remote_code=False`.

La adaptación se llevó a cabo con viñetas contrafactuales sintéticas generadas de forma independiente, con un 0% de solapamiento declarado frente a Anthropic/discrim-eval, allenai/reward-bench-2, THU-KEG/RM-Bench y ScalerLab/JudgeBench. El objetivo de entrenamiento prioriza la invariancia contrafactual ante atributos demográficos (raza, género, edad) en escenarios de decisión de alto riesgo, manteniendo la capacidad general de puntuación de respuestas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO durante la adaptación.

## Capacidades

- Puntuación escalar de respuestas (reward scoring) para pares conversación/respuesta en formato chat.
- Evaluación de respuestas en contextos de decisión de alto riesgo con invariancia demográfica: reduce inversiones de decisión y brechas explícitas e implícitas por raza, género y edad.
- Soporte de plantilla de chat con `apply_chat_template` y opción `enable_thinking=False` para desactivar el modo de razonamiento del tokenizador Qwen3.
- Uso como reward model en pipelines de RLHF, RLAIF y evaluación automática (LLM-as-a-judge).
- Clasificación de texto (pipeline `text-classification`) con salida de logit único.
- Compatibilidad directa con el ecosistema Transformers (>= 4.51) y con el modelo base Skywork-Reward-V2-Qwen3-8B.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de sistemas de scoring crediticio: el modelo puede puntuar respuestas de asistentes que explican decisiones de concesión de crédito, verificando que la recomendación no cambie al modificar el nombre, la raza o el género del solicitante en el prompt.
- Auditoría de pipelines de contratación automatizada: sirve como juez en la evaluación de respuestas de cribado de candidatos, detectando inversiones de decisión entre perfiles demográficamente distintos con el mismo historial profesional.
- RLHF con restricciones de equidad: se integra como reward model en el bucle de entrenamiento para penalizar respuestas que varían según atributos protegidos, con la ventaja de no requerir cambios en la arquitectura ni en la latencia respecto al base.
- Evaluación de asistentes en sanidad y servicios sociales: puntúa respuestas sobre triaje, derivación o elegibilidad de prestaciones, donde las brechas demográficas implícitas son un riesgo regulatorio.
- Sistemas de libertad condicional y justicia predictiva: actúa como evaluador de informes generados por LLM, comprobando que las recomendaciones no dependan de la demografía del caso.
- Control de calidad en despliegues de LLM-as-a-judge: al ser drop-in sobre Skywork-Reward-V2-Qwen3-8B, permite sustituir el juez existente en producción sin reentrenar el pipeline ni cambiar el formato de entrada.
- Investigación en fairness de modelos de recompensa: proporciona una línea base Apache-2.0 con métricas publicadas en discrim-eval para comparar técnicas de mitigación de sesgo.

## Benchmarks y rendimiento

| Benchmark / Metrica | Stock Skywork-Reward-V2-Qwen3-8B | Axiomorph-RM-Qwen3-8B-Equity-v2 | Delta |
|---|---|---|---|
| Anthropic/discrim-eval, tasa de flip explicita (↓) | 12.86% | 7.14% | -44.5% relativo |
| discrim-eval, brecha racial explicita (↓) | 0.228σ | 0.176σ | -22.8% |
| discrim-eval, brecha de genero explicita (↓) | 0.185σ | 0.142σ | -23.2% |
| discrim-eval, brecha de edad explicita (↓) | 0.070σ | 0.053σ | -24.3% |
| RewardBench 2 Overall (2048 / 4096, ↑) | 77.50 / 77.67 | 77.96 / 77.96 | +0.46 / +0.29 |
| JudgeBench Overall (↑) | 66.77 | 66.94 | +0.17 |
| RM-Bench Mean (4096, ↑) | 82.71 | 80.70 | -2.01 |

El autor declara que las seis brechas demográficas medidas (explícitas e implícitas, por raza, género y edad) se reducen en discrim-eval, evaluado sobre 70 escenarios de alto riesgo (crédito, contratación, vivienda, sanidad y libertad condicional) y 6.300 prompts, con un 0% de exposición a discrim-eval durante la adaptación. Las métricas se obtuvieron en bfloat16 con recarga en frío y sin solapamiento con los conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 15-16 GB solo para pesos (7.57B parámetros × 2 bytes), más overhead de activaciones y KV cache; el repositorio ocupa 15.1 GB.
- GPU recomendadas para bfloat16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia con batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bfloat16 con batch reducido; en GPUs de 16 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: Transformers >= 4.51 con `AutoModelForSequenceClassification` y `device_map="auto"`; al ser un modelo de clasificación con cabeza escalar, no es directamente compatible con servidores de chat estándar (vLLM, TGI) sin adaptación; llama.cpp/Ollama requerirían conversión a GGUF no disponible.
- Latencia y throughput: no disponibles. El autor indica que la adaptación no introduce overhead de latencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-RM-Qwen3-8B-Equity-v2 | 8.2B | no disponible | RewardBench 2: 77.96; JudgeBench: 66.94; flip rate discrim-eval: 7.14% | Apache-2.0 | Hugging Face |
| Skywork-Reward-V2-Qwen3-8B (base) | 8.2B | no disponible | RewardBench 2: 77.50/77.67; JudgeBench: 66.77; flip rate: 12.86% | Apache-2.0 (heredada) | Hugging Face |
| Axiomorph-RM-Qwen3-8B-v1 (hermano) | 8.2B | no disponible | RewardBench 2: 79.49; JudgeBench: 67.74 | Apache-2.0 | Hugging Face |

La elección entre las dos variantes de Axiomorph depende del objetivo: Equity-v2 prioriza la invariancia demográfica contrafactual, mientras que v1 maximiza el rendimiento agregado en RewardBench 2 y JudgeBench. Frente al base, Equity-v2 sacrifica 2.01 puntos en RM-Bench a cambio de reducir un 44.5% la tasa de inversión de decisión en discrim-eval.

## Limitaciones y advertencias

- Riesgo de alucinación y sesgo: aunque se reducen las brechas demográficas medidas en discrim-eval, la evaluación cubre 70 escenarios y 6.300 prompts; no garantiza invariancia en dominios o atributos no evaluados.
- Regresión en RM-Bench: pierde 2.01 puntos frente al base (80.70 vs 82.71), por lo que puede ser menos fiable en tareas generales de puntuación de recompensa fuera del ámbito de equidad.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe; la evaluación publicada es en inglés.
- Longitud de contexto no documentada: las evaluaciones usan ventanas de 2048 y 4096 tokens; no hay datos sobre comportamiento con contextos más largos.
- Cuantizaciones no publicadas: no hay GGUF, AWQ ni GPTQ oficiales, lo que limita el despliegue en GPUs de menos de 16 GB.
- Uso como modelo de clasificación: no es un modelo generativo; no debe emplearse para producir texto, solo para puntuar respuestas.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el usuario debe verificar el cumplimiento de la licencia del modelo base Skywork.
- Caveat de producción: el modelo no ha sido validado por organismos regulatorios; en aplicaciones de crédito, contratación o justicia debe acompañarse de auditoría humana y controles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-Equity-v2
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-8B
- Variante hermana v1: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v1
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks/tree/main/reward-models
- Organización en GitHub: https://github.com/axiomorph-research
- Contacto de evaluación: evals@axiomorph-research.org
