# mcemri/commenv-task-many-partbypart

## Resumen

`mcemri/commenv-task-many-partbypart` es un checkpoint de investigación derivado de Qwen3-4B, publicado por el autor independiente mcemri, en el que se ha aplicado ajuste fino mediante aprendizaje por refuerzo (GRPO) para que un único agente lea un corpus de 108 pasajes de Wikipedia por partes y extraiga una lista de respuestas correctas a preguntas del benchmark QAMPARI. El objetivo experimental es comparar si una tarea larga requiere varios agentes coordinados o basta con un solo agente que realice varias llamadas secuenciales con notas intermedias.

El modelo no es un producto final: es un control dentro de una línea de investigación sobre entornos multiagente y comunicación. La tarea consiste en responder preguntas con entre 5 y 15 respuestas correctas distribuidas en pasajes distintos; cada llamada muestra 36 pasajes (un tercio del total) más las notas acumuladas del agente (hasta 96 tokens), y se realizan seis llamadas hasta emitir la lista final. El entrenamiento se hizo durante 30 pasos con 32 preguntas y 8 muestras por paso, con una recompensa basada en el F1 de la lista final.

La relevancia es metodológica: proporciona evidencia empírica sobre el rendimiento de un agente único con contexto troceado frente a un equipo de tres agentes sobre el mismo problema, con intervalos de confianza y ablaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen/Qwen3-4B) |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens por llamada (límite indicado en la model card); el corpus completo de 108 pasajes excede ese límite |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card; el modelo base Qwen3-4B es multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `export/global_step_30/policy`, 8,8 GB) y checkpoint del entrenador en `ckpt/global_step_30` (22,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso de 4.000 millones de parámetros, y se ajusta con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization). El entrenamiento se realizó durante 30 pasos, con 32 preguntas y 8 muestras por paso. La recompensa depende únicamente de la lista final de respuestas: mitad F1 de la lista y mitad indicador de lista correcta en su conjunto, y se propaga a las seis llamadas de cada episodio.

La tarea se construye a partir de QAMPARI (Amouyal et al., 2023), donde cada pregunta tiene entre 5 y 15 respuestas correctas repartidas en pasajes de Wikipedia distintos. Cada pregunta incluye 108 pasajes: los que contienen las respuestas y los mejores resultados de una búsqueda por palabras clave. El agente lee el montón por partes: cada llamada muestra un tercio (36 pasajes) más sus propias notas (hasta 96 tokens); seis llamadas cubren cada tercio dos veces y la última solicita la lista de respuestas. El modelo base dispone de 8.192 tokens de contexto por llamada, insuficientes para el montón completo.

Se trata de la segunda ejecución de este entrenamiento. La primera (`mcemri/commenv-task-many-partbypart-try1`) presentó un fallo por el que la recompensa solo alcanzaba el 34% de los tokens de las llamadas de redacción de notas. Esta segunda ejecución escribe más (362 tokens por llamada frente a 267) y un 2,0% de sus respuestas finales alcanza el límite de 2.048 tokens de réplica (0,25% en la primera ejecución, 0,75% sin entrenar).

## Capacidades

- Generación de texto y razonamiento sobre documentos largos troceados en llamadas secuenciales.
- Extracción de listas de respuestas a partir de múltiples pasajes, manteniendo notas intermedias entre llamadas.
- Gestión explícita de estado mediante notas limitadas a 96 tokens por llamada.
- Ejecución de un protocolo multi-llamada de seis pasos con contexto de 8.192 tokens por llamada.
- Capacidad multilingüe heredada del modelo base Qwen3-4B (no verificada específicamente en la model card).
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de respuestas múltiples en preguntas abiertas: el modelo puede procesar un corpus de pasajes repartido en varias llamadas y emitir una lista consolidada de entidades, útil en tareas de question answering con múltiples respuestas correctas como QAMPARI.
- Investigación sobre agentes únicos frente a equipos multiagente: sirve como control experimental para medir si un solo agente con llamadas secuenciales iguala a un equipo de tres agentes en coste y precisión.
- Procesamiento de documentos que exceden la ventana de contexto: el patrón de lectura por partes con notas intermedias es aplicable a resúmenes o extracción sobre corpus mayores que 8.192 tokens.
- Evaluación de estrategias de memoria intermedia: permite estudiar el efecto de limitar las notas a 96 tokens en la calidad de la respuesta final.
- Reproducción de experimentos de RL con GRPO: el checkpoint del entrenador (22,5 GB con estado del optimizador) permite continuar el entrenamiento y replicar el protocolo.
- Análisis de coste computacional por consulta: con 6 llamadas y unos 36.000 tokens por pregunta frente a los ~15 llamadas y ~103.000 tokens de un equipo de tres agentes, sirve para comparar eficiencia en pipelines de recuperación aumentada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 800 preguntas reservadas (400 de dev y 400 de test), F1 de la lista en escala 0-100:

