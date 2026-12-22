# diffbot/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo de meta-models y distribuido en Hugging Face bajo el identificador `meta-models/Muse-Glimmer-1.5-30B`. La ficha analizada, `diffbot/Muse-Glimmer-1.5-30B`, no es un modelo nuevo, sino un paquete de despliegue (serving stack) que reutiliza los pesos oficiales de Meta y los ejecuta sobre la imagen oficial de vLLM con una receta de inferencia optimizada para agentes de programación multi-turno.

El problema que aborda esta receta es concreto: en sesiones de agentes de código, los prompts crecen hasta cientos de miles de tokens mientras que las respuestas son llamadas a herramientas muy cortas, lo que hace que el coste dominante sea el prefill. La receta de Diffbot combina cuantización NVFP4 en las capas feed-forward, atención en FP8, decodificación especulativa con el drafter DFlash-2 de Meta en 4 bits y caché de prompts orientada a agentes, logrando sesiones de agente entre 1,7 y 2,2 veces más rápidas que la receta oficial de vLLM de Meta sobre una única RTX PRO 6000 Blackwell o una DGX Spark (GB10).

Es relevante ahora porque demuestra que un modelo de 30B multimodal con contexto de al menos 128K tokens puede servir cargas de trabajo de agentes de código en hardware de estación de trabajo o de escritorio con acelerador Blackwell, sin recurrir a clústeres multinodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | Al menos 128K tokens (evaluado hasta 128K en la model card); maximo oficial no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) en capas feed-forward, FP8 en atencion, BF16 en KV cache y en el modelo de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Meta en safetensors (repositorios `Muse-Glimmer-1.5-30B`, `-NVFP4` y `-NVFP4-assistant`); receta de despliegue basada en Docker + vLLM |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (número de capas, tipo de atención, mecanismo multimodal, datos de entrenamiento, tokens vistos o si hubo RLHF/DPO). Lo que sí documenta es la pila de inferencia: los prompts se procesan con capas feed-forward en NVFP4 de Meta y atención en FP8; los tokens generados usan pesos de 4 bits con activaciones de 16 bits; la caché KV permanece en BF16. Se emplea decodificación especulativa con el drafter DFlash-2 de Meta en 4 bits y una cabeza de draft de 4 bits re-puntuada a precisión completa, además de kernels fusionados y omisión de trabajo entre las multiplicaciones matriciales grandes.

La innovación destacable es de sistema, no de entrenamiento: kernels de atención específicos para prefills largos en FP8, un kernel de atención de decodificación que mantiene su velocidad a medida que crece el contexto, y caché de prompts y tokenización ajustadas para agentes, de modo que cada turno nuevo solo paga por lo que es nuevo. Según la model card, el modelo base es un fine-tune de `meta-models/Muse-Glimmer-1.5-30B` y existen variantes NVFP4 y NVFP4-assistant publicadas por Meta.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado: `image-text-to-text`).
- Programación agéntica multi-turno con llamadas a herramientas: el servidor expone la API de OpenAI en `127.0.0.1:8000` con nombre de modelo `muse-glimmer-1.5-30b`, soporte de tool calls y razonamiento.
- Modo de razonamiento: la model card menciona soporte de reasoning; no se detalla el formato de las etiquetas think.
- Manejo de contextos muy largos: los benchmarks de la receta usan prompts con mediana de 66K tokens y hasta 226K tokens.
- Decodificación especulativa integrada mediante el drafter DFlash-2 en 4 bits.
- Capacidades multilingües: no disponible.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Agentes de programación multi-turno en estación de trabajo: ejecutar un agente que edita código, lanza tests y consulta documentación con prompts de 60K a 200K tokens. La receta está optimizada precisamente para este patrón, con un tiempo de pared de 172 s frente a 386 s de la receta oficial de Meta para 104 peticiones en una RTX PRO 6000.
- Asistentes de código en IDE con caché de prompts: al mantener la conversación completa en cada turno, la caché de prompts ajustada para agentes reduce los tokens de prompt computados de 1,73M a 1,32M en el replay de referencia.
- Despliegue en DGX Spark para equipos pequeños: con 799 s frente a 1.395 s en el mismo replay, permite servir sesiones de agente en un dispositivo GB10 sin GPU de centro de datos.
- Servicio compatible con OpenAI para integrar en pipelines existentes: el endpoint `/v1/chat/completions` con autenticación Bearer permite sustituir proveedores externos en herramientas que ya hablan el protocolo de OpenAI.
- Procesamiento de imágenes con texto asociado (image-text-to-text): tareas de descripción, extracción de información o preguntas sobre imágenes combinadas con instrucciones textuales, aunque la model card no detalla la calidad en estas tareas.
- Evaluación comparativa de cuantización: usar la receta como referencia para medir divergencia KL y acuerdo top-1 frente al modelo BF16 en cargas propias antes de adoptar NVFP4 en producción.
- Inferencia concurrente moderada: la model card reporta sesiones de 4 en paralelo con 1,94x de mejora en RTX PRO 6000 y 1,89x en DGX Spark, adecuado para equipos de desarrollo que comparten un servidor.

