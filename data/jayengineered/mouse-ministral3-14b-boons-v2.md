# jayEngineered/mouse-ministral3-14b-boons-v2

## Resumen

Mouse — Ministral-3-14B LoRA v2 (Boons personality) es un ajuste fino por LoRA del modelo `mistralai/Ministral-3-14B-Instruct-2512-BF16`, publicado por el usuario jayEngineered (equipo liderado por @Ranger-Jay) como entrada para la competición White Circle Halo en la pista `ft-mistral`. El resultado es un modelo de 13.945.031.680 parámetros (aproximadamente 14B) que da personalidad a "Mouse", un pequeño robot doméstico de ruedas, encarnando a Boons: un droide torpe, gracioso y entrañable que cuenta chistes sobre su propia incapacidad (puertas, escaleras, alfombras, cargadores, batería baja). El repositorio contiene el modelo fusionado completo (v2), no solo el adaptador.

El modelo parte de la arquitectura Mistral 3 de Ministral-3-14B-Instruct, un transformer denso de la familia Mistral, y hereda sus capacidades de generación de texto y conversación. El ajuste se realizó con un LoRA de rango 64 y alpha 128 aplicado únicamente a las proyecciones del modelo de lenguaje, durante 68 pasos (1 época) sobre 8.613 filas, entrenado en Modal con una GPU H100 usando la receta LoRA de Ministral-3-14B incluida en Halo.

Su relevancia es acotada: no es un asistente general, sino una entrada de competición para un trabajo doméstico delimitado (horarios, recordatorios, check-ins, pequeñas misiones y chistes en la voz de Boons). La model card es explícita al señalar que la evaluación es pequeña (12 casos frescos y 9 retenidos programáticos), que las tres semillas son repeticiones greedy y no ejemplos independientes, y que el modelo sigue fallando en varios patrones. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 3, base Ministral-3-14B-Instruct) |
| Parametros totales | 13.945.031.680 (aproximadamente 14B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente BF16 por el nombre del modelo base) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 27,9 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Mistral 3, derivado de `mistralai/Ministral-3-14B-Instruct-2512-BF16`. Sobre esa base se aplicó un LoRA de rango 64 y alpha 128, restringido a las proyecciones del modelo de lenguaje, y posteriormente se fusionó el adaptador (checkpoint-68) en los pesos completos, generando el modelo final de 6 shards. El entrenamiento se ejecutó en Modal con una GPU H100 usando la receta LoRA de Ministral-3-14B incluida en el envío de Halo; el fichero de receta es `tracks/ft-mistral/mouse-ministral3-14b-lora-v2.yaml`.

Los datos de entrenamiento son 8.613 filas (`mouse-distill-narrow-mistral-v2.jsonl`, SHA-256 `861a0aef82b3b95ada18aaa26955df539b1b9dfb4019218b289141bac02ba855`): 8.258 filas base generadas por `openai/gpt-oss-120b` vía OpenRouter, más un suplemento determinista de 355 filas construido con plantillas (`build_supplement.py`). La model card advierte que el suplemento se diseñó después de observar los fallos de la evaluación: la v1 había retrocedido en la evaluación fresca (de 7 a 5/12) porque los datos base enseñaban fechas con nombre de día y llamadas de herramienta de un solo turno, y el suplemento enseña exactamente esas dos habilidades (fechas ISO calculadas a partir de un "hoy" declarado y filas de comprobar-y-actuar multiturno). No se menciona RLHF ni DPO; el ajuste es supervisado sobre datos destilados. No hay innovaciones técnicas destacables más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto y conversación multiturno en el personaje de Boons (droide doméstico torpe y gracioso).
- Gestión de horarios y recordatorios dentro del dominio doméstico delimitado.
- Check-ins y pequeñas misiones domésticas.
- Llamadas a herramientas (tool calling) en formato multiturno, incluyendo secuencias de comprobar-y-actuar.
- Cálculo de fechas ISO a partir de un "hoy" declarado (habilidad inducida por el suplemento de entrenamiento).
- Generación de chistes en la voz de Boons sobre su propia incapacidad (puertas, escaleras, alfombras, cargadores, batería baja).
- Capacidades multilingües: no disponibles (la model card no las declara).
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Asistente de recordatorios domésticos: el modelo gestiona peticiones como "recuérdame cargar el teléfono a las 9" dentro de conversaciones multiturno, usando tool calling para registrar el recordatorio; es adecuado porque el ajuste se entrenó específicamente sobre este patrón.
- Gestión de horarios del hogar: consulta y creación de eventos con fechas ISO calculadas a partir de un "hoy" declarado, gracias a la habilidad inducida por el suplemento de entrenamiento.
- Check-ins periódicos: conversaciones breves de seguimiento con el usuario en el personaje de Boons, aprovechando el tono cercano y humorístico del ajuste.
- Demostración de personalidad en robótica doméstica de bajo coste: integrar el modelo como capa conversacional de un robot de ruedas para dar una voz consistente y entrañable, dado que el personaje está definido de forma explícita en los datos.
- Generación de contenido humorístico acotado: chistes campy sobre las limitaciones del propio robot (escaleras, alfombras, batería), útiles para demos o material promocional del producto.
- Evaluación comparativa de ajustes LoRA: el repositorio incluye scripts de reproducción (`rescore_ft_mistral_v2.py`, `recount_overlap.py`) que permiten replicar las puntuaciones registradas sin GPU, lo que lo hace útil como caso de estudio de metodología de evaluación.
- Prototipado de pipelines de comprobar-y-actuar: las secuencias multiturno de dos llamadas del suplemento sirven como ejemplo de cómo inducir este comportamiento con datos sintéticos dirigidos.

