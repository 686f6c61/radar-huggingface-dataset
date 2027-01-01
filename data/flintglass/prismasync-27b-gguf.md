# flintglass/PrismAsync-27B-GGUF

## Resumen

PrismAsync-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/PrismAsync-27B, un ajuste fino (PEFT LoRA) de Qwen/Qwen3.8-27B orientado a programacion concurrente en Python con `asyncio`. Lo desarrolla el usuario flintglass y se entrena sobre el corpus sintetico flintglass/PrismAsync-Hard-Corpus, con verificacion por ejecucion real de cada implementacion frente a arneses visibles y ocultos de concurrencia. El modelo base es denso, con 26.895.998.464 parametros segun los metadatos del Hub, y la distribucion GGUF ocupa 16,7 GB en el repositorio.

El problema que aborda es muy concreto: generar codigo `asyncio` correcto en condiciones dificiles, verificando limites reales de concurrencia, propagacion de cancelaciones, gestion de timeouts, backpressure y ausencia de tareas en segundo plano filtradas. Frente al modelo base identico, el autor reporta una mejora de +11,40 puntos en Pass@1 sobre el conjunto combinado de pruebas visibles y ocultas (de 40,60 % a 52,00 %), con una reduccion del 8,8 % en tokens de salida medios.

Es relevante ahora porque los modelos generalistas suelen fallar en patrones concurrentes sutiles de Python y porque la distribucion GGUF permite desplegar el modelo en llama.cpp y Ollama sin infraestructura adicional, con licencia Apache-2.0 en toda la cadena (base, corpus y adaptador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B), ajuste fino con PEFT LoRA |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: `PrismAsync-27B-Q4_K_M.gguf`, 15,59 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el adaptador LoRA original esta en flintglass/PrismAsync-27B |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27B parametros (26,9 mM segun metadatos). No se especifica en la informacion disponible la arquitectura interna del base (atencion, normalizacion, tipo de tokenizador) ni el numero de capas o dimensiones ocultas. La model card no indica si el ajuste empleo RLHF o DPO; se describe unicamente el ajuste supervisado sobre el corpus sintetico.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismAsync-Hard-Corpus, un conjunto sintetico generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado dos veces mediante ejecucion real en Python 3.10 con `asyncio`. Cada implementacion se ejecuta contra arneses visibles y arneses ocultos adversariales que comprueban limites de concurrencia, propagacion de cancelacion, manejo de timeouts, backpressure y cero tareas en segundo plano filtradas. La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=2`). La model card no detalla el volumen de tokens del corpus ni la composicion exacta del dataset mas alla de la naturaleza sintetica y el dominio de concurrencia en memoria.

## Capacidades

- Generacion de codigo Python centrado en `asyncio`: tareas, `gather`, semaforos, colas, cancelacion y timeouts.
- Razonamiento tecnico sobre concurrencia: limites de paralelismo, backpressure y ciclo de vida de tareas.
- Verificacion implicita de patrones concurrentes dificiles gracias al entrenamiento con arneses de ejecucion.
- Capacidad conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Formato GGUF listo para inferencia con llama.cpp y Ollama.
- Capacidades multilingues: no disponibles (la model card no documenta idiomas; el dominio es codigo Python y, presumiblemente, instrucciones en ingles).
- Tool calling, modo thinking, vision o audio: no documentados en la informacion disponible.

## Casos de uso

- Generacion de codigo `asyncio` en produccion: el ajuste verifica cancelacion, timeouts y backpressure, por lo que es adecuado para servicios que gestionan muchas conexiones concurrentes y necesitan evitar fugas de tareas.
- Revision automatica de codigo concurrente: integrar el modelo en un pipeline de CI/CD para auditar funciones `asyncio` y detectar semaforos mal dimensionados, `await` faltantes o tareas sin `try/except` de cancelacion.
- Asistentes de copiloto para equipos de backend Python: completar plantillas de clientes concurrentes con reintentos, `asyncio.Queue` con limite y gestion de `asyncio.timeout` (`Python 3.11+` o equivalente con `wait_for` en versiones anteriores).
- Migracion de codigo sincrono a `asyncio`: tareas de refactor donde el modelo reescribe funciones bloqueantes en corotinas con semaforos y backpressure adecuados.
- Generacion de clientes HTTP/websocket en memoria y pruebas unitarias con `pytest` y `asyncio`: el modelo esta entrenado con arneses sin sockets reales, lo que encaja con pruebas hermeticas en CI.
- Educacion y formacion en concurrencia: elaborar ejercicios y soluciones sobre cancelacion y backpressure con explicaciones verificables por ejecucion.
- Prototipado rapido de utilidades de concurrencia: `gather` con limite, `TaskGroup` (si la version de Python lo soporta), patrones de `shield` y limpieza de recursos.
- Despliegue local en estaciones de trabajo con Ollama para consultas interactivas sobre diseno de sistemas concurrentes.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al adaptador PrismAsync-27B (mismo base y datos) evaluado en `hard_test` con `n=500`, comparando el modelo entrenado con el base identico y otros modelos. La model card no aclara si estas cifras se miden sobre la cuantizacion Q4_K_M o sobre los pesos completos.

| Modelo | All-Async Pass@1 | Hygiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismAsync-27B (27B denso) | 52,00 % | 93,0 % | 71,2 % | 52,0 % | 854,8 |
| Gemma-4-31B-IT | 51,20 % | 98,0 % | 70,6 % | 51,2 % | 898,2 |
| Base identico (Qwen/Qwen3.8-27B) | 40,60 % | 93,6 % | 59,2 % | 40,6 % | 937,6 |
| Qwen3.8-27B | 39,20 % | 94,6 % | 58,6 % | 39,2 % | 963,9 |
| GPT-OSS-120B | 31,80 % | 90,0 % | 51,2 % | 31,8 % | 1414,3 |
| DeepSeek-V3.2 | 25,20 % | 84,0 % | 44,4 % | 25,2 % | 1370,7 |
| Qwen3.6-35B-A3B | 19,80 % | 80,2 % | 35,8 % | 19,8 % | 1312,2 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 a 18 GB para Q4_K_M a contexto 8192, sumando pesos (15,59 GB) y cache KV segun la implementacion. El repositorio completo ocupa 16,7 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para produccion con contexto amplio; en consumer, RTX 4090 24 GB o RTX 3090 24 GB permiten cargar Q4_K_M con margen. GPUs de 16 GB (por ejemplo RTX 4080) quedan al limite y requieren contexto reducido.
- Despliegue: `llama-server -hf flintglass/PrismAsync-27B-GGUF:Q4_K_M --port 8080 -c 8192` o `ollama run hf.co/flintglass/PrismAsync-27B-GGUF:Q4_K_M`; compatible con llama.cpp y Ollama. vLLM y TGI no estan documentados para esta distribucion GGUF.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones; solo se conoce la media de tokens de salida en evaluacion (854,8 tokens, -8,8 % respecto al base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Async Pass@1 | Licencia | Distribucion |
|---|---|---|---|---|---|
| PrismAsync-27B-GGUF | 26,9 mM (denso) | no disponible | 52,00 % | Apache-2.0 | GGUF (Q4_K_M) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 40,60 % (base identico) | no disponible en la ficha | pesos completos |
| Gemma-4-31B-IT | 31B | no disponible | 51,20 % | no disponible en la ficha | pesos completos |
| GPT-OSS-120B | 120B | no disponible | 31,80 % | no disponible en la ficha | pesos completos |
| DeepSeek-V3.2 | no disponible | no disponible | 25,20 % | no disponible en la ficha | pesos completos |

El dato diferencial es que PrismAsync-27B supera a modelos de mayor tamano en la tarea concreta de concurrencia `asyncio`, manteniendo Apache-2.0 en toda la cadena y un empaquetado GGUF listo para consumer GPU.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; el ajuste se centra en una tarea muy especifica y no hay datos sobre comportamiento fuera de dominio.
- Dominio limitado: el entrenamiento se ha realizado con arneses en memoria sin sockets, disco ni hilos del sistema operativo; el rendimiento en escenarios con I/O real, red o `multiprocessing` no esta medido.
- Contexto: no se publica la longitud de contexto efectiva del modelo; el ejemplo de despliegue usa 8192 tokens, que no debe asumirse como maximo del base.
- Cuantizacion: solo se publica Q4_K_M; no hay variantes Q5, Q6, Q8 ni pesos en safetensors en esta ficha, lo que limita la evaluacion de perdida por cuantizacion.
- Idioma: no se documentan idiomas soportados; la model card esta redactada en ingles y no confirma capacidades en castellano.
- Licencia: Apache-2.0 permite uso comercial; conviene verificar la cadena de licencias del modelo base Qwen/Qwen3.8-27B en el Hub antes de un despliegue comercial.
- Trazabilidad: los benchmarks son del autor y se basan en un conjunto sintetico; conviene validarlos con evaluaciones propias en el dominio de destino.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismAsync-27B-GGUF
- Adaptador LoRA original: https://huggingface.co/flintglass/PrismAsync-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo generador del corpus (mencionado en la model card): https://huggingface.co/google/gemma-4-26b-a4b-it
