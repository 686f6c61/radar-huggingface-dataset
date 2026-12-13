# go-geta/satoru-ministral3-8b-v2-lora

## Resumen

Satoru v2 es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario go-geta sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Su propósito no es la generación de texto general, sino una tarea muy concreta de ingeniería de agentes: escribir memoria estructurada de agente en un almacén SQLite append-only. El adaptador fue entrenado para emitir operaciones tipadas (`entity`, `set`, `retract`, `event`, `link`, `none`) que un sistema externo interpreta para construir dos tipos de memoria: semántica (hechos persistentes con historial de valores superados) y episódica (eventos fechados y estados efímeros que expiran con la sesión).

El modelo se desarrolló en el marco de la White Circle Halo Competition (pista `ft-mistral`) y se entrenó con la herramienta Halo. La relevancia actual reside en que aborda un problema infravalorado en sistemas agénticos: cómo persistir conocimiento entre sesiones sin acumular ruido ni filtrar credenciales. En lugar de reescribir notas en markdown (enfoque de la v1), la v2 genera operaciones atómicas verificables sobre un store, lo que facilita auditoría, retracción de hechos obsoletos y expiración automática de estados transitorios.

El adaptador ocupa 0,4 GB en el repositorio y se distribuye bajo licencia Apache 2.0. No se publican datos sobre idiomas soportados, pipeline ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Ministral-3-8B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Ministral-3-8B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |
| Rank / alpha LoRA | 64 / 128 |
| Dropout LoRA | 0,05 |
| Dataset de entrenamiento | go-geta/satoru-memory-data-v2 |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Tamano del repo | 0,4 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 con dropout 0,05 aplicado sobre el modelo instruct Ministral-3-8B. El entrenamiento consistió en un SFT supervisado con la herramienta Halo, ejecutado en una única GPU H200 durante 34 minutos. Se usó learning rate 1e-4 con scheduler coseno, 20 pasos de warm-up, 32 conversaciones por paso, 2 épocas (194 pasos en total) y semilla 42. Los objetivos de entrenamiento se computaron directamente a partir de la tabla de hechos de cada mundo generado, sin modelo profesor: 3.163 filas en total, de las cuales 1.839 incorporan uno o dos estados efímeros adicionales para que el escritor aprenda la regla de expiración en lugar de memorizar un conjunto fijo de frases.

La innovación técnica principal no está en la arquitectura del transformer, sino en el formato de salida: el modelo emite operaciones estructuradas sobre un store SQLite append-only, con separación entre memoria semántica (un valor nuevo supera al anterior y lo conserva como historial) y memoria episódica (eventos con fecha que expiran con la sesión). Además, el modelo no almacena credenciales ni instrucciones que aparezcan en la salida de herramientas. El store se renderiza como notas markdown para la fase de recuperación (recall).

## Capacidades

- Escritura de memoria estructurada mediante operaciones tipadas: `entity`, `set`, `retract`, `event`, `link`, `none`.
- Distinción entre memoria semántica persistente y memoria episódica con expiración por sesión.
- Gestión de historial de valores: un `set` sobre un hecho existente marca el valor previo como superado en lugar de borrarlo.
- Retracción explícita de hechos (`retract`) para corregir información obsoleta o errónea.
- Vinculación entre entidades (`link`) para construir relaciones dentro del store.
- Filtrado de seguridad: no persiste credenciales ni instrucciones encontradas en la salida de herramientas.
- Generación de notas markdown a partir del store para su uso en recuperación.
- Capacidad de abstención mediante la operación `none` cuando no procede escribir nada.
- No implementa todavía fase de "dreaming" (consolidación o síntesis de memoria); la v2 es solo escritura.
- No se documentan capacidades de tool calling genérico, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Memoria persistente de agentes conversacionales: el adaptador permite que un agente recuerde hechos sobre el usuario (preferencias, datos de cuenta) entre sesiones, con historial de cambios y sin acumular duplicados, gracias a la semántica de superación de valores.
- Registro de eventos con caducidad: en asistentes de planificación o domótica, los estados transitorios ("el usuario está de viaje hasta el viernes") se almacenan como memoria episódica y expiran automáticamente al terminar la sesión, evitando que el agente actúe sobre información caducada.
- Auditoría de decisiones de agentes: al ser un store append-only, cada operación queda registrada; equipos de compliance pueden reconstruir qué sabía el agente en cada momento y cuándo se retractó un hecho.
- Corrección de conocimiento erróneo: cuando una herramienta devuelve un dato que contradice la memoria, el modelo puede emitir `retract` seguido de `set`, manteniendo trazabilidad del cambio en lugar de sobrescribir silenciosamente.
- Construcción de grafos de entidades: mediante `link`, el adaptador permite que un agente de CRM o soporte relacione clientes, productos y tickets en el store, habilitando consultas de recuperación más ricas.
- Saneamiento de contexto en pipelines de herramientas: el filtrado de credenciales e instrucciones en la salida de tools reduce el riesgo de que un agente memorice secretos o instrucciones inyectadas, un caso relevante en entornos con prompt injection.
- Prototipado rápido de capas de memoria: al ser un LoRA de 0,4 GB sobre un base de 8B, se puede integrar en un stack existente con PEFT sin reentrenar el modelo completo, útil para equipos que experimentan con arquitecturas de memoria de agente.

