# mis2/WorldIDE-8B

## Resumen

WorldIDE-8B es un modelo de vision-lenguaje (image-text-to-text) afinado a partir de Qwen/Qwen3-VL-8B-Instruct por el autor mis2, publicado como checkpoint oficial del articulo "Supervise Relations, Not Answers: Relational State Identification for Spatial World Models" (arXiv:2611.41228). Su proposito es el razonamiento espacial en secuencias de video o imagenes: identificar relaciones de estado entre objetos (categoricas, metricas, de trayectoria y de movimiento del observador) para construir representaciones de estado del mundo.

El modelo parte del backbone Qwen3-VL-8B-Instruct (8.000 millones de parametros aproximadamente, arquitectura transformer multimodal de Qwen) y se ajusta con 45.472 ejemplos relacionales anotados con fuente, repartidos en cuatro familias: categorica (30.635), metrica (2.545), trayectoria (6.381) y movimiento del observador (5.911). El entrenamiento se realizo durante 1 epoca, 1.421 actualizaciones del optimizador, batch global de 32, learning rate 2e-6 con schedule coseno, bfloat16, FlashAttention 2 y ZeRO-3 solo en GPU.

Es relevante porque propone una supervision basada en relaciones de estado en lugar de respuestas finales, lo que mejora de forma consistente el rendimiento en benchmarks de razonamiento espacial en streaming (OST-Bench, UCS-Bench y SIS-Bench) frente al modelo base, con una ganancia media de +13,25 puntos. La licencia es Apache 2.0 y el checkpoint se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3-VL-8B-Instruct) |
| Parametros totales | 8B (aproximado, segun el backbone Qwen3-VL-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16 safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WorldIDE-8B es un fine-tuning del modelo multimodal Qwen3-VL-8B-Instruct, que combina un codificador visual con un decoder de lenguaje transformer para tareas image-text-to-text. El ajuste se centra en la identificacion de relaciones de estado espacial entre objetos a lo largo de secuencias de imagenes o video, con cuatro familias de supervision: categorica, metrica, trayectoria y movimiento del observador. La funcion de perdida normaliza la masa entre familias con pesos (1/12, 1/3, 1/3, 1/4), lo que equilibra la contribucion de cada tipo de relacion durante el entrenamiento.

El entrenamiento consumio 45.472 ejemplos relacionales anotados con fuente, con 1 epoca, 1.421 actualizaciones del optimizador, batch global de 32, semilla 509, learning rate 2e-6 con schedule coseno, precision bfloat16, FlashAttention 2 y ZeRO-3 solo en GPU (sin offload a CPU o NVMe). El checkpoint incluye marcadores SHA-256 del config, indice de pesos y tokenizer del backbone, y el pipeline de inferencia fija el tamano del procesador de imagen a un minimo de 128*28*28 y un maximo de 256*28*28 pixeles (200.704 pixeles), que corresponde al limite exacto usado en entrenamiento y evaluacion del articulo. El modelo conserva el comportamiento exacto del regex del tokenizer congelado del backbone.

## Capacidades

- Razonamiento espacial sobre secuencias de imagenes o video: relaciones categoricas, metricas, de trayectoria y de movimiento del observador.
- Comprension image-text-to-text y generacion de respuestas conversacionales en ingles.
- Razonamiento multi-frame: el ejemplo de la model card procesa varias imagenes en un mismo prompt y responde a preguntas sobre cambios de perspectiva ("tras girar la camara a la derecha, en que lado queda el sofa").
- Distincion de operaciones y estados visuales a lo largo del tiempo (cross-operation distinguishability).
- Soporte de chat template con identificadores de vision (`add_vision_id=True`).
- Generacion determinista con decodificacion greedy (`do_sample=False`) en la evaluacion oficial.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en modelos del mundo espacial: el modelo sirve como checkpoint de referencia para estudiar representaciones de estado visual y distinguibilidad entre operaciones en secuencias de video, gracias a su supervision relacional especifica.
- Evaluacion de razonamiento espacial en streaming: util para reproducir los resultados de OST-Bench, UCS-Bench y SIS-Bench con decodificacion greedy y el cap de pixeles del articulo.
- Analisis de trayectorias de objetos en video: la familia de supervision de trayectoria (6.381 ejemplos) permite preguntar por el desplazamiento relativo de objetos entre frames.
- Interpretacion de cambios de punto de vista: la familia de movimiento del observador (5.911 ejemplos) permite responder preguntas sobre como cambia la escena tras rotaciones o desplazamientos de la camara.
- Comparacion relacional categorica y metrica: util para tareas de descripcion de escenas donde se necesita distinguir relaciones cualitativas (izquierda/derecha, delante/detras) y cuantitativas (distancias, angulos) entre objetos.
- Base para ablaciones y estudios de supervision: el repositorio publica checkpoints de control (Joint Control, sin categorica, sin movimiento del observador) y scripts para reproducir ablaciones sin trayectoria y sin metrica, lo que facilita estudios comparativos.
- Prototipado de asistentes visuales en ingles: aunque no esta auditado para control encarnado ni navegacion autonoma, puede usarse en demos de comprension de escenas multi-frame con el wrapper CLI incluido en el repositorio.

## Benchmarks y rendimiento

Resultados publicados en la model card con decodificacion greedy:

| Benchmark | Poblacion | Base (Qwen3-VL-8B) | Joint Control | WorldIDE | Delta vs. Base |
|---|---|---:|---:|---:|---:|
| OST-Bench | 1.386 escenas / 9.528 items | 50,78 | 64,10 | 64,55 | +13,78 |
| UCS-Bench | 532 videos / 8.114 preguntas | 45,24 | 58,71 | 58,39 | +13,15 |
| SIS-Bench | 1.601 videos / 4.856 preguntas | 65,09 | 77,76 | 77,90 | +12,81 |
| Media | Media equiponderada de 3 benchmarks | 53,70 | 66,86 | 66,95 | +13,25 |

Nota: en UCS-Bench el checkpoint Joint Control obtiene 58,71 frente a 58,39 de WorldIDE, por lo que la mejora no es uniforme en todos los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; al ser un modelo de 8B en bfloat16, el peso completo ocupa del orden de 16 GB, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card documenta inferencia con `transformers` (`AutoModelForImageTextToText` y `AutoProcessor`), `device_map="auto"`, precision `bfloat16` y `attn_implementation="flash_attention_2"` (con alternativa `sdpa` si FlashAttention 2 no esta disponible). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Otros requisitos: el procesador de imagen debe configurarse con `shortest_edge = 128*28*28` y `longest_edge = 256*28*28` (200.704 pixeles) para reproducir el entrenamiento y la evaluacion del articulo; se recomienda `trust_remote_code=True` y `fix_mistral_regex=False`.
- El entrenamiento se realizo con ZeRO-3 solo en GPU, sin offload a CPU ni NVMe, aunque no se especifica el numero de GPU empleadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 3 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldIDE-8B | 8B (aprox.) | no disponible | 66,95 | apache-2.0 | Hugging Face (mis2/WorldIDE-8B) |
| Qwen3-VL-8B-Instruct (base) | 8B (aprox.) | no disponible | 53,70 | no disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen3-VL-8B-Instruct) |
| Joint Control (checkpoint de control del mismo articulo) | 8B (aprox.) | no disponible | 66,86 | no disponible en la informacion proporcionada | Bucket publico HU22333/arr-spatial-dev2-archive |

