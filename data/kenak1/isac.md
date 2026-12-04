# kenak1/ISAC

## Resumen

ISAC (Intelligent Switch for Agentic Communication) es un conjunto de checkpoints de investigación publicados por el usuario kenak1 como proyecto de grupo del curso ECS 282G. No es un modelo fundacional nuevo, sino un estudio empírico sobre comunicación entre agentes construido sobre Interlat (Apache 2.0, commit `66a89cb`): la pregunta que aborda es cuándo un agente emisor debe enviar a otro un mensaje en texto y cuándo conviene enviar directamente vectores latentes. Todos los pesos se obtienen por ajuste fino del modelo base Qwen/Qwen3-4B-Base, mientras que el emisor que genera planes y notas es Qwen/Qwen3-4B sin modificar.

El repositorio contiene actores entrenados para dos entornos: ALFWorld (tareas de manipulación de objetos en texto, con el objetivo oculto al actor) y BIRD (text-to-SQL), además de resultados y logs de experimentos en ALFWorld con modelos de 0,5B y 4B, BIRD 4B y MATH 0,5B. Cada checkpoint incluye los pesos completos del modelo (unos 8,4 GB de safetensors) más un adaptador `hidden_mha_state.pt` que proyecta los estados ocultos del emisor a la entrada del actor.

Su relevancia es metodológica más que de producto: explora la comunicación latente entre agentes frente a la comunicación textual, con protocolos de evaluación y logs de entrenamiento (pérdida y sonda de información mutua) publicados. El proyecto es explícitamente académico, con resultados parciales y una comparación retirada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Base) con adaptador de comunicación latente `hidden_mha_state.pt` para leer mensajes latentes |
| Parametros totales | No disponible con exactitud; el modelo base Qwen3-4B-Base tiene aproximadamente 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos del modelo) y PyTorch pickle (`hidden_mha_state.pt` para el adaptador) |

## Arquitectura y entrenamiento

Cada checkpoint es un ajuste fino completo de Qwen/Qwen3-4B-Base que actúa como actor en un pipeline multiagente. El emisor (Qwen/Qwen3-4B sin modificar) produce un plan o una nota; el actor recibe esa información bien como texto, bien como vectores latentes proyectados mediante un adaptador de atención multi-cabeza (`hidden_mha_state.pt`, con su configuración en `prepended_config.json`). Esta dualidad texto/latente es el eje del estudio: se comparan variantes `-text-s1` y `-latent-s1` sobre las mismas tareas.

Los entrenamientos documentados incluyen ALFWorld 4B (variantes con objetivo oculto, latente y texto, con checkpoints en los pasos 250, 500 y 1000), BIRD 4B text-to-SQL (variantes latente con `keep-1500` y `checkpoint-2000`, y texto con `checkpoint-1000`), además de experimentos con modelos de 0,5B en ALFWorld y MATH. Cada carpeta de ejecución incluye `loss_log.csv` y `mi_probe_log.csv`, lo que permite analizar la evolución de la pérdida y de una sonda de información mutua durante el entrenamiento. Las ejecuciones de ALFWorld 4B se detuvieron en el paso 1000 de una programación de 3000 porque la pérdida de validación aumentó tras el paso 500; los resultados de rollout usan el checkpoint 500. No se detalla la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento dentro del rol de actor en tareas de agente (ALFWorld).
- Text-to-SQL sobre el conjunto BIRD (variantes `bird-4b-latent-s1` y `bird-4b-text-s1`).
- Recepción de mensajes latentes de otro agente mediante el adaptador Interlat, además de la vía textual convencional.
- Ejecución de tareas con el objetivo oculto: el actor debe inferir la meta a partir del plan o nota recibidos.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: sí, en el sentido de actuar como componente de un pipeline multiagente; no se documentan capacidades de planificación autónoma general.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo de comunicación latente entre agentes y logs de información mutua para analizar el canal.

## Casos de uso

