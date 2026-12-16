# Lanilen/qwen-3.5-9B-Bicameral

## Resumen

`qwen-3.5-9B-Bicameral` es un par de adaptadores sidecar ligeros (no un modelo completo) publicados por Lanilen para el backbone congelado `Qwen/Qwen3.5-9B`. El paquete combina un nucleo recurrente de profundidad variable (`Looper`) con un supervisor metacognitivo externo (`Pantheon v2.2` + `Delphi` + `Thanatos`), y se distribuye en formato GGUF para su uso con llama.cpp. No se modifican ni redistribuyen los pesos base: el usuario carga un checkpoint estandar de Qwen3.5-9B (BF16 o `Q4_K_XL` de 5,6 GiB) y acopla los sidecars en tiempo de inferencia.

El objetivo no es mejorar el conocimiento del modelo base, sino su eficiencia en modo de razonamiento: el Qwen3.5-9B original consume entre 6.000 y 10.000 tokens de pensamiento en problemas que podria resolver con mucho menos, y colapsa cuando se le imponen presupuestos de 2K o 4K tokens. Los sidecars activos ocupan unos 68 MiB en total (34 MiB en VRAM para el nucleo FP16, equivalente al 0,19% de los parametros del backbone, y 34,26 MiB en cache L3 de CPU para el supervisor).

Es relevante porque propone una via de adaptacion sin reentrenamiento de pesos: decodificacion adaptativa con salida temprana, compresion de KV y un detector de bucles degenerados (`Thanatos`) que actua solo en inferencia. La licencia es MIT y el repo ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores sidecar: nucleo recurrente de profundidad variable (looped-transformer) + supervisor metacognitivo externo (Pantheon/Delphi) |
| Parametros totales | No disponible (los sidecars suman ~68 MiB en runtime; el backbone Qwen3.5-9B no se incluye en el repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor evalua con ventanas de hasta 32K) |
| Tipos de cuantizacion | GGUF; el autor recomienda `Q4_K_XL` (5,6 GiB) para servicio local y BF16 para paridad de precision |
| Idiomas soportados | Ingles y multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (sidecars); el backbone se carga aparte en BF16 o cuantizado |

## Arquitectura y entrenamiento

La arquitectura es un transformer congelado al que se le acoplan dos capas externas. La primera es un adaptador de profundidad recurrente (`Looper`, inspirado en el trabajo `loopedqwen` de Jason Titus) que anade un nucleo compartido de bloques macro con compuertas GDN para salida temprana adaptativa (`SkipGateHead` y `HaltingHead`). La segunda es un supervisor metacognitivo (`Pantheon v2.2`, con 768 `GDNHeadGates` y el modulo `Delphi`) que observa la trayectoria de generacion, detecta callejones sin salida y bucles, y decide cuando cortar. `Thanatos` es un detector de bucles degenerados al final de la generacion, sin pesos, que actua dentro de las etiquetas think.

El entrenamiento de los adaptadores emplea un conjunto de datasets de post-entrenamiento y razonamiento: `allenai/Dolci-Think-SFT-Clean-v2`, `nvidia/Llama-Nemotron-Post-Training-Dataset`, `HuggingFaceTB/smoltalk2`, `EleutherAI/hendrycks_math`, `AI-MO/NuminaMath-1.5`, `openai/gsm8k`, `TIGER-Lab/AceCode-87K`, `likaixin/TACO-verified` y `allenai/ai2_arc`. Los tags indican uso de RLVR y `dr-grpo` (GRPO con recompensa verificable). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en modo think con presupuestos de tokens ajustables.
- Salida temprana adaptativa: el nucleo recurrente decide cuantas iteraciones de profundidad aplicar segun la dificultad del paso.
- Compresion de KV y gestion de contexto largo (el autor evalua ventanas de 32K).
- Deteccion y corte de bucles degenerados en la fase de pensamiento mediante `Thanatos`.
- Razonamiento matematico, logico y de codigo heredado del backbone Qwen3.5-9B.
- Soporte multilingue segun la model card (ingles y multilingue).
- Integracion con llama.cpp mediante una rama especifica (`polaris`).
- No se documenta soporte explicito de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Servicio de razonamiento con presupuesto estricto de tokens: en entornos donde el coste por consulta esta limitado a 2K o 4K tokens de pensamiento, el stack mantiene el rendimiento donde el modelo base colapsa (el autor reporta +41,25 pp a 2K y +27,50 pp a 4K en su suite de 400 problemas).
- Atencion al cliente y asistentes multi-turno: la reduccion del 45% en tokens generados y la compresion de KV permiten sostener conversaciones largas con menor coste de memoria y latencia.
- Generacion de codigo en pipelines de CI/CD: el modelo mantiene buen rendimiento en MBPP, HumanEval+ y HumanEvalFix, y el corte de bucles evita generaciones degeneradas en produccion.
- Evaluacion de modelos y benchmarking: util para investigadores que quieran medir el efecto de la profundidad recurrente y la salida temprana sobre un backbone congelado sin reentrenar pesos.
- Despliegue local en hardware consumer: al cargar el backbone en `Q4_K_XL` (5,6 GiB) y los sidecars en ~68 MiB, es viable en GPU de gama alta consumer.
- Tutorizacion matematica con respuestas mas concisas: la reduccion de la mediana de tokens en MATH-500 (2,2x mas corta) produce explicaciones mas directas sin perder exactitud.
- Investigacion sobre arquitecturas bicamerales y supervisores metacognitivos: el codigo de `looper` y `pantheon` esta disponible para extender el enfoque a otros backbones.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre BF16 con temperatura 0,0 y 0-shot think (21.333 items en nueve leaderboards oficiales):