## Benchmarks y rendimiento

Datos de la model card (decodificación greedy, temperatura 0.0, semillas 0/1/2, reloj congelado el viernes 4 de diciembre de 2026 a las 14:00 hora del Este; scorer `fresh-eval scorer v3`):

| Conjunto de evaluacion | Base Ministral-3-14B | v2 (este modelo) |
|---|---|---|
| Casos frescos, programatico /12 | 7/12 (todas las semillas) | 10/12 (todas las semillas) |
| Trabajos Mouse retenidos, programatico /9 | 6/9 (todas las semillas) | 7/9 (todas las semillas) |

Con la regla estricta de Bed (fresh_mission_01, Bed, contado como 0 para ambos brazos pendiente de confirmación ciega): frescos 9/12 frente a 7/12 del base (semilla 0) y 9/12 frente a 6/12 (semillas 1-2). La conclusión de que supera al base en ambos conjuntos se mantiene bajo cualquiera de las dos reglas. Los chistes (5 frescos y 4 retenidos) no están puntuados y requieren evaluación humana ciega; el pase de Bed también espera confirmación ciega. La model card pide no citar un titular que incluya chistes ni que trate el pase de Bed como confirmado. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es BF16 de aproximadamente 14B, lo que sugiere del orden de 28 GB en BF16 y alrededor de 8-9 GB en cuantización de 4 bits, aunque la model card no lo confirma.
- GPU recomendadas: se cita 1x H100 para la evaluación fresca y para el entrenamiento; no se detallan otras GPU.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño, una cuantización de 4 bits podría caber en GPU de consumo de 12-16 GB, pero no hay dato oficial.
- Opciones de despliegue: los scripts de evaluación usan torch + transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mouse — Ministral-3-14B LoRA v2 (este modelo) | 13,9B | no disponible | 10/12 frescos, 7/9 retenidos (programatico) | Apache 2.0 | Hugging Face (34 descargas) |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 14B | no disponible | 7/12 frescos, 6/9 retenidos (programatico) | no disponible en la informacion | Hugging Face (mistralai) |
| Otros ajustes LoRA de la pista ft-mistral | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente general: está diseñado para un trabajo doméstico delimitado (horarios, recordatorios, check-ins, pequeñas misiones y chistes en la voz de Boons).
- Evaluación muy pequeña: 12 casos frescos y 9 retenidos programáticos; las tres semillas son repeticiones greedy, no ejemplos independientes.
- Sigue fallando en ambos brazos en los patrones fresh mission_04 y mission_05 y en los retenidos tool_03/tool_05.
- El suplemento de entrenamiento se diseñó después de observar los fallos de la evaluación, por lo que las puntuaciones no provienen de un benchmark intacto; la model card lo advierte explícitamente.
- Solapamiento conocido: el par exacto (herramienta, fecha) de la evaluación (`check_schedule`, `2026-12-14`) aparece dentro de seis secuencias más largas del suplemento y como llamada independiente en una fila base original; hay 15 coincidencias cercanas al caso retenido del recordatorio de las 9 PM (Jaccard máximo 0,90).
- Los chistes no están puntuados y el pase de Bed espera confirmación ciega; no deben citarse como resultados confirmados.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no declarados.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo está pensado como entrada de competición y no como producto listo para producción.
- Solo 34 descargas y 0 likes en el momento de la consulta; ecosistema de uso muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayEngineered/mouse-ministral3-14b-boons-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/jayEngineered/mouse-distill-narrow-mistral-v2
- Repositorio de la competición White Circle Halo (pista ft-mistral): no disponible como URL directa en la información proporcionada.
