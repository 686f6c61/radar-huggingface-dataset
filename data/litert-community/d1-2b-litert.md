# litert-community/d1-2B-LiteRT

## Resumen

d1-2B-LiteRT es la conversion a LiteRT del modelo de decision LiquidAI/d1-2B, publicada por la comunidad litert-community. El modelo original, desarrollado por Liquid AI, lee un estado (una cadena de texto, cualquier valor JSON o, cuando las imagenes constituyen todo el estado, nada) junto con un numero variable de preguntas con nombre y devuelve respuestas tipadas con sus probabilidades en un unico forward pass, sin generar tokens. Es, por tanto, un modelo "decision" orientado a clasificacion estructurada y extraccion de campos, asi como a localizacion de objetos e instancias en imagenes.

La conversion usa litert-torch 0.10.0 para la API CompiledModel de ai-edge-litert 2.3.0 y se distribuye como archivos `.tflite` junto con un host en Python para escritorio que no requiere PyTorch. El modelo base, LiquidAI/d1-2B, es un modelo de 2B parametros derivado de LiquidAI/LFM3-VL-2B, de modo que hereda capacidades de vision y lenguaje (pipeline `image-text-to-text`).

Su relevancia actual radica en que permite ejecutar el modelo en dispositivos (Android con LiteRT, GPU Metal en Apple) con grafos compilados para la NPU del Qualcomm SM8850, manteniendo fidelidad numerica respecto al modelo de referencia en float32 (desviacion maxima de 3.68e-5 en probabilidades). La fecha de creacion es el 2 de noviembre de 2026 y la ultima actualizacion, el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decision basado en LiquidAI/LFM3-VL-2B (graph LiteRT/tflite, sin generacion autoregresiva) |
| Parametros totales | 2B (heredados de LiquidAI/d1-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128, 256, 512, 1,024, 2,048, 4,096 y 6,144 tokens (un grafo por longitud; grafo 4096 y 6144 con atencion en bloques de consulta de 1,024) |
| Tipos de cuantizacion | fp16 en los grafos (nombre `fp16fc`), computo en float32 en la ruta CPU/Metal |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia "other" segun metadatos de Hugging Face) |
| Formato de pesos | `.tflite` (LiteRT); incluye tokenizer, tabla de embeddings y fixtures de test |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo LiquidAI/d1-2B, que a su vez se construye sobre LiquidAI/LFM3-VL-2B. A diferencia de un modelo generativo, el grafo de decision recibe las embeddings de los tokens de una secuencia junto con dos tablas pequenas que indican que posiciones atienden a cuales, y devuelve los estados ocultos tras la normalizacion final. Las preguntas y respuestas se procesan en un unico forward pass mediante las interfaces `system_one()` y `system_one_batch()` del proveedor (codigo `api.py`, `prompt.py`, etc.).

La distribucion en LiteRT incluye siete grafos de decision (hasta 128, 256, 512, 1,024, 2,048, 4,096 y 6,144 tokens), un grafo que ejecuta ocho secuencias de hasta 128 tokens en una llamada, y un grafo unificado que contiene los ocho grafos sobre una sola copia de los pesos. Ademas, siete archivos "tower" convierten imagenes en tokens (uno por forma de lienzo), y cinco de los grafos de decision estan compilados ahead-of-time para la NPU del Qualcomm SM8850 (Galaxy S26).

No se dispone de informacion sobre la composicion del dataset de entrenamiento, numero de tokens, ni uso de RLHF o DPO en la documentacion proporcionada. La referencia numerica para las comprobaciones es el codigo del proveedor en float32 sobre CPU; en Apple M4 Max (CPU y Metal GPU, float32) la conversion paso las 520 peticiones de test con la misma opcion mas probable en todas las preguntas no empatadas y probabilidades dentro de 3.68e-5 del original.

## Capacidades

- Decision tipada sin generacion de tokens: respuestas "si/no" (`noul`), eleccion de una o varias opciones (`choice`), nivel ordenado (`score`).
- Extraccion de campos con span: `text`, `number`, `date`, y estimaciones numericas con intervalo (`number` con `range`).
- Vision: localizacion de objetos e instancias en imagenes (`box`, `boxes`) y preguntas sobre imagenes.
- Procesamiento de estado multimodal: cadenas, cualquier valor JSON, o solo imagenes cuando estas constituyen el estado.
- Multiples preguntas con nombre en una sola llamada, con probabilidades por opcion.
- Inferencia en dispositivo (on-device) con LiteRT, incluyendo NPU Qualcomm SM8850 en Android y Metal en Apple.
- Host de escritorio en Python sin PyTorch, con tokenizer incluido.
- Idiomas: no disponible.

## Casos de uso

