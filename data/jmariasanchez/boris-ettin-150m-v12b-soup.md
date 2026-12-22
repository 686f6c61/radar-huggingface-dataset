# jmariasanchez/boris-ettin-150m-v12b-soup

## Resumen

`boris-ettin-150m-v12b-soup` es un modelo de decisión (scoring de opciones) de 150 millones de parámetros, desarrollado por jmariasanchez y publicado en Hugging Face bajo licencia MIT. Se obtiene mediante el promedio uniforme de los pesos de tres ejecuciones independientes de fine-tuning (semillas 0, 1 y 2) sobre un mismo tronco (`out-v12b`), todas ellas derivadas de `jhu-clsp/ettin-encoder-150m`, un encoder bidireccional de la familia ModernBERT.

El modelo no genera texto ni mantiene conversaciones: recibe un estado en formato JSON y una lista de preguntas con opciones (entre 2 y 26), y puntúa todas las opciones en una única pasada. Este diseño bidireccional lo hace aproximadamente 10 veces más rápido en forward pass que la referencia causal Qwen3.5-4B (unos 20 ms frente a 193 ms en A100 con entrada pre-tokenizada) y 27 veces más pequeño (575 MiB en CPU o GPU de gama baja).

Su relevancia actual reside en que explora hasta dónde puede llegar un scorer de decisiones por debajo de 500 millones de parámetros entrenado exclusivamente con 13 conjuntos de datos permisivos (CC-BY, Apache-2.0, CC0), sin licencias share-alike ni destilación de modelos propietarios. Está etiquetado explícitamente como modelo de investigación y aprendizaje, no apto para producción ni para decisiones automatizadas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional ModernBERT (base: `jhu-clsp/ettin-encoder-150m`) |
| Parámetros totales | 150 millones |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (`MAX_LEN=2048`); `QUESTION_CAP=128` para la pregunta |
| Tipos de cuantización | No disponible (pesos safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-150m`, un encoder bidireccional de tipo ModernBERT. La entrada se construye con la plantilla `[CLS] question [SEP] [MASK] option1 [MASK] option2 ... [SEP] state [SEP]`, lo que permite puntuar todas las opciones de una pregunta en una sola pasada, a diferencia de los modelos causales que requieren una pasada por opción. El modelo base se fine-tunea primero para obtener el tronco `out-v12b`, y sobre él se lanzan tres ejecuciones independientes de la etapa 3 con barajado de opciones (`optshuf`) usando las semillas 0, 1 y 2, que alcanzan 148, 139 y 139 casos completos respectivamente. Los tres checkpoints se combinan después mediante un promedio uniforme de pesos, aprovechando que comparten el mismo tronco y permanecen en una misma cuenca lineal.

El entrenamiento utiliza 13 conjuntos de datos: `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `legacy-datasets/banking77`, `google/civil_comments`, `clinc/clinc_oos`, `davidheineman/consumer-finance-complaints-large`, `tasksource/esci`, `google-research-datasets/go_emotions`, `ucberkeley-dlab/measuring-hate-speech`, `nvidia/HelpSteer2`, `tasksource/procedural-typed-decisions`, `allenai/qasc`, `LocalLLaMA/typed-decisions` y `alisawuffles/WANLI`. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica principal es el promedio de pesos de ejecuciones con barajado de opciones, que reduce la sensibilidad al orden de las opciones: el modelo logra un 2,55 % de flips, frente al 4,70 % de la referencia Qwen3.5-4B y el 13,80 % de la ejecución individual `v13`.

## Capacidades

- Puntuación de decisiones: evalúa entre 2 y 26 opciones de texto por pregunta, condicionadas a un estado en JSON.
- Evaluación en una sola pasada: puntúa todas las opciones simultáneamente gracias a la arquitectura bidireccional.
- Consistencia frente al orden de opciones: 2,55 % de flips con barajado `seed=42` (51 de 2000 decisiones).
- Consistencia frente al orden de preguntas: 0,00 % de flips por construcción (una pregunta por forward pass).
- Clasificación y selección en dominios de contenido sensible: seguridad de contenido, toxicidad, discurso de odio, emociones.
- Clasificación de intenciones y consultas: `banking77`, `clinc_oos`, `esci`.
- Razonamiento procedimental tipado: `procedural-typed-decisions`.
- No es un modelo de generación de texto ni de chat; no soporta tool calling, ni agentes, ni razonamiento multi-paso, ni visión, ni audio, ni modo de pensamiento.

## Casos de uso

- Selección de respuestas en tareas de clasificación con estado: el modelo recibe un estado JSON y una pregunta con opciones (por ejemplo, intenciones de `banking77`) y devuelve la opción más probable en una sola pasada, lo que lo hace adecuado para pipelines de clasificación de baja latencia.
- Moderación de contenido en investigación: entrenado con `civil_comments`, `measuring-hate-speech` y `Aegis-AI-Content-Safety-Dataset-2.0`, puede puntuar opciones de etiquetado de toxicidad y seguridad en experimentos de evaluación.
- Análisis de emociones en redes sociales: con `go_emotions` en el conjunto de entrenamiento, permite clasificar emociones en publicaciones de texto corto como parte de estudios académicos.
- Evaluación de sistemas de decisión: sirve como referencia compacta (575 MiB) para comparar la consistencia frente al orden de opciones de otros scorers, incluidos modelos causales de mayor tamaño como Qwen3.5-4B.
- Clasificación de consultas de búsqueda: con `tasksource/esci` puede puntuar opciones de intención de búsqueda de producto en entornos de evaluación offline.
- Investigación sobre promediado de pesos: el modelo es un caso de estudio reproducible de cómo el promedio uniforme de semillas que comparten tronco reduce flips y KL calibrada (0,08640) en modelos pequeños.
- Evaluación de decisiones procedimentales: con `procedural-typed-decisions` puede puntuar opciones en tareas de decisión con estado tipado, siempre en contexto de investigación.

## Benchmarks y rendimiento

Evaluación sobre `LocalLLaMA/typed-decisions` (400 casos, 2000 decisiones):

| Métrica | Resultado |
|---|---|
| Acuerdo con el profesor | 1584/2000 (79,20 %) |
| Suelo de respuesta mayoritaria | 48,25 % |
| Casos completos (5 de 5 correctas) | 144/400 (36,00 %) |
| KL calibrada (T global = 1,12202) | 0,08640 (menor es mejor) |
| Flips por orden de opciones (`seed=42`) | 2,55 % (51/2000) |
| Flips por orden de preguntas | 0,00 % |
| `typed-heldq` | 87,80 % |
| `procedural` | 50,20 % |
| `fast-decisions` | 48,84 % |
| `contested` | 44,63 % |
| `nostate` | 45,90 % |
| `safeagents` | 19,21 % |

Comparativa interna de variantes Ettin 150M:

| Variante | Logro distintivo | All-5 / 400 | Acuerdo | KL (T global) | Flips opción | Flips pregunta |
|---|---|---:|---:|---:|---:|---:|
| `v12b-optshuf` | Mayor número de casos completos (semilla única) | 148 | 79,35 % | 0,08750 | 3,15 % | 0,00 % |
| `smol-soup` | Mejor acuerdo y transferencia externa | 147 | 79,80 % | 0,08790 | 3,55 % | 0,00 % |
| `v12b-soup` (este modelo) | Menor KL, flips más estables, pico en `typed-heldq` | 144 | 79,20 % | 0,08640 | 2,55 % | 0,00 % |
| `joint` | `v13` original (19,1 ms A100 fwd) | 138 | 78,50 % | 0,08906 | 12,95 % | 7,05 % |

Referencia GPU de 4B: `jmariasanchez/boris-qwen35-4b-linear-optshuf` obtiene 167/400, 81,00 % de acuerdo, KL 0,06918, 4,70 % de flips de opción y 6,75 % de flips de pregunta, con unos 193 ms frente a unos 20 ms en forward pass pre-tokenizado en A100.

## Requisitos de hardware

- VRAM estimada: unos 575 MiB en CPU o GPU pequeña para el modelo completo en precisión nativa; no se documentan requisitos para cuantizaciones adicionales.
- GPU recomendadas: el modelo cabe en una GTX 1650 de 4 GB, entorno en el que se desarrolló el proyecto; en A100 el forward pass pre-tokenizado ronda los 20 ms.
- GPU de consumo: sí, cabe en cualquier GPU con al menos 1 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: el repositorio incluye `predict.py` con `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 20 ms por forward pass pre-tokenizado en A100 (excluyendo tokenización y transferencia), frente a 192,6 ms de la referencia causal Boris-2 y 193 ms de Qwen3.5-4B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acuerdo | KL | Flips opción | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `boris-ettin-150m-v12b-soup` | 150 M | 2048 | 79,20 % | 0,08640 | 2,55 % | MIT | Hugging Face |
| `boris-ettin-150m-v12b-optshuf` | 150 M | 2048 | 79,35 % | 0,08750 | 3,15 % | MIT | Hugging Face |
| `boris-ettin-150m-smol-soup` | 150 M | 2048 | 79,80 % | 0,08790 | 3,55 % | MIT | Hugging Face |
| `boris-qwen35-4b-linear-optshuf` | 4 B | No disponible | 81,00 % | 0,06918 | 4,70 % | No disponible | Hugging Face |
| `opencerebral/Boris-2` | 144 M | No disponible | 75,7–77,25 % | 0,110–0,116 | No disponible | Apache-2.0 | Hugging Face |

La comparativa muestra que el modelo de 150 M iguala o supera en consistencia frente al orden de opciones a la referencia de 4 B (2,55 % frente a 4,70 %) con un coste de cómputo unas 10 veces menor, a cambio de un acuerdo ligeramente inferior (79,20 % frente a 81,00 %) y una KL calibrada peor (0,08640 frente a 0,06918).

## Limitaciones y advertencias

- Uso restringido: el autor indica explícitamente que es un modelo de investigación y aprendizaje, no apto para producción ni para decisiones automatizadas.
- Tasa de error elevada: falla al menos 1 de las 5 respuestas en 256 de 400 casos (64,00 %), frente a 233 de 400 en Qwen3.5-4B; se recomienda mantener supervisión humana en decisiones consecuentes.
- Suelo trivial alto: elegir siempre la respuesta más común del entrenamiento ya alcanza el 48,25 % (unos 45,5 % con estado vacío), lo que reduce el margen real de mejora.
- Transferencia zero-shot sin resolver: 34,5 % en `v11z` y 45,8 % en `v11q` sobre preguntas completamente no vistas.
- Selección de llamadas a herramientas (`When2Call`) y seguridad de agentes (`safeagents`, 19,21 %) sin resolver.
- Evaluación sobre plantillas familiares: las métricas se midieron frente a distribuciones suaves del profesor en plantillas conocidas, y el split de test se había inspeccionado en experimentos previos.
- Revisión del modelo base no registrada: no se anotó la revisión original de `jhu-clsp/ettin-encoder-150m` en las notas del proyecto.
- Solo inglés: el modelo está entrenado y etiquetado únicamente para inglés.
- Sin sesgos documentados explícitamente, pero el entrenamiento incluye conjuntos de contenido sensible (toxicidad, discurso de odio) que pueden introducir sesgos no caracterizados.
- Licencia MIT con atribuciones: los 13 conjuntos de datos tienen licencias permisivas (CC-BY, Apache-2.0, CC0) cuyas atribuciones figuran en `LICENSE` y `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmariasanchez/boris-ettin-150m-v12b-soup
- Variante `boris-ettin-150m-v12b-optshuf`: https://huggingface.co/jmariasanchez/boris-ettin-150m-v12b-optshuf
- Variante `boris-ettin-150m-smol-soup`: https://huggingface.co/jmariasanchez/boris-ettin-150m-smol-soup
- Variante `boris-ettin-150m-joint`: https://huggingface.co/jmariasanchez/boris-ettin-150m-joint
- Referencia 4B: https://huggingface.co/jmariasanchez/boris-qwen35-4b-linear-optshuf
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Modelo precursor: https://huggingface.co/opencerebral/Boris-2
