# jinzijie-bupt/TRIAD-8B

## Resumen

TRIAD-8B es un modelo de lenguaje y vision para video desarrollado por jinzijie-bupt (Jin, Zhao, Tao y Huang, articulo arXiv pendiente de 2027) que resuelve tres tareas de recuperacion temporal sobre video: moment retrieval (localizar el intervalo exacto que corresponde a una frase), highlight detection y ordenacion de multiples intervalos candidatos. Parte del modelo base Qwen/Qwen3-VL-8B-Instruct, sobre el que se aplica un ajuste fino supervisado en QVHighlights, Charades-STA y ActivityNet Captions, seguido de 400 pasos de aprendizaje por refuerzo con recompensa IoU y 353 actualizaciones adicionales sobre objetivos suaves ("soft targets"), una clase por instruccion.

La innovacion principal es de lectura de salida: un modelo de video-lenguaje escribe los tiempos digito a digito, de modo que cada intervalo posible tiene una probabilidad. TRIAD entrena esa distribucion hacia un objetivo distinto para cada una de las tres preguntas y extrae las respuestas de la propia distribucion de probabilidades, no solo del texto generado. El modelo tiene 8.767.123.696 parametros (~8,8 B), un repositorio de 17,5 GB en el Hub, procesa video a 2 fps (configurable) e incluye etiquetas de respuesta tipo `<answer>inicio a fin</answer>`. Es relevante ahora porque demuestra que un VLM de tamano 8B, sin arquitectura especifica para grounding temporal, puede superar a versiones previas de la misma familia en mAP y HIT@1 tras entrenamiento RL sobre la distribucion de intervalos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visio-lenguaje) basada en Qwen3-VL-8B-Instruct; variante qwen3_vl |
| Parametros totales | 8.767.123.696 (~8,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Entrada | video + texto (pipeline video-text-to-text) |
| Frecuencia de muestreo | 2 fps en el ejemplo de uso (parametro `fps`) |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Dataset de entrenamiento | jinzijie-bupt/TRIAD-data |
| Tamano del repo | 17,5 GB |
| Fecha de creacion / actualizacion | 2027-01-01 / 2027-01-01 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B-Instruct, un transformer multimodal con codificador visual y decodificador de lenguaje, etiquetado en el Hub con la arquitectura `qwen3_vl`. No se introducen nuevos bloques de red: el cambio esta en el procedimiento de entrenamiento y en la forma de leer la salida. TRIAD parte un VLM capaz de escribir marcas temporales como digitos, de modo que la probabilidad asociada a cada token de tiempo define implicitamente una distribucion sobre intervalos; esa distribucion se reorienta hacia la respuesta correcta en funcion de la instruccion (un intervalo unico, un ranking o una puntuacion de highlight).

El entrenamiento se realizo en tres fases segun la model card: (1) ajuste fino supervisado de Qwen3-VL-8B-Instruct sobre QVHighlights, Charades-STA y ActivityNet Captions; (2) 400 pasos de RL con recompensa IoU, que produce el checkpoint intermedio TRIAD-8B-RL-start; (3) 353 actualizaciones sobre objetivos suaves con una clase por instruccion, cuyo resultado se promedia a pesos iguales con TRIAD-8B-RL-start para obtener TRIAD-8B final. La inferencia con `transformers` devuelve una respuesta de una sola linea con etiquetas `<answer>`; el repositorio de codigo lee la distribucion completa de probabilidades para recuperar intervalos multiples y puntuaciones por clip de 2 segundos.

## Capacidades

- **Localizacion de intervalos (moment retrieval)**: dado un video y una frase, devuelve el intervalo `start time to end time` en segundos dentro de etiquetas `<answer>`.
- **Ranking de multiples intervalos**: el repositorio de codigo lee la distribucion de probabilidades para devolver una lista ordenada de intervalos candidatos, no solo uno.
- **Deteccion de highlights**: asigna una puntuacion de highlight a cada clip de 2 segundos del video.
- **Entrada de video + texto**: pipeline `video-text-to-text` con procesado a 2 fps (parametro `fps` del processor).
- **Comprension temporal precisa**: formato de respuesta con marcas temporales en segundos (`<answer>12 to 18</answer>`).
- **Razonamiento multietapa**: no documentado explicitamente; la respuesta es una eleccion temporal, no una cadena de razonamiento.
- **Tool calling / function calling**: no disponible en la informacion proporcionada.
- **Soporte multilingue**: solo ingles (`language: en`).
- **Vision/audio**: vision sobre fotogramas de video; audio no documentado.
- **Modo thinking**: no documentado en la model card.
- **Compatibilidad con endpoints**: marcadp `endpoints_compatible`.

## Casos de uso

- **Busqueda semantica dentro de videos extensos**: dada una consulta en lenguaje natural ("a humpback whale leaps out of the water"), el modelo devuelve el intervalo exacto en segundos. Sirve para indexar grabaciones largas y saltar a la seccion relevante sin visionado completo.
- **Recuperacion de momento k-pool en archivos audiovisuales**: cuando varias respuestas son validas (consultas de tipo QV-M²), la lectura de la distribucion de probabilidades permite devolver un ranking de intervalos y no solo el primero; util en buscadores internos de video.
- **Resumen automatico / creacion de clips de highlights**: la puntuacion por clip de 2 segundos permite seleccionar los fragmentos mas relevantes de un video (deportes, eventos, produccion audiovisual) para montar trailers o reels.
- **Anotacion y revision asistida de datasets de video**: investigadores que curan anotaciones temporales pueden usarlo como propuesta automatica de intervalos a revisar; reduce coste frente a anotacion manual en Charades-STA, ActivityNet Captions o QVHighlights.
- **Navegacion por video en aplicaciones de estudio o formacion**: localizar pronunciamientos o demostraciones concretas en clases grabadas a partir de una descripcion textual.
- **Control de calidad en pipelines de video bajo demanda (VOD)**: localizar momentos especificos en retransmisiones para generar marcadores, indices de capitulos o metadatos automaticos.
- **Traduccion temporal en produccion**: combinar el intervalo devuelto con un pipeline externo de redaccion (subtitulos, insertar cortinilla o b-roll) usando los tiempos como entrada a un script de edicion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre QVHighlights (%): mAP evalua la lista ordenada; HD y HIT@1 evaluan los highlights en el umbral "muy bueno".

| Split | Modelo | R@0.5 | R@0.7 | mAP | HD | HIT@1 |
|---|---|---:|---:|---:|---:|---:|
| val | TRIAD-8B-RL-start | 82,19 | 68,52 | 60,88 | 44,54 | 74,00 |
| val | **TRIAD-8B** | **82,97** | **70,32** | **65,53** | **47,01** | **78,39** |
| test | TRIAD-8B-RL-start | 81,19 | 66,80 | 60,34 | 44,25 | 72,89 |
| test | **TRIAD-8B** | **81,71** | **67,64** | **64,56** | **46,89** | **77,63** |

En las consultas de test de QV-M² (con varias coincidencias por consulta), mAP es 32,54 para TRIAD-8B-RL-start y 42,11 para TRIAD-8B; ninguno de los dos modelos se entreno con las anotaciones de QV-M².

| Benchmark | Modelo | R@0.3 | R@0.5 | R@0.7 | mIoU |
|---|---|---:|---:|---:|---:|
| Charades-STA | TRIAD-8B-RL-start | 84,1 | 75,2 | 58,0 | 65,0 |
| Charades-STA | **TRIAD-8B** | **84,3** | **75,8** | **57,5** | **65,0** |
| ActivityNet Captions | TRIAD-8B-RL-start | 73,3 | 56,7 | 37,2 | 53,6 |
| ActivityNet Captions | **TRIAD-8B** | **72,2** | **55,5** | **36,2** | **52,8** |

ActivityNet Captions usa respuestas greedy en val_2 y TRIAD pierde aproximadamente un punto ahi. No se publican comparativas con modelos externos (por ejemplo otros VLM o modelos especificos de grounding) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en bf16 (~8,8 B parametros) mas el codificador visual, se necesita el entorno de ~17-20 GB de VRAM; con cuantizacion de 8 bits, del orden de 9-10 GB; con 4 bits, ~5-6 GB. Las cifras exactas no estan publicadas en la informacion proporcionada.
- **GPU recomendadas**: para bf16, A100 40/80 GB, H100 o L40S; apto para despliegue en un unico GPU de centro de datos.
- **Consumidor**: no cabe en GPUs de 8 GB en bf16; en 4 bits podria caber en RTX 4070/4080/4090 (16-24 GB) y, con margen escaso, en RTX 3060 de 12 GB. No hay datos de rendimiento medidos para confirmar estas cifras.
- **Opciones de despliegue**: `transformers` (`AutoModelForImageTextToText`) es la via oficial documentada; el repositorio TRIAD (GitHub) proporciona la lectura de la distribucion de probabilidades. vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint en la informacion disponible; al heredar la arquitectura `qwen3_vl`, serian candidatos logicos pero no confirmados.
- **Latencia y throughput**: no disponible; la model card no publica mediciones. El ejemplo de uso fija `max_new_tokens=32` y `do_sample=False`, lo que da salidas muy cortas y predecibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| TRIAD-8B | 8,77 B | no disponible | VLM con post-entrenamiento RL sobre distribucion de intervalos | Apache-2.0 | Hugging Face + codigo GitHub |
| Qwen3-VL-8B-Instruct | 8 B (clase) | no disponible en la informacion | VLM generalista base | Apache-2.0 | Hugging Face |
| TRIAD-8B-RL-start | 8,77 B | no disponible | Mismo base pero solo con RL de 400 pasos | Apache-2.0 | Hugging Face |
| QVHighlights baselines (no especificados) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas con modelos de terceros (por ejemplo, otras familias VLM o modelos especificos de video moment retrieval); las unicas comparaciones directas son con el checkpoint intermedio TRIAD-8B-RL-start. Para una comparativa con alternativas externas habria que consultar el articulo arXiv referenciado, que no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Alucinacion temporal**: al tratarse de un VLM que genera tiempos como texto, puede producir intervalos plausibles pero sin correspondencia real; la lectura de la distribucion de probabilidades ayuda pero no elimina el problema.
- **Idioma**: solo ingles (`language: en`); las consultas o instrucciones en otros idiomas no estan soportadas oficialmente.
- **Sesgos**: no se documentan analisis de sesgos por genero, raza, cultura o tipo de contenido audiovisual; el entrenamiento con QVHighlights, Charades-STA y ActivityNet Captions (videos mayoritariamente de actividades domesticas y redes sociales) puede introducir sesgos de dominio.
- **Rendimiento**: en ActivityNet Captions se pierde alrededor de un punto en R@0.7 y mIoU respecto a TRIAD-8B-RL-start; en Charades-STA R@0.7 tambien retrocede ligeramente (58,0 -> 57,5).
- **Generalizacion**: TRIAD no se entreno con anotaciones de QV-M², y los resultados en ese conjunto son sustancialmente menores que en QVHighlights (mAP 42,11 frente a 64,56 en test), lo que sugiere dificultad con consultas de multiples intervalos.
- **Licencia**: Apache-2.0 para el modelo, igual que Qwen3-VL-8B-Instruct; los datasets subyacentes (QVHighlights, Charades-STA, ActivityNet Captions, TRIAD-data) tienen sus propios terminos que deben verificarse antes de uso comercial en produccion.
- **Integracion**: la modalidad de video requiere procesado conjunto con el processor (muestreo a 2 fps); el uso con `transformers` solo devuelve un intervalo y pierde la lectura de la distribucion de probabilidades (rankings y puntuaciones de highlights).
- **Novedad del checkpoint**: creado y actualizado el mismo dia (2027-01-01) con 0 descargas y 0 likes; sin validacion externa de la comunidad ni resultados reproducidos por terceros.
- **Caveat de produccion**: no hay documentacion sobre cuantizacion, vLLM/TGI, throughput ni estabilidad frente a videos muy largos; la longitud de contexto no se detalla explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/TRIAD-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint intermedio TRIAD-8B-RL-start: https://huggingface.co/jinzijie-bupt/TRIAD-8B-RL-start
- Dataset de entrenamiento: https://huggingface.co/datasets/jinzijie-bupt/TRIAD-data
- Codigo (repositorio GitHub): https://github.com/jinzijie-bupt/TRIAD
- Pagina del proyecto: https://jinzijie-bupt.github.io/TRIAD/
- Articulo arXiv (citado en la model card, pendiente de publicacion en 2027): no disponible