- Investigación sobre comunicación entre agentes: comparar empíricamente el rendimiento de un actor que recibe planes en texto frente a uno que recibe vectores latentes, usando los checkpoints `-text-s1` y `-latent-s1` sobre el mismo entorno.
- Reproducción de experimentos académicos: los logs de rollout, las tablas de resultados y los ficheros `loss_log.csv` y `mi_probe_log.csv` permiten replicar el análisis de pérdida y de información mutua del canal.
- Estudio de compresión de mensajes: el adaptador latente sirve como banco de pruebas para medir cuánta información de un plan textual se conserva al transmitirlo como estados ocultos.
- Evaluación de actores con objetivo oculto: los checkpoints de ALFWorld `nogoal` permiten estudiar cómo un agente reconstruye la meta a partir de una comunicación parcial.
- Text-to-SQL como tarea downstream: los checkpoints de BIRD permiten evaluar si la nota textual o el vector latente bastan para generar consultas correctas sobre esquemas de bases de datos.
- Docencia y proyectos de curso: el repositorio está estructurado por experimentos con resultados y logs, lo que facilita su uso como material de partida en asignaturas de agentes o aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en formato de tabla comparativa. La model card menciona únicamente un dato concreto: en `results/alfworld-0.5b-ds/README.md` se reportaba que la variante latente greedy superaba en +4,4 puntos (z = 2,68) al latente de otra tarea, pero esa comparación fue retirada porque con rollouts muestreados la diferencia se reduce a +0,2 (z = 0,12). No se ofrecen cifras de MMLU, HumanEval, GSM8K ni de los propios entornos ALFWorld o BIRD en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan unos 8,4 GB por checkpoint; en precisión completa (fp16/bf16) se necesitan aproximadamente 8-9 GB solo para pesos, más memoria para el adaptador y el contexto.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a escala; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 de un checkpoint de 4B.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB de VRAM en bf16; con cuantización a 8 bits o 4 bits (no publicada) cabría en GPUs de 8 GB, aunque requeriría conversión manual.
- Opciones de despliegue: `AutoModelForCausalLM` carga solo el modelo de lenguaje; para leer mensajes latentes es necesario usar la clase de modelo de Interlat (`core_training/hidden_model/custom_model.py`) con los parches del proyecto. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISAC (kenak1) | ~4B (base Qwen3-4B-Base) | No disponible | Actor multiagente con canal latente o textual | Apache 2.0 | Hugging Face, checkpoints por subcarpeta |
| Qwen/Qwen3-4B-Base | ~4B | No disponible en la informacion | Modelo base generalista | Apache 2.0 | Hugging Face |
| Interlat (XiaoDu-flying) | No disponible | No disponible | Framework de comunicación latente entre agentes | Apache 2.0 | GitHub |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y naturaleza del proyecto.

## Limitaciones y advertencias

- Proyecto académico con resultados parciales: las ejecuciones de ALFWorld 4B se detuvieron en el paso 1000 de 3000 por aumento de la pérdida de validación, y los rollouts usan el checkpoint 500.
- Una de las comparaciones principales (latente frente a otra tarea en ALFWorld 0,5B) fue retirada por el propio autor al no sostenerse con rollouts muestreados (+0,2, z = 0,12).
- Cargar el checkpoint con `AutoModelForCausalLM` no permite leer mensajes latentes: se requiere la clase de modelo de Interlat con los parches del proyecto, lo que añade complejidad de integración.
- El adaptador `hidden_mha_state.pt` es un pickle de PyTorch, con el riesgo de seguridad asociado a cargar pickles de origen no verificado.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- No hay datos publicados sobre sesgos, tasas de alucinación ni robustez fuera de los entornos evaluados.
- Los checkpoints están especializados en ALFWorld y BIRD; no deben tratarse como modelos generalistas.
- Las preguntas y bases de datos de BIRD citadas en `logs/bird` y `results/bird-4b-gate` siguen bajo licencia CC BY-SA 4.0, lo que condiciona su reutilización aunque el código y los pesos sean Apache 2.0.
- El repositorio ocupa 79,9 GB, lo que implica un coste de almacenamiento y descarga considerable para quien quiera reproducir todos los experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenak1/ISAC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio Interlat: https://github.com/XiaoDu-flying/Interlat
- ALFWorld (licencia MIT): no disponible enlace directo en la informacion
- BIRD (licencia CC BY-SA 4.0): no disponible enlace directo en la informacion
