# fish30106/qwen2.5-3b-gsm8k-lora-r16

## Resumen

`qwen2.5-3b-gsm8k-lora-r16` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario fish30106 sobre el modelo base Qwen/Qwen2.5-3B, desarrollado por Alibaba Qwen. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (29,9 millones de parametros, aproximadamente el 1 % del modelo base) que se cargan junto con los pesos congelados de Qwen2.5-3B para especializarlo en la resolucion de problemas matematicos de enunciado verbal del tipo GSM8K mediante razonamiento en cadena (chain-of-thought) zero-shot.

El problema que aborda es concreto: Qwen2.5-3B en modo zero-shot solo produce una respuesta parseable en el 47,4 % de sus salidas, aunque su exactitud bruta sea razonable. Este adaptador eleva la conformidad de formato al 99,17 % sin degradar el exact match (69,75 % fusionado frente a 69,83 % del base), de modo que las respuestas terminan siempre en el formato `#### <numero>` y son extraibles de forma automatica. Es relevante porque demuestra que un ajuste LoRA ligero y barato (34,88 minutos en una NVIDIA L4) basta para hacer utilizable un modelo de 3B en pipelines de evaluacion matematica sin necesidad de few-shot prompting.

El adaptador se publica junto a otras dos variantes del mismo entrenamiento (r=8 y QLoRA NF4), lo que permite comparar el compromiso entre tamano del adaptador, precision de cuantizacion y rendimiento en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B) con adaptador LoRA PEFT (`task_type: CAUSAL_LM`) |
| Parametros totales | 29.933.568 parametros entrenables en el adaptador (504 tensores, float32); modelo base Qwen2.5-3B no disponible en la informacion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion (heredada del modelo base Qwen2.5-3B); max sequence length de entrenamiento: 512 tokens |
| Tipos de cuantizacion | El adaptador se guarda en float32; el base en BF16. Se reportan evaluaciones del modelo fusionado cuantizado a INT8, NF4 con doble cuantizacion y FP4 |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (etiquetada como `other` con `license_name: qwen-research`) |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B, un transformer decoder-only con pesos congelados en BF16. La configuracion LoRA usa rango 16, alpha 32 y dropout 0,05, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en los 36 bloques del modelo base. El entrenamiento emplea el optimizador `adamw_torch` con tasa de aprendizaje 2e-4, schedule coseno, warmup del 3 %, batch efectivo de 16, longitud maxima de secuencia 512 y una sola epoca (436 pasos) con semilla 42. La perdida se calcula solo sobre los tokens de la solucion, no sobre el enunciado.

Los datos provienen de GSM8K (`main`): de los 7.473 problemas de entrenamiento se reservan 6.973 para entrenar y 500 para validacion; el split de test oficial (1.319 problemas) nunca se usa en entrenamiento. Cada ejemplo sigue una plantilla fija de prompt (`Question: ... Let's solve this step by step. Answer:`) seguida de la solucion trabajada del dataset terminada en `#### <numero>`, sin few-shot y sin plantilla de chat. El entrenamiento se ejecuto en una NVIDIA L4 con un pico de memoria de 13,65 GiB, 34,88 minutos de tiempo de pared a 648,0 tokens/s, perdida final de entrenamiento 0,2883 y mejor perdida de validacion 0,2795.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso sobre problemas de enunciado verbal de nivel escolar (GSM8K).
- Resolucion zero-shot de problemas matematicos con formato de respuesta consistente terminado en `#### <numero>`.
- Alta conformidad de formato: el 99,17 % de las salidas contienen una respuesta numerica extraible mediante los patrones `#### <numero>`, `\boxed{<numero>}` o "the answer is <numero>".
- Generacion conversacional segun el pipeline declarado (`text-generation`, `conversational`), aunque el adaptador no usa plantilla de chat.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion automatica de razonamiento matematico: el adaptador garantiza que la respuesta final sea extraible de forma programatica en el 99,17 % de los casos, lo que permite construir pipelines de scoring sobre GSM8K sin postprocesado heuristico fragil.
- Generacion de soluciones paso a paso para tutoria educativa: el modelo produce cadenas de razonamiento completas en ingles que pueden mostrarse a un estudiante, con la respuesta final claramente delimitada.
- Benchmarking de tecnicas de ajuste eficiente: al publicarse junto a variantes r=8 y QLoRA NF4, sirve como referencia reproducible para comparar el impacto del rango y la cuantizacion en una tarea concreta.
- Prototipado rapido en hardware modesto: el adaptador ocupa 114 MiB y se entrena en una sola L4 en menos de 35 minutos, lo que lo hace adecuado para experimentar con fine-tuning en entornos con recursos limitados.
- Generacion de datos sinteticos de problemas matematicos resueltos: puede emplearse para producir pares pregunta-solucion con formato uniforme destinados a aumentar datasets de entrenamiento.
- Despliegue en produccion de bajo coste para tareas acotadas de aritmetica verbal: fusionado y cuantizado a INT8 mantiene 69,83 % de exact match con una perplejidad de 7,76 en WikiText-2, lo que permite servirlo en GPUs de consumo con perdida minima.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre el split de test oficial de GSM8K (1.319 problemas), zero-shot, decodificacion greedy, `max_new_tokens=384`:

