# ltg/mt0-definition-sv-xl-dbnary

## Resumen

ltg/mt0-definition-sv-xl-dbnary es un adaptador LoRA (PEFT) construido sobre el modelo base bigscience/mt0-xl, un transformer encoder-decoder de tipo T5 con aproximadamente 3.500 millones de parametros. Lo desarrolla el grupo de investigacion LTG (Language Technology Group) y esta especializado en una unica tarea: la generacion de definiciones de palabras suecas en contexto, es decir, dado un ejemplo de uso real de una palabra, producir su definicion lexicografica.

El modelo resuelve el problema de la definicion automatica en sueco, una tarea de modelado de definiciones (definition modeling) util para la construccion de diccionarios, la lexicografia asistida por ordenador y el enriquecimiento de recursos linguisticos. Se ha ajustado sobre el dataset Dbnary-sv, que contiene ejemplos de uso y definiciones extraidos de Wiktionary en sueco.

Es relevante para investigadores en procesamiento del lenguaje natural que trabajen con sueco o con tareas lexicograficas, ya que ofrece un adaptador ligero (4,6 GB en el repositorio, incluyendo el modelo base) que puede cargarse con la libreria PEFT y que parte de un modelo multilingue ya entrenado. Su licencia CC-BY-SA-4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) con adaptador LoRA sobre bigscience/mt0-xl |
| Parametros totales | Aproximadamente 3.500 millones (modelo base mt0-xl); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso trunca a 300 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Sueco (sv) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base bigscience/mt0-xl es un transformer encoder-decoder de la familia T5, con aproximadamente 3.500 millones de parametros, preentrenado de forma multilingue sobre el corpus mT5 y posteriormente ajustado de forma supervisada en una mezcla de tareas multilingues (mt0). Sobre esta base se ha entrenado un adaptador LoRA, lo que permite ajustar el modelo a la tarea de definicion en sueco sin modificar los pesos originales y con un coste computacional reducido.

El ajuste se ha realizado sobre el dataset Dbnary-sv, compuesto por ejemplos de uso y definiciones de palabras suecas. La tarea es de generacion condicionada: el modelo recibe un ejemplo de uso seguido de la pregunta "Vad betyder <palabra>?" y debe generar la definicion de la palabra objetivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El ejemplo de la model card emplea decodificacion greedy (do_sample=False, num_beams=1) y penaliza la generacion de la propia palabra objetivo mediante bad_words_ids.

## Capacidades

- Generacion de definiciones lexicograficas de palabras suecas a partir de un ejemplo de uso en contexto.
- Generacion de texto condicionada a una instruccion en sueco ("Vad betyder <palabra>?").
- Modelado de definiciones (definition modeling) especializado en sueco.
- Capacidad multilingue residual heredada del modelo base mt0-xl, aunque el ajuste esta orientado exclusivamente al sueco.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode), vision ni audio.

## Casos de uso

- Lexicografia asistida: generar borradores de definiciones para nuevas entradas de diccionario a partir de ejemplos de uso recogidos de corpus, reduciendo el trabajo manual de los lexicografos.
- Enriquecimiento de Wiktionary en sueco: producir definiciones automaticas para palabras que carecen de ella, usando ejemplos de uso existentes como entrada.
- Sistemas de aprendizaje de idiomas: ofrecer definiciones contextuales de palabras suecas a estudiantes, mostrando el significado segun el uso concreto en una frase.
- Procesamiento de corpus linguisticos: anotar automaticamente ejemplos de uso con definiciones para construir recursos lexicos anotados.
- Investigacion en definition modeling: servir como linea base o punto de comparacion para experimentos sobre generacion de definiciones en lenguas nordicas.
- Desambiguacion lexica asistida: dado un ejemplo de uso ambiguo, generar una definicion que refleje el sentido contextual de la palabra.
- Integracion en pipelines de edicion: ayudar a redactores y traductores a consultar el significado de una palabra sueca en su contexto de aparicion dentro de un texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base mt0-xl tiene aproximadamente 3.500 millones de parametros; en precision fp16 requiere del orden de 7 GB de VRAM solo para los pesos, mas memoria para activaciones y cache.
- El repositorio ocupa 4,6 GB, lo que sugiere pesos en fp16 o similar para el adaptador y posiblemente el base.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer con al menos 16 GB de VRAM (RTX 4090, RTX 4080) para inferencia en fp16 con batches pequenos.
- Cabe en GPUs consumer de gama alta (RTX 3090/4090 con 24 GB) y potencialmente en GPUs de 16 GB con cuantizacion, aunque no se documentan recetas de cuantizacion.
- Opciones de despliegue: transformers con PEFT (como muestra la model card), y potencialmente vLLM o TGI si se fusionan los pesos del adaptador; no se documenta soporte explicito para llama.cpp u Ollama.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ltg/mt0-definition-sv-xl-dbnary | ~3.500 M (base) + LoRA | No disponible | Definicion en sueco | CC-BY-SA-4.0 | Hugging Face (PEFT) |
| bigscience/mt0-xl | ~3.500 M | No disponible | Generacion multilingue general | Apache 2.0 (segun modelo base) | Hugging Face |
| bigscience/mt0-base | ~580 M | No disponible | Generacion multilingue general | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros adaptadores de definition modeling comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en sueco y en la tarea de definicion; su rendimiento fuera de ese dominio no esta documentado.
- Al ser un adaptador LoRA, requiere cargar el modelo base bigscience/mt0-xl junto con el adaptador, lo que incrementa los requisitos de memoria.
- Riesgo de alucinacion: puede generar definiciones plausibles pero incorrectas, especialmente para palabras poco frecuentes o polisemicas.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir igual; es necesario revisar las implicaciones para uso comercial y obras derivadas.
- No se documentan sesgos especificos, pero al heredar el preentrenamiento multilingue de mt0 puede reflejar sesgos presentes en los datos de origen.
- La model card no especifica el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de su robustez.
- El ejemplo de la model card trunca la entrada a 300 tokens; entradas mas largas pueden perder contexto relevante.
- No se han publicado benchmarks, por lo que no es posible comparar su calidad de forma objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltg/mt0-definition-sv-xl-dbnary
- Modelo base: https://huggingface.co/bigscience/mt0-xl
- Dataset de entrenamiento: https://huggingface.co/datasets/FrancescoPeriti/Dbnary-sv
