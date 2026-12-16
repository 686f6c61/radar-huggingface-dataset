# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v2

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-256GB-v2 es una cuantización comunitaria del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek), publicada por el usuario botdevhq y optimizada para ejecutarse en Apple Silicon, concretamente en un Mac Studio con chip Apple M5 Ultra y 256 GB de memoria unificada. El modelo base es un transformer de tipo Mixture-of-Experts con 384 expertos por capa, y esta versión mantiene los 384/384 expertos intactos en todas las capas, sin poda.

El problema que resuelve es el de ejecutar un modelo de gran tamaño (originalmente distribuido en unos 512 GB de pesos) en hardware de consumo profesional con 256 GB de RAM unificada, reduciendo la distorsión de cuantización frente a la versión v1 del mismo autor (KL aproximado de 0,0293 frente a 0,1022) y manteniendo cero "confident token flips" (0/633) respecto al modelo original. Emplea un diseño de almacenamiento modular: 212,83 GiB de pesos safetensors residentes en GPU/RAM y una tabla `engram/` de 189 GiB residente en SSD sin asignación de memoria GPU.

Es relevante porque demuestra que es viable servir localmente un modelo de esta escala con contexto de 256K tokens y 8 streams concurrentes en una única máquina Apple Silicon, con throughput medido de 71-88 tok/s en decodificación individual y 116,3 tok/s agregados en 8 streams.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (384 expertos por capa, todos conservados) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no se debe inferir) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), verificado con NIAH a 237.177 tokens |
| Tipos de cuantizacion | Cuantizacion propia de Bot.dev v2 (formato MLX), mas referencia a FITQ 1.0 como comparativa |
| Idiomas soportados | Multilingue: ingles, aleman, frances, espanol, italiano, chino, japones, coreano (segun los buckets de evaluacion de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (88 shards), libreria MLX; tabla `engram/` separada en SSD |
| Tamano del repo | 431,6 GB |
| Memoria GPU en warmup | 216,85 GiB (212,83 GiB de pesos + overhead) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de tipo Mixture-of-Experts con 384 expertos en cada capa. Esta cuantizacion conserva la totalidad de los expertos (384/384), asi como la torre de vision, las cabezas especulativas nativas DSpark y la tabla Engram sin modificar. La tabla Engram (189 GiB) se mantiene en SSD de forma modular, con cero asignacion de memoria GPU, y puede enlazarse simbolicamente si ya se dispone de DS1214 en disco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La innovacion tecnica destacable de esta version es la cuantizacion Bot.dev v2, que reduce la distorsion frente a v1 (KL aproximado de 0,0293 frente a 0,1022) manteniendo todos los expertos, y la integracion con `botdevhq/mlx-serve`, que soporta decodificacion especulativa nativa mediante las cabezas DSpark (`--dspark --no-drafter`).

## Capacidades

- Generacion de texto conversacional y continuacion de codigo en multiples lenguajes (los benchmarks cubren buckets de "Code & Tools" en ingles).
- Razonamiento y matematicas, con modo de pensamiento (bloques con etiquetas think) y niveles de esfuerzo de razonamiento configurables.
- Soporte multilingue: ingles, aleman, frances, espanol, italiano, chino, japones y coreano evaluados en la model card.
- Vision: la torre de vision se conserva intacta en la cuantizacion.
- Tool calling y extraccion de herramientas (buckets de evaluacion especificos de "Code & Tools").
- Decodificacion especulativa nativa mediante cabezas DSpark.
- Contexto largo de hasta 256K tokens con recuperacion verificada (needle-in-a-haystack a 237K).
- Servicio concurrente de hasta 8 streams simultaneos.

## Casos de uso

- Asistente de programacion local: el modelo mantiene 91,16% de Top-1 en buckets de codigo y herramientas, y sirve 71-88 tok/s en decodificacion individual con 0,21-0,24 s de TTFT, adecuado para autocompletado y generacion de codigo en un flujo de trabajo de desarrollador en una sola maquina.
- Analisis de repositorios completos: con 256K de contexto y recuperacion verificada a 237K, puede procesar codebases extensos o documentos largos en una sola pasada sin trocear.
- Atencion al cliente multilingue: soporta conversaciones multi-turno en ocho idiomas (ingles, aleman, frances, espanol, italiano, chino, japones, coreano) con 8 streams concurrentes a 14,5 tok/s por stream.
- Procesamiento de documentos con vision: la torre de vision intacta permite extraccion de informacion de imagenes y documentos escaneados junto con texto.
- Agentes con tool calling: los buckets de "Code & Tools" (1.052 posiciones evaluadas, 91,16% Top-1) indican capacidad para function calling y extraccion estructurada en pipelines de agentes.
- Servicio de inferencia local para equipos pequenos: 116,3 tok/s agregados en 8 streams sobre un unico Mac Studio de 256 GB, sin pageouts adicionales del sistema operativo, permite atender a varios usuarios sin infraestructura de GPU dedicada.
- Razonamiento con modo de pensamiento: util para tareas de matematicas y analisis que requieren cadenas de razonamiento, con la advertencia de limitar el esfuerzo de razonamiento para evitar sobre-rumiacion.

## Benchmarks y rendimiento

Evaluacion en vivo frente al modelo original de 512 GB (1.470 posiciones validas comunes, 64 documentos en 16 buckets, mas 16 rollouts greedy de 96 tokens):

| Modelo (256 GB, vs original 512 GB) | KL_LB aprox. | Top-1 | Top-5 | Confident flips (p>=0,90, n=633) | Code & Tools (n=1.052) | EN & EU (n=285) | CJK (n=133) | Rollouts greedy (16 prompts) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Bot.dev 256 GB (v2) | 0,0293 | 92,11% | 99,32% | 0/633 (0,00%) | 91,16% | 93,68% | 96,24% | 33,5 ch mediana (3/16 exactos) |
| FITQ 1.0 (referencia local) | 0,0268 | 92,72% | 99,59% | 0/633 (0,00%) | 92,11% | 93,68% | 95,49% | 25,0 ch mediana (4/16 exactos) |
| Bot.dev 256 GB (v1) | 0,1022 | 86,26% | 98,30% | 4/633 (0,63%) | 84,89% | 89,12% | 90,98% | 17,5 ch mediana (1/16 exactos) |

Rendimiento en Apple M5 Ultra (Mac Studio 256 GB, `mlx-serve --ctx-size 262144 --max-concurrent 8 --dspark --no-drafter --warmup-full`):

| Escenario | Resultado |
|---|---|
| Decodificacion individual (c=1, 4 prompts polyglot, 256 tok) | 70,6-87,7 tok/s (media 79,1), TTFT 0,21-0,24 s |
| c=1 wall-clock | 76,7 tok/s (83,8 agg decode), TTFT mediana 0,25 s |
| c=2 wall-clock | 86,8 tok/s (43,4 tok/s/stream) |
| c=4 wall-clock | 102,9 tok/s (25,7 tok/s/stream) |
| c=8 wall-clock | 116,3 tok/s (14,5 tok/s/stream) |
| NIAH a 237.177 tokens (needle al 55% de profundidad) | needle_hit: True, decodificacion 75,75 tok/s, prefill 1.147 tok/s (206,8 s) |
| Pageouts adicionales del SO | 0 (Pageouts constante en 394) |

Nota metodologica: `KL_LB` es una cota inferior aproximada coarse-grained sobre la interseccion top-20 observada (92,54% de cobertura media de probabilidad del teacher), porque la API expone logprobs top-20 por cadena emitida en lugar de logits completos.

## Requisitos de hardware

- Memoria: 216,85 GiB de memoria GPU cableada en warmup (212,83 GiB de pesos en 88 shards safetensors) mas 189 GiB de tabla Engram en SSD. Requiere una maquina con 256 GB de memoria unificada.
- GPU recomendada: Apple M5 Ultra (Mac Studio `Mac17,15`, 256 GB). Es el unico hardware sobre el que se han publicado mediciones.
- GPU consumer: no cabe en GPUs consumer tipo RTX 4090 (24 GB) ni en configuraciones multi-GPU convencionales sin un esquema de descarga a disco equivalente.
- Despliegue: `botdevhq/mlx-serve` (libreria MLX), con flags `--ctx-size 262144 --max-concurrent 8 --dspark --no-drafter --warmup-full`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,21-0,24 s en decodificacion individual; 70,6-87,7 tok/s en solitario; 116,3 tok/s agregados en 8 streams; 75,75 tok/s de decodificacion a 237K de contexto con 1.147 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (Top-1 vs original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bot.dev DeepSeek-V4.1-Flash-1214 MLX 256GB v2 | no disponible (MoE, 384 expertos) | 256K | 92,11% | no disponible | Hugging Face (botdevhq) |
| FITQ 1.0 (referencia local) | no disponible (mismos 384 expertos) | 256K | 92,72% | no disponible | Repo GitHub Morrowmake/fitq |
| Bot.dev DeepSeek-V4.1-Flash-1214 MLX 256GB v1 | no disponible (MoE, 384 expertos) | no disponible | 86,26% | no disponible | Hugging Face (botdevhq) |
| DeepSeek-V4.1-Flash-1214 original (512 GB) | no disponible | no disponible | referencia | no disponible | Hugging Face (deepseek-ai) |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de desplegar en produccion.
- Requiere hardware muy especifico: Apple M5 Ultra con 256 GB de memoria unificada; no es portable a GPUs NVIDIA ni a configuraciones de menor memoria sin rehacer la cuantizacion.
- La tabla Engram de 189 GiB reside en SSD; el rendimiento depende de la velocidad y la salud del almacenamiento, y se recomienda enlazarla simbolicamente si ya se dispone del modelo base en disco.
- Riesgo de sobre-rumiacion: la model card advierte que el modelo tiende a razonar en exceso dentro de los bloques con etiquetas think bajo esfuerzos de razonamiento `high` o `medium` sin guia, agotando con frecuencia el limite de 8K-12K tokens; se recomienda fijar un nivel de pensamiento conciso.
- La evaluacion de calidad se basa en logprobs top-20 de la API, no en logits completos, por lo que `KL_LB` es una cota inferior aproximada.
- Los tamanos de muestra de la evaluacion son pequenos (1.470 posiciones, 16 rollouts), por lo que las diferencias frente a FITQ 1.0 estan dentro del ruido segun el propio autor.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; aplica el riesgo habitual de los modelos generativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v2
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card, sin URL directa proporcionada)
- Servidor de inferencia: https://github.com/botdevhq/mlx-serve
- Proyecto FITQ (referencia comparativa): https://github.com/Morrowmake/fitq
