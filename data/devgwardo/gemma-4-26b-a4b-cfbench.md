# DevGwardo/gemma-4-26b-a4b-cfbench

## Resumen

Gemma 4 26B-A4B CFBench es un checkpoint fusionado (merged) del modelo `google/gemma-4-26B-A4B-it` de Google, especializado mediante post-entrenamiento en la resolución de problemas de programación competitiva al estilo de Codeforces. Lo desarrolla el usuario DevGwardo en el contexto de la competición White Circle Halo (pista de post-entrenamiento `ft-gemma`) y se distribuye públicamente en Hugging Face bajo el identificador `DevGwardo/gemma-4-26b-a4b-cfbench`.

El modelo parte de una arquitectura Gemma 4 con 25.805.933.872 parámetros totales según los pesos en safetensors, y el sufijo A4B del nombre base indica una configuración de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parámetros activos por token, aunque la model card no detalla este extremo de forma explícita. El ajuste se realizó mediante SFT iterativo on-policy con razonamiento compacto (STaR) sobre un conjunto de 2.402 filas compuesto por completions verificadas por ejecución, soluciones docentes de banda dura y una réplica de un conjunto previo.

Su relevancia actual radica en que demuestra una mejora medible y verificada en una tarea de razonamiento exigente: pasa del 35,71 % al 51,19 % de tasa de aprobación en 56 problemas cronológicos no vistos de Codeforces (rango 800-2400) con `max_new_tokens=2048`, manteniendo además la no regresión en GSM8K. Es un caso práctico de cómo el post-entrenamiento selectivo sobre datos verificados por ejecución puede mover la aguja en dominios de código y matemáticas sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4, variante MoE (A4B, ~4B activos segun nomenclatura del modelo base) |
| Parametros totales | 25.805.933.872 |
| Parametros activos | no disponible (la model card no lo explicita; el sufijo A4B sugiere ~4B) |
| Longitud de contexto | no disponible (el entrenamiento uso `max_length=4096`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-26B-A4B-it |
| Metodo de ajuste | LoRA r=64, lora_alpha=128, use_rslora=true sobre q/k/v/o_proj, fusionado |
| Tamano del repo | 154,9 GB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Gemma 4 26B-A4B-it, un transformer con mezcla de expertos cuya nomenclatura A4B indica activación de aproximadamente 4.000 millones de parámetros por token sobre un total de unos 25.800 millones. El ajuste se aplicó como LoRA de rango 64 con `lora_alpha=128` y `use_rslora=true` sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, con learning rate 1e-5, scheduler coseno, `max_length=4096`, 2 épocas y 590 pasos, y posteriormente se fusionó en el checkpoint final.

Los datos de entrenamiento provienen de un pipeline de SFT iterativo on-policy con razonamiento compacto (STaR) y suman 2.402 filas: 1.267 completions generadas por el propio modelo que superaron la ejecución contra el conjunto completo de tests y superaron el umbral de política WhiteCircle de 0,50 (las 3 mejores por problema, ordenadas por puntuación y luego longitud, con scratchpad intacto), 123 soluciones docentes verificadas de banda dura 1600-2400, y la réplica completa del conjunto limpio `sft-v7` de 1.012 filas. Se realizó una auditoría de contaminación contra las particiones de selección y held-out con resultado PASS: 0 coincidencias exactas y 0 casi-duplicados de 8-gramas (`max_containment=0.0`).

## Capacidades

- Generación de código en C++ y otros lenguajes para resolución de problemas de programación competitiva.
- Razonamiento multi-paso con scratchpad compacto, entrenado explícitamente para mantener el razonamiento intacto durante el SFT.
- Resolución de problemas algorítmicos en el rango de dificultad 800-2400 de Codeforces, con mejora especialmente marcada en la banda 1600-1999.
- Razonamiento matemático general, con no regresión verificada en GSM8K (96,0 % a 512 tokens, 98,0 % a 1024 tokens, `n=50`, greedy).
- Generación de soluciones que pasan ejecución contra tests completos, no solo compilación.
- Capacidades del modelo base Gemma 4 26B-A4B-it (no detalladas en la model card): presumiblemente generación de texto general, tool calling y multilingüismo, pero no confirmadas para este checkpoint.
- Modo de razonamiento con etiquetas think heredado del modelo base instruct, no verificado de forma independiente en esta ficha.

## Casos de uso

- Evaluación de modelos de código en benchmarks de programación competitiva: el checkpoint sirve como referencia de hasta dónde llega el post-entrenamiento selectivo sobre un modelo base, con tasas de aprobación medidas en 56 problemas cronológicos no vistos y 3 semillas.
- Generación de soluciones para problemas de Codeforces de dificultad media-alta: la banda 1600-1999 pasa del 23,81 % al 52,38 %, lo que lo hace útil como asistente de práctica para programadores que entrenan para concursos en ese rango.
- Investigación en SFT on-policy y STaR: el pipeline documentado (filtrado por ejecución, umbral de política, ranking por puntuación y longitud) es replicable y el dataset está publicado, lo que permite estudiar la contribución de cada componente.
- Estudio de contaminación y evaluación rigurosa: la auditoría con 0 coincidencias exactas y 0 casi-duplicados de 8-gramas sirve como plantilla metodológica para validar otros ajustes sobre benchmarks públicos.
- Generación de datos sintéticos de razonamiento: las completions verificadas por ejecución pueden reutilizarse para destilar razonamiento algorítmico en modelos más pequeños.
- Pruebas de regresión de capacidades generales: el modelo mantiene GSM8K al nivel del base, por lo que puede usarse para comprobar que un ajuste especializado no degrada el razonamiento matemático general.
- Base para ajustes posteriores en dominios de código: al ser un merge de safetensors sobre Gemma 4, se puede reajustar con LoRA para otros lenguajes o plataformas de jueces en línea.

## Benchmarks y rendimiento

Resultados verificados en 56 problemas cronológicos no vistos de Codeforces (rango 800-2400), T=0,6, top_p=0,95, semillas 42, 43 y 44:

| Protocolo | Tasa de aprobacion (media 3 semillas ± std) | No-code | 800-1199 | 1200-1599 | 1600-1999 | 2000-2400 |
|---|---:|---:|---:|---:|---:|---:|
| Base, `max_new_tokens=2048` | 35,71 % ± 1,46 % | 60,12 % | 91,11 % | 30,00 % | 23,81 % | 0,00 % |
| sft-v8-onpolicy Ep2, `max_new_tokens=2048` | 51,19 % ± 2,23 % | 35,71 % | 100,00 % | 36,67 % | 52,38 % | 15,69 % |
| Base, `max_new_tokens=1536` | 34,52 % ± 0,84 % | 63,10 % | 88,89 % | 30,00 % | 21,43 % | 0,00 % |
| sft-v8-onpolicy Ep2, `max_new_tokens=1536` | 42,86 % ± 2,91 % | 51,79 % | 91,11 % | 36,67 % | 35,71 % | 9,80 % |

Mejora frente al base: +15,48 puntos a 2048 tokens (27/56, 29/56 y 30/56 en las semillas 42, 43 y 44) y +8,34 puntos a 1536 tokens.

No regresión en GSM8K (`test`, `n=50`, greedy): 96,0 % (48/50) a `max_new_tokens=512`, igual que el base, y 98,0 % (49/50) a 1024.

Brazo A/B separado (864 filas, ranking WhiteCircle): 53,57 % ± 2,52 % a 2048 y 40,48 % ± 1,68 % a 1536, no promovido por menor rendimiento en la partición de selección `val_200` (77,50 % frente a 79,67 %). Sus pesos no se publican.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parámetros totales, en FP16 se necesitan aproximadamente 52 GB solo para pesos; en cuantización de 8 bits, unos 26 GB; en 4 bits, unos 13-15 GB. Estas cifras son estimaciones por tamaño y no aparecen en la model card.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16 sin cuantizar; A100 40 GB o L40S 48 GB para 8 bits; RTX 4090 24 GB para cuantizaciones de 4-8 bits con contexto reducido.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización de 4 bits, con margen limitado para contexto largo.
- Opciones de despliegue: al publicarse en safetensors y ser un merge de Gemma 4, es compatible con vLLM, TGI, llama.cpp y Ollama previa conversión a GGUF; no se documentan recetas específicas en la model card.
- Latencia y throughput: no disponibles. La configuración de evaluación usa `max_new_tokens` de 1536 y 2048, lo que da una idea del presupuesto de generación necesario para obtener las tasas reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codeforces (56 problemas, 2048 tok) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B CFBench (este) | 25,8 B totales, ~4 B activos | no disponible | 51,19 % ± 2,23 % | no disponible | Hugging Face, safetensors |
| google/gemma-4-26B-A4B-it (base) | 25,8 B totales, ~4 B activos | no disponible | 35,71 % ± 1,46 % | no disponible | Hugging Face, safetensors |
| sft-v7-onpolicy (version previa del mismo proyecto) | 25,8 B totales | no disponible | 45,24 % ± 3,67 % a 1536 tok | no disponible | no publicada en este repo |
| Brazo A/B WhiteCircle (no promovido) | 25,8 B totales | no disponible | 53,57 % ± 2,52 % | no disponible | pesos no publicados |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto y al modelo base.

## Limitaciones y advertencias

- La mejora a 2048 tokens no se traslada a 1536: en ese presupuesto el checkpoint obtiene 42,86 % ± 2,91 %, 2,38 puntos por debajo del campeón anterior `sft-v7-onpolicy` (45,24 % ± 3,67 %).
- La tasa de `no_code` sigue siendo del 35,71 % a 2048 tokens, es decir, más de un tercio de las respuestas no generan código ejecutable.
- La banda 2000-2400 sigue siendo la más difícil, con solo 15,69 % de aprobación.
- La selección de checkpoint se hizo sobre la partición local `val_200`, que solo ordena checkpoints con una precisión de aproximadamente 1 punto, por lo que la elección del mejor checkpoint es frágil.
- Los datos de entrenamiento fueron generados por checkpoints anteriores del mismo proyecto, de modo que el conjunto hereda su distribución; no se ha probado con un segundo modelo base ni con otra fuente de problemas.
- La auditoría de contaminación es positiva frente a las particiones de selección y held-out, pero no se ha auditado contra otros benchmarks públicos de código.
- La licencia no está indicada en la información disponible, por lo que no se puede confirmar el uso comercial; el modelo base Gemma de Google tiene sus propios términos que probablemente apliquen.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de programación competitiva.
- El modelo está especializado en un dominio estrecho; su uso como asistente general de código no está validado y podría degradar respecto al base en tareas fuera de distribución.
- El tamaño del repo (154,9 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevGwardo/gemma-4-26b-a4b-cfbench
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/DevGwardo/halo-cfbench-gemma4-dataset
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Competición White Circle Halo: no disponible (no se proporciona URL)
- Paper o blog técnico: no disponible
