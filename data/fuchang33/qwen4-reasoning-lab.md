# fuchang33/qwen4-reasoning-lab

## Resumen

Qwen4 Reasoning Lab es un espacio de trabajo en Hugging Face creado por el usuario `fuchang33` y vinculado al repositorio de GitHub `github.com/cwRising/qwen4-reasoning-lab`. Su proposito es entrenar y publicar dos adaptadores LoRA sobre el modelo base `Qwen/Qwen4-35B-A3B`: uno mediante SFT con las propias respuestas verificadas del modelo y otro mediante GRPO asincrono con recompensas verificables por programa (right-or-wrong rewards). En el momento de redactar esta ficha el repositorio no contiene pesos publicados (tamano de 0.0 GB) y la model card indica explicitamente que, hasta que las LoRA esten disponibles, debe usarse el modelo base.

El objeto de investigacion es determinar cuanto incrementa la precision el modo de razonamiento explicito (thinking) frente a la respuesta directa en Qwen4-35B-A3B, y si esa mejora puede destilarse en las respuestas directas mediante recompensas verificables automaticamente. La relevancia actual reside en que proponen una metodologia reproducible (codigo, checks y plan disponibles en GitHub) y publican las evaluaciones paritarias problema a problema en el dataset `fuchang33/qwen4-reasoning-lab-evals`.

La informacion publicada es fundamentalmente experimental: no hay fichas de pesos descargables, ni especificaciones tecnicas propias del adaptador, ni benchmarks del modelo entrenado. Todo lo que sigue distingue de forma explicita los datos del espacio experimental de los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Qwen/Qwen4-35B-A3B; arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35 mil millones totales, 3 mil millones activos, segun la nomenclatura) |
| Parametros activos | Aproximadamente 3B en el modelo base (inferido de la nomenclatura A3B); no disponible para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en el espacio; el checkpoint del modelo base usado para la evaluacion es FP8 (`Qwen/Qwen4-35B-A3B-FP8`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; 0.0 GB) |

## Arquitectura y entrenamiento

El proyecto no define una arquitectura nueva, sino que aplica tecnicas de adaptacion de bajo rango (LoRA) sobre el modelo base `Qwen/Qwen4-35B-A3B`. Se planean dos adaptadores: uno entrenado mediante SFT (supervised fine-tuning) sobre respuestas del propio modelo verificadas como correctas, y otro entrenado con GRPO (Group Relative Policy Optimization) asincrono usando recompensas verificables por programa, es decir, penalizacion o recompensa binaria correcto/incorrecto comprobable de forma automatica en tareas con respuesta unica.

La evaluacion de referencia se ha realizado con el modelo base sin modificar, en su checkpoint FP8, sobre un A100-SXM4-80GB, con los primeros 50 problemas de cada conjunto de test oficial (GSM8K, MATH-500, ARC-Challenge y LogiQA), comparando dos modos: thinking (razonamiento previo a la respuesta) y direct (respuesta sin razonamiento). La comparacion pareada resultado a resultado esta publicada en el dataset de evaluacion asociado. El siguiente paso declarado es ejecutar la evaluacion completa sobre los 3.642 problemas. No se detallan hiperparametros, rangos de LoRA, ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento aritmetico y logico en el modelo base (las capacidades del adaptador no estan verificadas ni publicadas).
- Resolucion de problemas matematicos (GSM8K, MATH-500) y de razonamiento comun y logico (ARC-Challenge, LogiQA) segun los conjuntos de evaluacion declarados.
- Modo de razonamiento explicito ("thinking") frente a respuesta directa, segun la model card.
- Entrenamiento y evaluacion con recompensas verificables por programa (verifiable rewards) y GRPO.
- Soporte de tool calling, function calling, agentes, vision, audio o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilinguismo: solo se declara ingles; no se documentan otras lenguas.

## Casos de uso

- Investigacion sobre razonamiento explicito frente a respuesta directa: el proyecto proporciona exactamente el andamiaje (dataset de evaluaciones, script de comparacion pareada) para medir la brecha de precision y el coste en tokens entre ambos modos en un modelo de 35B totales y 3B activos.
- Destilacion de razonamiento en respuestas directas: los adaptadores SFT y GRPO buscan inducir en las respuestas directas la precision alcanzada en modo thinking, util para servicios que no pueden permitirse el coste de generar cadenas de razonamiento largas.
- Benchmarking reproducible de modelos Qwen4: la metodologia con 50 problemas por conjunto y comparacion exacta McNemar permite a otros grupos replicar el analisis antes de escalar a los 3.642 problemas.
- Entrenamiento con RL de recompensas verificables en entornos academicos o de bajo presupuesto: el uso de LoRA sobre un modelo de 35B-A3B permite experimentar con GRPO en una unica A100-SXM4-80GB en formato FP8, sin reentrenar pesos completos.
- Evaluacion de coste en tokens en produccion: los datos de tokens por respuesta (por ejemplo, 290 frente a 238 en GSM8K, y 951 frente a 578 en MATH-500) sirven para estimar el ahorro energetico y economico de forzar respuestas directas cuando el modo thinking no aporta ventaja estadisticamente significativa.
- Analisis de fiabilidad de evaluaciones de razonamiento: la publicacion de cada respuesta y su puntuacion permite auditar precision, errores tipicos y diferencias entre dominios matematicos y logicos.

