# jmariasanchez/boris-ettin-150m-v12b-optshuf

## Resumen

Boris Ettin 150M v12b (option-shuffle) es un modelo encoder de decisión de 150 millones de parámetros desarrollado por jmariasanchez, obtenido mediante ajuste fino del encoder bidireccional `jhu-clsp/ettin-encoder-150m` (arquitectura ModernBERT). No es un modelo generativo ni de chat: su tarea es puntuar opciones discretas para responder preguntas de decisión de tipo test (entre 2 y 26 opciones) dado un estado en formato JSON, devolviendo la opción más probable en una única pasada de forward.

El modelo se enmarca en el proyecto Boris Decide, orientado a explorar hasta dónde puede llegar un scorer de decisiones por debajo de 500M de parámetros con licencias permisivas (MIT) y sin destilar modelos propietarios. Frente al modelo causal original (Boris-2, 144M), el cambio a un encoder bidireccional permite puntuar todas las opciones en una sola pasada, lo que se traduce en una latencia de forward pass de ~20 ms en A100 (frente a 192,6 ms del enfoque causal pretokenizado) y un tamaño autocontenido de 575 MiB ejecutable en CPU o GPUs pequeñas.

Su relevancia radica en que, dentro de las cuatro variantes de 150M publicadas por el autor, esta es la que logra el mayor número de casos completos (148/400 con las 5 preguntas correctas) gracias al entrenamiento con permutación aleatoria del orden de opciones por época y la receta de optimización del Smol Training Playbook. El modelo está etiquetado explícitamente como de investigación y aprendizaje, no apto para producción ni para decisiones automatizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional ModernBERT (Ettin encoder) |
| Parametros totales | 150M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | MAX_LEN=2048 tokens (QUESTION_CAP=128 para la pregunta) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-150m`, un encoder bidireccional de la familia ModernBERT de 150M de parámetros. La entrada sigue el formato `[CLS] question [SEP] [MASK] option1 [MASK] option2 ... [SEP] state [SEP]`, con un tope de 128 tokens para la pregunta y 2048 tokens de longitud máxima total. Cada opción se marca con un token `[MASK]` y se puntúa en la misma pasada, de modo que el coste de inferencia no escala con el número de opciones.

El entrenamiento se realizó en dos fases: primero una etapa general multi-redacción (`out-v12b`, dataset `data-v12`, 6 épocas) y después un ajuste fino tipado de Stage-3 sobre `train-typed.jsonl` durante 10 épocas, con batch 16, learning rate 2e-5, AdamW (β₁=0,9, β₂=0,95), weight decay 0,10 aplicado con 0,0 en embeddings, norms y biases, y un schedule WSD con 20% de decaimiento. La innovación clave de esta variante es la permutación aleatoria del orden de opciones en cada época, que reduce los flips por orden de opciones hasta el 3,15% (63/2.000) y elimina por construcción los flips por orden de pregunta (0,00%). El entrenamiento usó la semilla 0; con tres semillas se obtuvieron 148, 139 y 139 casos completos.

Los datos de ajuste provienen de 13 fuentes permisivas (CC-BY, Apache-2.0 y CC0), entre ellas `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `legacy-datasets/banking77`, `google/civil_comments`, `clinc/clinc_oos`, `davidheineman/consumer-finance-complaints-large`, `tasksource/esci`, `google-research-datasets/go_emotions`, `ucberkeley-dlab/measuring-hate-speech`, `nvidia/HelpSteer2`, `tasksource/procedural-typed-decisions`, `allenai/qasc`, `LocalLLaMA/typed-decisions` y `alisawuffles/WANLI`. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Puntuación de decisiones de tipo test: dado un estado JSON y una pregunta con entre 2 y 26 opciones distintas, devuelve la opción más probable.
- Evaluación de todas las opciones en una sola pasada de forward (encoder bidireccional), con coste independiente del número de opciones.
- Estabilidad frente al orden: 3,15% de flips al permutar opciones y 0,00% de flips al permutar preguntas.
- Calibración de probabilidades mediante temperatura global (T=1,12202) con KL calibrada de 0,08750.
- Capacidades multilingües: no; solo inglés.
- Tool calling / function calling: no disponible como capacidad nativa; el autor señala que la selección de tool calls (`When2Call`) sigue sin resolverse.
- Modo thinking, visión o audio: no dispone de ninguna de estas capacidades.
- No es un modelo de generación de texto ni de chat; no se promete widget de inferencia alojado.

## Casos de uso

- Evaluación de decisiones en investigación: el modelo permite comparar recetas de entrenamiento (permutación de opciones, WSD, Smol Playbook) sobre un benchmark controlado de 400 casos y 2.000 decisiones (`LocalLLaMA/typed-decisions`), sirviendo como línea base reproducible para estudiar calibración y estabilidad de scorers pequeños.
- Clasificación de intenciones en atención al cliente: con datos como `banking77` o `clinc_oos`, el modelo puede asignar una consulta de usuario a una de las intenciones predefinidas en una sola pasada, con latencia de ~20 ms en A100, adecuado para prototipos de enrutamiento de tickets.
- Moderación de contenido en fase de prototipo: entrenado con `civil_comments`, `measuring-hate-speech` y `Aegis-AI-Content-Safety-Dataset-2.0`, puede puntuar opciones de categoría de toxicidad o seguridad; siempre con revisión humana obligatoria dado su 63% de casos con al menos un fallo.
- Análisis de emociones y opiniones: el uso de `go_emotions` y `WANLI` permite clasificar reseñas o comentarios en categorías emocionales o de inferencia de lenguaje natural en pipelines de análisis exploratorio.
- Selección de respuestas en entornos con estado estructurado: al aceptar un `state` JSON y preguntas con opciones, encaja en simulaciones de agentes o entornos de decisión donde el estado se serializa y las acciones son discretas y acotadas.
- Estudio de robustez y calibración: los flips por permutación de opciones (3,15%) y la KL calibrada lo convierten en una herramienta para medir sesgo posicional en modelos de decisión de pequeño tamaño, replicable en una GTX 1650 de 4 GB.
- Evaluación comparativa frente a modelos mayores: el autor lo usa como referencia de 150M frente a un modelo de 4B (`boris-qwen35-4b-linear-optshuf`), útil para estudios de escalado en tareas de decisión.

