# jinzijie-bupt/TRIAD-4B

## Resumen
TRIAD-4B es un modelo de vision-lenguaje especializado en localizacion temporal de eventos en video (video temporal grounding), recuperacion de momentos (moment retrieval) y deteccion de highlights. Lo desarrolla el usuario de Hugging Face jinzijie-bupt y parte de Qwen/Qwen3-VL-4B-Instruct, sobre el que se aplica un ajuste fino supervisado seguido de entrenamiento con refuerzo. El problema que aborda es dar respuesta a una consulta textual devolviendo el intervalo temporal que mejor coincide, una lista ordenada de intervalos candidatos y una puntuacion de highlight por cada clip de 2 segundos.

Su relevancia radica en el enfoque: en lugar de leer un unico intervalo generado por el modelo, utiliza la distribucion de probabilidades sobre los intervalos para responder a tres preguntas distintas (mejor intervalo, ranking y highlight), mejorando de forma clara los resultados frente al checkpoint intermedio TRIAD-4B-RL-start en QVHighlights, con un mAP de 66,42 frente a 61,75 en validacion. Con 4.437.815.808 parametros y una licencia Apache-2.0, es una opcion practica para pipelines de analisis de video en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje, transformer multimodal, family `qwen3_vl`) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors; cuantizacion no documentada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
TRIAD-4B es un ajuste fino de Qwen3-VL-4B-Instruct, un modelo vision-lenguaje que procesa video y texto para tareas image-text-to-text y video-text-to-text. La innovacion del metodo TRIAD consiste en explotar la distribucion de probabilidades sobre intervalos temporales que produce el modelo al escribir los tiempos digito a digito, y leer de esa distribucion tres respuestas distintas: el intervalo mas probable, una lista ordenada y una puntuacion de highlight por clip de 2 segundos. El codigo del repositorio realiza esa lectura.

El entrenamiento se estructura en tres fases: ajuste fino supervisado sobre QVHighlights, Charades-STA y ActivityNet Captions; a continuacion 400 pasos de aprendizaje por refuerzo con recompensa basada en IoU, que da lugar a TRIAD-4B-RL-start; y finalmente 353 actualizaciones adicionales con objetivos suaves (soft targets), uno por cada tipo de instruccion. El checkpoint final TRIAD-4B promedia con igual peso el resultado de esa fase y TRIAD-4B-RL-start. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Localizacion temporal de eventos en video a partir de una consulta textual en ingles.
- Recuperacion de momentos (moment retrieval) con devolucion del intervalo `start to end` expresado en segundos.
- Ranking de multiples intervalos candidatos para una misma consulta.
- Deteccion de highlights con una puntuacion por cada clip de 2 segundos.
- Procesamiento de video y texto (multimodal) mediante `transformers` y `AutoModelForImageTextToText`.
- Muestreo de fotogramas configurable en la inferencia (por ejemplo, `fps=2`).
- Compatible con endpoints y con el pipeline `video-text-to-text`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, audio ni modo thinking.

## Casos de uso
- Busqueda de momentos en archivos de video: dada una consulta como "una ballena salta fuera del agua", el modelo devuelve el intervalo temporal exacto y un ranking de candidatos, adecuado para indexadores de contenido audiovisual.
- Generacion de resumenes automaticos por capítulos: las puntuaciones de highlight por clip de 2 segundos permiten construir marcas de tiempo y resaltar los fragmentos mas relevantes de una grabacion larga.
- Moderacion y revision de contenido: localizar verbalmente eventos concretos en videos de vigilancia o en plataformas de UGC para su revision posterior.
- Edicion de video y postproduccion: localizar rapidamente planos que cumplan una descripcion textual para seleccionar tomas o construir cortes.
- Analisis deportivo y retransmisiones: recuperar intervalos donde ocurre un evento descrito ("un jugador marca de cabeza") y asignar relevancia a cada tramo.
- Sistemas de recomendacion y clips virales: combinar el ranking de intervalos con las puntuaciones de highlight para proponer automaticamente fragmentos destacados.
- Investigacion en vision-lenguaje: base reproducible (codigo, dataset y checkpoint) para evaluar tecnicas de distribucion de respuestas sobre intervalos temporales.

