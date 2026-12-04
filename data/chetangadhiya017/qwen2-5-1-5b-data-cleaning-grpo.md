# chetangadhiya017/qwen2.5-1.5b-data-cleaning-grpo

## Resumen

Qwen2.5-1.5B data-cleaning agent es un adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, desarrollado por chetangadhiya017, que se ha entrenado mediante aprendizaje por refuerzo (GRPO) para resolver tareas de limpieza de datos tabulares dentro del entorno open-env-nuclei. El modelo recibe una descripción de una tabla desordenada y responde con una unica accion de limpieza en formato JSON, que el entorno aplica y evalua. La senal de entrenamiento es la recompensa del propio entorno, sin demostraciones expertas.

La relevancia de esta ficha es doble: por un lado, demuestra que GRPO puede aplicarse a un modelo pequeno (1.500 millones de parametros) para aprender una politica de agente con acciones estructuradas; por otro, documenta un hallazgo metodologico interesante: GRPO iniciado desde un modelo ya ajustado con SFT (casi determinista) no aprende nada, mientras que partiendo del modelo base conserva la diversidad necesaria para que la ventaja relativa del grupo no sea cero. El adaptador es pequeno (repo de 0,1 GB) y se puede cargar sobre el modelo base con PEFT.

El modelo no es un asistente general de limpieza de datos: esta especializado en el esquema de acciones y el formato de prompt de un entorno concreto. Su interes es principalmente como ejemplo reproducible de entrenamiento por refuerzo con recompensa de entorno para agentes de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r 16, alpha 32, dropout 0,05) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) implementado en TRL 1.19.0, con 8 generaciones por prompt, batch efectivo de 32 completaciones, 200 pasos, learning rate 2e-5 con decaimiento coseno y 20 pasos de warm-up, coeficiente KL beta 0,02, temperatura 1,0 y un maximo de 96 tokens nuevos por respuesta. El adaptador LoRA usa rango 16, alpha 32, dropout 0,05, se aplica a todas las capas lineales, en bf16 y con gradient checkpointing. El entrenamiento completo se ejecuto en una unica NVIDIA RTX 4000 Ada (20 GB) en 1,9 horas.

Los prompts de entrenamiento consisten en 800 estados del entorno (semillas GRPO 1100-1499), cada uno con un prefijo de acciones reproducible. La recompensa es la del propio entorno para la accion generada (-1 si la respuesta es invalida), mas un bonus de 0,1 por responder con JSON limpio. No se usaron demostraciones expertas: el unico profesor es el entorno. El autor documenta que GRPO iniciado desde un modelo SFT no aprende, porque la politica es casi determinista y las 8 muestras por prompt reciben la misma recompensa, anulando la ventaja relativa del grupo; partir del modelo base mantiene la diversidad necesaria.

## Capacidades

- Generacion de acciones de limpieza de datos en formato JSON dentro del esquema del entorno open-env-nuclei.
- Interpretacion de descripciones de tablas desordenadas (estados del entorno) y seleccion de una accion por paso.
- Reduccion drastica de acciones invalidas: 0 % en easy y medium, 9 % en hard, frente al 74 %, 30 % y 33 % del modelo base zero-shot.
- Razonamiento de un solo paso con formato estructurado; no esta disenado para cadenas de razonamiento largas.
- No soporta tool calling generico, vision, audio ni modo thinking; su "herramienta" es el esquema de acciones del entorno.
- Capacidades multilingues: no disponibles (el entrenamiento se limita al formato de prompt del entorno, presumiblemente en ingles).

## Casos de uso

- Limpieza automatizada de tablas en pipelines de datos: el adaptador puede integrarse como politica de agente que propone acciones de limpieza paso a paso sobre tablas sucias, aplicando cada accion en el entorno y midiendo la recompensa.
- Evaluacion de tecnicas de RL para agentes de datos: sirve como referencia reproducible para comparar GRPO frente a SFT en tareas de accion estructurada, con resultados publicados en easy, medium y hard.
- Prototipado de agentes con recompensa de entorno: util para equipos que quieran replicar el ciclo prompt-accion-recompensa en un dominio acotado antes de escalar a entornos mas complejos.
- Investigacion sobre diversidad en GRPO: el hallazgo de que GRPO desde SFT no aprende es un caso de estudio util para disenar experimentos de RL con modelos pequenos.
- Generacion de acciones JSON validas en entornos con esquema estricto: el bonus por JSON limpio y la reduccion de acciones invalidas lo hacen adecuado para entornos donde los errores de formato tienen coste alto.
- Docencia y formacion en RL aplicado: el entrenamiento cabe en una GPU consumer de 20 GB en menos de 2 horas, lo que facilita su uso en cursos y talleres practicos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre semillas de test 0-9 (nunca usadas en entrenamiento ni seleccion de modelo), decodificacion greedy, puntuacion del grader del entorno (media ± desviacion estandar):

