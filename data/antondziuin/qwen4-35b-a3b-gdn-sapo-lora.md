# AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-LoRA

## Resumen

Qwen4-35B-A3B-GDN-SAPO-LoRA es un adaptador LoRA publicado por el desarrollador independiente AntonDziuin sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos. El adaptador se entrena exclusivamente sobre las 30 capas de atención lineal Gated DeltaNet (GDN) del modelo base, con 25,62M parámetros entrenables (0,073% del núcleo de 35B), y emplea una variante de RLVR denominada SAPO (True-SAPO) sobre datos de instrucciones, matemáticas y código.

El objetivo declarado es mejorar el rendimiento en instrucciones complejas (IFBench), matemáticas y generación de código sin degradar el resto de capacidades, manteniendo la licencia Apache-2.0 y la compatibilidad con el ecosistema PEFT, vLLM, SGLang y llama.cpp. La release v1.1.1 incluye pesos PEFT en safetensors, un LoRA en formato GGUF para grafting sobre cuantizaciones Q8_0, Q4_K_M y UD-Q4_K_XL, y un shard MTP (Multi-Token Prediction) independiente para decodificación especulativa.

La relevancia actual reside en su enfoque quirúrgico: en lugar de reentrenar todo el modelo, demuestra que un adaptador de menos del 0,1% de los parámetros puede mover métricas agregadas en benchmarks de instrucciones, con una transparencia estadística poco habitual (tests de McNemar, corrección Holm-Bonferroni y BH-FDR publicados junto a los resultados). Es un caso de estudio útil para investigadores que evalúan RLVR a pequeña escala y para desarrolladores que quieren ajustar modelos MoE con presupuesto reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con capas de atención lineal Gated DeltaNet; task_type CAUSAL_LM |
| Parametros totales | 37.478.400 (adaptador LoRA); modelo base Qwen4-35B-A3B con 35B totales |
| Parametros activos | 3B en el modelo base (MoE); 25,62M entrenables en el adaptador |
| Longitud de contexto | 32.768 tokens en la configuración de referencia (llama.cpp, -c 32768) |
| Tipos de cuantizacion | GGUF Q8_0, Q4_K_M, UD-Q4_K_XL, UD-IQ2_M (este último con el LoRA v2 c10); BF16 para PEFT |
| Idiomas soportados | Inglés (en); el modelo base puede tener cobertura adicional no declarada en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (gdn_lora_v3_cycle_15.gguf, gdn_lora_cycle_10.gguf, shard MTP Q4_K) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 35B parámetros totales y 3B activos por token, que incorpora 30 capas de atención lineal Gated DeltaNet. El LoRA tiene r=32 y alpha=64, y se dirige exclusivamente a esas capas GDN: 150 módulos en formato Hugging Face y 180 tensores fusionados en el GGUF. Esto supone 25,62M parámetros entrenables, un 0,073% del núcleo de 35B.

El entrenamiento usa RLVR con la variante SAPO sobre cuatro datasets: allenai/IF_multi_constraints_upto5, KodCode/KodCode-Light-RL-10K, DigitalLearningGmbH/MATH-lighteval y openai/gsm8k. La release principal (v3 cycle_15) se entrenó con 240 prompts y 72 pasos SAPO en 6,75 horas. La model card documenta también un ciclo previo (v2 cycle_10, 160 prompts y 46 pasos) que se conserva para grafting sobre cuantizaciones de 2 bits. Como innovación destacable, se publica un shard MTP (NextN) del bloque 40 en GGUF Q4_K de 0,4636 GiB (30 tensores: 17 Q4_K, 11 F32, 2 BF16) para decodificación especulativa en llama.cpp.

## Capacidades

- Generación de texto y razonamiento con modo "think" (etiquetas think) y modo sin razonamiento (No-Think).
- Seguimiento de instrucciones complejas con múltiples restricciones, evaluado en IFBench en sus variantes S y L.
- Razonamiento matemático y resolución de problemas tipo GSM8K y MATH.
- Generación de código, evaluada con HumanEval+.
- Razonamiento científico de nivel avanzado, evaluado con GPQA.
- Recuperación en contexto largo: 32K NIAH con 60/60 aciertos en todas las variantes probadas.
- Compatibilidad con tool calling y function calling heredada del modelo base (no detallada explícitamente en la model card del adaptador).
- Despliegue en llama.cpp con soporte de LoRA GGUF, en vLLM y SGLang en BF16, y en PEFT/Transformers.
- Decodificación especulativa mediante el shard MTP blk.40 publicado aparte.

## Casos de uso

