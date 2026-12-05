# FINAL-Bench/Darwin-27B-ZTC-v5

## Resumen

Darwin-27B-ZTC-v5 es un modelo de decisión desarrollado por FINAL-Bench. No es un modelo generativo: dado un estado (texto de entrada) y una pregunta tipada, devuelve en un solo forward pass una probabilidad calibrada para cada opción. Soporta tres tipos de decisión: `noul` (sí/no), `choice` (selección entre varias opciones) y `score` (nivel en una escala ordenada). Las peticiones siguen el formato System One (`state` más `questions`), de modo que los clientes escritos para ese formato funcionan sin cambios.

Se trata de la evolución de Darwin-27B-ZTC-v2, del que hereda la arquitectura base (Qwen 3.5 Text) y sobre el que aplica un ajuste fino de pesos completos con datos de decisión de dominio público. Con 25.624.600.064 parámetros totales y un repositorio de 53,8 GB en BF16, es un modelo de gran tamaño orientado exclusivamente a clasificación y toma de decisiones estructuradas, no a generación de lenguaje.

Su relevancia actual radica en que ocupa el primer puesto del benchmark S1MB (System One Mosaic Benchmark) en su edición english-v1, con una puntuación Borda de 91,33 y un promedio de tarea de 70,61, por delante de alternativas como pplx-decider-v1.1-27b y torchcast-decision-27b. Está pensado para integrarse en pipelines donde se necesita una señal de decisión calibrada y de baja latencia por paso, en lugar de una respuesta textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base qwen3_5_text), ajustada como modelo de decisión con cabecera de clasificación |
| Parametros totales | 25.624.600.064 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados están en BF16) |
| Idiomas soportados | no disponible (el benchmark de referencia es english-v1) |
| Licencia | Apache-2.0 (el código de decisión en `autojev/` es MIT, derivado de autojev de Denis Yarats) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer decoder-only de la familia Qwen 3.5 Text y se adapta mediante ajuste fino de pesos completos (full-weight fine-tuning) sobre Darwin-27B-ZTC-v2. La salida no es texto generado sino una distribución de probabilidad sobre las opciones definidas en cada pregunta tipada, lo que permite obtener decisiones calibradas en un único forward pass. La forma de petición System One (`state` más `questions`) separa el estado observable de las preguntas, y cada pregunta declara su tipo (`noul`, `choice`, `score`) junto con instrucciones y criterios.

El entrenamiento se realizó sobre los splits públicos de entrenamiento de conjuntos de datos de decisión, incluido el split de entrenamiento de Typed Decisions, bajo licencias que permiten uso comercial. Según la model card, no se utilizó ningún split de test de S1MB, Typed Decisions ni de otros benchmarks para el entrenamiento, y cada fila de entrenamiento fue cribada contra los casos de test de S1MB english-v1 para evitar contaminación. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación binaria calibrada mediante preguntas de tipo `noul` (sí/no).
- Selección entre múltiples opciones mediante preguntas de tipo `choice`.
- Puntuación en escalas ordenadas mediante preguntas de tipo `score`.
- Respuesta a múltiples preguntas tipadas en una sola petición (formato `state` más `questions`).
- Salida de probabilidad calibrada por opción en un único forward pass, sin generación autorregresiva.
- Servicio HTTP mediante `POST /v1/systemone` con batching (`ztc_server.py`).
- Compatibilidad con el endpoint `/v1/systemone` de `transformers serve` mediante `systemone_config.json`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso en el sentido de los modelos generativos.
- Capacidades multilingües: no disponible (el benchmark de referencia es en inglés).

## Casos de uso

- Triaje de atención al cliente: dado el mensaje de un usuario como `state`, formular preguntas `noul` (por ejemplo, "¿requiere respuesta hoy?") y `choice` (intención: reembolso, cancelación, seguimiento) para enrutar el ticket al equipo adecuado con una probabilidad calibrada por opción.
- Moderación de contenido: evaluar mensajes con preguntas `noul` y `score` para decidir si requieren revisión humana y con qué nivel de severidad, aprovechando la calibración de probabilidades para fijar umbrales operativos.
- Enrutamiento de intenciones en asistentes conversacionales: usar preguntas `choice` para clasificar la intención del turno del usuario antes de invocar el modelo generativo o la herramienta correspondiente, reduciendo coste y latencia frente a un LLM generativo.
- Clasificación de documentos y correos: puntuar correos entrantes con preguntas tipadas (urgencia, departamento, necesidad de acción) en un pipeline por lotes, gracias al batching del servidor `ztc_server.py`.
- Señal de decisión en sistemas de agentes: integrar el modelo como componente "system one" que emite decisiones rápidas y calibradas (continuar, escalar, abortar) dentro de un bucle de agente más amplio gobernado por un LLM generativo.
- Evaluación de riesgo y cumplimiento: aplicar escalas ordenadas (`score`) a textos regulatorios o comunicaciones para priorizar revisiones, usando la probabilidad calibrada como entrada a un sistema de umbrales.
- Investigación en benchmarks de decisión: servir como referencia en experimentos sobre S1MB y Typed Decisions, dado que el código de evaluación (`autojev`) y la configuración (`systemone_config.json`) se distribuyen con el modelo.