## Benchmarks y rendimiento

Resultados sobre `LocalLLaMA/typed-decisions` (400 casos / 2.000 decisiones), comparados con las otras variantes de 150M del mismo autor y con la referencia de 4B:

| Modelo | Casos completos (all-5 / 400) | Acuerdo con profesor | KL calibrada (T global) | Flips de opción | Flips de pregunta |
|---|---:|---:|---:|---:|---:|
| boris-ettin-150m-v12b-optshuf (este) | 148 (37,00%) | 79,35% (1587/2000) | 0,08750 | 3,15% | 0,00% |
| boris-ettin-150m-smol-soup | 147 | 79,80% | 0,08790 | 3,55% | 0,00% |
| boris-ettin-150m-v12b-soup | 144 | 79,20% | 0,08640 | 2,55% | 0,00% |
| boris-ettin-150m-joint (v13) | 138 | 78,50% | 0,08906 | 12,95% | 7,05% |
| boris-qwen35-4b-linear-optshuf (referencia 4B) | 167 | 81,00% | 0,06918 | 4,70% | 6,75% |

Comprobaciones externas del modelo (precisión de acuerdo): `typed-heldq` 86,60%, `procedural` 50,00%, `fast-decisions` 48,88%, `contested` 43,97%, `nostate` 44,00% y `safeagents` 18,91%. Suelo de referencia: elegir siempre la respuesta más frecuente del entrenamiento da un 48,25% (≈45,5% con estado vacío). Transferencia zero-shot a preguntas completamente no vistas: `v11z` 34,5% y `v11q` 45,8%.

## Requisitos de hardware

- VRAM estimada: el autor indica 575 MiB autocontenido, ejecutable en CPU o en GPUs pequeñas; el repo safetensors ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el proyecto se inició sobre una GTX 1650 de 4 GB. En A100 el forward pass pretokenizado mide ~20 ms.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o superiores (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: inferencia directa con `predict.py` (requiere `requirements.txt` y un JSON con `state` y `questions`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se promete widget de inferencia alojado.
- Latencia y throughput: ~20 ms por forward pass en A100 pretokenizado (excluyendo tokenización y transferencia), frente a 192,6 ms del enfoque causal de Boris-2; ~193 ms para la referencia de 4B. El throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (all-5 / acuerdo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boris-ettin-150m-v12b-optshuf | 150M | 2048 tokens | 148/400 · 79,35% | MIT | Hugging Face (jmariasanchez) |
| boris-ettin-150m-smol-soup | 150M | 2048 tokens | 147/400 · 79,80% | MIT | Hugging Face (jmariasanchez) |
| boris-ettin-150m-v12b-soup | 150M | 2048 tokens | 144/400 · 79,20% | MIT | Hugging Face (jmariasanchez) |
| boris-qwen35-4b-linear-optshuf | 4B | no disponible | 167/400 · 81,00% | no disponible | Hugging Face (jmariasanchez) |
| opencerebral/Boris-2 (línea base causal) | 144M | no disponible | ~75,7-77,25% de acuerdo (KL 0,110-0,116) | Apache-2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, clasificadores de intención o encoders ModernBERT estándar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo falla al menos una de las 5 respuestas en 252 de 400 casos (63,00%), frente a 233/400 de la referencia de 4B; las decisiones consecuentes deben quedar siempre en manos humanas.
- El suelo trivial de elegir la respuesta más frecuente ya alcanza el 48,25%, por lo que la mejora real sobre una heurística simple es moderada.
- Transferencia zero-shot a preguntas no vistas sin resolver (34,5%-45,8%), selección de tool calls (`When2Call`) sin resolver y seguridad de agentes muy baja (`safeagents` 18,91%, frente a 29,95% de `out-v11b-s1-fit`).
- Solo inglés; no hay capacidades multilingües.
- Riesgo de alucinación: no es un modelo generativo, pero puede asignar alta probabilidad a opciones incorrectas en plantillas no familiares; las métricas se midieron contra distribuciones suaves del profesor en plantillas conocidas.
- El split de test había sido inspeccionado en experimentos anteriores, lo que puede inflar ligeramente las métricas reportadas.
- La revisión original del modelo base `jhu-clsp/ettin-encoder-150m` no quedó registrada en las notas del proyecto.
- Licencia MIT permisiva, pero el autor restringe explícitamente el uso a investigación y aprendizaje, no a producción ni a decisiones automatizadas; las 13 fuentes de datos tienen atribuciones CC-BY, Apache-2.0 y CC0 recogidas en `LICENSE` y `NOTICE`.
- No dispone de widget de inferencia alojado ni de integraciones documentadas con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmariasanchez/boris-ettin-150m-v12b-optshuf
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Variante smol-soup: https://huggingface.co/jmariasanchez/boris-ettin-150m-smol-soup
- Variante v12b-soup: https://huggingface.co/jmariasanchez/boris-ettin-150m-v12b-soup
- Variante joint (v13): https://huggingface.co/jmariasanchez/boris-ettin-150m-joint
- Referencia 4B: https://huggingface.co/jmariasanchez/boris-qwen35-4b-linear-optshuf
- Línea base causal Boris-2: https://huggingface.co/opencerebral/Boris-2
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