| Modelo | GSM8K EM | Strict `####` EM | Format compliance | WikiText-2 PPL |
|---|---|---|---|---|
| Qwen2.5-3B, 4-shot | 79,00 | 77,86 | 97,42 | 7,66 |
| Qwen2.5-3B, 0-shot | 69,83 | 18,50 | 47,38 | 7,66 |
| Este adaptador, sin fusionar (BF16) | 70,51 (930/1.319) | no medido | no medido | no medido |
| Este adaptador, fusionado (BF16) | 69,75 (920/1.319) | 69,75 | 99,17 | 7,70 |

Cuantizacion post-entrenamiento del modelo fusionado con bitsandbytes:

| Cuantizacion | GSM8K EM | WikiText-2 PPL |
|---|---|---|
| INT8 (`llm_int8_threshold=6.0`) | 69,83 | 7,76 |
| NF4 con doble cuantizacion | 63,15 | 8,13 |
| FP4 | 55,72 | 9,54 |

Comparativa de las tres variantes del mismo entrenamiento:

| Adaptador | Pesos base en entrenamiento | r | GSM8K EM | Tamano |
|---|---|---|---|---|
| `qwen2.5-3b-gsm8k-lora-r16` (este) | BF16 | 16 | 69,75 fusionado / 70,51 sin fusionar | 114 MiB |
| `qwen2.5-3b-gsm8k-lora-r8` | BF16 | 8 | 70,05 fusionado | 57 MiB |
| `qwen2.5-3b-gsm8k-qlora-nf4-r16` | NF4 4-bit | 16 | 68,01 sin fusionar | 114 MiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo requiere 114 MiB adicionales; el modelo base Qwen2.5-3B en BF16 necesita aproximadamente 6-7 GB, y en cuantizacion de 4 bits alrededor de 2-3 GB (estimacion, no declarada en la model card).
- GPU recomendadas: NVIDIA L4 es la GPU usada para el entrenamiento (pico de 13,65 GiB). Para inferencia, cualquier GPU con al menos 8 GB de VRAM en BF16 o 4 GB en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, incluso en BF16 con margen.
- Opciones de despliegue: `transformers>=4.56` junto con `peft` y `accelerate` para cargar el adaptador; el modelo fusionado puede servirse con vLLM, TGI o llama.cpp tras conversion a GGUF (no documentado por el autor).
- Latencia y throughput: no se reportan cifras de inferencia; solo se documenta el throughput de entrenamiento (648,0 tokens/s en L4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-3B) | 29,9 M en adaptador + 3B base | no disponible | 69,75-70,51 | qwen-research | Hugging Face |
| Qwen2.5-3B (4-shot) | 3B | no disponible | 79,00 | qwen-research | Hugging Face |
| `qwen2.5-3b-gsm8k-lora-r8` | 14,9 M en adaptador (aprox.) + 3B base | no disponible | 70,05 | qwen-research | Hugging Face |
| `qwen2.5-3b-gsm8k-qlora-nf4-r16` | 29,9 M en adaptador + 3B base | no disponible | 68,01 | qwen-research | Hugging Face |

La comparacion con otros modelos de la misma categoria (por ejemplo, adaptadores GSM8K sobre Llama o Mistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora la exactitud bruta del modelo base en zero-shot: el cambio de EM va de -0,08 pp (fusionado) a +0,68 pp (sin fusionar). Su aportacion principal es la conformidad de formato, no la precision matematica.
- Sigue estando 8,49-9,25 pp por debajo del modelo base con cuatro ejemplos resueltos en el prompt (79,00 %), por lo que el few-shot sigue siendo competitivo si el coste de tokens no es un problema.
- Entrenado exclusivamente sobre GSM8K en ingles; no se documenta generalizacion a otros dominios matematicos ni a otros idiomas.
- La cuantizacion agresiva degrada notablemente el rendimiento: NF4 baja a 63,15 % y FP4 a 55,72 % de EM, frente a 69,83 % en INT8.
- Riesgo de alucinacion en los pasos intermedios del razonamiento: el modelo puede producir cadenas plausibles con errores aritmeticos que conduzcan a una respuesta final incorrecta.
- Licencia `qwen-research`: restricciones para uso comercial derivadas del modelo base; es necesario revisar los terminos del LICENSE de Qwen2.5-3B antes de desplegar en produccion.
- El autor declara que todos los numeros se midieron con `transformers` 5.24.0, `peft` 0.22.0 y `accelerate` 1.16.0; otras versiones no fueron probadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y los resultados de benchmarks no estan verificados por un tercero.
- No se documenta soporte de tool calling, agentes ni plantilla de chat, lo que limita su uso en aplicaciones conversacionales complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fish30106/qwen2.5-3b-gsm8k-lora-r16
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Paper Qwen2.5 (arXiv:2412.15115): https://arxiv.org/abs/2412.15115
- Paper GSM8K (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
