# BurnyCoder/occam-rl-chain-steps-seed29

## Resumen

`occam-rl-chain-steps-seed29` es un adaptador LoRA de investigacion entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica el usuario BurnyCoder dentro de un proyecto de experimentacion abierta sobre razonamiento aritmetico paso a paso y evaluacion automatica con LLM como juez. El adaptador esta disenado para tareas de suma encadenada en las que el modelo debe descomponer la operacion en pasos intermedios y emitir el resultado final dentro de una etiqueta de respuesta.

El repositorio ocupa aproximadamente 0,1 GB y contiene pesos en formato safetensors compatibles con la libreria PEFT, por lo que no es un modelo autonomo: requiere cargar el base Qwen/Qwen3.5-0.8B y aplicar el adaptador. La model card documenta un entrenamiento de 64 actualizaciones completado en 5,7 minutos de computo, con un pico de memoria de GPU libre minimo de 5730 MiB, lo que indica que el experimento se ejecuto en una GPU de consumo o de gama media.

Su relevancia es metodologica mas que de producto: forma parte de una serie de semillas exploratorias (seed 29) en las que se comparan variantes de recompensa, como un bonus por pasos (step bonus), y se miden tasas de acierto estricto y laxo sobre conjuntos de 256 muestras. Aunque no es un modelo listo para produccion, resulta util para investigadores que quieran reproducir experimentos de RL sobre modelos pequenos de 0,8B parametros con tecnicas de evaluacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (el adaptador modifica 192 tensores; el base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros, utilizando LoRA (Low-Rank Adaptation) mediante el framework PEFT. La model card indica que se modificaron 192 tensores del modelo base durante 64 actualizaciones (updates) de entrenamiento por refuerzo, con un tiempo total de 5,7 minutos y un minimo de memoria GPU libre de 5730 MiB.

El esquema de recompensa combina una señal de acierto estricto con un "step bonus" (bonus por pasos correctos). En las 256 muestras evaluadas, el bonus se pago en 244 casos y la recompensa variable en 9 de 64 actualizaciones. Entre las muestras correctas, solo 2 de 64 mostraron bonus variable, lo que sugiere que el adaptador tiende a estabilizar la recompensa hacia el final del entrenamiento. El gradiente fue positivo en 64 de 64 actualizaciones.

## Capacidades

- Generacion de texto con razonamiento aritmetico paso a paso para operaciones de suma encadenada (por ejemplo, `51 - 11 + 37 + 14`).
- Emision de la respuesta final dentro de una etiqueta `<answer>` (etiqueta angle-bracket de respuesta) seguida de `<|im_end|>`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y multi-step reasoning: parcial; el modelo genera pasos intermedios, pero no hay evidencia de planificacion autonoma.
- Capacidades multilingues: no disponibles; la model card no documenta idiomas.
- Capacidades especiales: el adaptador esta especializado en una unica tarea sintetica (chain sum) y su evaluacion se realiza mediante un procedimiento de juez externo descrito en el repositorio del proyecto.

## Casos de uso

- Investigacion reproducible en RL para LLM: el adaptador y su protocolo detallado en GitHub permiten reproducir experimentos de recompensa con bonus por pasos sobre un modelo de 0,8B, util para validar tecnicas antes de escalar a modelos mayores.
- Evaluacion comparativa de semillas: al ser una semilla concreta (seed 29) de una serie, sirve para comparar la varianza entre semillas y entender que configuraciones de recompensa son mas estables.
- Estudio de evaluacion automatica (LLM-as-a-judge): el proyecto incluye un juez basado en LLM y diagnosticos alternativos (strict/loose), por lo que el adaptador permite estudiar sesgos y discrepancias entre metricas.
- Prototipado de razonamiento aritmetico con modelos pequenos: util para docentes o estudiantes que quieran demostrar como un modelo de 0,8B puede aprender a resolver sumas encadenadas con precision (242/256 en estricto, 246/256 en laxo).
- Base para fine-tuning posterior: al ser un adaptador LoRA de bajo coste computacional (5,7 minutos de entrenamiento), se puede reutilizar como punto de partida para nuevas variantes de recompensa o datasets.
- Analisis de alucinacion en tareas aritmeticas: la model card señala que, de 7 grupos con exito y fallo estricto, 6 contenian un entero etiquetado incorrecto junto a uno correcto, lo que lo hace adecuado para estudiar errores de consistencia en la salida del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acierto estricto (4 terminos) | 242/256 |
| Acierto laxo (ultimo entero correcto) | 247/256 |
| Respuestas con envio valido | 255/256 |
| Recompensa pagada (bonus) | 244/256 |
| Correccion global | 246/256 |
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 5,7 minutos |
| Memoria GPU libre minima | 5730 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero el entrenamiento consumio un minimo de 5730 MiB de GPU libre con el modelo base de 0,8B y el adaptador LoRA, lo que sugiere una huella de inferencia en torno a 2-4 GB en precision completa y menos con cuantizacion.
- GPU recomendadas: el entrenamiento se ejecuto en una GPU con al menos 5730 MiB libres, compatible con tarjetas de consumo como RTX 3060 (12 GB), RTX 4070 o RTX 4090; no hay datos sobre A100 o H100.
- Cabe en consumer GPU: si, el entrenamiento documentado cabe en GPUs de consumo con 6 GB o mas de VRAM libre.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la libreria `transformers` + `peft`; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occam-rl-chain-steps-seed29 | Adaptador sobre 0,8B | No disponible | 242/256 estricto (tarea sintetica) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | Apache 2.0 (segun el adaptador) | Hugging Face |
| Otros adaptadores de la serie seed* | Adaptador sobre 0,8B | No disponible | No disponible | Apache 2.0 | Repositorio del proyecto |

No se han identificado modelos comparables publicados con datos de rendimiento directamente contrastables en la informacion disponible.

## Limitaciones y advertencias

- Es un adaptador experimental de una unica semilla (seed 29); no hay garantia de generalizacion a otras tareas ni de estabilidad entre semillas.
- La evaluacion se realiza sobre una tarea sintetica de suma encadenada de 4 terminos; el rendimiento fuera de ese dominio es desconocido.
- La model card advierte de que 6 de 7 grupos con exito y fallo estricto contenian un entero etiquetado incorrecto junto a uno correcto, lo que indica riesgo de inconsistencia en la salida del modelo.
- No se documentan idiomas soportados ni sesgos conocidos; no hay informacion sobre seguridad o filtros de contenido.
- La licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base, deben respetarse tambien las condiciones de Qwen/Qwen3.5-0.8B.
- No debe considerarse un modelo listo para produccion: carece de benchmarks estandar, soporte de tool calling y documentacion de cuantizacion.
- El adaptador no es autonomo; requiere cargar el modelo base y aplicar PEFT, lo que anade complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-steps-seed29
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros de este adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/steps_29
- Revision de evidencia y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