## Benchmarks y rendimiento
QVHighlights (en %; mAP evalua la lista ordenada, HD y HIT@1 las highlights con umbral "very good"):

| Split | Modelo | R@0.5 | R@0.7 | mAP | HD | HIT@1 |
|---|---|---:|---:|---:|---:|---:|
| val | TRIAD-4B-RL-start | 82,00 | 68,71 | 61,75 | 44,51 | 74,19 |
| val | TRIAD-4B | 82,90 | 70,71 | 66,42 | 46,73 | 77,94 |
| test | TRIAD-4B-RL-start | 81,52 | 66,47 | 60,92 | 44,49 | 73,67 |
| test | TRIAD-4B | 82,36 | 67,44 | 65,19 | 46,61 | 77,82 |

En QV-M² (test, consultas con varios intervalos coincidentes, sin entrenamiento sobre sus anotaciones), el mAP es 32,33 para TRIAD-4B-RL-start y 40,96 para TRIAD-4B.

Benchmarks de intervalo unico (en %):

| Benchmark | Modelo | R@0.3 | R@0.5 | R@0.7 | mIoU |
|---|---|---:|---:|---:|---:|
| Charades-STA | TRIAD-4B-RL-start | 85,2 | 76,0 | 58,1 | 65,3 |
| Charades-STA | TRIAD-4B | 85,5 | 76,3 | 58,2 | 65,5 |
| ActivityNet Captions | TRIAD-4B-RL-start | 72,1 | 55,3 | 35,8 | 52,6 |
| ActivityNet Captions | TRIAD-4B | 71,2 | 53,9 | 35,1 | 52,0 |

ActivityNet Captions se evalua con respuestas greedy en val_2; TRIAD-4B pierde aproximadamente un punto frente a TRIAD-4B-RL-start en ese benchmark.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB para los 4.437.815.808 parametros, mas memoria para el procesador de video y el contexto; el repositorio ocupa 8,9 GB.
- GPU recomendadas para bfloat16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB) para trabajar con margen.
- En GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs de 12-16 GB en bfloat16 con margen limitado; se desconoce si existen cuantizaciones GGUF oficiales.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (procedimiento documentado) y endpoints compatibles; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (QVHighlights val mAP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIAD-4B | 4.437.815.808 | no disponible | 66,42 | Apache-2.0 | Hugging Face |
| TRIAD-4B-RL-start | misma base | no disponible | 61,75 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | aproximadamente 4B | no disponible | no disponible | Apache-2.0 (segun el autor) | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros modelos comparables de tamano similar evaluados en QVHighlights, Charades-STA o ActivityNet Captions.

## Limitaciones y advertencias
- El modelo solo declara soporte para ingles; las consultas en otros idiomas no estan garantizadas.
- Riesgo de alucinacion en intervalos temporales: la respuesta se apoya en probabilidades, pero puede devolver intervalos que no correspondan al evento descrito.
- En ActivityNet Captions el modelo final rinde aproximadamente un punto menos que TRIAD-4B-RL-start en R@0.5, R@0.7 y mIoU.
- El procedimiento completo (ranking y puntuaciones de highlight) requiere el codigo del repositorio y no solo `transformers`; con `transformers` solo se obtiene un intervalo en formato `start to end`.
- La licencia Apache-2.0 cubre los pesos, pero los datasets de entrenamiento (QVHighlights, Charades-STA, ActivityNet Captions y TRIAD-data) tienen sus propios terminos de uso.
- No se documentan la longitud de contexto, los tipos de cuantizacion ni el rendimiento en hardware concreto, lo que complica el dimensionamiento en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario reducidos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/TRIAD-4B
- Modelo intermedio TRIAD-4B-RL-start: https://huggingface.co/jinzijie-bupt/TRIAD-4B-RL-start
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Pagina del proyecto: https://jinzijie-bupt.github.io/TRIAD/
- Codigo: https://github.com/jinzijie-bupt/TRIAD
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/TRIAD-data
- Paper (referencia en la model card, arXiv preprint, 2027): no disponible como URL directa
