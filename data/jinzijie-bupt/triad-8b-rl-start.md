# jinzijie-bupt/TRIAD-8B-RL-start

## Resumen

TRIAD-8B-RL-start es un modelo multimodal de vision-lenguaje especializado en localizacion temporal de eventos en video (video temporal grounding), recuperacion de momentos (moment retrieval) y deteccion de highlights. Lo desarrolla jinzijie-bupt y se construye como un ajuste fino de Qwen3-VL-8B-Instruct tras supervised fine-tuning sobre QVHighlights, Charades-STA y ActivityNet Captions, seguido de 400 pasos de reinforcement learning con recompensa IoU.

El modelo devuelve intervalos temporales en segundos para una consulta textual, con respuestas del tipo `<answer>12 to 18</answer>`, y puede usarse con `transformers` o con el repositorio TRIAD, que lee las distribuciones de probabilidad sobre intervalos para generar las tres respuestas mencionadas en la model card. Cuenta con 8.767.123.696 parametros, un repositorio de 17,5 GB en safetensors, licencia Apache-2.0 y soporte para video-text-to-text e image-text-to-text.

Es relevante porque sirve como punto de partida reproducible y baseline de comparacion del proyecto TRIAD: el autor lo recomienda para entrenar objetivos propios o replicar comparativas, mientras que para uso general apunta a TRIAD-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3-VL (`qwen3_vl`), vision-lenguaje con procesamiento de imagen y video |
| Parametros totales | 8.767.123.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada; los pesos se publican en safetensors y la model card usa `bfloat16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (biblioteca `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL de Qwen3-VL-8B-Instruct, un modelo vision-lenguaje capaz de procesar imagenes y video junto con texto. La tarea principal es la localizacion temporal: dada una consulta textual, predecir un intervalo de inicio y fin en segundos dentro del video. La model card indica que las tres respuestas del pipeline TRIAD se obtienen a partir de las probabilidades de los intervalos, que el codigo del repositorio lee directamente; con `transformers` puro se obtiene una unica respuesta con formato `<answer>start to end</answer>`.

El entrenamiento parte de Qwen3-VL-8B-Instruct y aplica primero supervised fine-tuning sobre QVHighlights, Charades-STA y ActivityNet Captions, y despues 400 pasos de RL con una recompensa basada en IoU. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO. El dataset asociado se publica como `jinzijie-bupt/TRIAD-data`.

## Capacidades

- Localizacion temporal de eventos en video a partir de una consulta textual, devolviendo inicio y fin en segundos.
- Recuperacion de momentos (moment retrieval) en videos, incluyendo consultas con varios intervalos coincidentes.
- Deteccion de highlights y ranking de intervalos mediante las probabilidades sobre intervalos que lee el codigo TRIAD.
- Procesamiento de video e imagen junto con texto (pipeline `video-text-to-text` e `image-text-to-text`).
- Generacion de texto multimodal en ingles.
- Integracion con `transformers` mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Recuperacion de momentos en archivos de video: dado un video largo y una consulta como "una ballena salta fuera del agua", el modelo devuelve el intervalo temporal exacto, lo que permite indexar y buscar fragmentos sin visionar el video completo.
- Generacion automatica de clips destacados: usando la deteccion de highlights y el ranking de intervalos, se pueden extraer los momentos mas relevantes de un video para resumenes o redes sociales.
- Edicion y postproduccion de video: localizar rapidamente planos o acciones concretas descritas por texto para acelerar el montaje y la seleccion de material.
- Moderacion y analisis de contenido audiovisual: localizar eventos concretos en videos subidos por usuarios para revision humana o automatica de fragmentos especificos.
- Investigacion en grounding temporal: el modelo sirve como baseline reproducible para comparar nuevos metodos de moment retrieval y highlight detection sobre QVHighlights, Charades-STA y ActivityNet Captions.
- Entrenamiento de modelos derivados: el autor lo indica explicitamente como punto de partida para entrenar objetivos propios o repetir la comparativa con TRIAD-8B.
- Anotacion asistida de datasets de video: proponer intervalos temporales para consultas textuales y reducir el coste de etiquetado manual.

## Benchmarks y rendimiento

Resultados en QVHighlights, en porcentaje. mAP puntua la lista ordenada; HD y HIT@1 puntuan los highlights en el umbral "very good".

