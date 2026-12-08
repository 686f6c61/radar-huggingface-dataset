# JiaZihan1/SoccerNarrate-7B-SFT

## Resumen

SoccerNarrate-7B-SFT es un checkpoint de ajuste supervisado (SFT) presentado como parte del trabajo "SoccerNarrate: Event-Grounded Streaming Soccer Commentary with Macro-Window Preference Alignment", aceptado en NeurIPS 2026. El modelo parte de Qwen2.5-VL-7B-Instruct y se especializa en la generacion de comentarios de futbol en tiempo real (streaming) a partir de video sin recortar de partidos completos. Lo desarrolla el grupo MCG-NJU (Universidad de Nanjing) y el primer autor es Zihan Jia.

El modelo resuelve un problema concreto: generar narracion deportiva anclada a eventos sobre flujos de video largos, algo que los modelos vision-language generalistas no cubren bien por la necesidad de razonamiento temporal, deteccion de eventos y coherencia discursiva a lo largo de un partido completo. La arquitectura subyacente es la de Qwen2.5-VL (transformer con vision encoder y ventana de contexto de 128K tokens en su version base), reajustada sobre el dataset SoccerNarrate-Data.

Este checkpoint es relevante como linea base reproducible: es el punto de partida del entrenamiento MWPA (Macro-Window Preference Alignment) y sirve como termino de comparacion frente al checkpoint final SoccerNarrate-7B, que mejora sustancialmente sus metricas de recuperacion de eventos. Su licencia MIT facilita la experimentacion y el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Qwen2.5-VL), vision encoder + LLM decoder |
| Parametros totales | 7B (heredados de Qwen2.5-VL-7B-Instruct; el dato de safetensors del repo, 848.896, corresponde al recuento de tensores, no a parametros) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Qwen2.5-VL soporta 128K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un transformer denso de aproximadamente 7.000 millones de parametros con un codificador visual acoplado a un decoder de lenguaje, disenado para tareas image-text-to-text y video-text-to-text. Sobre esta base se aplica un ajuste supervisado (SFT) con el dataset SoccerNarrate-Data, orientado a la generacion de comentarios de futbol anclados a eventos sobre video en streaming.

El entrenamiento SFT constituye la primera fase del pipeline descrito en el paper; el checkpoint resultante sirve tanto de linea base SFT como de modelo de referencia para la fase posterior de Macro-Window Preference Alignment (MWPA), que no esta aplicada en esta version. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO mas alla del esquema MWPA del trabajo completo. La innovacion central del proyecto es el enfoque de comentario en streaming con anclaje a eventos y alineacion por preferencias sobre ventanas macro, aunque en este checkpoint solo se materializa la parte SFT.

## Capacidades

- Generacion de comentarios de futbol en ingles a partir de video de partidos completos sin recortar.
- Procesamiento de video en streaming con razonamiento temporal sobre eventos del partido.
- Comprension image-text-to-text y video-text-to-text heredada de Qwen2.5-VL.
- Deteccion y descripcion de eventos deportivos (clases de eventos evaluadas en SoccerNarrate-Eval).
- Generacion de subtitulos en formato VTT mediante el script de inferencia oficial.
- Capacidades generales de Qwen2.5-VL-7B-Instruct (descripcion de imagenes, OCR, grounding visual) potencialmente preservadas tras el fine-tuning, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion automatica de comentarios para retransmisiones de futbol: el modelo procesa un partido completo en streaming y produce narracion anclada a eventos, adecuado para medios deportivos que quieran narracion automatizada o asistida.
- Subtitulado deportivo accesible: genera ficheros VTT con la narracion de eventos, util para accesibilidad de personas con discapacidad auditiva en retransmisiones.
- Investigacion en video-language models: sirve como linea base SFT reproducible para comparar con el checkpoint MWPA y para estudiar alineacion por preferencias en dominios temporales largos.
- Analisis y resumen de partidos: la deteccion de eventos con anclaje temporal permite extraer resumenes de momentos clave a partir del video completo.
- Prototipado de productos de segunda pantalla: integracion en aplicaciones que ofrecen narracion o alertas de eventos en directo durante un partido.
- Generacion de contenido editorial deportivo: a partir de la narracion por eventos se pueden derivar cronicas o resumenes para publicacion posterior.
- Evaluacion de pipelines de streaming VLM: el codigo oficial de inferencia permite probar arquitecturas de procesamiento de video largo en un dominio acotado y medible.

