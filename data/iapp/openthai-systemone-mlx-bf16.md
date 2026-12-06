# iapp/OpenThai-SystemOne-MLX-bf16

## Resumen

OpenThai-SystemOne-MLX-bf16 es la version cuantizada en formato MLX bf16 de OpenThai-SystemOne v0.3, un modelo de decision de tipo "System One" desarrollado por iApp (parte de la familia OpenThai, anteriormente OpenThaiGPT) y lanzado junto con AIEAT. A diferencia de un modelo generativo, este modelo responde en un unico forward pass a preguntas tipadas sobre un estado de texto o JSON: eleccion entre hasta 255 opciones (`choice`), puntuacion ordinal (`score`) y si/no (`noul`), devolviendo probabilidades calibradas sin generar texto libre.

Arquitectura y tamano: se compone de una torre de texto Qwen3.5-0.8B con preentrenamiento continuado en tailandes, mas una cabeza de decision de 256 ranuras. El modelo cuenta con 752.412.480 parametros totales (aproximadamente 0,75 mil millones) y un repositorio de 1,5 GB. Esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y mlx-lm.

Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia (aproximadamente 19 ms por decision de 3 preguntas en un M3 Max con 4 bits, frente a los 150 ms del modelo PyTorch en MPS) para tareas de clasificacion y decision estructurada en tailandes e ingles, con licencia Apache-2.0 y una precision practicamente identica al modelo original en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto Qwen3.5-0.8B) + cabeza de decision de 256 ranuras |
| Parametros totales | 752.412.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (MLX); la model card menciona resultados medidos con 4 bits, pero este repo es bf16 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX bf16); cabeza de decision en fp32 (`head.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un hibrido de torre transformer y cabeza de clasificacion. La torre es Qwen3.5-0.8B con preentrenamiento continuado en tailandes, y sobre ella se anade una cabeza de decision de 256 ranuras que se aplica sobre los estados ocultos finales. La inferencia se realiza en dos fases: mlx-lm ejecuta la torre y el cliente incluido aplica la cabeza de decision sobre los hidden states. En esta cuantizacion MLX se cuantiza la torre, incluida la tabla de embeddings (MLX cuantiza tambien los embeddings), mientras que la cabeza de 256 ranuras y las temperaturas por tipo de pregunta permanecen en fp32 (`head.safetensors`), de modo que la cuantizacion solo perturba el estado oculto que lee la cabeza.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El modelo base es OpenThai-SystemOne v0.3 (commit `f3709948`), y la model card remite al repositorio del modelo base para los detalles completos de datos y entrenamiento. La innovacion principal es el paradigma "System One": una unica pasada hacia delante para responder preguntas tipadas con probabilidades calibradas, sin generacion de texto, lo que reduce la latencia y evita la variabilidad de la decodificacion autoregresiva.

## Capacidades

- Decision estructurada: responde preguntas de tipo `choice` (hasta 255 opciones), `score` (puntuacion ordinal) y `noul` (si/no) sobre un estado de texto o JSON.
- Clasificacion de texto: pipeline declarado como `text-classification`, con conjuntos de evaluacion como sentimiento, consistencia, relevancia, NLI, QA y clasificacion de intenciones.
- Probabilidades calibradas: devuelve `probabilities` junto con la opcion elegida, lo que permite umbrales y analisis de confianza.
- Multilingue: soporte de tailandes e ingles, con conjuntos de evaluacion especificos para tailandes (wisesight, wongnai, prachathai, xnli_th, massive_th, contrastive_th, sib200_th).
- Clasificacion de intenciones y herramientas: evaluado en xlam_tools (choice) con 99,4 de precision.
- Sin generacion de texto: no produce respuestas libres, solo decisiones tipadas.
- Ejecucion en Apple Silicon mediante MLX y mlx-lm.

## Casos de uso

- Analisis de sentimiento en resenas tailandesas: el modelo clasifica resenas de productos o restaurantes en categorias (positivo, negativo, neutro) con una sola pasada y probabilidades calibradas, adecuado para procesar grandes volumenes de opiniones en tailandes.
- Moderacion de comentarios: uso de la tarea `noul` sobre conjuntos tipo civil_comments o aegis2 para decidir si un comentario es toxico o aceptable, con umbrales de probabilidad ajustables.
- Clasificacion de intenciones en atencion al cliente: la tarea `choice` sobre conjuntos tipo banking77 o massive permite enrutar consultas de usuarios a la cola o departamento correcto en tailandes e ingles.
- Deteccion de contradicciones y verificacion de consistencia: las tareas `choice`/`noul` sobre multinli y summeval-consistency permiten comprobar si un resumen o respuesta es consistente con la fuente.
- Puntuacion de calidad de resumenes: la tarea `score` sobre summeval-relevance y summeval-consistency asigna puntuaciones ordinales de relevancia y consistencia a resumenes generados.
- Clasificacion de preguntas de soporte tecnico: la tarea `choice` sobre xlam_tools (99,4 de precision) permite identificar la herramienta o accion solicitada por el usuario en un asistente.
- Procesamiento local en portatiles Apple: al ejecutarse con MLX en Apple Silicon con latencias de aproximadamente 19 ms por decision de 3 preguntas, es viable para prototipado y despliegue en el dispositivo sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de precision (accuracy) del modelo cuantizado frente al original bf16, sobre los mismos registros (primeros 800 por conjunto, un solo orden de opciones):

| Subconjunto | bf16 original | Este modelo | Delta |
|---|---|---|---|
| **Bench publico de 13 subconjuntos** | | | |
| aegis2 (noul) | 83,2 | 83,2 | +0,0 |
| boolq (noul) | 79,7 | 80,0 | +0,3 |
| civil_comments (noul) | 79,0 | 79,0 | +0,0 |
| helpsteer2 (score) | 41,6 | 41,6 | +0,0 |
| massive-de-DE (choice) | 88,3 | 88,3 | +0,0 |
| massive-en-US (choice) | 88,3 | 88,3 | +0,0 |
| multinli (choice) | 89,0 | 88,6 | -0,3 |
| paws (noul) | 94,0 | 94,0 | +0,0 |
| pubmedqa (choice) | 64,0 | 64,0 | +0,0 |
| squad2 (noul) | 89,3 | 89,3 | +0,0 |
| summeval-consistency (score) | 75,0 | 75,7 | +0,7 |
| summeval-relevance (score) | 21,7 | 20,8 | -0,8 |
| vitaminc-dev (choice) | 72,5 | 72,8 | +0,3 |
| *Macro, bench publico de 13* | *74,3* | *74,3* | *+0,0* |
| **Conjuntos tailandeses** | | | |
| banking77 (choice) | 59,1 | 59,4 | +0,2 |
| contrastive_th (choice) | 80,7 | 81,1 | +0,3 |
| contrastive_th (noul) | 83,5 | 82,7 | -0,8 |
| contrastive_th (score) | 78,6 | 78,6 | +0,0 |
| massive_th (choice) | 90,6 | 90,9 | +0,2 |
| prachathai (choice) | 98,3 | 98,3 | +0,0 |
| prachathai (noul) | 93,4 | 93,3 | -0,1 |
| sib200_th (choice) | 77,9 | 78,4 | +0,5 |
| wisesight (choice) | 48,9 | 49,0 | +0,1 |
| wongnai (score) | 64,5 | 64,6 | +0,1 |
| xlam_tools (choice) | 99,4 | 99,4 | +0,0 |
| xnli_th (choice) | 79,8 | 79,8 | +0,0 |
| xnli_th (noul) | 86,8 | 86,8 | +0,0 |
| *Macro, conjuntos tailandeses* | *80,1* | *80,2* | *+0,0* |

Latencia medida en un MacBook Pro M3 Max: aproximadamente 19 ms por decision de 3 preguntas en tailandes con 4 bits, frente a aproximadamente 150 ms del modelo PyTorch en MPS. No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,5 GB en bf16; en memoria unificada de Apple Silicon el modelo completo cabe holgadamente en 8 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Max/Ultra) mediante MLX; el modelo original PyTorch puede ejecutarse en MPS.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada; no esta disenado para CUDA.
- Opciones de despliegue: mlx-lm (libreria declarada), con el cliente `openthai_systemone.mlx_client.MLXSystemOneClient` incluido en el repositorio.
- Latencia y throughput: aproximadamente 19 ms por decision de 3 preguntas en M3 Max con 4 bits; el modelo PyTorch en MPS tarda aproximadamente 150 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai-SystemOne-MLX-bf16 | 752 M | no disponible | Decision tipada (System One), th/en | Apache-2.0 | Hugging Face, MLX |
| OpenThai-SystemOne (base, bf16) | 752 M | no disponible | Decision tipada, th/en | Apache-2.0 | Hugging Face, PyTorch |
| Modelos de clasificacion tipo XLM-R / mBERT | no disponible | no disponible | Clasificacion por fine-tuning | varía | Hugging Face |

La comparacion con modelos generativos de tamano similar no es directa, ya que OpenThai-SystemOne no genera texto. Frente a clasificadores tradicionales tipo XLM-R, la diferencia principal es el paradigma de preguntas tipadas con probabilidades calibradas y soporte nativo de tailandes. No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo responde preguntas tipadas predefinidas.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse con datos tailandeses e ingleses puede reflejar sesgos de esos corpus.
- Riesgo de alucinacion: reducido por el paradigma de decision, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Limitaciones de contexto e idioma: solo tailandes e ingles; la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base OpenThai-SystemOne.
- Caveat de produccion: la cabeza de decision y las temperaturas por tipo permanecen en fp32 y deben cargarse junto con la torre; el cliente incluido es necesario para aplicar la cabeza sobre los hidden states.
- Requiere Apple Silicon y MLX; no es portable directamente a CUDA sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/iapp/OpenThai-SystemOne-MLX-bf16
- Modelo base: https://huggingface.co/iapp/OpenThai-SystemOne
- mlx-lm: https://github.com/ml-explore/mlx-lm
