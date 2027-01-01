# BurnyCoder/occam-rl-chain-accuracy-seed29

## Resumen

Occam RL Chain Accuracy Seed 29 es un adaptador LoRA de aprendizaje por refuerzo (RL) publicado por el usuario BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B. No es un modelo completo, sino un adaptador PEFT (safetensors, ~0,1 GB en el repositorio) entrenado para mejorar la precision en tareas aritmeticas encadenadas de tipo "chain sum": sumas y restas de varios terminos resueltas paso a paso y con la respuesta final etiquetada.

El adaptador forma parte de un estudio empirico mas amplio sobre el uso de un LLM como juez (LLM-as-a-judge) para recompensas en RL, con experimentos comparativos entre entrenamiento centrado en correccion y variantes con criterio de "navaja de Occam". El entrenamiento de esta semilla concreta consistio en 64 actualizaciones en 5,9 minutos, con un pico de memoria libre minima en GPU de 5730 MiB, y se evaluo con criterios estrictos y laxos sobre 256 respuestas.

Es relevante como artefacto reproducible y como ejemplo metodologico de RL aplicado a un modelo pequeno (0,8B) con recursos modestos, mas que como modelo de proposito general. Su utilidad practica esta acotada al dominio aritmetico de cadenas de operaciones y a la investigacion sobre recompensas y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (base: Qwen/Qwen3.5-0.8B) |
| Parametros totales | No disponible (adaptador PEFT; 192 tensores modificados; repeticion de 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT / LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre una arquitectura transformer densa (Qwen/Qwen3.5-0.8B). El entrenamiento se realizo con aprendizaje por refuerzo: 64 actualizaciones, 5,9 minutos de computo, memoria GPU libre minima de 5730 MiB y 192 tensores modificados entre las capas inyectadas. No se especifica el algoritmo RL exacto (por ejemplo GRPO o PPO), ni el numero de tokens de entrenamiento.

El protocolo del estudio define un juez LLM que asigna recompensa y analiza el formato de la respuesta (pasos intermedios y entero etiquetado). Los datos reportados para esta semilla indican 238/256 respuestas correctas, 0/256 con bonus pagado, recompensa variable en 7 de 64 grupos, bonus variable en 0/64 grupos y `grad > 0` en 64/64. La precision estricta con cuatro terminos fue 254/256; 255/256 respuestas incluian un envio valido; y 239/256 terminaban con el entero final correcto bajo el diagnostico laxo. El autor documenta limitaciones del juez: la salida del juez solo se parseo correctamente en una de las dos versiones de 4 de 30 pares emparejados que diferian por una linea en blanco, lo que puede alterar el credito de entrenamiento en aritmetica identica.

## Capacidades

- Generacion de texto y razonamiento aritmetico encadenado (cadenas de sumas y restas con respuesta final etiquetada).
- Resolucion paso a paso con formato de pasos intermedios en LaTeX en linea y etiqueta de respuesta final (`<answer>`).
- Ejecucion de tareas con multiples operaciones encadenadas (evaluado con cuatro terminos: precision estricta 254/256).
- Capacidad incremental de seguir instrucciones de formato: la model card muestra que 239/256 respuestas acaban con el entero final correcto bajo un diagnostico laxo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo "thinking" o etiquetas think en la informacion disponible.
- Capacidades multilingues: no documentadas; los idiomas figuran como "no disponibles".

## Casos de uso

- Investigacion sobre recompensas en RL: el adaptador sirve como punto de partida reproducible para estudiar el impacto del juez LLM en el aprendizaje de una habilidad aritmetica concreta, comparando semillas como esta (semilla 29) con otras.
- Evaluacion de metodos LLM-as-a-judge: permite replicar las comparaciones entre entrenamiento centrado en correccion y con criterio de "navaja de Occam", y medir como las limitaciones del parser del juez afectan al credito de entrenamiento.
- Prototipado de asistentes aritmeticos de baja huella: sobre un modelo base de 0,8B con adaptador de 0,1 GB, es apto para entornos con poca memoria (entrenamiento con ~5,6 GB de VRAM) y prototipos de resolucion de cadenas de operaciones.
- Validacion de pipelines de RL a pequena escala: las metricas de la model card (238/256 correctas, 64 actualizaciones, 192 tensores modificados) permiten comprobar la reproducibilidad de un pipeline de PEFT+RL en minutos.
- Formacion y demostracion didactica: ejemplo de como un adaptador LoRA sobre un modelo de <1B parametros puede especializarse en un dominio muy concreto con entrenamiento breve.
- Analisis de robustez de evaluadores: usar el adaptador como sonda para investigar como variaciones de formato (lineas en blanco, pasos adicionales) afectan la evaluacion de una tarea aritmetica.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Correctas (criterio estricto) | 238/256 |
| Bonus pagado | 0/256 |
| Recompensa variable | 7/64 grupos |
| Bonus variable | 0/64 grupos |
| Entre correctas (grad > 0) | 64/64 |
| Envio valido | 255/256 |
| Entero final correcto (diagnostico laxo) | 239/256 |
| Precision estricta con cuatro terminos | 254/256 |

No hay comparacion con modelos similares en la informacion proporcionada; los datos son internos del estudio del autor.

## Requisitos de hardware

- VRAM minima observada durante el entrenamiento: 5730 MiB de memoria libre minima en GPU (segun la model card).
- El adaptador ocupa 0,1 GB; la inferencia depende del modelo base Qwen3.5-0.8B, por lo que el requisito dominante es el del modelo base (no cuantificado en la informacion).
- GPU recomendadas: no disponible. Los datos de entrenamiento apuntan a una GPU consumer de gama media/alta (memoria libre minima ~5,6 GB), pero no se especifica el modelo de GPU.
- Cabe en GPU consumer con buenas posibilidades: el modelo base tiene 0,8B parametros y el adaptador pesa 0,1 GB; con cuantizacion (no documentada) cabria en GPUs de 8-16 GB.
- Opciones de despliegue: PEFT (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion. Al ser un adaptador LoRA, requiere cargarlo junto al base Qwen/Qwen3.5-0.8B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | occam-rl-chain-accuracy-seed29 | Qwen/Qwen3.5-0.8B (base) | Otros adaptadores de la misma serie |
|---|---|---|---|
| Parametros | Adaptador LoRA (0,1 GB) sobre 0,8B | 0,8B | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 (segun el estudio) |
| Especializacion | Cadenas aritmeticas (sumas/restas) | proposito general | Cadenas aritmeticas (semillas y variantes) |
| Prestaciones | 238/256 correctas en la tarea | No disponible para esta tarea | No disponible |

No hay datos publicados de comparacion con modelos de la misma categoria fuera del propio estudio.

## Limitaciones y advertencias

- Sesgos: no documentados para este adaptador; al derivar de un modelo base pequeno de proposito general, no se garantiza una eliminacion de sesgos preexistentes.
- Alucinacion: no hay analisis de alucinacion fuera de la tarea aritmetica; el dominio evaluado es estrecho (cadenas de sumas y restas).
- Riesgo de dependencia del juez: la model card reconoce que el juez LLM podria cambiar el credito de entrenamiento para aritmetica identica si el formato varia (lineas en blanco) y que solo se parseo una de dos versiones en 4/30 pares emparejados.
- Sensibilidad al formato: la evaluacion depende de etiquetas (`<answer>`), pasos intermedios y enteros etiquetados; los criterios estricto y laxo difieren (238/256 frente a 239/256 de enteros final correctos).
- Limitaciones de contexto e idioma: no disponibles; los idiomas figuran como no disponibles.
- Licencia: Apache 2.0, sin restriccion comercial conocida, pero al ser un adaptador hay que respetar tambien la licencia del modelo base.
- Para produccion: no es un modelo de proposito general ni un asistente autonomo; su uso razonable es experimental y de investigacion, con validacion propia de la calidad aritmetica en el dominio objetivo.
- Artefacto con traccion minima (48 descargas, 0 likes) y una unica semilla (29); los resultados corresponden a un panel reducido (256 respuestas).

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed29
- Protocolo del estudio: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/accuracy_29
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revision de comprobaciones y limites: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
