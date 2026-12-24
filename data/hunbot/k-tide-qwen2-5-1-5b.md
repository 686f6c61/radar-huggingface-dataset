# HunBot/K-TIDE-Qwen2.5-1.5B

## Resumen

K-TIDE-Qwen2.5-1.5B (tambien conocido como K-TIDE Soup) es un modelo de lenguaje de 1.500 millones de parametros desarrollado por HunBot, obtenido mediante el promediado de pesos (model soup) de tres ajustes finos completos de Qwen2.5-1.5B-Instruct. Su objetivo concreto es responder preguntas cortas de NLP y machine learning en coreano, manteniendo los terminos tecnicos en ingles, con explicaciones de 40 eojeol (unidades de palabra coreanas) o menos.

El modelo esta orientado a un nicho muy especifico: la preservacion de terminologia tecnica en coreano. Para ello, el autor amplio el conjunto de datos con 11.515 variantes de formulacion de preguntas sobre las mismas respuestas, un enfoque dirigido a mejorar la robustez frente a reformulaciones. El checkpoint publicado es la media de tres modelos (K-RF, K-PA y K-CFT) que presentaban fortalezas complementarias: uno destacaba en calculos y los otros dos en cobertura de conocimiento.

La relevancia de esta ficha radica en que documenta un caso poco frecuente de model soup bien instrumentado a pequena escala, con evaluaciones por LLM juez, comparaciones entre ingredientes y analisis de coste de entrenamiento. No obstante, los propios autores advierten de que no se evaluo el modelo base en el conjunto sellado, por lo que no puede establecerse una mejora frente a Qwen2.5-1.5B-Instruct original. El modelo se distribuye como un ZIP de 3,1 GB que contiene los pesos completos sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1,5B (aproximadamente, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se distribuye cuantizado; el checkpoint es unquantized. Compatible con cuantizacion posterior a traves de formatos derivados |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (separada de las restricciones del dataset) |
| Formato de pesos | safetensors, empaquetados en un archivo ZIP de 3,1 GB (qwen25_sft_model.zip) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo denso (no MoE) construido sobre Qwen2.5-1.5B-Instruct. No hay innovaciones arquitectonicas propias: conserva el tokenizador y la plantilla de chat de Qwen. La aportacion tecnica consiste en el proceso de entrenamiento y fusion: tres ajustes finos completos (full fine-tuning) denominados K-RF, K-PA y K-CFT, promediados por media ponderada de pesos igualitaria (model soup). El resultado es un modelo que se ejecuta en un unico forward pass por token generado, sin necesidad de adaptadores ni del modelo base por separado.

El entrenamiento se centro en un conjunto ampliado a partir del dataset K-TIDE: 11.515 variantes de preguntas introducidas preservando las respuestas originales, para paliar que el 62,3% de las respuestas de conocimiento distintas solo tuvieran una formulacion. K-PA partio de Qwen y K-CFT continuo desde K-RF sobre el mismo conjunto ampliado. El autor reporta que K-PA supero a K-RF en 5,2 puntos porcentuales bajo el juez Claude y 6,2 bajo Codex en el conjunto de desarrollo Dev3, aunque los modelos difirieron en duracion de entrenamiento y datos de seleccion de checkpoint, por lo que la mejora no puede atribuirse unicamente al cambio de formulaciones. La fusion con K-RF elevo el recuento de aciertos en calculo de 17 a 20 sobre 42 preguntas en cuatro conjuntos. No se menciona uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto en coreano con terminos tecnicos en ingles, orientada a explicaciones breves (objetivo de 40 eojeol o menos).
- Respuesta a preguntas de conceptos de NLP y machine learning (terminologia, metodos, formulacion).
- Formato de conversacion chat mediante la plantilla de Qwen (mensajes user/assistant).
- Capacidad bilingue coreano-ingles heredada del modelo base.
- Razonamiento aritmetico debil: solo 13 aciertos completos de 102 preguntas de calculo en Dev3 dev con decodificacion greedy.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el uso previsto son preguntas cortas y aisladas.
- Modo thinking: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Respuesta asistida en documentacion tecnica coreana: el modelo justifica su existencia en este escenario, respondiendo preguntas sobre conceptos de ML con terminologia tecnica en ingles y explicaciones concisas, lo que encaja con manuales y FAQ corporativas.
- Busqueda semantica en wikis internas de NLP en coreano: puede reformular preguntas de usuarios en explicaciones normalizadas para indexar o resumir entradas de conocimiento de un glosario tecnico.
- Generacion de FAQs para tutoriales de machine learning: permite construir bancos de preguntas-respuestas breves a partir de conceptos estandar (dropout, regularizacion, atencion) revisados despues por un editor humano.
- Prototipado de asistentes de estudio: por su tamano de 1,5B y ejecucion en GPU consumer, es util para construir un tutor offline en coreano en entornos educativos sin conexion.
- Evaluacion de tecnicas de model soup: como caso de referencia reproducible, sirve a investigadores que quieran comparar estrategias de fusion de pesos (full fine-tuning frente a LoRA) gracias a las notas y codigo publicados.
- Base para ajuste adicional en dominios coreanos especificos: al conservar la plantilla de chat y el tokenizador de Qwen, puede servir de checkpoint inicial para fine-tuning con LoRA en tareas verticales como soporte interno de herramientas de ML.
- Filtrado y normalizacion de terminologia en corpus coreanos: el enfasis en preservar terminos tecnicos en ingles lo hace adecuado para tareas de anotacion asistida o armonizacion de glosarios en pipelines de datos.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones por LLM juez (Claude y Codex) con escala 0-2, donde la puntuacion completa es 2. No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion proporcionada.

| Conjunto / comparacion | Juez Claude | Juez Codex | Notas |
|---|---|---|---|
| Dev3 sealed (1.334 preguntas), K-TIDE Soup | 480/1.334 (36,0%) | no disponible | Base Qwen no fue puntuada en este split |
| Dev3 dev, Soup vs K-PA | 411 vs 354 | 380 vs 354 | Ambas comparaciones favorecen a Soup; solo la de Claude con K-PA alcanzo p < 0,05 en test de signos pareado bilateral |
| Dev3 sealed, Soup vs K-ETA | 480 vs 492 | no disponible | p = 0,54; K-ETA no cumplio el criterio de seleccion preestablecido (su mejora cayo de 70 a 12 aciertos en sealed) |
| Dev3 dev, eficiencia Soup vs K-LoRA256 | Soup 30,9% en 5,4 horas A40 | K-LoRA256 29,4% en 2,6 horas A40 | Diferencia de 1,5 puntos porcentuales; los autores no establecen equivalencia |
| Dev3 dev, calculo (102 preguntas) | 13 aciertos completos | no disponible | Decodificacion greedy |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en bfloat16 para los pesos del modelo (1,5B parametros), mas memoria para KV cache y activaciones; el codigo de ejemplo usa bfloat16 en CUDA con fallback a float32 en CPU.
- GPUs recomendadas: A40 (usada en los entrenamientos reportados), A100 u H100 para lotes mayores; cualquier GPU con 4 GB o mas de VRAM en bf16 es suficiente para inferencia individual.
- GPU consumer: cabe en RTX 3060 (12 GB), RTX 4070, RTX 4090 y en GPUs con 4-8 GB de VRAM; en CPU es viable con float32 aunque lento.
- Opciones de despliegue: transformers 4.57.1 con torch; el repo no incluye GGUF, por lo que llama.cpp u Ollama requeririan conversion previa. No se documenta integracion con vLLM ni TGI, aunque al seguir la arquitectura Qwen2.5 son compatibles en principio no verificadas aqui.
- Latencia y throughput: no disponibles. El unico dato relacionado con coste es que el entrenamiento de Soup consumio 5,4 horas A40 frente a 2,6 horas de K-LoRA256 en el mismo conjunto de desarrollo, dato de entrenamiento y no de inferencia.
- Flujo de carga: el release se descarga como ZIP (qwen25_sft_model.zip) que debe extraerse antes de cargar con AutoModelForCausalLM y use_safetensors=True.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K-TIDE-Qwen2.5-1.5B (Soup) | 1,5B | no disponible | 480/1.334 (36,0%) en Dev3 sealed bajo Claude; base Qwen no puntuada | Apache-2.0 | Hugging Face, ZIP extractable |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible en esta ficha | no evaluado en el split sellado de K-TIDE | Apache-2.0 | Hugging Face |
| K-PA (ingrediente del soup) | 1,5B | no disponible | 354 frente a 411 en Dev3 dev bajo Claude | derivado de Apache-2.0 | no publicado por separado |
| K-ETA (variante exploratoria) | 1,5B | no disponible | 492 en sealed frente a 480 de Soup, p = 0,54 | derivado de Apache-2.0 | no distribuido como release verificado |

No se han identificado otros modelos comparables de 1,5B especificamente ajustados para explicaciones tecnicas en coreano en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha demostrado mejora sobre el modelo base: Qwen2.5-1.5B-Instruct no fue puntuado en Dev3 sealed, por lo que los 480 aciertos no establecen una ganancia frente al original.
- Debilidad marcada en calculo: solo 13 aciertos completos de 102 preguntas de calculo en Dev3 dev con greedy decoding. El autor advierte expresamente de errores factuales en calculos.
- Riesgo de alucinacion y de exceder la longitud objetivo: el modelo puede superar los 40 eojeol y producir afirmaciones tecnicas erroneas; se recomienda verificar las afirmaciones antes de confiar en ellas.
- Evaluacion con LLM juez, sin validacion humana independiente: las puntuaciones de Claude y Codex son juicios automaticos contra referencias; la evaluacion ciega previa de Dev2 no constituye validacion humana.
- Test estadistico limitado: solo la comparacion Soup frente a K-PA bajo Claude alcanzo el umbral de 0,05 en un test de signos pareado bilateral, y los tests miden diferencias entre preguntas para checkpoints fijos, no variacion entre semillas de entrenamiento.
- Sesgo de seleccion: Dev2 informo la seleccion de checkpoint y Dev3 dev se uso para explorar variantes (K-ETA), por lo que existe riesgo de sobreajuste al conjunto de desarrollo.
- Contexto largo no documentado: el checkpoint no especifica en la ficha su ventana de contexto efectiva; el uso previsto son preguntas breves y aisladas.
- Restriccion de licencia: el modelo es Apache-2.0, pero el dataset K-TIDE tiene restricciones de uso separadas que deben revisarse si se reproduce el entrenamiento.
- Distribucion en ZIP: el repo ocupa 6,2 GB en total y el flujo de carga requiere extraer un archivo zip de 3,1 GB; herramientas que esperan safetensors directos desde el repo (como vLLM o TGI con carga directa del hub) pueden requerir pasos manuales.
- No es un modelo generalista: su rendimiento fuera del ambito de NLP/ML en coreano y de preguntas breves no ha sido evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HunBot/K-TIDE-Qwen2.5-1.5B
- Space de comparacion con Qwen: https://huggingface.co/spaces/HunBot/K-TIDE
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/HunBot/K-TIDE-Dataset
- Restricciones del dataset: https://huggingface.co/datasets/HunBot/K-TIDE-Dataset#use-and-license
- Codigo del proyecto: https://github.com/Hun-Bot2/K-TIDE
- Notas de entrenamiento: https://github.com/Hun-Bot2/K-TIDE/blob/main/docs/experiment-notes.md
- Codigo de promediado de pesos: https://github.com/Hun-Bot2/K-TIDE/blob/main/src/ktide/train/merge.py
- Repositorio del modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