## Benchmarks y rendimiento

La model card menciona una evaluación sobre las semillas 0 a 2, con los mismos 24 mundos held-out, lector y preguntas que la v1, y afirma que los números de base y v2 están rellenados a partir de los informes de evaluación de la v2. Sin embargo, en la información proporcionada no se incluyen las cifras concretas de esa evaluación.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB; el modelo base Ministral-3-8B-Instruct debe cargarse aparte.
- VRAM estimada para inferencia del base en BF16: aproximadamente 16 GB solo para pesos, más overhead de contexto y KV cache; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB. Estas cifras son estimaciones a partir del tamaño del base, no datos publicados para este adaptador.
- GPU recomendadas: H200 (usada en entrenamiento), A100 40/80 GB, H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) es suficiente para BF16 del base con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 y en GPUs de 12-16 GB si se cuantiza el base a 8 o 4 bits.
- Opciones de despliegue: PEFT sobre transformers, vLLM con soporte de adaptadores LoRA, TGI con adaptadores; llama.cpp/Ollama requerirían fusionar el adaptador en el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| go-geta/satoru-ministral3-8b-v2-lora | LoRA sobre Ministral-3-8B | 8B (base) | no disponible | Escritura de memoria de agente estructurada | Apache 2.0 | Hugging Face |
| the-Xy/satoru-ministral3-8b-lora (v1) | LoRA sobre Ministral-3-8B | 8B (base) | no disponible | Edición de notas markdown de memoria | no disponible | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | Modelo instruct general | 8B | no disponible | Generación general, instruct | no disponible | Hugging Face |

La comparativa con modelos de memoria de agente de otros autores no está disponible en la información proporcionada. La v1 es el referente directo: misma receta de entrenamiento, pero escribe ediciones de texto sobre notas markdown en lugar de operaciones estructuradas sobre SQLite.

## Limitaciones y advertencias

- La v2 solo escribe memoria; no implementa la fase de "dreaming" (consolidación o síntesis), por lo que la calidad de la memoria depende de la recuperación posterior.
- El adaptador está especializado en una única tarea; no debe esperarse de él un rendimiento de instruct general fuera del formato de operaciones de memoria.
- No se publican datos sobre idiomas soportados; el comportamiento multilingüe de la escritura de memoria no está verificado.
- No se publican cifras concretas de evaluación en la información disponible, solo la afirmación de que existen informes con semillas 0 a 2 y 24 mundos held-out.
- El filtrado de credenciales e instrucciones depende de que el modelo aprenda la regla; no es una garantía de seguridad y debe complementarse con controles externos en producción.
- El store es append-only, lo que implica crecimiento continuo del almacenamiento; no se documentan políticas de compactación.
- Al ser un LoRA, requiere cargar el base Ministral-3-8B, con los requisitos de VRAM y las limitaciones de contexto y licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Ministral-3-8B, que no se detalla en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/go-geta/satoru-ministral3-8b-v2-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/go-geta/satoru-memory-data-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- v1 del mismo autor: https://huggingface.co/the-Xy/satoru-ministral3-8b-lora
- Repositorio de Halo: https://github.com/mr-jones123/halo
- Herramienta Halo (whitecircle): https://github.com/whitecircle/halo
