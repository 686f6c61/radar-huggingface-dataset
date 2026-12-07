# mzhaoshuai/Qwen3-8B-RL2R

## Resumen

Qwen3-8B-RL2R es un ajuste fino del modelo Qwen3-8B de Alibaba, desarrollado por Shuai Zhao (mzhaoshuai) y colaboradores, que aplica aprendizaje por refuerzo para mejorar el razonamiento matemático. El modelo parte de la base densa de 8.190.735.360 parámetros de Qwen3-8B y se entrena con RL2R (Reinforcement Learning with Reference-Based Rewards), una variante de RL estilo R1-Zero que combina verificación binaria de la respuesta con recompensas de similitud semántica respecto a soluciones de referencia.

La innovación principal es que, además de la recompensa por acierto exacto (`R_rule`), el entrenamiento añade dos señales densas: similitud a nivel de respuesta (`Sim_ans`) y a nivel de paso (`Sim_step`), calculadas con BERTScore ponderado por IDF contra soluciones sintetizadas. Esto proporciona gradiente de aprendizaje en problemas donde la verificación basada en reglas no ofrece señal, algo habitual en matemáticas de competición.

El resultado es un incremento notable en precisión bajo decodificación greedy: la media en cinco benchmarks matemáticos pasa del 20,2 % del Qwen3-8B base al 60,9 %. Es relevante para quienes necesitan un modelo de razonamiento matemático de 8B parámetros con licencia Apache-2.0 y despliegue sencillo en infraestructura convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (contexto usado en entrenamiento); el modelo base Qwen3-8B soporta ventanas mayores, pero la ficha del ajuste no las garantiza |
| Tipos de cuantizacion | no disponible en la model card (los pesos safetensors en bf16 son compatibles con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 16,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8,19 mil millones de parametros, heredado de Qwen3-8B. El ajuste se realiza con Dr. GRPO (una variante de GRPO con normalizacion de ventaja modificada), 1 epoca interna por lote de rollouts, doble clipping de 3,0 y sin penalizacion KL. Los hiperparametros clave son: 10 epocas de prompt, learning rate constante de 1e-6 con AdamW, batch global de prompts de 128, 8 rollouts por prompt, temperatura de rollout de 1,0, longitud de prompt de 1024, generacion maxima de 3072 tokens y contexto de 4096, todo en bf16.

El dataset de entrenamiento son 8.523 problemas de MATH de niveles de dificultad 3 a 5, sin soluciones paso a paso. Las soluciones de referencia se sintetizaron una vez por problema con `gpt-5.4` y solo se conservaron aquellas cuyo resultado final coincidia con la verdad de referencia bajo el grader de equivalencia usado en entrenamiento. La funcion de recompensa es `R = 1.0 · R_rule + 0.3 · Sim_ans + 0.3 · Sim_step`, donde `R_rule` es verificacion binaria con `math-verify` y `Sim_ans`/`Sim_step` son BERTScore ponderado por IDF (recall) contra la solucion de referencia, calculado con `facebook/bart-large-mnli`. Las recompensas se usan sin normalizar (`Z_norm = 1`). El checkpoint final (paso 540) se selecciono por precision media en el conjunto de evaluacion. El framework de entrenamiento esta basado en `oat` y usa vLLM para los rollouts (transformers 4.57.3).

## Capacidades

- Razonamiento matematico paso a paso con formato de respuesta final en `\boxed{}`.
- Resolucion de problemas de competicion (AIME, AMC, OlympiadBench, Minerva, MATH500).
- Generacion de texto conversacional en formato ChatML de Qwen3 (sin mensaje de sistema).
- Razonamiento multi-paso con cadenas de pensamiento largas (hasta 3072 tokens de generacion).
- Capacidad de muestreo multiple para pass@k (hasta pass@16 reportado).
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes: no documentado en la model card.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Tutoria matematica automatizada: el modelo genera soluciones paso a paso con justificacion detallada, adecuado para plataformas educativas que necesitan explicaciones verificables en problemas de algebra y competicion.
- Generacion de datasets sinteticos de razonamiento: su capacidad de producir cadenas de pensamiento largas y correctas lo hace util para destilar razonamiento matematico en modelos mas pequenos.
- Evaluacion y benchmark de pipelines de RL: sirve como referencia reproducible para comparar tecnicas de reward shaping en entrenamiento por refuerzo.
- Verificacion asistida de soluciones: dado un problema y una solucion candidata, el modelo puede razonar sobre la correccion y producir una respuesta final en `\boxed{}` que se compara programaticamente.
- Investigacion en razonamiento: base para experimentos de pass@k y analisis de diversidad de soluciones gracias a su entrenamiento con 8 rollouts por prompt.
- Preprocesamiento en pipelines de QA cientifico: resolucion de subproblemas matematicos intermedios dentro de flujos mas amplios, con decodificacion greedy determinista.

## Benchmarks y rendimiento

Precision (%) bajo decodificacion greedy (temperatura 0, top-p 1), generacion maxima de 3072 tokens, formato de prompt Qwen3 usado en entrenamiento y extraccion con `math-verify`:

| Modelo | AIME 2024 (n=30) | AMC (n=83) | MATH500 (n=500) | Minerva (n=272) | OlympiadBench (n=675) | Media |
|---|---|---|---|---|---|---|
| Qwen3-8B (base) | 1,0 | 16,9 | 50,3 | 17,8 | 15,1 | 20,2 |
| Qwen3-8B-RL2R | 30,0 | 79,5 | 91,2 | 42,3 | 61,3 | 60,9 |

Pass@k con 16 muestras por problema a temperatura 0,6:

| Metrica | AIME 2024 | AMC | MATH500 | Minerva | OlympiadBench | Media |
|---|---|---|---|---|---|---|
| pass@4 | 56,6 | 85,0 | 94,8 | 50,1 | 72,2 | 71,7 |
| pass@8 | 64,0 | 87,9 | 96,0 | 53,6 | 75,4 | 75,4 |
| pass@16 | 70,0 | 90,4 | 97,0 | 57,0 | 77,8 | 78,4 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: unos 8-9 GB de pesos; a 4 bits: unos 4-5 GB, aunque la model card no valida explicitamente variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto completo de 4096 tokens.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con margen ajustado; en RTX 3090 (24 GB) tambien; en GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: transformers (referencia oficial), vLLM (usado en entrenamiento para rollouts), TGI (el repo declara compatibilidad con text-generation-inference y endpoints_compatible); llama.cpp/Ollama no estan documentados en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo denso de 8B, el throughput dependera del backend y del hardware, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento matematico (media reportada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-RL2R | 8,19B | 4096 (entrenamiento) | 60,9 % (greedy) | Apache-2.0 | Hugging Face |
| Qwen3-8B (base) | 8,19B | no disponible en esta ficha | 20,2 % (greedy) | Apache-2.0 | Hugging Face |
| Alternativas RL de 7-8B (p. ej. DeepSeek-R1-Distill-Qwen-7B) | ~7B | no disponible | no disponible en la informacion proporcionada | MIT (segun su propia ficha) | Hugging Face |

La comparacion directa con otros ajustes RL de tamano similar no puede completarse con los datos disponibles; solo se dispone de la comparacion con el modelo base proporcionada por el autor.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta validado y probablemente sea inferior.
- Especializado en matematicas de competicion; su rendimiento en tareas generales de lenguaje, codigo o dialogo abierto puede degradarse respecto al Qwen3-8B base.
- Riesgo de alucinacion en problemas fuera de la distribucion de MATH niveles 3-5; las soluciones de referencia usadas en entrenamiento fueron sintetizadas por un modelo, lo que puede introducir sesgos en el estilo de razonamiento.
- El contexto de entrenamiento es de 4096 tokens; usarlo con ventanas mayores no esta garantizado y puede degradar la calidad.
- La respuesta final se espera en formato `\boxed{}`; en produccion es necesario parsear ese formato o el rendimiento de extraccion puede caer.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios terminos que conviene revisar.
- No hay datos publicados sobre sesgos sociales, toxicidad o robustez adversarial; se recomienda evaluacion propia antes de desplegar en produccion.
- El checkpoint se selecciono por precision media en el conjunto de evaluacion, lo que puede introducir un ligero sesgo de seleccion hacia esos benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzhaoshuai/Qwen3-8B-RL2R
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper (arXiv 2504.09895): https://huggingface.co/papers/2504.09895
- Repositorio GitHub (rama reasoning): https://github.com/mzhaoshuai/RL2R/tree/reasoning
- Framework de entrenamiento `oat`: https://github.com/sail-sg/oat
- Modelo BERTScore usado: https://huggingface.co/facebook/bart-large-mnli