## Benchmarks y rendimiento

S1MB (System One Mosaic Benchmark), english-v1, 137 benchmarks completos, medidos con el evaluador S1MB y su adaptador `autojev` sin cambios. Puntuación Borda calculada con el código del leaderboard (`viewer/src/lib/borda.ts`) sobre los resultados publicados (150 modelos, 2026-10-11) con este modelo añadido. Envío pendiente de revisión por los mantenedores.

| Rank | Modelo | Puntuación Borda | Promedio de tarea |
|---|---|---|---|
| 1 | Darwin-27B-ZTC-v5 | 91,33 | 70,61 |
| 2 | perplexity-ai/pplx-decider-v1.1-27b | 88,82 | 68,79 |
| 3 | torchcast-ai/torchcast-decision-27b | 88,72 | 67,10 |
| 4 | FINAL-Bench/Darwin-27B-ZTC-v2 | 87,18 | 66,46 |

Typed Decisions test (LocalLLaMA/typed-decisions, 2.000 decisiones):

| Modelo | Precisión |
|---|---|
| Darwin-27B-ZTC-v5 | 0,812 |
| Darwin-27B-ZTC-v2 | 0,743 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generativos, lo cual es coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB de memoria libre en GPU para los pesos en BF16, según la model card.
- GPU recomendadas: A100 de 80 GB, H100 de 80 GB o GPUs con al menos 60 GB de memoria libre. No se especifican requisitos para cuantizaciones de menor precisión.
- Compatibilidad con GPU de consumo: no cabe en GPU de consumo de 24 GB en BF16; no se dispone de información sobre cuantizaciones que permitan reducir el requisito.
- Opciones de despliegue: código propio `autojev/` en Python 3.12 con PyTorch y CUDA; servidor HTTP `ztc_server.py` con `POST /v1/systemone` y batching; `transformers serve` con `--decision-config systemone_config.json` (build de transformers con `/v1/systemone`, rama main a octubre de 2026).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | S1MB Borda | Typed Decisions (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Darwin-27B-ZTC-v5 | 25,62 B | no disponible | 91,33 | 0,812 | Apache-2.0 | Hugging Face |
| pplx-decider-v1.1-27b | no disponible | no disponible | 88,82 | no disponible | no disponible | Hugging Face |
| torchcast-decision-27b | no disponible | no disponible | 88,72 | no disponible | no disponible | Hugging Face |
| Darwin-27B-ZTC-v2 | no disponible | no disponible | 87,18 | 0,743 | no disponible | Hugging Face |

Los datos de parámetros, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: no puede usarse para tareas de generación, resumen, traducción ni diálogo abierto.
- No soporta tool calling ni razonamiento multi-paso en el sentido de los modelos generativos; su función es emitir decisiones calibradas por forward pass.
- Los idiomas soportados no están declarados; el benchmark de referencia es english-v1, por lo que el rendimiento fuera del inglés no está verificado.
- La longitud de contexto no está disponible, lo que impide garantizar el comportamiento con estados largos.
- Los resultados de S1MB están pendientes de revisión por los mantenedores del leaderboard; la puntuación Borda se ha calculado con el código del leaderboard sobre los resultados publicados, no con una entrada oficial validada.
- Riesgo de alucinación: aunque no genera texto libre, las probabilidades calibradas pueden estar mal calibradas fuera de la distribución de entrenamiento; conviene validar umbrales en el dominio de producción.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con datasets públicos de decisión, puede heredar sesgos de esos conjuntos.
- La licencia Apache-2.0 permite uso comercial, pero el código de decisión en `autojev/` es MIT con modificaciones sobre el autojev original de Denis Yarats; conviene revisar los términos de ambas licencias en producción.
- Requiere aproximadamente 60 GB de VRAM en BF16, lo que limita su despliegue a GPUs de gama alta y encarece la inferencia frente a modelos más pequeños.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC-v5
- Versión anterior: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC-v2
- Leaderboard S1MB: https://huggingface.co/spaces/hotchpotch/S1MB-leaderboard
- Dataset Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