## Benchmarks y rendimiento

Resultados publicados por el autor en SoccerNarrate-Eval (45 partidos completos):

| Modelo | Class Recall | Overall Recall | Class Precision | Overall Precision | Class F1 | Overall F1 |
|---|---|---|---|---|---|---|
| SoccerNarrate-7B-SFT | 34,6 | 30,3 | 31,5 | 42,3 | 30,0 | 35,3 |
| SoccerNarrate-7B (MWPA) | 71,8 | 61,3 | 38,5 | 48,8 | 46,9 | 54,4 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 7B en precision completa (bf16) se requieren aproximadamente 14-16 GB de pesos, mas el coste del codificador visual y del procesamiento de video largo, que puede elevar el consumo de forma significativa.
- GPU recomendadas: A100 40/80 GB o H100 para procesar partidos completos en streaming con video de alta resolucion; RTX 4090 (24 GB) podria ser suficiente en cuantizacion, aunque no confirmado en la informacion disponible.
- Cabe en GPU de consumo: probablemente en RTX 4090 o superiores en bf16, sujeto al coste de memoria del procesamiento de video; no verificado.
- Opciones de despliegue: transformers y el pipeline oficial de streaming-vlm del repositorio GitHub; compatibilidad con text-generation-inference segun los tags del repo. Soporte de vLLM, llama.cpp u Ollama no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoccerNarrate-7B-SFT | 7B | no disponible | Comentario de futbol en streaming (SFT) | MIT | Hugging Face |
| SoccerNarrate-7B (MWPA) | 7B | no disponible | Comentario de futbol en streaming (SFT + MWPA) | MIT | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | 128K tokens | VLM generalista | Apache 2.0 (segun modelo base) | Hugging Face |

La comparacion con otros modelos especializados en comentario deportivo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para comentario de futbol en ingles; su rendimiento fuera de ese dominio no esta caracterizado.
- Idioma limitado al ingles segun la model card.
- Es el checkpoint SFT, no el modelo final: sus metricas de recuperacion de eventos son notablemente inferiores a las del checkpoint MWPA (Overall F1 de 35,3 frente a 54,4).
- Riesgo de alucinacion en la descripcion de eventos no presentes en el video, inherente a los modelos generativos sobre video.
- Posibles sesgos derivados de los datos de entrenamiento (SoccerNarrate-Data) y de la cobertura de competiciones y equipos incluidos.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-VL-7B-Instruct y del dataset utilizado.
- Requiere el pipeline especifico de streaming-vlm para inferencia sobre partidos completos; no es un modelo plug-and-play en pipelines genericos.
- No se han publicado datos sobre cuantizacion, latencia ni requisitos exactos de memoria, lo que dificulta la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JiaZihan1/SoccerNarrate-7B-SFT
- Checkpoint MWPA: https://huggingface.co/JiaZihan1/SoccerNarrate-7B
- Dataset: https://huggingface.co/datasets/JiaZihan1/SoccerNarrate-Data
- Paper: https://arxiv.org/abs/2611.32153
- Pagina del proyecto: https://mcg-nju.github.io/SoccerNarrate/
- Codigo: https://github.com/MCG-NJU/SoccerNarrate
- Coleccion: https://huggingface.co/collections/MCG-NJU/soccernarrate-6b03e5ec4b39ad06088131d2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
