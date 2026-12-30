# flintglass/PrismAsync-4B-GGUF

## Resumen

PrismAsync-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo ajustado flintglass/PrismAsync-4B, un especialista en concurrencia con Python `asyncio` desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. El modelo se ha entrenado sobre el corpus sintetico flintglass/PrismAsync-Hard-Corpus y cada implementacion generada se ejecuta en harnesses de Python `asyncio` (visibles y ocultos, estos ultimos adversariales) para verificar limites reales de concurrencia, propagacion de cancelacion, manejo de timeouts, backpressure y ausencia de tareas en segundo plano filtradas.

Se trata de un modelo denso de 4.205.751.296 parametros (aproximadamente 4B) con licencia Apache-2.0, tanto en el modelo base como en el ajuste y en los datos. Segun los resultados publicados por el autor en su prueba `hard_test` (n=500), el ajuste eleva el Pass@1 en pruebas de concurrencia de 6,20% a 34,00% (un incremento de 27,80 puntos) y reduce la longitud media de salida un 26,7%, manteniendo un tamano que cabe en GPU de consumo en cuantizacion Q4_K_M (2,55 GB en disco).

Su relevancia actual radica en que demuestra un caso de especializacion vertical sobre un modelo pequeno: un 4B supera en su dominio concreto a modelos mucho mayores (GPT-OSS-120B, DeepSeek-V3.2, Qwen3.6-35B-A3B) en la metrica especifica de concurrencia asincrona verificada por ejecucion, lo que resulta interesante para quien necesite asistencia en codigo de concurrencia sin desplegar infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tuning LoRA/PEFT sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en el repo) |
| Idiomas soportados | No disponibles (sin declarar en los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismAsync-4B-Q4_K_M.gguf, 2,55 GB) |

