# Accuknoxtechnologies/accuknox-guard-pii-1.0

## Resumen

AccuKnox Guard-PII 1.0 es un modelo guardrail de 4,5B parametros desarrollado por AccuKnox (autor: Vijay Mariappan) que combina dos funciones en una sola pasada de inferencia: la deteccion de peticiones daninas, jailbreaks e inyecciones de prompt, y la deteccion y localizacion de datos personales (PII) con offsets de caracteres sobre 47 etiquetas. Se distribuye como adaptador sobre el modelo base `vllm-sr/vela3-mini` (Vela 3.0, 4B) y se expone mediante la libreria `transformers` con `trust_remote_code=True` y una API propia (`system_one`) que acepta preguntas tipadas (`noul` para probabilidad de bloqueo, `span` para extraccion de entidades).

El modelo resuelve un problema concreto en pipelines de agentes: filtrar entradas y salidas antes de que lleguen al LLM o al usuario, sin desplegar dos modelos separados. Su relevancia practica esta en la latencia: 61 ms para la comprobacion de guard, 93 ms para PII y 153 ms para ambas en p50, con una sola peticion a la vez sobre una RTX PRO 6000. En el leaderboard unsafe-eval (ejecucion local, media de balanced accuracy sobre 6 datasets) obtiene 0,880, identico a TypeSafe Jev 1.13.0.

Es un modelo solo texto, con el componente de PII entrenado en 23 idiomas europeos y el componente de guard entrenado en ingles. La licencia declarada es Apache-2.0, aunque parte de los datos de entrenamiento del guard (lmsys/toxic-chat) tiene restricciones de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador sobre `vllm-sr/vela3-mini` (tag `qwen3_5`, `custom_code`) |
| Parametros totales | 4,5B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en el repo de 2,0 GB; no se listan formatos cuantizados) |
| Idiomas soportados | PII: 23 idiomas europeos; guard: ingles |
| Licencia | Apache-2.0 (con caveat por datos no comerciales en el entrenamiento del guard) |
| Formato de pesos | safetensors via `transformers` (`trust_remote_code=True`); no se menciona GGUF |
| Pipeline | token-classification (tambien feature-extraction en los tags) |
| Modelo base | `vllm-sr/vela3-mini` (relacion: adapter) |
| Tamano del repo | 2,0 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador montado sobre `vllm-sr/vela3-mini`, un modelo de 4B de la familia Vela 3.0 (KR Labs / vLLM Semantic Router) orientado a extraccion zero-shot y senales de enrutamiento sobre Decision 3.0. El tag `qwen3_5` sugiere una arquitectura derivada de Qwen 3.5, aunque la model card no detalla la arquitectura interna. La inferencia se realiza con codigo personalizado (`custom_code`), lo que obliga a usar `trust_remote_code=True` al cargar el modelo.

La innovacion principal es la interfaz unificada de preguntas: el metodo `system_one` recibe un diccionario `questions` con preguntas tipadas. El tipo `noul` devuelve una probabilidad de bloqueo (umbral recomendado 0,5) evaluando criterios booleanos definidos en el prompt; el tipo `span` devuelve entidades con `start`, `end`, `label`, `text` y `score`. Se puede consultar solo el guard, solo PII o ambos en la misma llamada. Para PII, `criteria: "pii"` activa las 47 etiquetas definidas en `vela3_config.json` (ruta `span.pii_wide.labels`), y se puede pasar una lista para consultar un subconjunto. El parametro `threshold` (por defecto 0,15) permite ajustar el compromiso precision/recall. No se han publicado detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Deteccion de peticiones daninas, jailbreaks e inyecciones de prompt, tanto en entradas del usuario como en respuestas de herramientas o documentos.
- Clasificacion binaria de bloqueo con probabilidad calibrada (`noul`), con umbral configurable (0,5 recomendado).
- Extraccion de PII con offsets de caracteres sobre 47 etiquetas, incluyendo datos como nombres, tarjetas de credito y numeros de identificacion.
- Enmascaramiento y redaccion de PII a partir de los spans devueltos (ejemplo `redact.py`).
- Consulta combinada de guard y PII en una sola llamada (`guard_and_pii.py`).
- Soporte multilingue limitado al componente de PII (23 idiomas europeos); el guard solo en ingles.
- No es un modelo generativo: no produce texto libre, solo probabilidades y spans.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Filtrado de entrada en agentes conversacionales: antes de reenviar el mensaje del usuario al LLM principal, se consulta la pregunta `noul` con los criterios de bloqueo; si la probabilidad es >= 0,5 se rechaza la peticion, con 61 ms de latencia p50.
- Proteccion frente a inyecciones de prompt en documentos y respuestas de herramientas: el mismo guard se aplica a contenido recuperado por RAG o devuelto por APIs, donde los ataques suelen esconderse en texto aparentemente benigno.
- Redaccion de PII en logs y trazas: se consulta `criteria: "pii"` y se sustituyen los spans devueltos por marcadores antes de persistir la conversacion, cumpliendo requisitos de minimizacion de datos.
- Cumplimiento normativo en atencion al cliente: deteccion de tarjetas, identificadores y nombres en 23 idiomas europeos para RGPD, con umbral ajustable segun el coste de falsos positivos frente a falsos negativos.
- Moderacion de salidas de modelos: comprobar la respuesta generada antes de mostrarla al usuario, usando los textos de pregunta de respuesta que aparecen en `examples/guard.py`.
- Pipeline de evaluacion de seguridad: ejecutar el modelo localmente sobre datasets de unsafe-eval para medir balanced accuracy por politica, replicando el 0,880 reportado.
- Preprocesado en sistemas de enrutamiento: al estar construido sobre `vela3-mini`, encaja en arquitecturas que ya usan senales de enrutamiento del modelo base para decidir que modelo atiende cada peticion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| unsafe-eval (media balanced accuracy, 6 datasets, ejecucion local, politica por muestra) | 0,880 | TypeSafe Jev 1.13.0: 0,880 |

