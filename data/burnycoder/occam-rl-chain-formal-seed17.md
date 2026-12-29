# BurnyCoder/occam-rl-chain-formal-seed17

## Resumen

BurnyCoder/occam-rl-chain-formal-seed17 es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario BurnyCoder dentro de un proyecto exploratorio denominado Occam's Razor Reinforcement Learning, cuyo objetivo es investigar el uso de un juez LLM (LLM-as-a-judge) para premiar respuestas correctas y penalizar razonamientos innecesariamente largos en tareas aritmeticas de cadena.

El adaptador se centra en una tarea concreta: resolver sumas y restas encadenadas de cuatro terminos presentando el razonamiento paso a paso y devolviendo el resultado final en una etiqueta answer. Se trata de un experimento de investigacion (seed 17) con 64 actualizaciones de entrenamiento en 56,3 minutos, no de un modelo generalista. Su relevancia es metodologica: documenta con detalle las metricas de recompensa, la tasa de fallos del juez y las limitaciones del protocolo de evaluacion.

Al estar construido sobre Qwen3.5-0.8B, hereda la arquitectura y el contexto del modelo base, aunque la model card no detalla estos datos de forma explicita. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors para la libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B; arquitectura del base no detallada |
| Parametros totales | No disponible (modelo base de 0,8B; 192 tensores modificados en el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador LoRA en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con aprendizaje por refuerzo sobre Qwen/Qwen3.5-0.8B. La model card indica que se modificaron 192 tensores y que se completaron 64 actualizaciones en 56,3 minutos, con un minimo de 4106 MiB de memoria GPU libre muestreada durante el proceso. No se especifica la configuracion de LoRA (rango, alpha, modulos objetivo) ni el algoritmo de RL concreto.

El entrenamiento emplea un juez LLM para asignar recompensas sobre respuestas aritmeticas de cuatro terminos. Los datos reportados muestran: 238/256 respuestas correctas, bonus pagado en 186/256, recompensa variable en 7/64 grupos, bonus variable en 5/64 grupos, recompensa variable entre respuestas correctas en 2/64 grupos, gradiente no nulo en 64/64 pasos y 0 respuestas que agotaran el contexto. La precision estricta en sumas de cuatro terminos fue 236/256. Sin embargo, la propia model card advierte que 14 de 64 llamadas al juez fueron invalidas, afectando a 49 de 235 muestras candidatas elegibles tras reutilizar juicios identicos dentro de una pregunta, y concluye que el juez de entrenamiento no cualifica.

## Capacidades

- Resolucion de expresiones aritmeticas encadenadas de cuatro terminos con sumas y restas.
- Generacion de razonamiento paso a paso en notacion matematica (por ejemplo, expresiones delimitadas por dolares).
- Emision del resultado final en una etiqueta answer, con cierre de turno mediante la etiqueta de fin de instruccion del modelo base.
- Capacidades generales heredadas del modelo base Qwen3.5-0.8B (no documentadas en la model card).
- No se documenta soporte de tool calling, modo thinking, vision, audio, agentes ni capacidades multilingues especificas.

## Casos de uso

- Evaluacion de protocolos de RL con juez LLM: el adaptador sirve como caso de estudio reproducible para analizar tasas de juicios invalidos y variabilidad de recompensa en experimentos de investigacion.
- Generacion de datos sinteticos de aritmetica encadenada: puede utilizarse para producir trazas de razonamiento paso a paso con formato consistente en tareas de suma y resta.
- Benchmark interno de parsimonia de razonamiento: permite comparar respuestas cortas frente a respuestas largas bajo un mismo esquema de premios y penalizaciones.
- Pruebas de infraestructura de entrenamiento PEFT con recursos limitados: con un minimo muestreado de 4106 MiB de GPU libre, es adecuado para validar pipelines de RL en GPU de gama media.
- Linea base para ablaciones de seed: al ser el seed 17 de una serie formal, sirve para comparar variabilidad entre ejecuciones del mismo protocolo.
- Demostracion educativa de LoRA y RL: util para ilustrar como un adaptador pequeno modifica el comportamiento de un modelo de 0,8B en una tarea acotada.

## Benchmarks y rendimiento

Resultados reportados en la model card (tarea propia de suma y resta de cuatro terminos, 256 muestras):

| Metrica | Valor |
|---|---|
| Respuestas correctas | 238/256 |
| Precision estricta (cuatro terminos) | 236/256 |
| Bonus pagado | 186/256 |
| Recompensa variable (grupos) | 7/64 |
| Bonus variable (grupos) | 5/64 |
| Recompensa variable entre respuestas correctas | 2/64 |
| Gradiente no nulo | 64/64 |
| Tensores modificados | 192 |
| Respuestas con envio valido | 255/256 |
| Ultimo entero correcto (diagnostico laxo) | 239/256 |
| Llamadas al juez invalidas | 14/64 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; durante el entrenamiento el minimo de memoria GPU libre muestreada fue de 4106 MiB, lo que sugiere un entorno de entrenamiento con al menos ~4-6 GB disponibles.
- GPU recomendadas: no disponible; por el tamano del modelo base (0,8B) y del adaptador (0,1 GB), cabe en GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, al tratarse de un adaptador LoRA sobre un modelo de 0,8B.
- Opciones de despliegue: PEFT con el modelo base Qwen/Qwen3.5-0.8B; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-formal-seed17 | Adaptador LoRA sobre 0,8B | No disponible | 236/256 precision estricta en tarea propia | Apache 2.0 | Hugging Face (37 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros adaptadores de la serie Occam RL (seed distinto) | Adaptador LoRA sobre 0,8B | No disponible | No disponible | Apache 2.0 | Repositorio del autor en GitHub |

No se dispone de datos de benchmarks comparables publicados para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El juez de entrenamiento no cualifica: 14 de 64 llamadas fueron invalidas y afectaron a 49 de 235 muestras candidatas elegibles.
- Riesgo de sobreajuste al formato de la tarea: el adaptador esta especializado en sumas y restas de cuatro terminos y no se documenta su comportamiento fuera de ese dominio.
- La precision reportada (236/256) corresponde a una tarea propia y no a benchmarks estandar, por lo que no es directamente comparable con otros modelos.
- Idiomas soportados no disponibles; la model card esta en ingles y los ejemplos usan notacion matematica estandar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se presenta como semilla exploratoria sin garantias de robustez en produccion.
- No se documentan sesgos conocidos, pero al ser un adaptador sobre un modelo base no se hereda un analisis de sesgos en la informacion disponible.
- El ejemplo de la model card contiene un error de calculo (77 + 14 = 89 en lugar de 91), lo que ilustra el riesgo de alucinacion aritmetica del adaptador.
- Requiere cargar el modelo base Qwen/Qwen3.5-0.8B junto con el adaptador; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-formal-seed17
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/formal
- Revision independiente y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
