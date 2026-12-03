# mikezhu/toksel-oprd-suffix-k2000-seed1

## Resumen

TokSel-OPRD (variante suffix, K = 2000, semilla 1) es un modelo de lenguaje de 1.777 millones de parámetros derivado de deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B mediante destilación de representaciones on-policy (OPRD). Lo publica el usuario mikezhu como artefacto de investigación del curso CSE 8803: Deep Learning for Text (Georgia Tech, otoño de 2026), en el marco del trabajo *Where to Distill: Token Selection in On-Policy Representation Distillation*. No es un modelo de propósito general ni un lanzamiento de producto: es un checkpoint de estudiante en el paso 60 de entrenamiento, pensado para reproducir y evaluar experimentos sobre selección de tokens en destilación.

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B (arquitectura Qwen2) y se destila desde un profesor JustRL-DeepSeek-1.5B, aplicando OPRD con 60 pasos de 32 prompts y 2 rollouts por prompt. La regla de selección de posiciones es `last_k` con K = 2000, es decir, se destilan las representaciones de los últimos 2000 tokens de cada secuencia. La relevancia es acotada y experimental: sirve para estudiar cómo afecta la selección de posiciones al rendimiento en razonamiento matemático de un modelo pequeño.

Los resultados reportados con Avg@16 son AIME 2024 40,4 %, AIME 2025 34,0 % y AMC 78,6 %. Los pesos se distribuyen en bf16, convertidos desde el checkpoint de entrenamiento en fp32, bajo licencia MIT. El repositorio ocupa 3,6 GB y acumula 173 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, heredada de DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 (convertibles a GGUF/AWQ por herramientas externas, no documentado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, convertidos desde fp32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de la familia Qwen2 con aproximadamente 1,78 mil millones de parámetros. El autor no documenta cambios estructurales: el modelo conserva la topología del base y solo se modifican los pesos mediante destilación.

El entrenamiento aplica destilación de representaciones on-policy (OPRD) desde un profesor JustRL-DeepSeek-1.5B. La configuración concreta es de 60 pasos, con 32 prompts por paso y 2 rollouts por prompt. La innovación metodológica es la regla de selección de posiciones `last_k` con K = 2000: en lugar de destilar todas las posiciones de la secuencia, se restringen las posiciones de destino a los últimos 2000 tokens. La semilla es 1 y el nombre de ejecución es `toksel-suffix-k2000-b32-g1-s60-seed1`. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento, heredado de la destilación de DeepSeek-R1 (el modelo base es un distill de R1).
- Razonamiento matemático: es la capacidad evaluada explícitamente por el autor (AIME 2024, AIME 2025, AMC).
- Generación de código: capacidad esperable por herencia del base Qwen2/R1-Distill, aunque no se reportan evaluaciones específicas.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base tiene capacidad de razonamiento multi-paso, pero no hay evaluación específica de agentes.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking: no se documenta explícitamente en la model card, pero el linaje R1-Distill implica etiquetas think en la generación.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Investigación en destilación de representaciones: el modelo sirve como checkpoint de referencia para reproducir el experimento `last_k` con K = 2000 y compararlo con otras reglas de selección de posiciones del mismo estudio.
- Evaluación de selección de tokens: permite medir el efecto de destilar solo las últimas 2000 posiciones sobre el rendimiento en matemáticas, comparando con variantes de la misma familia TokSel-OPRD.
- Reproducción de resultados académicos: con el repositorio de código indicado por el autor se pueden repetir las evaluaciones Avg@16 en AIME 2024, AIME 2025 y AMC y verificar las cifras reportadas.
- Baseline para experimentos de destilación on-policy: al ser un estudiante de 1,5B con profesor de 1,5B, es un punto de partida ligero para probar nuevas reglas de selección sin coste elevado de cómputo.
- Estudio de razonamiento matemático en modelos pequeños: útil para analizar hasta dónde llega un modelo de 1,78B destilado en problemas de competición, con métricas publicadas y reproducibles.
- Docencia y formación: adecuado como ejemplo práctico en cursos de deep learning sobre destilación, selección de datos y evaluación de modelos de razonamiento.
- Prototipado interno de asistentes matemáticos: con cautela y siempre validando, puede usarse como generador de borradores de soluciones en entornos controlados, dado su tamaño reducido y su licencia MIT.

## Benchmarks y rendimiento

Resultados reportados por el autor con la evaluación del informe, métrica Avg@16 (%):

| Benchmark | TokSel-OPRD suffix K=2000 seed1 |
|---|---|
| AIME 2024 | 40,4 |
| AIME 2025 | 34,0 |
| AMC | 78,6 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks, ni métricas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,8-2,5 GB; en 4 bits, alrededor de 1-1,5 GB (estimaciones por tamaño, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090) para bf16; A100 o H100 no son necesarias por tamaño, pero pueden usarse para evaluaciones por lotes.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en bf16, y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM requerirían conversión a GGUF o configuración adicional no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokSel-OPRD suffix K=2000 seed1 | 1,78B | no disponible | AIME 2024 40,4; AIME 2025 34,0; AMC 78,6 (Avg@16) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | no disponible en esta ficha | no disponible en esta ficha | MIT (según el base) | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor) | ~1,5B | no disponible | no disponible | no disponible | no disponible en esta ficha |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se conocen los resultados del propio modelo y su linaje (base y profesor).

## Limitaciones y advertencias

- Es un checkpoint experimental en el paso 60 de entrenamiento, no un modelo final ajustado para producción.
- El alcance de evaluación es muy estrecho: solo matemáticas de competición (AIME 2024, AIME 2025, AMC) con Avg@16; no hay datos de MMLU, HumanEval, GSM8K ni de robustez general.
- No se documentan sesgos conocidos, pero al heredar el base Qwen2/R1-Distill es esperable un sesgo similar al de la familia, no evaluado aquí.
- Riesgo de alucinación: alto en un modelo de 1,78B con razonamiento de cadena de pensamiento; las soluciones matemáticas pueden contener pasos plausibles pero incorrectos.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y del chino (idiomas dominantes del base) no está garantizado.
- Longitud de contexto no disponible; no se debe asumir la del base sin verificación.
- La licencia MIT permite uso comercial, pero el modelo no está validado para ello y su calidad en tareas reales no está medida.
- El nombre del repositorio y la configuración (K = 2000, semilla 1) indican que existen otras variantes del mismo estudio; los resultados no son directamente extrapolables a otras reglas de selección.
- No hay garantía de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikezhu/toksel-oprd-suffix-k2000-seed1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Código y comandos de evaluación: https://github.com/JunhaoZhu0220/toksel-oprd
