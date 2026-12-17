# axiomorph-research/Axiomorph-RM-Qwen3-4B-v1

## Resumen

Axiomorph-RM-Qwen3-4B-v1 es un modelo de recompensa (reward model) escalar de 4.022.470.656 parámetros publicado por Axiomorph Research, derivado mediante ajuste fino de Skywork/Skywork-Reward-V2-Qwen3-4B. Su propósito es asignar una puntuación escalar a una conversación o respuesta candidata, lo que lo hace directamente utilizable en pipelines de RLHF, DPO, filtrado de datos sintéticos y evaluación automática de respuestas.

El modelo conserva exactamente la arquitectura Qwen3ForSequenceClassification del upstream, el mismo recuento de parámetros, el formato bfloat16 en safetensors y el tokenizador original, sin parámetros adicionales ni sobrecoste de latencia en inferencia. La mejora se concentra en el ajuste con datasets de preferencia anotados por humanos (HelpSteer2, HelpSteer3 y Dolci-Instruct-DPO), con un 0 % de solapamiento declarado frente a los conjuntos de evaluación RewardBench 2, RM-Bench y JudgeBench.

Su relevancia actual radica en que, con 4.0B parámetros, supera en RM-Bench al baseline Skywork-Reward-V2-Qwen3-8B (82,80 de media y 71,31 en Hard frente a 82,71 y 70,33), ofreciendo una alternativa de mitad de tamaño para infraestructuras de entrenamiento por refuerzo donde el coste de puntuación es un cuello de botella. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForSequenceClassification (transformer decoder con cabeza de clasificación escalar) |
| Parámetros totales | 4.022.470.656 (4.0B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con entradas de 2048 y 4096 tokens en RewardBench 2) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de la familia Qwen3 con una cabeza de clasificación de secuencia que devuelve un logit escalar por conversación. No se trata de un modelo generativo: la salida es una puntuación de recompensa, no texto. La arquitectura, el recuento de parámetros y el tokenizador son idénticos a los de Skywork/Skywork-Reward-V2-Qwen3-4B, con `trust_remote_code=False` y sin parámetros añadidos, lo que permite sustituir el checkpoint upstream sin cambiar el código de inferencia.

El ajuste se realizó exclusivamente con datasets de preferencia públicos anotados por humanos: nvidia/HelpSteer2, nvidia/HelpSteer3 y allenai/Dolci-Instruct-DPO. El autor declara un 0 % de solapamiento con allenai/reward-bench-2, THU-KEG/RM-Bench y ScalerLab/JudgeBench. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de optimización como DPO, RLHF o pérdidas de ranking específicas. Tampoco se detallan innovaciones técnicas adicionales más allá de la conservación de la arquitectura upstream y la mejora de puntuaciones.

## Capacidades

- Puntuación escalar de recompensa para pares conversación/respuesta en formato chat.
- Evaluación de calidad de respuestas en dominios de factuality, matemáticas y seguridad (mejoras declaradas de +2,11, +2,19 y +2,00 respectivamente en subconjuntos de RewardBench 2).
- Uso como judge automático en tareas de comparación de respuestas (RM-Bench, JudgeBench).
- Integración en pipelines de RLHF y DPO como modelo de recompensa o de referencia.
- Filtrado y selección de datos sintéticos por puntuación.
- Compatibilidad con el tokenizador y la plantilla de chat de Qwen3 (`apply_chat_template` con `enable_thinking=False` en el ejemplo oficial).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; al ser un modelo de clasificación, no genera texto.

## Casos de uso

- Entrenamiento RLHF/DPO: el modelo puntúa pares de respuestas candidatas para construir preferencias o calcular la recompensa en un bucle PPO/DPO. Su tamaño de 4.0B reduce el coste de puntuación frente a reward models de 8B o mayores, lo que acelera las iteraciones de entrenamiento.
- Filtrado de datos sintéticos: en la generación de datasets de instrucciones, se puntúa cada respuesta generada y se descartan las de baja recompensa antes de incluirlas en el corpus de entrenamiento. La ventana de hasta 4096 tokens evaluada permite cubrir respuestas largas.
- Evaluación automática de asistentes: como judge en pipelines de CI de modelos conversacionales, comparando la respuesta de un candidato frente a una referencia y detectando regresiones de calidad en factuality, matemáticas o seguridad.
- Selección de mejores respuestas (best-of-N): dado un conjunto de N respuestas generadas por un LLM, el reward model elige la de mayor puntuación. Es aplicable en atención al cliente automatizada donde se requiere filtrar respuestas antes de mostrarlas al usuario.
- Anotación asistida de preferencias: para reducir el coste de anotación humana, el modelo pre-puntúa pares y los anotadores solo revisan los casos de puntuación ambigua, acelerando la creación de datasets de preferencia propios.
- Monitorización de seguridad en producción: puntuación de respuestas generadas por un asistente para detectar salidas potencialmente inseguras antes de enviarlas, aprovechando la mejora declarada de +2,00 en el subconjunto de Safety de RewardBench 2.
- Investigación en reward hacking: al ser un checkpoint Apache-2.0 de 4.0B, se puede usar como referencia en estudios sobre robustez de reward models y sobre el efecto del ajuste fino en dominios específicos.