| Split | Modelo | R@0.5 | R@0.7 | mAP | HD | HIT@1 |
|---|---|---:|---:|---:|---:|---:|
| val | TRIAD-8B-RL-start | 82.19 | 68.52 | 60.88 | 44.54 | 74.00 |
| val | TRIAD-8B | 82.97 | 70.32 | 65.53 | 47.01 | 78.39 |
| test | TRIAD-8B-RL-start | 81.19 | 66.80 | 60.34 | 44.25 | 72.89 |
| test | TRIAD-8B | 81.71 | 67.64 | 64.56 | 46.89 | 77.63 |

En las consultas de test de QV-M², que suelen tener varios intervalos coincidentes, el mAP es de 32,54 para TRIAD-8B-RL-start y de 42,11 para TRIAD-8B. Ninguno de los dos modelos fue entrenado con anotaciones de QV-M².

Resultados en benchmarks de un unico intervalo, en porcentaje:

| Benchmark | Modelo | R@0.3 | R@0.5 | R@0.7 | mIoU |
|---|---|---:|---:|---:|---:|
| Charades-STA | TRIAD-8B-RL-start | 84.1 | 75.2 | 58.0 | 65.0 |
| Charades-STA | TRIAD-8B | 84.3 | 75.8 | 57.5 | 65.0 |
| ActivityNet Captions | TRIAD-8B-RL-start | 73.3 | 56.7 | 37.2 | 53.6 |
| ActivityNet Captions | TRIAD-8B | 72.2 | 55.5 | 36.2 | 52.8 |

ActivityNet Captions usa respuestas greedy en val_2; TRIAD-8B cede aproximadamente un punto respecto a este modelo en ese benchmark.

## Requisitos de hardware

- El repositorio ocupa 17,5 GB en safetensors, lo que corresponde a pesos en precision de 16 bits para 8.767.123.696 parametros; en `bfloat16` la inferencia requiere aproximadamente 17,5 GB solo para pesos, mas memoria para activaciones y el procesamiento de video.
- La model card emplea `device_map="cuda"` con `dtype=torch.bfloat16`; no especifica GPU concretas.
- Con cuantizacion a 8 bits o 4 bits el modelo podria caber en GPU de consumo como RTX 4090 (24 GB) o similares, aunque no se publican cuantizaciones oficiales ni requisitos verificados en la informacion disponible.
- GPU de datacenter recomendadas para precision completa: A100 (40/80 GB), H100 (80 GB) o equivalentes; no hay datos oficiales de despliegue.
- Opciones de despliegue: `transformers` (documentado en la model card) y el repositorio TRIAD (`demo.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | QVHighlights test mAP | Charades-STA R@0.5 | ActivityNet Captions R@0.5 | Licencia |
|---|---|---:|---:|---:|---:|---|
| TRIAD-8B-RL-start | 8,77 B | no disponible | 60,34 | 75,2 | 56,7 | Apache-2.0 |
| TRIAD-8B | no disponible | no disponible | 64,56 | 75,8 | 55,5 | no disponible |
| Qwen3-VL-8B-Instruct (modelo base) | 8 B (familia Qwen3-VL) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

TRIAD-8B supera a TRIAD-8B-RL-start en QVHighlights y en Charades-STA, mientras que TRIAD-8B-RL-start obtiene mejores resultados en ActivityNet Captions. No hay datos de benchmarks de Qwen3-VL-8B-Instruct en la informacion disponible para comparar directamente con el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado solo en ingles y sobre datasets especificos de video, su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: como modelo generativo, puede producir intervalos temporales plausibles pero incorrectos; conviene validar las predicciones o usar las probabilidades sobre intervalos del repositorio TRIAD.
- Limitaciones de idioma: solo se declara soporte de ingles.
- Limitaciones de tarea: no fue entrenado con anotaciones de QV-M² y su rendimiento en consultas con multiples intervalos es notablemente inferior al de TRIAD-8B (mAP 32,54 frente a 42,11).
- Restricciones de licencia: el modelo es Apache-2.0, pero los datasets de entrenamiento tienen sus propios terminos, que deben revisarse para uso comercial.
- Para produccion, el autor recomienda usar TRIAD-8B en lugar de este checkpoint, que esta pensado como baseline y punto de partida para entrenamiento.
- No se dispone de datos de longitud de contexto, cuantizaciones oficiales, latencia ni throughput, lo que dificulta dimensionar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/TRIAD-8B-RL-start
- TRIAD-8B: https://huggingface.co/jinzijie-bupt/TRIAD-8B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Pagina del proyecto: https://jinzijie-bupt.github.io/TRIAD/
- Codigo: https://github.com/jinzijie-bupt/TRIAD
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/TRIAD-data
