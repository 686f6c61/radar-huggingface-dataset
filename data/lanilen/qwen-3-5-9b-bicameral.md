# Lanilen/qwen-3.5-9B-Bicameral

## Resumen

`qwen-3.5-9B-Bicameral` es un par de adaptadores sidecar ligeros desarrollados por Lanilen sobre el backbone congelado `Qwen/Qwen3.5-9B`. No redistribuye ni modifica los pesos base: el usuario carga un checkpoint estándar de Qwen3.5-9B (BF16 o cuantizado `Q4_K_XL`) y acopla los sidecars en tiempo de inferencia, con un coste adicional de aproximadamente 68 MiB en total (34 MiB en VRAM para el núcleo Loop en FP16 y 34,26 MiB en caché L3 de CPU para el supervisor metacognitivo).

El objetivo no es mejorar el conocimiento del modelo base, que ya es sólido en matemáticas, lógica y código, sino corregir su principal cuello de botella en modo razonamiento: la verbosidad excesiva, el colapso bajo presupuestos ajustados de tokens y la ineficiencia de cómputo. Para ello combina un adaptador de profundidad recurrente micro (Looper, con salida temprana adaptativa mediante `SkipGateHead` y `HaltingHead` sobre bloques macro compartidos de GDN) con un supervisor metacognitivo externo (Pantheon v2.2 + 768 GDNHeadGates + Delphi), más un detector de bucles repetitivos en la cola del razonamiento denominado Thanatos.

