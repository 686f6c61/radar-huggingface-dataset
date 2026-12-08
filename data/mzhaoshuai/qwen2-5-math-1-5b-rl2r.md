# mzhaoshuai/Qwen2.5-Math-1.5B-RL2R

## Resumen

Qwen2.5-Math-1.5B-RL2R es un ajuste fino del modelo Qwen2.5-Math-1.5B de Alibaba, desarrollado por Shuai Zhao (mzhaoshuai) y colaboradores, que aplica aprendizaje por refuerzo para mejorar el razonamiento matematico. La tecnica empleada, RL2R (Reinforcement Learning with Reference-Based Rewards), sustituye parcialmente la verificacion binaria de respuestas por recompensas densas basadas en similitud semantica contra soluciones de referencia, lo que aporta senal de aprendizaje en problemas donde la verificacion por reglas no discrimina entre respuestas correctas e incorrectas.

El modelo parte de la arquitectura transformer densa de Qwen2.5 (1.777 millones de parametros, 1.5B nominales) y se entrena con Dr. GRPO sobre 12.000 problemas matematicos del split math_12k, reutilizando sus soluciones paso a paso como referencias. El resultado es un incremento sustancial de precision en benchmarks de matematica competitiva: la media agregada pasa del 24,2 % al 43,4 % respecto al modelo base.

Es relevante porque demuestra que recompensas de similitud semantica (BERTScore con ponderacion IDF) combinadas con verificacion binaria mejoran el razonamiento en modelos pequenos, un regimen donde el RL con recompensas puramente binarias suele colapsar por falta de senal. Su licencia Apache 2.0 y su tamano lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 1.777.088.000 (1.5B nominales) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con prompt de 1024 tokens y generacion maxima de 3072 tokens) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers (bf16 en origen) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Math-1.5B, sin modificaciones estructurales. El entrenamiento consiste en RL con Dr. GRPO: 10 epocas de prompt, tasa de aprendizaje constante de 1e-6, batch global de prompts de 128, 8 rollouts por prompt, temperatura de rollout 1.0, longitud de prompt 1024 y generacion maxima de 3072 tokens, en bf16, sin penalizacion KL y con dual clip de 3.0. Se selecciono el checkpoint del paso 480 por precision media en el conjunto de evaluacion.

La innovacion central es la funcion de recompensa: R = 1.0 · R_rule + 0.15 · Sim_ans + 0.15 · Sim_step. R_rule es la verificacion binaria de correccion con math-verify; Sim_ans y Sim_step son BERTScore ponderado por IDF (recall) a nivel de respuesta y de paso, calculado con facebook/bart-large-mnli contra la solucion de referencia, con estadisticas IDF estimadas sobre math_12k. Las recompensas se normalizan con Z_norm = 1.3. El entrenamiento se realizo con un framework basado en oat, transformers 4.57.3 y rollouts con vLLM.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con respuesta final en formato `\boxed{}`.
- Resolucion de problemas de competicion: AIME, AMC, MATH500, Minerva y OlympiadBench.
- Razonamiento multi-paso con cadenas de pensamiento largas (hasta 3072 tokens de generacion).
- Verificacion y autocorreccion implicita derivada del entrenamiento con recompensas de similitud.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No dispone de modo thinking explicito con etiquetas think ni de capacidades de vision o audio.
- Capacidad multilingue limitada al ingles.
- Uso previsto con texto crudo del problema, sin plantilla de chat.

## Casos de uso

- Resolucion automatizada de problemas de matematicas de nivel secundaria y competicion: el modelo recibe el enunciado en crudo y genera la solucion completa con respuesta en `\boxed{}`, adecuado para pipelines de correccion o generacion de soluciones.
- Generacion de datos sinteticos de razonamiento matematico: produce cadenas de solucion paso a paso que pueden usarse para destilar o aumentar datasets de entrenamiento de modelos mayores.
- Tutoria matematica automatizada en ingles: explica procedimientos y verifica resultados, con la salvedad de que debe alimentarse sin plantilla de chat.
- Evaluacion de modelos de razonamiento: sirve como baseline pequeno y reproducible en suites tipo MATH500 u OlympiadBench para comparar tecnicas de RL.
- Investigacion en aprendizaje por refuerzo: su receta RL2R es replicable y sirve para estudiar recompensas densas frente a binarias en modelos de 1.5B.
- Prototipado en hardware de consumo: su tamano permite inferencia local en GPUs de gama alta de consumo para experimentos de razonamiento sin coste de API.
- Filtrado y validacion de soluciones en plataformas educativas: puede puntuar la plausibilidad de soluciones generadas por otros sistemas comparando pasos intermedios.

## Benchmarks y rendimiento

Resultados de la model card, decodificacion greedy (temperatura 0, top-p 1), generacion maxima de 3072 tokens, prompts crudos sin plantilla de chat y extraccion con math-verify:

| Modelo | AIME 2024 (n=30) | AMC (n=83) | MATH500 (n=500) | Minerva (n=272) | OlympiadBench (n=675) | Media |
|---|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B (base) | 20.0 | 32.5 | 33.0 | 12.5 | 22.8 | 24.2 |
| Qwen2.5-Math-1.5B-RL2R | 26.7 | 54.2 | 74.8 | 22.8 | 38.4 | 43.4 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,6 GB en bf16/fp16 (pesos de 1.777 M de parametros); en cuantizacion de 8 bits unos 2 GB y en 4 bits alrededor de 1 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o L40S para despliegue con throughput alto.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, con margen amplio para la ventana de generacion de 3072 tokens.
- Opciones de despliegue: transformers (referencia oficial), vLLM (usado en los rollouts de entrenamiento), TGI (tag text-generation-inference), llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en suite matematica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B-RL2R | 1.5B | no disponible | 43.4 | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B (base) | 1.5B | no disponible | 24.2 | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B | 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible | no disponible | MIT | Hugging Face |

La comparacion directa con el modelo base es la mas solida: RL2R casi duplica la precision media. Frente a otras alternativas de 1.5B no se dispone de resultados en la misma suite bajo identicas condiciones de evaluacion.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta caracterizado.
- No debe usarse con plantilla de chat: la model card indica que se alimente el problema en crudo, lo que limita su integracion en frameworks conversacionales estandar.
- Riesgo de alucinacion en pasos intermedios: las recompensas de similitud pueden premiar soluciones formalmente parecidas a la referencia aunque el razonamiento sea incorrecto.
- Sesgos derivados del dataset math_12k, de dominio matematico y probablemente sesgado hacia problemas de competicion estadounidense y china.
- No dispone de tool calling ni de modo thinking explicito, por lo que no es adecuado como agente generalista.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre exactitud en dominios fuera de la matematica.
- El checkpoint se selecciono por precision media en la suite de evaluacion, lo que puede introducir sobreajuste a esos benchmarks concretos.
- Modelo con pocas descargas (51) y sin likes: ecosistema de validacion externa muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mzhaoshuai/Qwen2.5-Math-1.5B-RL2R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Paper RL2R: https://huggingface.co/papers/2504.09895
- Repositorio GitHub: https://github.com/mzhaoshuai/RL2R/tree/reasoning
- Paper Understanding R1-Zero-Like Training: https://arxiv.org/abs/2503.20783
- Framework oat: https://github.com/sail-sg/oat
- Modelo BERTScore usado: https://huggingface.co/facebook/bart-large-mnli