| Benchmark | Resultado |
|---|---|
| GSM8K | 95,68% |
| MATH-500 (math_verify oficial) | 93,20% |
| AIME 24/25/26 | 67,78% (64,44% a 32K) |
| BBH (macro, 27 subtareas) | 86,81% (86,91% micro en 6.511 items) |
| MMLU-Pro | 74,88% (9.009 / 12.032 estrictamente 0-shot) |
| MBPP / MBPP+ estricto | 88,62% / 75,40% |
| HumanEval+ (EvalPlus estricto) | 85,37% |
| HumanEvalFix | 92,68% (0 cortes por limite) |
| LiveCodeBench v6 | 49,14% (100% Easy, 51,92% Medium) |

Comparacion frente al Qwen3.5-9B base en `Q4_K_XL` sobre la suite reservada de 400 problemas a 32K:

| Metrica | Bicameral | Stock Q4_K_XL |
|---|---|---|
| Precision global | 92,25% | 91,25% |
| Tokens generados (media) | 3.194 | 5.806 |
| Precision a presupuesto 2K | 73,00% | 31,75% |
| Precision a presupuesto 4K | 83,50% | 56,00% |
| Tiempo total (400 problemas) | 409,9 min | 482,8 min |

El autor reporta +6,0 pp en MBPP+ y una reduccion del 45,0% en tokens generados (mediana 2,2x mas corta en MATH-500 y 5,2x en MBPP+). Estos datos proceden de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM: los sidecars ocupan ~34 MiB en VRAM (nucleo FP16) y ~34,26 MiB en cache L3 de CPU (supervisor). El backbone Qwen3.5-9B requiere aparte ~5,6 GiB en `Q4_K_XL` o ~18 GiB en BF16.
- GPU recomendadas: el autor reporta pruebas en `1920X + R9700`. Para el backbone en cuantizacion 4-bit, una RTX 4090 (24 GB) o superior es suficiente; en BF16 se recomienda A100 40/80 GB o H100.
- Cabe en GPU consumer: si, con el backbone en `Q4_K_XL` y los sidecars en CPU/VRAM.
- Despliegue: llama.cpp mediante la rama `Lanilen/llama.cpp` (`polaris`); los repos `Lanilen/looper` y `Lanilen/pantheon` contienen los runtimes. No se documenta soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: el autor reporta una mejora del 15,1% en tiempo total de pared en su suite de 400 problemas (409,9 min frente a 482,8 min). No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen-3.5-9B-Bicameral | Sidecars ~68 MiB sobre backbone 9B | No disponible (evaluado a 32K) | MIT | GGUF + repos GitHub | Adaptacion sin reentrenar pesos; foco en eficiencia de razonamiento |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la informacion | Hugging Face | Modelo base congelado sobre el que se aplica el stack |
| qwen-3.5-0.8B-Bicameral | Sidecars sobre backbone 0.8B | No disponible | MIT | Hugging Face | Version hermana del mismo autor; corrige colapso de razonamiento en modelo pequeno |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- El modelo base Qwen3.5-9B no se distribuye en este repo: hay que obtenerlo por separado y respetar su licencia.
- El soporte depende de una rama no oficial de llama.cpp (`polaris`), lo que puede complicar el mantenimiento y la actualizacion.
- No se documenta soporte de tool calling, vision ni audio; no asumir estas capacidades.
- El idioma principal es el ingles; el rendimiento en espanol no esta cuantificado.
- El supervisor metacognitivo y el detector de bucles pueden introducir heuristicas que afecten a casos limite; conviene validar en el dominio de produccion.
- Riesgo de alucinacion heredado del backbone; la reduccion de tokens de pensamiento podria incrementar ese riesgo en tareas muy complejas.
- La licencia MIT cubre los sidecars; verificar la licencia del backbone antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Lanilen/qwen-3.5-9B-Bicameral
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version hermana 0.8B: https://huggingface.co/Lanilen/qwen-3.5-0.8B-Bicameral
- Repo Looper: https://github.com/Lanilen/looper
- Repo Pantheon: https://github.com/Lanilen/pantheon
- Rama llama.cpp (polaris): https://github.com/Lanilen/llama.cpp/tree/polaris
- Proyecto loopedqwen (base del nucleo recurrente): https://github.com/jasontitus/loopedqwen