No se dispone en la informacion proporcionada de comparativas con otros modelos de razonamiento espacial de terceros.

## Limitaciones y advertencias

- Disenado para investigacion en comprension espacial en streaming, distinguibilidad entre operaciones y representaciones de estado visual; no esta auditado para control encarnado critico para la seguridad, navegacion autonoma ni vigilancia.
- La discriminacion direccional con signo relativa al observador (`signed_sector`) sigue siendo dificil: 3,13% de PairAcc nativo, por lo que no debe asumirse resuelta a partir de la precision agregada de QA.
- Idioma soportado: unicamente ingles.
- Riesgo de alucinacion: no se documenta de forma especifica en la informacion disponible, pero al ser un modelo generativo de vision-lenguaje es aplicable el caveat general.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales documentadas para uso comercial en la informacion disponible.
- Existe una divulgacion de solapamiento de espacio fisico upstream publicada en `audits/scene_overlap_summary.md` del dataset de anotaciones.
- Los checkpoints de ablacion sin trayectoria y sin metrica no estan alojados y deben reproducirse con los scripts del repositorio.
- El checkpoint esta marcado con un SHA-256 concreto (`0f1e054316cdbada3e1959e36c354cd03a08ed0ddddda53a2ee42792dc93c8a4`); cualquier modificacion de pesos invalida la reproducibilidad de los resultados publicados.
- El repositorio de Hugging Face figura con 0,0 GB de tamano y 0 descargas en el momento de la consulta, lo que sugiere que los pesos pueden no estar completamente subidos o que el modelo es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/mis2/WorldIDE-8B
- Articulo: https://arxiv.org/abs/2611.41228
- Pagina del proyecto: https://yihaohu0118.github.io/WorldIDE/
- Repositorio de codigo: https://github.com/yihaohu0118/WorldIDE
- Dataset de anotaciones: https://huggingface.co/datasets/mis2/WorldIDE-Annotations
- Auditoria de solapamiento de escenas: https://huggingface.co/datasets/mis2/WorldIDE-Annotations/blob/main/audits/scene_overlap_summary.md
- Bucket con checkpoints archivados: https://huggingface.co/buckets/HU22333/arr-spatial-dev2-archive
- Script de inferencia CLI: https://github.com/yihaohu0118/WorldIDE/blob/main/scripts/eval/infer_worldide.py
- Script de descarga de checkpoints archivados: https://github.com/yihaohu0118/WorldIDE/blob/main/scripts/release/download_archived_checkpoints.py
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