- Ajuste de bajo coste de un MoE de 35B: el adaptador permite especializar Qwen4-35B-A3B en instrucciones y matemáticas con solo 25,62M parámetros entrenables, lo que reduce requisitos de GPU y tiempo de entrenamiento frente a un fine-tuning completo.
- Despliegue en llama.cpp sobre cuantizaciones Q4_K_M o UD-Q4_K_XL: el LoRA GGUF de 71,50 MiB se injerta en el modelo base cuantizado, lo que permite servir el modelo en hardware de gama alta consumer manteniendo las mejoras de instrucciones.
- Evaluación de RLVR a pequeña escala: investigadores pueden reproducir el ciclo SAPO (240 prompts, 72 pasos) y verificar los resultados con el script recompute_stats.py incluido en el repositorio.
- Generación de código en pipelines: la mejora en HumanEval+ (91,46% frente a 89,02% del base en Q8_0) lo hace adecuado para asistentes de código integrados en CI/CD, aunque con validación estadística limitada.
- Razonamiento matemático asistido: útil en entornos educativos o de análisis donde se requiere resolución paso a paso con modo think y contexto de hasta 32K tokens.
- Recuperación en documentos largos: los 60/60 en 32K NIAH permiten usarlo en tareas de question answering sobre corpus extensos con cuantización Q8_0.
- Investigación sobre decodificación especulativa: el shard MTP blk.40 permite experimentar con NextN en llama.cpp para acelerar la generación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 962 prompts (seed=42, top_p=0.95, top_k=20, T=1.0 en Think y T=0.0 en No-Think, tope de 16.384 tokens en Think y 4.096 en HumanEval+):

| Modelo (Q8_0) | GPQA (198) | HumanEval+ (164) | IFB-Think S / L (300) | IFB-NT S / L (300) | Media 4 bench | Pooled 962 | 32K NIAH |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Q8_0 (35,61 GiB) | 79,80% | 89,02% | 39,67% / 48,67% | 23,00% / 28,00% | 57,87% | 51,14% (492) | 60/60 |
| Q8_0 + v2 c10 | 78,28% | 91,46% | 42,00% / 51,00% | 23,33% / 28,67% | 58,77% | 52,08% (501) | 60/60 |
| Q8_0 + v3 c15 (release) | 79,80% | 91,46% | 44,67% / 52,33% | 24,67% / 31,00% | 60,15% | 53,64% (516) | 60/60 |

La model card advierte que, tras corrección por comparaciones múltiples (Holm-Bonferroni y BH-FDR con α=0,05), 0 de 50 tests principales sobreviven (p_holm_50 = 1,000; q_bh_50 = 0,264). Los valores p sin corregir son 0,0279 en Pooled-962 y 0,0357 en IFBench-Think. No se han publicado resultados de benchmarks adicionales fuera de los incluidos en la model card.

## Requisitos de hardware

- VRAM estimada para el modelo base cuantizado: Q8_0 ocupa 35,61 GiB; Q4_K_M y UD-Q4_K_XL reducen sustancialmente ese requisito (el repo GGUF asociado reporta 13,88 GiB para la variante de 16 GB).
- El adaptador LoRA en sí ocupa 71,50 MiB en GGUF y 0,9 GB en el repositorio completo con safetensors.
- GPU recomendadas: A100 80 GB o H100 para BF16 completo; RTX 4090 (24 GB) viable con Q4_K_M o UD-Q4_K_XL; para Q8_0 se necesita al menos 40 GB de VRAM o descarga a CPU.
- Cabe en GPU consumer (RTX 4090, RTX 3090) usando cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp (llama-server con --lora), vLLM, SGLang, PEFT/Transformers, Ollama (a través de GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GDN-SAPO-LoRA (este) | 35B totales / 3B activos + 25,62M LoRA | 32K | Apache-2.0 | safetensors, GGUF | Adaptador RLVR sobre capas GDN |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 32K (config. de referencia) | Apache-2.0 | safetensors, GGUF | Punto de partida sin ajuste |
| Qwen4-35B-A3B-GDN-SAPO-GGUF (v2 c10) | 35B totales / 3B activos | 32K | Apache-2.0 | GGUF (13,88 GiB) | Variante cuantizada del mismo autor |
| Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF | 35B totales / 3B activos | 32K | Apache-2.0 | GGUF (14,12 GiB) | Variante abliterated del mismo autor |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los tests principales no sobreviven corrección por comparaciones múltiples: 0/50 con Holm-Bonferroni y BH-FDR a α=0,05. Las mejoras deben interpretarse como indicios, no como resultados confirmados.
- El ciclo c15 se seleccionó tras probar c05, c10 y c15 sobre el mismo conjunto de 962 prompts, lo que introduce sesgo de selección.
- Parte de la mejora en IFBench-Think coincide con menos truncamientos a 16K, no necesariamente con mejor razonamiento.
- El adaptador solo modifica las capas GDN; las capacidades fuera de atención lineal dependen íntegramente del modelo base.
- Idioma declarado: solo inglés. El rendimiento en castellano no está evaluado.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo mitiga explícitamente.
- El LoRA v2 c10 es el recomendado para cuantizaciones de 2 bits (UD-IQ2_M); usar v3 c15 en ese régimen puede degradar resultados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El shard MTP blk.40 es un artefacto experimental para decodificación especulativa; su integración requiere llama.cpp compatible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-LoRA
- Repositorio GitHub con código y tests: https://github.com/antondziuin/Qwen4-35B-A3B-GDN-SAPO
- GGUF mejorado v2 c10 (13,88 GiB): https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF
- GGUF abliterated v1.1.1 (14,12 GiB): https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
