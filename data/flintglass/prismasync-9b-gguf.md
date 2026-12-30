# flintglass/PrismAsync-9B-GGUF

## Resumen

PrismAsync-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/PrismAsync-9B, un ajuste fino (LoRA fusionado) de Qwen/Qwen3.5-9B especializado en programacion concurrente con `asyncio` en Python. Lo desarrolla el usuario flintglass y esta entrenado exclusivamente sobre el corpus sintetico flintglass/PrismAsync-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado mediante ejecucion real en Python 3.10.

El modelo resuelve un problema muy concreto: la generacion de codigo asincrono correcto en escenarios dificiles (propagacion de cancelaciones, timeouts, backpressure y ausencia de tareas en segundo plano filtradas). Segun la model card, el ajuste eleva el Pass@1 en pruebas de concurrencia de 8,40% a 43,80% frente al modelo base identico, con una reduccion del 32,8% en tokens de salida.

Su relevancia radica en que demuestra que un ajuste fino pequeno y verificado por ejecucion puede superar a modelos mucho mayores en una tarea de sistemas acotada, y todo ello bajo licencia Apache-2.0 con pesos de 8.953.803.264 parametros en un unico archivo GGUF Q4_K_M de 5,29 GB listo para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-9B) con ajuste LoRA fusionado |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismAsync-9B-Q4_K_M.gguf, 5,29 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 8.953.803.264 parametros. Sobre esa base se aplica un ajuste fino mediante adaptador LoRA PEFT (publicado aparte en flintglass/PrismAsync-9B) y se distribuye la version cuantizada a Q4_K_M en GGUF, con un tamano de repositorio de 5,7 GB.

El entrenamiento utiliza unicamente el dataset sintetico flintglass/PrismAsync-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado dos veces mediante ejecucion en vivo sobre Python 3.10 `asyncio`. Cada implementacion se ejecuta contra arneses visibles y ocultos que comprueban limites reales de concurrencia, propagacion de cancelaciones, gestion de timeouts, backpressure y cero tareas en segundo plano filtradas. La seleccion de checkpoint se realizo estrictamente sobre validacion, con best_epoch=2. No se indica en la informacion disponible si hubo RLHF, DPO ni detalles de composicion del dataset mas alla de su origen sintetico.

## Capacidades

- Generacion de codigo Python centrado en `asyncio`: corrutinas, semaforos, colas, `TaskGroup` y patrones de concurrencia.
- Razonamiento sobre mecanica de concurrencia: cancelacion cooperativa, timeouts, backpressure y limpieza de tareas.
- Capacidad conversacional (tag `conversational` en el Hub).
- Compatible con endpoints (tag `endpoints_compatible`).
- Despliegue directo en llama.cpp y Ollama (tags del Hub).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, modo thinking, vision, audio ni agentes multi-paso.

## Casos de uso

