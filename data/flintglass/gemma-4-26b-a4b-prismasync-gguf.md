# flintglass/Gemma-4-26B-A4B-PrismAsync-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismAsync-GGUF` es la distribucion cuantizada en formato GGUF (`Q4_K_M`, 15,64 GB) del ajuste fino `flintglass/Gemma-4-26B-A4B-PrismAsync` (Wave 62), un modelo especializado en programacion concurrente con `asyncio` en Python. Deriva del modelo base `google/gemma-4-26b-a4b-it`, una arquitectura de mezcla de expertos (MoE) con 25.233.142.046 parametros totales segun los metadatos del Hub, publicada bajo licencia Apache-2.0.

El modelo ha sido entrenado sobre el corpus sintetico `flintglass/PrismAsync-Hard-Corpus`, generado con el propio Gemma-4-26B-A4B-IT y verificado mediante doble ejecucion en Python 3.10. Segun la model card, cada implementacion se ejecuta en vivo contra arneses visibles y ocultos que comprueban limites de concurrencia reales, propagacion de cancelacion, gestion de timeouts, backpressure y ausencia de tareas en segundo plano filtradas.

Su relevancia es acotada pero concreta: el autor reporta una mejora de 8,60 puntos en Pass@1 sobre el modelo base identico (43,40% a 52,00%) en una evaluacion de `n=500` tareas de concurrencia `asyncio`, con una reduccion del 38,2% en tokens de salida promedio (1502,9 a 928,7). La model card se declara 100% Apache-2.0 y publica el empaquetado GGUF para su uso directo con `llama.cpp` y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de `google/gemma-4-26b-a4b-it` |
| Parametros totales | 25.233.142.046 (25,23B) |
| Parametros activos | ~4B (segun la designacion A4B de la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (unico fichero publicado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-PrismAsync-Q4_K_M.gguf`, 15,64 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `google/gemma-4-26b-a4b-it`, un transformer de mezcla de expertos con una designacion A4B que indica aproximadamente 4B de parametros activos sobre un total de 25,23B. El ajuste se distribuye como adaptador PEFT LoRA en el repositorio hermano `flintglass/Gemma-4-26B-A4B-PrismAsync`, mientras que esta ficha corresponde a la exportacion cuantizada en GGUF.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismAsync-Hard-Corpus`, un corpus sintetico generado con Gemma-4-26B-A4B-IT y verificado con doble ejecucion en Python 3.10. La seleccion de checkpoint se hizo unicamente sobre el conjunto de validacion, con `best_epoch=1`. No se detalla en la informacion disponible el volumen de tokens, la composicion del dataset ni el uso de tecnicas de RLHF o DPO. Las pruebas de evaluacion se ejecutan en primitivas de concurrencia `asyncio` autocontenidas en memoria, sin sockets externos, E/S a disco ni hilos del sistema operativo.

## Capacidades

- Generacion de codigo Python centrada en concurrencia con `asyncio` y patrones de sistemas.
- Implementacion de limites de concurrencia reales, propagacion de cancelacion, gestion de timeouts y backpressure.
- Escritura de codigo que evita tareas en segundo plano filtradas, segun los arneses de verificacion de la model card.
- Capacidad conversacional (etiqueta `conversational` del Hub).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo `asyncio` en produccion: el modelo puede analizar y reescribir funciones que gestionan `asyncio.gather`, `TaskGroup`, cancelaciones y timeouts, aplicando criterios de concurrencia real verificados frente a arneses ocultos.
- Generacion de utilidades de concurrencia reutilizables: colas con backpressure, semaforos con limite configurable o wrappers de reintento con cancelacion, escritos para que no dejen tareas huerfanas.
- Formacion interna de equipos de backend: uso como asistente que explica por que una implementacion de concurrencia concreta falla bajo carga y propone una version corregida.
- Integracion en pipelines de evaluacion automatica de codigo: como generador de candidatos que luego se ejecutan contra un arnes de pruebas de concurrencia propio, aprovechando la reduccion del 38,2% en tokens de salida reportada.
- Despliegue local con `llama.cpp` u Ollama: mediante `llama-server -hf ...:Q4_K_M --port 8080 -c 8192` o `ollama run hf.co/...`, para entornos sin acceso a API externa.
- Prototipado de servicios de IO asincrono: el modelo cubre el patron de limitacion de concurrencia y cancelacion que aparece en clientes HTTP, consumidores de colas y orquestadores de tareas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre `hard_test` (`n=500`, mismo arnes para todos los modelos):

| Modelo | All-Async Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismAsync` (26B MoE, 4B activos) | 52,00% | 94,0% | 71,8% | 52,0% | 928,7 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 51,20% | 98,0% | 70,6% | 51,2% | 898,2 |
| Base identico (`google/gemma-4-26b-a4b-it`) | 43,40% | 88,0% | 61,0% | 43,4% | 1502,9 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 39,20% | 94,6% | 58,6% | 39,2% | 963,9 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 31,80% | 90,0% | 51,2% | 31,8% | 1414,3 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 25,20% | 84,0% | 44,4% | 25,2% | 1370,7 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 19,80% | 80,2% | 35,8% | 19,8% | 1312,2 |

Mejora frente al base identico: +8,60 puntos en All-Async Pass@1, con Visible de 61,0% a 71,8% y Hidden de 43,4% a 52,0%. Reduccion del 38,2% en tokens de salida promedio. La seleccion de checkpoint uso solo validacion (`best_epoch=1`).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `Q4_K_M` ocupa 15,64 GB, de modo que se necesita al menos ese espacio de memoria mas el margen para la cache KV; con `-c 8192` el margen puede ser de varios GB adicionales.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB; esta ultima es razonable para el peso de 15,64 GB pero deja poco margen con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090). En tarjetas de 16 GB no cabe el fichero completo sin descarga parcial a RAM.
- Opciones de despliegue: `llama.cpp` (via `llama-server`), Ollama (via `hf.co/...`) y, por el formato GGUF, el ecosistema compatible con llama.cpp; vLLM y TGI no estan confirmados para este repositorio en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo reporta la reduccion del 38,2% en tokens de salida promedio (1502,9 a 928,7), que incide directamente en el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (All-Async Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismAsync (esta ficha, GGUF) | 25,23B totales, ~4B activos | No disponible | 52,00% | Apache-2.0 | Hugging Face (GGUF) y adaptador PEFT |
| `google/gemma-4-26b-a4b-it` (base identico) | 25,23B totales, ~4B activos | No disponible | 43,40% | No disponible en la informacion | Hugging Face |
| `google/gemma-4-31b-it` | 31B (segun la model card comparativa) | No disponible | 51,20% | No disponible en la informacion | Hugging Face |
| `qwen/qwen3.8-27b` | 27B (segun la model card comparativa) | No disponible | 39,20% | No disponible en la informacion | Hugging Face |
| `qwen/qwen3.6-35b-a3b` | 35B totales, 3B activos (segun la model card) | No disponible | 19,80% | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el ajuste se ha hecho sobre un corpus sintetico y estrecho de primitivas `asyncio`, lo que puede desplazar el comportamiento fuera del dominio de codigo general.
- Riesgo de alucinacion: los arneses de verificacion y los benchmarks se ejecutan en primitivas `asyncio` autocontenidas en memoria, sin sockets externos, E/S a disco ni hilos del sistema operativo; el rendimiento en escenarios reales de red y disco no esta medido y puede diferir.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la informacion proporcionada y los idiomas soportados figuran como no disponibles; el objetivo del ajuste es codigo Python en ingles.
- Restricciones de licencia: Apache-2.0 en la model card y en las etiquetas del Hub; no obstante, conviene verificar las condiciones del modelo base `google/gemma-4-26b-a4b-it`, cuya licencia no se detalla en la informacion disponible.
- Caveat de produccion: se trata de un ajuste estrecho y de un repositorio recien creado (0 descargas, 0 likes en el momento de la consulta); solo se publica una cuantizacion (`Q4_K_M`) y los benchmarks son autoevaluados por el autor sobre un corpus sintetico propio, sin evaluacion independiente.
- La evaluacion compara modelos con un arnes propio del autor, por lo que las cifras no son directamente extrapolables a suites externas como HumanEval o MMLU.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAsync-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAsync
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo comparativo Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it