| Uso del modelo | Sin entrenar | Este modelo | Diferencia (IC 95%) |
|---|---|---|---|
| Un agente, por partes, 6 llamadas (entrenamiento) | 37,7 | 41,3 | +3,6 (2,0 a 5,3) |
| Un agente, por partes, 3 llamadas | 33,8 | 37,8 | +4,0 (2,6 a 5,5) |
| Un agente, una llamada, la parte que cabe | 28,2 | 27,1 | -1,1 (-2,6 a 0,4) |
| Un agente, una llamada, el montón completo (límite mayor) | 26,6 | 25,1 | -1,6 (-3,3 a 0,1) |
| Un equipo de tres | 30,9 | 31,1 | +0,2 (-1,1 a 1,5) |

En seis llamadas encuentra el 45% de las respuestas (41% sin entrenar) y el 44% de los nombres que lista son correctos (41% sin entrenar). El equipo entrenado con estas preguntas (media de dos semillas) alcanza F1 40,1, 1,2 puntos por debajo de este agente en seis llamadas, con intervalo del 95% de -2,5 a 0,1. La primera ejecución (`try1`) alcanza F1 43,0 en seis llamadas, 1,7 puntos por encima de este modelo (IC 95%: 0,3 a 3,1).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en bf16/fp16 para los pesos de 4B (el repo de exportación ocupa 8,8 GB); cuantizado a 4 bits podría bajar a unos 2,5-3 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; para inferencia, cualquier GPU con 10-12 GB de VRAM o más.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 o superiores con al menos 10 GB de VRAM en bf16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: Transformers (carga documentada con `AutoModelForCausalLM` y `subfolder="export/global_step_30/policy"`); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint, pero al ser pesos safetensors estándar de Qwen3-4B son compatibles en principio.
- Latencia y throughput: no disponibles en la información proporcionada. El coste por consulta documentado es de 6 llamadas y unos 36.000 tokens por pregunta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 en la tarea (6 llamadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcemri/commenv-task-many-partbypart` (este) | 4B | 8.192 tokens/llamada | 41,3 | Apache-2.0 | Hugging Face |
| `mcemri/commenv-task-many-partbypart-try1` | 4B | 8.192 tokens/llamada | 43,0 | Apache-2.0 | Hugging Face |
| `mcemri/commenv-task-many` (equipo de tres) | 3 x 4B | 8.192 tokens/llamada | 40,1 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B sin entrenar | 4B | 8.192 tokens/llamada | 37,7 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto: la model card lo declara explícitamente y los resultados proceden de una única ejecución con una única semilla.
- El rendimiento en la tarea es modesto: F1 de 41,3 sobre 100 y solo el 45% de las respuestas encontradas; el 44% de los nombres listados son correctos.
- El entrenamiento perjudica el rendimiento cuando se usa en una sola llamada (-1,1 y -1,6 puntos frente al modelo sin entrenar): el modelo está especializado en el protocolo de seis llamadas.
- El 2,0% de las respuestas finales alcanza el límite de 2.048 tokens de réplica, lo que indica riesgo de truncamiento en producción.
- La recompensa solo se aplica a la lista final; las notas intermedias no se supervisan directamente, lo que puede producir estados internos poco fiables.
- El modelo está ajustado específicamente a QAMPARI y al formato de 108 pasajes con notas de 96 tokens; su generalización a otras tareas de recuperación no está evaluada.
- Riesgo de alucinación en la lista de respuestas: no se documentan mecanismos de abstención ni calibración de confianza.
- Sesgos conocidos: no disponibles; dependen del modelo base Qwen3-4B y del corpus de Wikipedia de QAMPARI.
- Licencia Apache-2.0: permite uso comercial, pero al ser un artefacto de investigación sin garantías de calidad, no se recomienda su despliegue en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/mcemri/commenv-task-many-partbypart
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Control multiagente: https://huggingface.co/mcemri/commenv-task-many
- Primera ejecución: https://huggingface.co/mcemri/commenv-task-many-partbypart-try1
- Benchmark QAMPARI: https://github.com/samsam3232/qampari
- Código y resultados: https://github.com/mert-cemri/mas_research (carpeta `marl`)