- Generacion de servicios asincronos HTTP: el modelo produce handlers y clientes `asyncio` con cancelacion y timeout bien gestionados, reduciendo tareas filtradas en produccion.
- Revision de codigo concurrente en CI: integrar el modelo como paso de revision que detecta semaforos mal liberados, `await` faltantes o tareas no esperadas en pull requests.
- Pipelines de workers con backpressure: redactar consumidores basados en `asyncio.Queue` con limites de tamano y politicas de descarte verificables.
- Automatizacion de tareas internas: generacion de scripts con fan-out controlado mediante semaforos, utiles para tareas de scraping o procesamiento por lotes.
- Formacion y evaluacion de desarrolladores: servir como asistente local que explica y corrige patrones de concurrencia en ejercicios de Python.
- Inferencia local en entornos sin GPU dedicada: al ser un GGUF Q4_K_M de 5,29 GB, puede ejecutarse en un portatil con llama.cpp u Ollama para asistencia offline.
- Generacion de tests asincronos: crear arneses de prueba con `pytest-asyncio` para validar timeouts y cancelaciones en componentes existentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test` (n=500, mismo conjunto para base y modelo ajustado):

| Modelo | Pass@1 async total | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 51,20% | 98,0% | 70,6% | 51,2% | 898,2 |
| PrismAsync-9B (9B denso) | 43,80% | 87,8% | 59,4% | 43,8% | 922,0 |
| Qwen3.8-27B | 39,20% | 94,6% | 58,6% | 39,2% | 963,9 |
| GPT-OSS-120B | 31,80% | 90,0% | 51,2% | 31,8% | 1414,3 |
| DeepSeek-V3.2 | 25,20% | 84,0% | 44,4% | 25,2% | 1370,7 |
| Qwen3.6-35B-A3B | 19,80% | 80,2% | 35,8% | 19,8% | 1312,2 |
| Base identico (Qwen/Qwen3.5-9B) | 8,40% | 59,0% | 17,6% | 8,4% | 1371,6 |

Mejora declarada frente al base: +35,40 puntos en Pass@1 total, de 17,6% a 59,4% en pruebas visibles y de 8,4% a 43,8% en pruebas ocultas, con un 32,8% menos de tokens de salida medios (1371,6 -> 922,0).

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,3 GB solo para los pesos Q4_K_M; con KV cache y contexto de 8192 tokens se recomienda reservar en torno a 7-8 GB en total.
- GPU recomendadas: cualquier GPU con 8 GB o mas para el Q4_K_M a contexto moderado; tarjetas de 16-24 GB (RTX 4080, RTX 4090, A10) permiten contextos mayores y mejor rendimiento.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4090). En CPU con RAM suficiente tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/PrismAsync-9B-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/PrismAsync-9B-GGUF:Q4_K_M`). El Hub marca compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 async | Licencia | Formato |
|---|---|---|---|---|---|
| PrismAsync-9B-GGUF | 8,95B densos | No disponible | 43,80% | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-9B (base) | 8,95B densos | No disponible | 8,40% | No disponible | No disponible |
| Qwen3.8-27B | 27B (no confirmado) | No disponible | 39,20% | No disponible | No disponible |
| Gemma-4-31B-IT | 31B (no confirmado) | No disponible | 51,20% | No disponible | No disponible |

La comparativa se limita a los datos de la model card; no hay informacion disponible sobre contexto, licencias ni formatos de los modelos de referencia.

## Limitaciones y advertencias

- Ambito muy estrecho: el ajuste se ha realizado solo sobre concurrencia `asyncio` en Python; podria degradar el rendimiento en otras tareas de proposito general respecto al base.
- Evaluacion sintetica: el propio autor advierte que los benchmarks se basan en primitivas en memoria sin sockets externos, E/S a disco ni hilos del sistema operativo, por lo que no cubren escenarios reales de red o full-stack asincrono.
- Higiene del 87,8%: por debajo del 98,0% de Gemma-4-31B-IT y del 94,6% de Qwen3.8-27B, lo que sugiere un mayor riesgo de artefactos o violaciones de estilo en salidas.
- Riesgo de alucinacion no medido en la informacion disponible; al ser un modelo pequeno especializado, conviene ejecutar pruebas de validez del codigo.
- Idiomas: no disponibles en los metadatos; no se garantiza soporte multilingual.
- Datos de contexto y latencia no disponibles; el ejemplo usa -c 8192, lo que no confirma el maximo real.
- Publicacion muy reciente (creada y actualizada el 2026-12-30) con 0 descargas y 0 likes: no hay validacion independiente de terceros.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones declaradas adicionales.

## Enlaces

- [Hugging Face: flintglass/PrismAsync-9B-GGUF](https://huggingface.co/flintglass/PrismAsync-9B-GGUF)
- [Adaptador LoRA: flintglass/PrismAsync-9B](https://huggingface.co/flintglass/PrismAsync-9B)
- [Dataset: flintglass/PrismAsync-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Modelo generador del corpus: google/gemma-4-26b-a4b-it](https://huggingface.co/google/gemma-4-26b-a4b-it)