El resultado declarado por el autor sobre una suite reservada de 400 problemas a 32K en `Q4_K_XL` es un 92,25 % frente al 91,25 % del Qwen3.5-9B estándar, con una reducción del 45 % en tokens generados y una mejora de +41,25 pp bajo presupuesto de 2K tokens. La licencia es MIT y la distribución se realiza en formato GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sidecar (looped-transformer con recurrent-depth, early-exit adaptativo y supervisor metacognitivo) sobre backbone transformer `Qwen/Qwen3.5-9B` congelado |
| Parametros totales | No disponible para el conjunto completo; los sidecars suman ~68 MiB (34 MiB Loop core en FP16, 34,26 MiB supervisor en CPU L3); el núcleo Loop representa el 0,19 % de los parámetros del backbone |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la evaluación del autor usa una suite a 32K |
| Tipos de cuantizacion | GGUF; el backbone se sirve en BF16 o `Q4_K_XL` (5,6 GiB) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | MIT |
| Formato de pesos | GGUF (librería `gguf`, runtime llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un stack bicameral: el backbone Qwen3.5-9B permanece 100 % congelado y actúa como "Driver" (generación táctica del siguiente token), mientras que los sidecars actúan como "Navigator". El componente Looper implementa un núcleo de profundidad recurrente (recurrent-depth looping) inspirado en el trabajo `loopedqwen` de Jason Titus, al que se añaden bloques macro con GDN compartido y cabezas de salida temprana adaptativa (`SkipGateHead` y `HaltingHead`). El componente Pantheon v2.2, con 768 GDNHeadGates y Delphi, supervisa la trayectoria global del razonamiento: detecta callejones sin salida y bucles, redirige ramas desviadas antes de que contaminen el contexto y decide cuándo la solución ha convergido. Thanatos añade un detector de bucles repetitivos en la cola del bloque de razonamiento sin pesos adicionales.

Los datasets de post-entrenamiento y evaluación listados en la model card incluyen `allenai/Dolci-Think-SFT-Clean-v2`, `nvidia/Llama-Nemotron-Post-Training-Dataset`, `HuggingFaceTB/smoltalk2`, `EleutherAI/hendrycks_math`, `AI-MO/NuminaMath-1.5`, `openai/gsm8k`, `TIGER-Lab/AceCode-87K`, `likaixin/TACO-verified` y `allenai/ai2_arc`. Los tags indican uso de RLVR y DR-GRPO para el ajuste de los adaptadores. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con etiquetas think y control adaptativo del presupuesto de cómputo.
- Salida temprana adaptativa: el modelo decide cuándo detener el bucle recurrente según la dificultad del problema.
- Razonamiento matemático y lógico de alto nivel (GSM8K, MATH-500, AIME, BBH).
- Generación y corrección de código (MBPP, MBPP+, HumanEval+, HumanEvalFix, LiveCodeBench v6).
- Supervisión metacognitiva externa: detección de bucles y callejones sin salida, redirección de ramas y terminación de soluciones convergentes.
- Thanatos: captura de colapsos repetitivos en la cola del razonamiento.
- Compresión de KV cache (tag `kv-compression`).
- Capacidades multilingües heredadas del backbone Qwen3.5-9B.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Razonamiento matemático con presupuesto ajustado: en entornos donde el límite de tokens de pensamiento es de 2K o 4K, el stack mantiene un 73,00 % y un 83,50 % respectivamente frente al 31,75 % y 56,00 % del modelo estándar, lo que lo hace adecuado para pipelines con coste por token acotado.
- Servicio local de código en estación de trabajo: con el backbone en `Q4_K_XL` (5,6 GiB) más 34 MiB en VRAM, cabe en GPU de consumo y acelera la generación de código (MBPP+ con un 75,40 % estricto y reducción de 5,2× en la mediana de tokens).
- Evaluación automática de soluciones matemáticas: el 95,68 % en GSM8K y el 93,20 % en MATH-500 con decodificación determinista (`temp = 0.0`) permiten usarlo como verificador o generador de referencia en pipelines de evaluación.
- Agentes de razonamiento multi-paso con control de bucles: Thanatos y Pantheon detectan colapsos repetitivos y ramas improductivas, reduciendo el riesgo de doomloops en cadenas de razonamiento largas.
- Inferencia de bajo coste en CPU/GPU mixta: el supervisor reside en caché L3 de CPU (34,26 MiB) y el núcleo Loop en VRAM, lo que permite desplegar el stack en máquinas con recursos limitados sin modificar el backbone.
- Aceleración de suites de benchmark a gran escala: el autor reporta un 15,1 % menos de tiempo de pared (409,9 min frente a 482,8 min) en una suite de 400 problemas, útil para equipos que ejecutan evaluaciones repetidas.
- Razonamiento competitivo (AIME 24/25/26 con un 67,78 %): aplicable a preparación de olimpiadas o generación de problemas resueltos con trazas de razonamiento comprimidas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BF16 con `temp = 0.0` y 0-shot thinking, salvo donde se indique:

| Benchmark | qwen-3.5-9B-Bicameral | Qwen3.5-9B estándar (Q4_K_XL) |
|---|---|---|
| GSM8K | 95,68 % | No disponible |
| MATH-500 (math_verify) | 93,20 % | No disponible |
| AIME 24/25/26 | 67,78 % (64,44 % a 32K) | No disponible |
| BBH (macro, 27 subtareas) | 86,81 % (86,91 % micro; 89,41 % sin dyck_languages) | No disponible |
| MMLU-Pro | 74,88 % (9.009/12.032 estrictamente 0-shot) | No disponible |
| MBPP / MBPP+ estricto | 88,62 % / 75,40 % | No disponible |
| HumanEval+ (EvalPlus estricto) | 85,37 % | No disponible |
| HumanEvalFix | 92,68 % (0 cap hits) | No disponible |
| LiveCodeBench v6 | 49,14 % (100 % Easy, 51,92 % Medium) | No disponible |
| Suite reservada 400 problemas, 32K (Q4_K_XL) | 92,25 % | 91,25 % |
| Misma suite a 2K | 73,00 % | 31,75 % |
| Misma suite a 4K | 83,50 % | 56,00 % |
| Tokens medios generados (suite 400) | 3.194 | 5.806 |

## Requisitos de hardware

- Los sidecars ocupan ~68 MiB en total: 34 MiB en VRAM (Loop core FP16) y 34,26 MiB en caché L3 de CPU (supervisor).
- El backbone Qwen3.5-9B se sirve en BF16 (requiere GPU con VRAM suficiente para un modelo de 9B en precisión completa, no cuantificada en la información disponible) o en `Q4_K_XL` con 5,6 GiB.
- En la configuración `Q4_K_XL`, el conjunto cabe en GPU de consumo con al menos ~6 GiB de VRAM libre más el overhead de contexto.
- El autor reporta ejecuciones en `1920X + R9700` (GPU de consumo AMD) para la suite de evaluación.
- Despliegue mediante llama.cpp, en concreto el fork `Lanilen/llama.cpp` rama `polaris`, con los flags `--thanatos` y los runtimes `Lanilen/looper` y `Lanilen/pantheon`.
- Throughput y latencia: el autor reporta un 15,1 % menos de tiempo de pared en la suite de 400 problemas (409,9 min frente a 482,8 min); no se publican cifras de tokens por segundo.
- No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-3.5-9B-Bicameral | Sidecars ~68 MiB sobre Qwen3.5-9B congelado | Evalúa a 32K | 92,25 % en suite 400 a 32K; 73,00 % a 2K | MIT | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (stock) | 9B | No disponible | 91,25 % en suite 400 a 32K; 31,75 % a 2K | No disponible | Hugging Face |
| qwen-3.5-0.8B-Bicameral | Sidecars sobre Qwen3.5-0.8B | No disponible | 48,50 % en thinking (frente a 22,75 % stock), -73 % KV | MIT | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los sidecars dependen de un backbone concreto (`Qwen/Qwen3.5-9B`); no son transferibles a otros modelos sin reentrenamiento.
- El stack requiere el fork `Lanilen/llama.cpp` rama `polaris` y los runtimes `Lanilen/looper` y `Lanilen/pantheon`; no se documenta compatibilidad con otros motores de inferencia.
- El recuento de parámetros del repositorio (0,4 GB) no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Los benchmarks reportados son del autor y se han ejecutado sobre una suite reservada propia; no hay validación independiente en la información disponible.
- El modo thinking puede seguir produciendo colapsos en casos extremos, mitigados por Thanatos pero no eliminados.
- Riesgo de alucinación heredado del backbone Qwen3.5-9B; no se documentan mitigaciones específicas.
- La licencia MIT cubre los adaptadores, pero el uso del backbone Qwen3.5-9B está sujeto a la licencia de Qwen, no detallada en la información disponible.
- El soporte multilingüe está declarado pero no se cuantifica; los benchmarks son en inglés.
- No se documenta soporte de tool calling ni de modalidades no textuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lanilen/qwen-3.5-9B-Bicameral
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Hermana 0.8B: https://huggingface.co/Lanilen/qwen-3.5-0.8B-Bicameral
- Runtime Looper: https://github.com/Lanilen/looper
- Runtime Pantheon: https://github.com/Lanilen/pantheon
- Fork llama.cpp (rama `polaris`): https://github.com/Lanilen/llama.cpp/tree/polaris
- Trabajo previo `loopedqwen`: https://github.com/jasontitus/loopedqwen