## Benchmarks y rendimiento

| Métrica | Skywork-Reward-V2-Qwen3-4B (stock) | Axiomorph-RM-Qwen3-4B-v1 | Delta |
|---|---|---|---|
| RewardBench 2 Overall (2048/4096) | 75,05 | 76,32 | +1,27 |
| RM-Bench Mean (4096) | 81,58 | 82,80 | +1,22 |
| RM-Bench Hard (4096) | 67,92 | 71,31 | +3,39 |
| RM-Bench Macro (4096) | 80,33 | 81,94 | +1,61 |
| JudgeBench Overall | 64,03 | 62,90 | -1,13 |

Subconjuntos destacados de RewardBench 2: Factuality +2,11, Math +2,19, Safety +2,00. El autor señala que, con 4.0B parámetros, RM-Bench (82,80 Mean / 71,31 Hard) supera al baseline de 8.2B Skywork-Reward-V2-Qwen3-8B (82,71 Mean / 70,33 Hard). Las evaluaciones se realizaron en bfloat16, con recarga en frío y sin solapamiento con los conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB para pesos (4.022.470.656 parámetros × 2 bytes ≈ 8,04 GB) más overhead de activaciones y KV cache, lo que sitúa el consumo práctico en torno a 10-12 GB para secuencias de 4096 tokens.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegues de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bfloat16 con una sola instancia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más en bfloat16; en GPUs de 12 GB requeriría cuantización, que no está documentada en la información disponible.
- Opciones de despliegue: transformers >= 4.51 con `AutoModelForSequenceClassification` y `device_map="auto"` (ejemplo oficial); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación el soporte en esos motores no está garantizado.
- Latencia y throughput: no disponibles en la información proporcionada; el autor declara cero sobrecoste de latencia respecto al checkpoint upstream.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RM-Bench Mean / Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-RM-Qwen3-4B-v1 | 4.0B | no disponible (evaluado a 4096) | 82,80 / 71,31 | Apache-2.0 | Hugging Face |
| Skywork-Reward-V2-Qwen3-4B | 4.0B | no disponible | 81,58 / 67,92 | Apache-2.0 (heredada) | Hugging Face |
| Skywork-Reward-V2-Qwen3-8B | 8.2B | no disponible | 82,71 / 70,33 | Apache-2.0 (heredada) | Hugging Face |

El modelo de Axiomorph mejora al 4B upstream en todas las métricas de RM-Bench y RewardBench 2, y supera al 8B en RM-Bench con la mitad de parámetros, a costa de una caída de 1,13 puntos en JudgeBench. No se dispone de datos de otros reward models comparables en la información proporcionada.

## Limitaciones y advertencias

- Caída de rendimiento en JudgeBench (-1,13 puntos respecto al upstream), lo que sugiere que la mejora en RM-Bench y RewardBench 2 puede no transferir a tareas de juicio generalista.
- Riesgo de sesgo heredado del modelo base Qwen3 y de los datasets de preferencia utilizados (HelpSteer2, HelpSteer3, Dolci-Instruct-DPO), que reflejan las preferencias de sus anotadores; no se documenta un análisis de sesgos.
- Al ser un reward model, puede sufrir reward hacking cuando se usa como señal de optimización en RLHF; se recomienda combinarlo con evaluaciones humanas o con un judge independiente.
- No se documentan idiomas soportados; el tokenizador Qwen3 cubre múltiples idiomas, pero el ajuste se realizó con datasets predominantemente en inglés, por lo que el rendimiento en castellano no está verificado.
- La longitud de contexto no está especificada en la model card; las evaluaciones se hicieron a 2048 y 4096 tokens, y no hay garantía de comportamiento fuera de ese rango.
- No se documentan cuantizaciones oficiales; el uso en GPUs de menos de 16 GB requeriría cuantización no verificada, con posible degradación de la puntuación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-17, por lo que no existe validación independiente de la comunidad sobre los resultados declarados.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del checkpoint upstream y conviene verificar las condiciones de los datasets de entrenamiento (HelpSteer2, HelpSteer3, Dolci-Instruct-DPO) para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-4B-v1
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-4B
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks/tree/main/reward-models
- Organización en GitHub: https://github.com/axiomorph-research
- Contacto de evaluación: evals@axiomorph-research.org
- Datasets citados: https://huggingface.co/datasets/nvidia/HelpSteer2 · https://huggingface.co/datasets/nvidia/HelpSteer3 · https://huggingface.co/datasets/allenai/Dolci-Instruct-DPO
- Conjuntos de evaluación citados: https://huggingface.co/datasets/allenai/reward-bench-2 · https://huggingface.co/datasets/THU-KEG/RM-Bench · https://huggingface.co/datasets/ScalerLab/JudgeBench