## Benchmarks y rendimiento

Resultados del modelo base `Qwen/Qwen4-35B-A3B-FP8` sin adaptador, primeros 50 problemas de cada conjunto oficial (evaluacion del 2026-12-24, A100-SXM4-80GB). Cada modo se evalua con el mismo conjunto de problemas:

| Benchmark | Problemas | Thinking | Tokens (thinking) | Direct | Tokens (direct) |
|---|---:|---:|---:|---:|---:|
| GSM8K | 50 | 96,0% | 290 | 100,0% | 238 |
| MATH-500 | 50 | 98,0% | 951 | 96,0% | 578 |
| ARC-Challenge | 50 | 100,0% | 233 | 100,0% | 148 |
| LogiQA | 50 | 86,0% | 1.114 | 76,0% | 989 |

Agregado sobre los 200 problemas: el modo thinking mejora a direct en +2,0 puntos porcentuales, con intervalo de confianza al 95% de -2,0 a +6,0 y prueba exacta de McNemar con p = 0,454, por lo que la diferencia no es estadisticamente significativa con la muestra actual. No se publican resultados de los adaptadores LoRA porque aun no estan entrenados ni disponibles.

## Requisitos de hardware

- Evaluaciones realizadas en una unica A100-SXM4-80GB con el checkpoint FP8 del modelo base.
- VRAM estimada no disponible en la informacion proporcionada; el uso de FP8 en 35B parametros totales sugiere que no cabe holgadamente en GPU de consumo de 24 GB sin cuantizacion adicional, pero no se documenta.
- GPU recomendadas: A100-SXM4-80GB (verificada para la evaluacion declarada); H100 o GPU de 80 GB equivalentes probablemente suficientes segun la nomenclatura 35B-A3B, aunque no se documenta.
- Consumer GPU: no disponible; no se indica compatibilidad con RTX 4090 u otras.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles; solo se reporta el numero de tokens generados por respuesta en cada modo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado en este espacio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fuchang33/qwen4-reasoning-lab (adaptadores LoRA) | No disponible (sobre 35B-A3B) | No disponible | Sin pesos publicados | Apache-2.0 | 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos aprox. | No disponible | Modelo base de referencia | Apache-2.0 | Publico en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | Cuantizado FP8 | No disponible | Checkpoint usado en la evaluacion | Apache-2.0 | Publico en Hugging Face |

Otras alternativas comparables de la misma categoria (modelos MoE de aproximadamente 35B totales y pocos miles de millones activos para razonamiento) no se documentan en la informacion proporcionada; comparativa de rendimiento frente a terceros no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB, 0 descargas, 0 likes): no es un modelo utilizable, sino un espacio de proyecto experimental.
- Los benchmarks publicados son del modelo base, no de los adaptadores, y con solo 50 problemas por conjunto; la diferencia entre thinking y direct no es estadisticamente significativa (p = 0,454).
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Los requisitos de hardware, contexto, cuantizaciones y formatos de pesos del adaptador no estan especificados.
- Riesgo de sesgo, alucinacion y fiabilidad en tareas abiertas: no documentado; los conjuntos evaluados son de respuesta unica y verificable, lo que no informa sobre tareas generativas libres.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo base; se recomienda verificar los terminos finales de los adaptadores cuando se publiquen.
- El momento de creacion y actualizacion (2026-12-24) indica que el proyecto esta en su fase inicial; los resultados completos sobre 3.642 problemas aun no estan publicados.

## Enlaces

- Espacio en Hugging Face: https://huggingface.co/fuchang33/qwen4-reasoning-lab
- Dataset de evaluaciones: https://huggingface.co/datasets/fuchang33/qwen4-reasoning-lab-evals
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de codigo: https://github.com/cwRising/qwen4-reasoning-lab
- README del repositorio en chino: https://github.com/cwRising/qwen4-reasoning-lab/blob/main/README.zh-CN.md