| Metrica de latencia (RTX PRO 6000, una peticion a la vez, entradas cortas) | p50 |
|---|---|
| Guard | 61 ms |
| PII | 93 ms |
| Guard + PII | 153 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 2,0 GB; con 4,5B parametros en precision completa serian aproximadamente 9 GB en bf16/fp16, y alrededor de 2,5-3 GB en cuantizacion de 4 bits (estimacion, no confirmada por el autor).
- GPU recomendadas: el autor reporta latencias sobre RTX PRO 6000; por tamano, cabe en GPUs consumer de gama alta (RTX 4090, 24 GB) en bf16 y en GPUs de 8-12 GB con cuantizacion.
- Despliegue: carga via `transformers` con `trust_remote_code=True` y `device="cuda:0"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput: 61 ms (guard), 93 ms (PII) y 153 ms (ambos) en p50, con una sola peticion concurrente; no se reporta throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AccuKnox Guard-PII 1.0 | 4,5B | no disponible | unsafe-eval: 0,880 | Apache-2.0 (con datos no comerciales en entrenamiento) | Hugging Face, via transformers |
| TypeSafe Jev 1.13.0 | no disponible | no disponible | unsafe-eval: 0,880 | no disponible | no disponible |
| vllm-sr/vela3-mini (base) | 4B | no disponible | no disponible | no disponible | Hugging Face |

La unica comparativa con datos es frente a TypeSafe Jev 1.13.0, con empate en unsafe-eval (0,880). No se dispone de datos de otros guardrails o detectores de PII para comparar parametros, contexto o licencia.

## Limitaciones y advertencias

- El componente de guard solo se entreno en ingles; su eficacia en otros idiomas no esta garantizada.
- El componente de PII cubre 23 idiomas europeos, pero no se detalla la lista ni el rendimiento por idioma.
- Es un modelo solo texto: no procesa imagenes, audio ni otros formatos.
- Riesgo de falsos positivos y negativos: el umbral de PII por defecto (0,15) prioriza recall sobre precision; el umbral de bloqueo (0,5) es una recomendacion del autor y debe validarse en el dominio de uso.
- Restriccion de licencia: aunque el modelo se publica como Apache-2.0, parte de los datos de entrenamiento del guard (lmsys/toxic-chat) es solo para uso no comercial; conviene revisar `LICENSE` y `NOTICE` antes de un despliegue comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor en el entorno de inferencia; es un riesgo de seguridad a evaluar en produccion.
- Los textos de las preguntas del guard deben usarse exactamente como aparecen en la model card y en `examples/guard.py`; modificarlos puede degradar la calibracion.
- No hay informacion sobre longitud de contexto, cuantizaciones soportadas ni sesgos conocidos.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Accuknoxtechnologies/accuknox-guard-pii-1.0
- Modelo base: https://huggingface.co/vllm-sr/vela3-mini
- Leaderboard unsafe-eval: https://huggingface.co/spaces/principled-intelligence/unsafe-eval-leaderboard
- Ejemplos incluidos en el repositorio: carpeta `examples/` (`guard.py`, `pii.py`, `redact.py`, `guard_and_pii.py`)
- Configuracion de etiquetas PII: `vela3_config.json` (ruta `span.pii_wide.labels`)
