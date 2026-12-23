# EastonS/qwen3-1.7b-conlang-v2

## Resumen

Qwen3-1.7B Conlang v2 es un ajuste fino del modelo Qwen/Qwen3-1.7B de Alibaba, desarrollado por EastonS, orientado a la traduccion de lenguas construidas (conlangs) a partir de una gramatica y un glosario proporcionados en el propio prompt. El modelo recibe reglas gramaticales, un listado de palabras y ejemplos de una lengua inventada que no ha visto nunca, y resuelve la traduccion paso a paso mediante razonamiento explicito antes de emitir la respuesta final.

La propuesta es relevante porque aborda una tarea de generalizacion linguistica fuera de distribucion: los idiomas de evaluacion combinan ordenes de palabras y sistemas de caso que no aparecen en los idiomas de entrenamiento. Frente al modelo anterior de la misma familia, mantiene una precision similar (14,2 % frente a 14,6 %) pero reduce la longitud mediana de las respuestas de 4.295 a 406 tokens, aproximadamente 11 veces menos, lo que abarata la inferencia y permite ejecutarlo en una GPU de consumo.

El modelo tiene 1.720.574.976 parametros, un repositorio de 3,5 GB en formato safetensors y licencia Apache 2.0. Se distribuye para la libreria transformers y es compatible con text-generation-inference y con despliegue mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue con vLLM usa `--max-model-len 8192` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en`); la tarea implica traduccion desde lenguas construidas al ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros con modo de razonamiento basado en etiquetas think. El ajuste fino se realizo mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), segun las etiquetas del repositorio (`reinforcement-learning`, `grpo`). El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases previas de SFT o DPO.

El entrenamiento se apoya en dos datasets publicados por el autor: `EastonS/conlang-translation-puzzles`, con acertijos de traduccion de lenguas inventadas, y `EastonS/conlang-reasoning-traces`, con trazas de razonamiento. La innovacion principal es la reduccion drastica de la verbosidad: el modelo mantiene el razonamiento paso a paso dentro de las etiquetas think, pero aprende a emitir respuestas finales mucho mas cortas, lo que se traduce en una reduccion de la longitud mediana de 4.295 a 406 tokens sin perdida apreciable de precision.

## Capacidades

- Razonamiento paso a paso sobre gramaticas formales: descompone reglas de orden de palabras, marcado de caso, prefijos, sufijos y concordancia.
- Traduccion de lenguas construidas al ingles a partir de una gramatica y un glosario incluidos en el prompt.
- Generalizacion a lenguas no vistas durante el entrenamiento, incluidas combinaciones nuevas de orden de palabras y sistemas de caso.
- Modo de razonamiento explicito con etiquetas think y respuesta final delimitada con etiquetas answer.
- Generacion de texto en ingles y seguimiento de instrucciones estructuradas con formato fijo.
- Capacidad de trabajar con ejemplos few-shot dentro del prompt (el formato de puzzle incluye oraciones de ejemplo).
- No se documentan capacidades de tool calling, function calling, vision, audio ni soporte multilingue fuera del ingles.

## Casos de uso

- Evaluacion de generalizacion linguistica: investigadores que estudian la capacidad de los LLM para inducir gramaticas a partir de ejemplos pueden usar el modelo como linea base reproducible sobre el benchmark de Kaggle publicado por el autor.
- Ensenanza de linguistica computacional: el modelo sirve para generar explicaciones paso a paso de como se aplican reglas morfologicas y sintacticas, utiles en materiales docentes sobre gramaticas formales.
- Prototipado de asistentes para lenguas con recursos escasos: dado un esbozo de gramatica y un glosario, el modelo puede producir traducciones preliminares que un linguista revisa y corrige.
- Pruebas de formato de prompt en pipelines de RL: el par de datasets publicados permite reproducir el entrenamiento GRPO y experimentar con variantes del formato de puzzle.
- Demostraciones interactivas: el modelo cabe en una GPU de consumo y puede servirse con vLLM para alimentar una demo tipo Space, como la publicada por el autor.
- Generacion de datos sinteticos de razonamiento: las trazas de razonamiento producidas pueden filtrarse y reutilizarse para entrenar o evaluar otros modelos en tareas de traduccion estructurada.
- Analisis de robustez ante cambios de formato: util para medir cuanto depende el rendimiento del formato exacto del prompt (reglas, glosario, ejemplos y peticion final con etiquetas answer).

## Benchmarks y rendimiento

Los resultados publicados corresponden a 240 acertijos del benchmark de Kaggle `eastonsell/conlang-translation-puzzles`. Los idiomas de evaluacion combinan ordenes de palabras y sistemas de caso ausentes en los idiomas de entrenamiento, y la respuesta debe coincidir exactamente con la referencia.

| Modelo | Respuestas correctas | Longitud mediana de respuesta (tokens) |
|---|---|---|
| Qwen3-1.7B (base) | 0,4 % | 4.609 |
| Modelo conlang anterior | 14,6 % | 4.295 |
| Qwen3-1.7B Conlang v2 | 14,2 % | 406 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): alrededor de 3,5 GB de pesos mas la cache KV, coherente con el tamano del repositorio de 3,5 GB.
- Con cuantizacion de 8 bits o 4 bits, la huella de pesos baja aproximadamente a 1,8 GB y 0,9 GB respectivamente, aunque el autor no publica versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; cabe con holgura en RTX 3060, RTX 4060, RTX 4070 y RTX 4090, y en GPUs de datacenter como A100 o H100 si se necesita mayor throughput.
- Despliegue: compatible con transformers, con vLLM (el autor indica `vllm serve EastonS/qwen3-1.7b-conlang-v2 --max-model-len 8192`) y con text-generation-inference, segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. La reduccion de la longitud mediana de respuesta de 4.295 a 406 tokens implica aproximadamente un orden de magnitud menos de tokens generados por consulta frente al modelo anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Conlang v2 | 1.720.574.976 | No disponible (ejemplo con 8192) | 14,2 % correctas, 406 tokens medianos | Apache 2.0 | Hugging Face |
| Qwen3-1.7B Conlang (anterior) | No disponible en la informacion | No disponible | 14,6 % correctas, 4.295 tokens medianos | No disponible | Hugging Face |
| Qwen3-1.7B (base) | No disponible en la informacion | No disponible | 0,4 % correctas, 4.609 tokens medianos | No disponible | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos comparables especializados en traduccion de lenguas construidas.

## Limitaciones y advertencias

- El rendimiento absoluto es bajo: solo el 14,2 % de los acertijos se resuelven correctamente, por lo que no es apto para traduccion fiable sin revision humana.
- El modelo esta entrenado con un formato de prompt muy concreto (reglas, glosario, ejemplos y peticion final con etiquetas answer); otros formatos pueden degradar el rendimiento, segun advierte el propio autor.
- La evaluacion se limita al ingles como idioma de destino; no hay evidencia de soporte para otros idiomas naturales.
- Riesgo de alucinacion en la aplicacion de reglas gramaticales: el modelo puede inventar afijos o malinterpretar el orden de las reglas en lenguas con morfologia compleja.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propias condiciones que conviene revisar antes de redistribuir.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v2
- Modelo anterior: https://huggingface.co/EastonS/qwen3-1.7b-conlang
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/EastonS/read-an-invented-language
- Codigo: https://github.com/EastonSell/conlang-rl
- Dataset de acertijos: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/EastonS/conlang-reasoning-traces
- Benchmark en Kaggle: https://www.kaggle.com/benchmarks/tasks/eastonsell/conlang-translation-puzzles
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
