# mzhaoshuai/Qwen2-Math-7B-RL2R

## Resumen

Qwen2-Math-7B-RL2R es un ajuste fino del modelo Qwen2.5-Math-7B de Alibaba (7.615.616.512 parametros) desarrollado por Shuai Zhao (mzhaoshuai) mediante aprendizaje por refuerzo con recompensas basadas en referencias (RL2R). El modelo parte de un transformer decoder-only denso especializado en matematicas y aplica un entrenamiento estilo R1-Zero en el que, ademas de la verificacion binaria de la respuesta final, se premia la similitud semantica con soluciones de referencia sintetizadas. El objetivo es resolver el problema del escaso senal de aprendizaje cuando la verificacion basada en reglas falla en problemas dificiles.

La innovacion principal es la funcion de recompensa: combina la correccion binaria con BERTScore ponderado por IDF a nivel de respuesta y de paso intermedio, lo que proporciona retroalimentacion densa en problemas donde el modelo nunca acierta y por tanto no recibiria gradiente con un esquema puramente binario. El resultado es una mejora sustancial en benchmarks de razonamiento matematico de competicion, con un promedio de 51.8% frente al 26.5% del modelo base.

Es relevante para investigadores interesados en RL para razonamiento (RLVR), en tecnicas de recompensa densa y en la reproducibilidad de pipelines R1-Zero sobre modelos matematicos de 7B. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo esta disenado exclusivamente para matematicas y no incorpora plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento); generacion maxima 3072 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | no disponible (entrenado sobre problemas matematicos, predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 (transformer decoder-only con RoPE, RMSNorm y atencion con GQA) del checkpoint Qwen2.5-Math-7B. Sobre esa base se aplica RL con el algoritmo Dr. GRPO, con 1 epoca interna por lote de rollouts, dual clip 3.0, sin penalizacion KL, learning rate constante de 1e-6, batch global de 128 prompts, 8 rollouts por prompt y temperatura 1.0. El entrenamiento se realizo en bf16 con el framework basado en oat y rollouts generados con vLLM.

Los datos de entrenamiento son 8.523 problemas matematicos de niveles 3 a 5 de dificultad (subconjunto del split `math_12k` de "Understanding R1-Zero-Like Training"), que omiten soluciones paso a paso. Para cada problema se sintetizo una solucion de referencia con `gpt-5.4`, retenida solo si su respuesta final coincidia con la verdad de referencia bajo el grader de equivalencia. La recompensa es `R = 1.0·R_rule + 0.3·Sim_ans + 0.3·Sim_step`, donde `R_rule` es verificacion binaria con `math-verify` y `Sim_ans`/`Sim_step` son BERTScore (recall) ponderado por IDF a nivel de respuesta y de paso, calculado con `facebook/bart-large-mnli`; las recompensas se normalizan con `Z_norm = 1.6`. El checkpoint final (paso 690) se selecciono por precision media en el conjunto de evaluacion. Se entrenaron 12 epocas de prompts.

## Capacidades

- Razonamiento matematico de competicion: resolucion de problemas de AIME, AMC, MATH500, Minerva y OlympiadBench con cadena de razonamiento y respuesta final en `\boxed{}`.
- Generacion de soluciones paso a paso con razonamiento extendido (hasta 3072 tokens de generacion).
- Verificacion y extraccion de respuestas mediante `math-verify` en el pipeline de evaluacion.
- No soporta tool calling ni function calling de forma nativa (no se menciona en la model card).
- No esta disenado para uso agentico ni multi-step con herramientas.
- Capacidades multilingues no documentadas; el entrenamiento se realizo sobre problemas en ingles.
- No dispone de modo thinking explicito con etiquetas think; el razonamiento es texto plano seguido de la respuesta en `\boxed{}`.
- Sin capacidades de vision ni audio.

## Casos de uso

- Evaluacion de tecnicas de RLVR: sirve como referencia reproducible para comparar recompensas binarias frente a recompensas densas basadas en referencias en tareas de razonamiento.
- Generacion de soluciones para problemas de olimpiada matematica: el modelo produce cadenas de razonamiento largas y respuestas verificables en `\boxed{}`, adecuado para pipelines de correccion automatica con `math-verify`.
- Destilacion de datos de razonamiento: sus salidas pueden usarse para generar trazas de solucion de alta calidad sobre problemas de nivel MATH 3-5, utiles para entrenar modelos menores.
- Investigacion en recompensas semanticas: el codigo y los checkpoints permiten reproducir el esquema BERTScore ponderado por IDF y estudiar su efecto en el aprendizaje.
- Benchmarking de modelos matematicos: al estar evaluado en cinco suites estandar con protocolo documentado (greedy, 3072 tokens, sin plantilla de chat), sirve como baseline en comparativas.
- Fine-tuning posterior sobre dominios cientificos: al ser un modelo de 7B con licencia Apache 2.0, puede adaptarse a fisica, quimica o ingenieria con recursos moderados.
- Analisis de robustez de verificadores: permite estudiar como se comporta el modelo cuando el grader de respuestas es ruidoso o cuando la solucion de referencia es incorrecta.

## Benchmarks y rendimiento

Precision (%) con decodificacion greedy (temperatura 0, top-p 1), generacion maxima de 3072 tokens, prompts sin plantilla de chat y extraccion con `math-verify`.

| Modelo | AIME 2024 (n=30) | AMC (n=83) | MATH500 (n=500) | Minerva (n=272) | OlympiadBench (n=675) | Media |
|---|---|---|---|---|---|---|
| Qwen2.5-Math-7B (base) | 16.7 | 38.6 | 50.6 | 9.9 | 16.6 | 26.5 |
| Qwen2-Math-7B-RL2R (este modelo) | 43.3 | 60.2 | 80.6 | 30.5 | 44.4 | 51.8 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15-16 GB solo para pesos, mas KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, cabe en GPUs consumer de 8-12 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para bf16 en contexto completo; RTX 4070 Ti / 4080 (16 GB) viables en 8 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 con bf16 y en GPUs de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (referencia oficial), vLLM (usado para rollouts en entrenamiento), llama.cpp y Ollama mediante conversion a GGUF, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; con generacion de hasta 3072 tokens por problema, la latencia por consulta es alta en comparacion con modelos de respuesta corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en suite matematica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2-Math-7B-RL2R | 7.6B | 4096 | 51.8 | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B (base) | 7.6B | 4096 | 26.5 | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7.6B | 32768 (segun model card publica) | no disponible en esta informacion | MIT (segun model card publica) | Hugging Face |

La comparacion con DeepSeek-R1-Distill-Qwen-7B no incluye cifras porque no se han proporcionado resultados de benchmarks de ese modelo en la informacion disponible; se incluye solo como referencia de categoria (7B con razonamiento estilo R1-Zero).

## Limitaciones y advertencias

- Entrenado exclusivamente para matematicas: no es un modelo de proposito general y su rendimiento en conversacion, codigo o tareas abiertas no esta documentado.
- No usa plantilla de chat: alimentar el modelo con formato conversacional puede degradar la calidad; debe recibir el problema en texto plano.
- Riesgo de alucinacion en pasos intermedios: aunque la respuesta final sea verificable, las cadenas de razonamiento pueden contener pasos incorrectos que no se detectan con la verificacion binaria.
- Dependencia de soluciones de referencia sintetizadas con `gpt-5.4`: si esas referencias contienen errores o sesgos, la recompensa densa puede reforzar razonamientos incorrectos.
- Contexto limitado a 4096 tokens y generacion a 3072: problemas muy largos pueden truncarse.
- Idiomas no documentados; probable sesgo hacia el ingles en problemas matematicos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Math-7B tambien debe cumplir su propia licencia (Apache 2.0).
- Solo 31 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado, sin garantias de mantenimiento.
- Los benchmarks se midieron con `math-verify` y sin plantilla de chat; reproducir las cifras requiere el mismo protocolo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzhaoshuai/Qwen2-Math-7B-RL2R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B
- Paper RL2R: https://huggingface.co/papers/2504.09895 (arXiv:2504.09895)
- Paper "Understanding R1-Zero-Like Training": https://arxiv.org/abs/2503.20783
- Repositorio GitHub: https://github.com/mzhaoshuai/RL2R/tree/reasoning
- Framework oat: https://github.com/sail-sg/oat
- Modelo BERTScore usado: https://huggingface.co/facebook/bart-large-mnli