Tamano del repositorio en el Hub: 2,7 GB. Modelo base: Qwen/Qwen3.5-4B. Adapter PEFT LoRA asociado: flintglass/PrismAsync-4B.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de unos 4,2B de parametros, sobre el que se aplica un ajuste mediante adapter PEFT LoRA (Wave 62, segun el autor). No se documenta en la informacion disponible ningun cambio en la arquitectura base (atencion, capas o activaciones), por lo que la innovacion reside en el proceso de datos y en la seleccion por validacion, no en la estructura de la red.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismAsync-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en doble pasada mediante ejecucion real en Python 3.10 con `asyncio`. Los ejemplos cubren primitivas de concurrencia en memoria sin sockets externos, E/S de disco ni hilos del sistema operativo. La seleccion de checkpoint se hizo estrictamente con el conjunto de validacion (`best_epoch=2`). No se informa del numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de codigo Python especializado en `asyncio`: `asyncio.gather`, `TaskGroup`, `create_task`, `wait_for`, semaforos, colas y patrones de concurrencia estructurada.
- Verificacion por ejecucion: el corpus de entrenamiento exige que las soluciones cumplan limites reales de concurrencia, propagacion de cancelacion, timeouts, backpressure y cero tareas huérfanas en segundo plano.
- Razonamiento de sistemas: gestion de ciclos de vida de tareas, cierre ordenado de recursos y deteccion de fugas en bucles de eventos.
- Capacidad conversacional (tag `conversational`): pensada para interacciones tipo asistente de codigo; no se menciona soporte explicito de tool calling ni function calling.
- Capacidad multimodal y de audio: no disponible.
- Idiomas: no disponible; no se declaran idiomas soportados en los metadatos ni en la model card.
- Modo de pensamiento (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Asistente de revision de PRs de concurrencia: el modelo puede revisar diffs con `asyncio` buscando cancelaciones mal propagadas, timeouts ausentes o tareas dejadas sin `await`, al haber sido entrenado con harnesses que penalizan explicitamente esos patrones.
- Generacion de clientes asincronos con backpressure: para servicios que hacen fan-out de peticiones, el modelo propone patrones con semaforos y colas acotadas validadas en entrenamiento contra limites de concurrencia reales.
- Escritura de tests de concurrencia: puede redactar pruebas que simulan cancelacion, timeouts y cierre de bucles, ya que el corpus incluye suites visibles y adversariales que el propio modelo ha visto en tarea de generacion.
- Migracion de codigo sincrono a `asyncio`: dado que reduce la longitud media de salida un 26,7%, resulta util para transformar funciones bloqueantes en corrutinas con salidas mas concisas que el modelo base.
- Agente local de bajo coste para tareas de codigo: al caber en GPU de consumo en Q4_K_M, puede desplegarse en un portatil o estacion de trabajo como asistente de edicion de archivos via Ollama o llama-server.
- Educacion y formacion en concurrencia: se puede usar como evaluador de soluciones de alumnos, generando harnesses de ejecucion para comprobar si una implementacion de `asyncio` cumple requisitos de cancelacion y timeouts.
- Integracion en pipeline de calidad de codigo: ejecutandolo en local a traves de llama.cpp con `-c 8192` para analizar funcionalidades asincronas en un repositorio antes de mergear.

## Benchmarks y rendimiento

Resultados publicados por el autor en la prueba `hard_test` (n=500, modelo base identico frente a modelo ajustado):

| Modelo | All-Async Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 51,20% | 98,0% | 70,6% | 51,2% | 898,2 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 39,20% | 94,6% | 58,6% | 39,2% | 963,9 |
| flintglass/PrismAsync-4B (4B denso) | 34,00% | 88,4% | 49,2% | 34,0% | 907,4 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 31,80% | 90,0% | 51,2% | 31,8% | 1414,3 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 25,20% | 84,0% | 44,4% | 25,2% | 1370,7 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 19,80% | 80,2% | 35,8% | 19,8% | 1312,2 |
| Base identica (Qwen/Qwen3.5-4B) | 6,20% | 65,4% | 13,8% | 6,2% | 1237,5 |

Otros datos del autor: Pass@1 global en suites visibles y ocultas de 6,20% a 34,00% (+27,80 puntos) y reduccion de tokens medios de salida del 26,7% (de 1237,5 a 907,4). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son de una evaluacion propia del autor sobre su corpus sintetico y no son directamente comparables con benchmarks generales.

## Requisitos de hardware

- VRAM estimada: con Q4_K_M (2,55 GB en disco) se necesita aproximadamente 3-4 GB de VRAM para los pesos mas la cache KV; para contexto de 8192 tokens, comunmente se recomienda contar con 4-6 GB en total segun implementacion.
- GPU recomendadas: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, L4, A10G; un A100 o H100 sobran para este tamano y solo tendrian sentido con muchos usuarios concurrentes o contexto muy amplio.
- Cabe en GPU de consumo: si, en la practica cualquier GPU con 6 GB o mas de VRAM; en tarjetas de 4 GB puede ser ajustado con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/PrismAsync-4B-GGUF:Q4_K_M --port 8080 -c 8192`), Ollama (`ollama run hf.co/flintglass/PrismAsync-4B-GGUF:Q4_K_M`), y en general cualquier runtime compatible con GGUF; vLLM o TGI requeririan pesos safetensors del adapter/modelo base, no incluidos en este repo.
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Async Pass@1 | Higiene | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismAsync-4B-GGUF | 4,2B (denso) | No disponible (ejemplo con 8192) | 34,00% | 88,4% | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4B (denso) | No disponible | 6,20% | 65,4% | No disponible en la informacion | HF |
| Qwen3.6-35B-A3B | 35B MoE (3B activos, segun nombre) | No disponible | 19,80% | 80,2% | No disponible en la informacion | No disponible en la informacion |
| GPT-OSS-120B | 120B | No disponible | 31,80% | 90,0% | No disponible en la informacion | No disponible en la informacion |
| Gemma-4-31B-IT | 31B | No disponible | 51,20% | 98,0% | No disponible en la informacion | HF |

La comparativa relevante es de dominio especifico: frente a la base Qwen3.5-4B, PrismAsync-4B multiplica por mas de cinco el Pass@1 en concurrencia asincrona con parametros identicos; frente a modelos de 27B a 120B de la tabla del autor, supera a DeepSeek-V3.2, GPT-OSS-120B y Qwen3.6-35B-A3B en esa tarea concreta, aunque queda por debajo de Gemma-4-31B-IT y Qwen3.8-27B. Los datos son evaluaciones del propio autor sobre su corpus, por lo que la ventaja frente a terceros debe tratarse con cautela.

## Limitaciones y advertencias

- Sesgo de dominio: el ajuste esta confinado a `asyncio` en Python 3.10; fuera de ese ambito puede degradarse respecto al modelo base Qwen/Qwen3.5-4B.
- Sesgo de entrenamiento: los benchmarks se basan en primitivas en memoria sin sockets externos, E/S de disco ni hilos del sistema operativo, por lo que los resultados no reflejan concurrencia real con red, disco o procesos.
- Riesgo de alucinacion: como todo modelo de 4B, puede generar APIs inexistentes o semantica erronea de cancelacion en bibliotecas no cubiertas por el corpus; la verificacion por ejecucion de entrenamiento no garantiza correccion en produccion.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales; sin embargo, el modelo base Qwen/Qwen3.5-4B no tiene su licencia documentada en la informacion disponible y conviene verificarla antes de usar en produccion.
- Idiomas: no se declaran idiomas soportados; el dominio tecnico de la model card esta en ingles, por lo que el rendimiento en castellano u otros idiomas no esta acreditado.
- Contexto: no identificado en la informacion; el ejemplo publica `-c 8192`, que debe considerarse minimo practico de despliegue.
- Madurez del repositorio: el modelo aparece con 0 descargas y 0 likes en el Hub, ha sido creado y actualizado el mismo dia (2026-12-30) y la metrica de benchmarks procede unicamente del autor; no hay evaluacion independiente.
- Cuantizacion unica: solo se publica Q4_K_M; si se necesita FP16 o cuantizaciones mas agresivas (Q2, Q3) o de mayor precision (Q5, Q8), habra que generarlas a partir del adapter o del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismAsync-4B-GGUF
- Adapter PEFT LoRA: https://huggingface.co/flintglass/PrismAsync-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus
- Modelo generador del corpus: google/gemma-4-26b-a4b-it (referenciado en la model card)
- Otros enlaces relevantes (papers, blogs, demos): no disponibles