- Triaje de tickets de soporte: clasificar un ticket en equipos (billing, shipping, technical), detectar temas multiples y urgencia en una sola llamada, como muestra el ejemplo de la model card, agrupando varias preguntas siempre que la longitud del estado quepa en alguno de los grafos disponibles (hasta 6,144 tokens).
- Extraccion estructurada de datos de documentos JSON: leer importes, fechas o textos con su span y valores con intervalo, sin generacion de tokens, reduciendo el riesgo de alucinacion en campos numericos.
- Deteccion y localizacion de instancias en imagenes: usar los grafos `box`/`boxes` con el tower de imagen adecuado a la forma del lienzo para tareas de localizacion sobre imagenes.
- Filtrado y enrutado en dispositivos moviles: ejecutar el grafo compilado para NPU en Qualcomm SM8850 con latencias de 70.1 ms por llamada (una pregunta en Galaxy S26), adecuado para decisiones en tiempo real en telefono.
- Clasificacion batch de respuestas cortas: el grafo de ocho secuencias de hasta 128 tokens en una llamada permite procesar lotes pequenos con una sola ejecucion del modelo, util para formularios o encuestas.
- Priorizacion en bandeja de entrada: usar preguntas `score` con niveles ordenados (low/medium/high) y probabilidades para ordenar elementos por urgencia.
- Evaluacion local sin dependencias de PyTorch: el host de Python en escritorio permite integrar el modelo en pipelines de analisis sin entorno de aprendizaje profundo, con verificacion numerica frente a la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Se dispone de datos de rendimiento y fidelidad reportados por el autor:

| Metrica | Valor |
|---|---|
| Latencia, 1 pregunta (M4 Max, Metal, float32) | 40.9 ms (mediana) |
| Latencia, 3 preguntas en una llamada (M4 Max, Metal, float32) | 41.3 ms |
| Latencia, 1 pregunta en NPU (Galaxy S26, SM8850) | 70.1 ms |
| Fidelidad vs referencia float32 CPU | Diferencia maxima 3.68e-5 en probabilidades; 520 peticiones de test superadas |
| Ejemplo del ticket (refund/team/topics/urgency) | Probabilidades coincidentes en proveedor CPU, repo CPU y repo Metal (redondeadas a 5 decimales) |

## Requisitos de hardware

- VRAM/RAM estimada: los grafos de decision ocupan entre 2.93 GB y 2.96 GB por archivo (p. ej. `d1-2b_decide_L128_fp16fc.tflite` 2,934,923,056 bytes; `L6144` 2,961,934,864 bytes), por lo que la inferencia requiere en torno a 3 GB de memoria; el repo completo ocupa 44.8 GB.
- Apple: probado en Apple M4 Max con CPU y Metal GPU a float32.
- Android: probado en Galaxy S26 (NPU Qualcomm SM8850, grafos compilados ahead-of-time) y en Pixel 11 Pro (GPU, float32).
- Cabe en consumer GPU de gama alta y en portatiles con 8-16 GB de memoria unificada; no hay datos de requisitos para GPU dedicadas de escritorio (A100, H100, RTX 4090) en la informacion disponible.
- Despliegue: LiteRT (ai-edge-litert 2.3.0 CompiledModel) en dispositivo; host Python para escritorio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 40.9-41.3 ms en M4 Max (Metal, float32) y 70.1 ms en NPU SM8850; throughput de produccion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/ejecucion | Licencia | Rendimiento/referencia |
|---|---|---|---|---|---|
| d1-2B-LiteRT (este) | 2B | 128-6,144 tokens (por grafo) | LiteRT/tflite, on-device (CPU/GPU/NPU) | lfm1.0 | 40.9 ms M4 Max; 70.1 ms NPU SM8850; fidelidad 3.68e-5 |
| LiquidAI/d1-2B | 2B | no disponible | Modelo original, referencia float32 CPU | no disponible en la documentacion | Referencia de todos los checks |
| LiquidAI/LFM3-VL-2B | 2B | no disponible | Modelo visual-lenguaje base | no disponible en la documentacion | Base arquitectonica de d1 |
| Otros modelos de decision on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar frente a modelos externos de clasificacion o extraccion estructurada.

## Limitaciones y advertencias

- Es un modelo de decision, no generativo: no produce texto libre ni respuestas abiertas; las salidas se limitan a los tipos definidos (`noul`, `choice`, `score`, `text`, `number`, `date`, `box`, `boxes`).
- La longitud maxima esta acotada a 6,144 tokens (con atencion en bloques de 1,024); secuencias mayores requieren otro grafo o particionar el estado.
- La fidelidad frente al original esta verificada en 520 peticiones de test; en empates cercanos la opcion mas probable puede diferir (el autor lo declara explicitamente para "near ties").
- Idiomas soportados no documentados; el uso en castellano no esta validado en la informacion disponible.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar el archivo LICENSE antes de uso comercial; no se dispone del texto de la licencia en la informacion proporcionada.
- Riesgo de error en tareas fuera del dominio de decision tipada, en imagenes de formatos de lienzo no cubiertos por los siete tower files, o en hardware distinto del probado.
- NPU solo cubierta en Qualcomm SM8850 (Galaxy S26); en otros chips se depende de CPU/GPU y de LiteRT 2.2.0 o superior.
- Repositorio de gran tamano (44.8 GB): descarga e integracion requieren planificacion de almacenamiento.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/d1-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Base arquitectonica: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Blog de Liquid AI: https://www.liquid.ai/blog/open-d1