| Agente | easy-clean | medium-clean | hard-clean | Acciones invalidas |
|---|---|---|---|---|
| do-nothing | 0,854 | 0,795 | 0,608 | 0 % |
| Qwen2.5-1.5B-Instruct zero-shot | 0,876 ± 0,033 | 0,894 ± 0,048 | 0,669 ± 0,056 | 74 % / 30 % / 33 % |
| Este adaptador (GRPO, 200 pasos) | 0,954 ± 0,018 | 0,939 ± 0,016 | 0,751 ± 0,027 | 0 % / 0 % / 9 % |
| SFT sobre demostraciones expertas | 0,967 ± 0,005 | 0,960 ± 0,003 | 0,968 ± 0,003 | 0 % |
| Experto basado en reglas | 0,967 ± 0,006 | 0,960 ± 0,004 | 0,968 ± 0,003 | 0 % |

El adaptador cierra la mayor parte de la brecha con el experto en easy y medium, pero en hard-clean queda claramente por debajo (0,751 frente a 0,968). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeno (repo de 0,1 GB), pero requiere cargar el modelo base Qwen2.5-1.5B-Instruct en bf16, aproximadamente 3 GB de pesos, mas overhead de activaciones y contexto; en la practica cabe en GPUs de 8 GB o menos con cuantizacion del base.
- GPU de entrenamiento usada por el autor: una NVIDIA RTX 4000 Ada (20 GB), 1,9 horas para 200 pasos.
- GPU recomendadas: cualquier GPU consumer con al menos 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) para inferencia; para reproducir el entrenamiento, 20 GB o mas (RTX 4000 Ada, A100 40 GB, H100).
- Cabe en GPU consumer: si, tanto en inferencia como en entrenamiento con el setup descrito.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible, aunque el base Qwen2.5-1.5B-Instruct si es compatible con ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (GRPO, 200 pasos) | 1,5 B + LoRA | no disponible | 0,954 / 0,939 / 0,751 (easy/medium/hard) | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct zero-shot | 1,5 B | no disponible | 0,876 / 0,894 / 0,669 | apache-2.0 | Hugging Face |
| SFT sobre demostraciones expertas | 1,5 B + LoRA | no disponible | 0,967 / 0,960 / 0,968 | no disponible | no disponible (solo referencia en la model card) |
| Experto basado en reglas | no aplica | no aplica | 0,967 / 0,960 / 0,968 | no disponible | no disponible (solo referencia en la model card) |

No se dispone de comparaciones con otros adaptadores GRPO de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para el formato de prompt y el esquema de acciones de open-env-nuclei; no es un asistente general de limpieza de datos.
- Entrenamiento corto (200 pasos); el autor indica que hay una ejecucion de 600 pasos en curso y que la model card se actualizara.
- Rendimiento en hard-clean claramente inferior al experto (0,751 frente a 0,968), con un 9 % de acciones invalidas en esa categoria.
- Riesgo de alucinacion y de respuestas fuera de esquema si se usa con prompts distintos a los del entorno; el bonus por JSON limpio mitiga pero no elimina este riesgo.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, puede arrastrar sesgos de Qwen2.5-1.5B-Instruct.
- Limitaciones de idioma: no disponibles; el entrenamiento se limita al formato del entorno.
- Licencia apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y del entorno open-env-nuclei por separado.
- Para produccion, requiere cargar el modelo base y el adaptador con PEFT; no hay artefactos cuantizados ni integracion documentada con servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/chetangadhiya017/qwen2.5-1.5b-data-cleaning-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del entorno: https://github.com/chetangadhiya5062/open-env-nuclei