## Benchmarks y rendimiento

Rendimiento de la receta frente a la receta oficial de vLLM de Meta, en un replay fijo de 13 sesiones, 104 peticiones, prompts con mediana de 66K tokens y máximo de 226K:

| Metrica (1 sesion a la vez) | RTX PRO 6000, receta de Meta | RTX PRO 6000, esta receta | DGX Spark, receta de Meta | DGX Spark, esta receta |
|---|---|---|---|---|
| Tiempo de pared total | 386 s | 172 s | 1.395 s | 799 s |
| Tiempo medio hasta el primer token | 2,49 s | 1,15 s | 10,06 s | 5,25 s |
| Prefill (tokens/s) | 8.050 | 12.850 | 1.830 | 2.820 |
| Tokens de prompt computados tras aciertos de caché | 1,73M | 1,32M | 1,73M | 1,32M |
| Decode (tokens/s) | 149 | 361 | 51,5 | 72,5 |
| Sesiones de 4 en paralelo (tiempo de pared) | 287 s | 148 s | 1.209 s | 640 s |

Prompts fijos, un solo stream:

| Metrica | RTX PRO 6000, Meta | RTX PRO 6000, esta receta | DGX Spark, Meta | DGX Spark, esta receta |
|---|---|---|---|---|
| Prefill con prompt de 32K (tokens/s) | 11.230 | 15.210 | 2.550 | 3.270 |
| Decode tras prompt de 2K (tokens/s) | 207 | 279 | 51 | 54 |
| Decode tras prompt de 32K (tokens/s) | 126 | 190 | 34 | 38 |

Calidad frente al modelo BF16 (divergencia KL y acuerdo top-1):

| Conjunto | RTX PRO 6000, esta receta | DGX Spark, esta receta | NVFP4 de Meta (RTX PRO 6000 / DGX Spark) |
|---|---|---|---|
| Todos los conjuntos | 0,0433 a 0,0448 / 94,5% | 0,0431 a 0,0441 / 94,5% | 0,0459 / 94,3% y 0,0467 / 94,2% |
| Texto general | 0,0462 a 0,0471 / 93,5% | 0,0470 a 0,0474 / 93,5% | 0,0506 / 93,3% y 0,0509 / 93,2% |
| Codigo | 0,0473 a 0,0495 / 94,6% | 0,0459 a 0,0477 / 94,6% | 0,0485 / 94,4% y 0,0499 / 94,5% |
| Codigo agentico (tokens del modelo) | 0,0096 a 0,0103 / 98,3% | 0,0095 a 0,0099 / 98,3% | 0,0100 / 98,1% y 0,0101 / 98,1% |

Calidad por longitud de contexto:

| Contexto | RTX PRO 6000, esta receta | NVFP4 de Meta | DGX Spark, esta receta | NVFP4 de Meta |
|---|---|---|---|---|
| 32K tokens | 0,0412 / 95,1% | 0,0392 / 95,1% | 0,0409 / 95,2% | 0,0400 / 95,1% |
| 64K tokens | 0,0349 / 95,5% | 0,0361 / 95,3% | 0,0356 / 95,4% | 0,0366 / 95,3% |
| 128K tokens | 0,0351 / 95,5% | 0,0355 / 95,4% | 0,0355 / 95,7% | 0,0362 / 95,4% |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de disco, la model card indica aproximadamente 75 GB para los tres repositorios de Meta (BF16, NVFP4 y NVFP4-assistant) y unos 36 GB para la imagen de vLLM, que se descarga en el primer arranque.
- GPU objetivo de la receta: una NVIDIA RTX PRO 6000 Blackwell o una DGX Spark con GB10.
- Cabe en GPU de consumo: no disponible; la receta está probada en Blackwell de estación de trabajo y en GB10, no en tarjetas de consumo como la RTX 4090.
- Requisitos de software: Docker con NVIDIA container toolkit, driver NVIDIA para CUDA 13 (versión 580 o superior).
- Opciones de despliegue: vLLM sobre la imagen oficial de Docker, con scripts `recipe/rtx-pro-6000/serve.sh` y `recipe/dgx-spark/serve.sh`. No se mencionan llama.cpp, Ollama ni TGI.
- Arranque: el servidor está listo en cuatro a seis minutos según la model card.
- Throughput y latencia: ver la tabla de benchmarks (por ejemplo, 361 tokens/s de decode en RTX PRO 6000 y 72,5 tokens/s en DGX Spark en el replay de agente; 1,15 s y 5,25 s de tiempo medio hasta el primer token respectivamente).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la informacion disponible. La única comparación documentada es con la receta oficial de vLLM de Meta sobre el mismo modelo base:

| Aspecto | Esta receta (Diffbot) | Receta oficial de Meta |
|---|---|---|
| Modelo base | Muse Glimmer 1.5 30B | Muse Glimmer 1.5 30B |
| Precisión de capas feed-forward | NVFP4 | NVFP4 |
| Precisión de atención | FP8 | no disponible |
| Decodificación especulativa | Drafter DFlash-2 en 4 bits | no disponible |
| Caché KV | BF16 | no disponible |
| Tiempo de pared (104 peticiones, RTX PRO 6000) | 172 s | 386 s |
| KL frente a BF16 | 0,0433 a 0,0448 | 0,0459 |
| Licencia | Apache 2.0 | Apache 2.0 (modelo base) |

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni comportamiento fuera de las tareas de programación agéntica evaluadas.
- Los benchmarks se limitan a un replay fijo de 13 sesiones y 104 peticiones; no hay datos de calidad en tareas generales, matemáticas o visión.
- El contexto evaluado llega a 128K tokens, pero los prompts del replay alcanzan 226K tokens; el comportamiento por encima de 128K no está cuantificado.
- La cuantización NVFP4 introduce una divergencia KL de aproximadamente 0,043 a 0,045 frente al BF16, con un acuerdo top-1 del 94,5%; en el conjunto de texto general el acuerdo baja al 93,5%, lo que puede ser relevante en tareas sensibles a la precisión.
- La receta depende de kernels y funcionalidades específicas de Blackwell (NVFP4, FP8) y de CUDA 13; no es portable a GPU anteriores sin cambios.
- Requiere descargar aproximadamente 111 GB entre pesos e imagen Docker y un driver muy reciente.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los repositorios de pesos de Meta y de la imagen de vLLM.
- La model card no detalla límites de concurrencia más allá de las pruebas con 4 sesiones simultáneas.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento fuera del inglés.

## Enlaces

- Repositorio de la receta: https://huggingface.co/diffbot/Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante NVFP4 assistant (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Revisiones citadas en la model card: `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` (base), `10be8b0abc62ea899ac715f7d9ad29517b203604` (NVFP4) y `29586efd3008f8df8f0c6fd573ec283e3cd85e43` (assistant)
