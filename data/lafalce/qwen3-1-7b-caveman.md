# lafalce/qwen3-1.7b-caveman

## Resumen

Qwen3-1.7B Caveman es un adaptador LoRA publicado por el usuario lafalce sobre el modelo base Qwen/Qwen3-1.7B (revisión `70d244c`). Su objetivo es reducir de forma drástica la longitud de las respuestas en tareas de razonamiento matemático en inglés, manteniendo la precisión del modelo original. El adaptador aprende el estilo de escritura "caveman", que elimina artículos, muletillas y fórmulas de cortesía en la respuesta final, mientras mantiene el razonamiento en inglés estándar.

El adaptador tiene 17,4 millones de parámetros (un 1 % del modelo base) y ocupa 70 MB. Según la evaluación del autor en el conjunto de test de GSM8K (1.319 preguntas), reduce la media de tokens de salida de 2.399 a 650 con el razonamiento activado (−73 %), con una precisión de 87,9 % frente al 88,6 % del modelo base (intervalo de confianza del 95 % de la diferencia: −2,4 a +0,9 puntos). Con el razonamiento desactivado la precisión cae a 62,1 %, por lo que el autor desaconseja explícitamente ese modo de uso.

Su relevancia radica en que permite desplegar un modelo de 1.700 millones de parámetros con costes de salida mucho menores en escenarios donde la longitud de la respuesta afecta directamente a latencia y coste por petición, sin necesidad de escribir instrucciones largas en el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer causal Qwen3-1.7B |
| Parametros totales | 17,4 M en el adaptador (1 % del modelo base, que tiene 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA, 70 MB); modelo base en bfloat16 |

Otras especificaciones relevantes: modelo base Qwen/Qwen3-1.7B (revisión `70d244c86ccca08cf5af4e1e306ecf908b1ad5e`), librería PEFT 0.22.0, transformers 5.27.1, accelerate 1.16.0, etiqueta de versión `v1.0`. Tamaño del repositorio: 0,1 GB. Pipeline: text-generation.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un modelo de lenguaje causal de la familia Qwen3 con modo de razonamiento (etiquetas think). La arquitectura del adaptador es LoRA (Low-Rank Adaptation), que congela los pesos del modelo base y entrena matrices de bajo rango, lo que explica su tamaño reducido (17,4 M de parámetros). La técnica de ajuste es SFT (supervised fine-tuning) con destilación de contexto: el modelo aprende a producir cadenas de razonamiento más cortas y a responder con el estilo "caveman", de modo que las reglas de concisión quedan absorbidas en los pesos y no es necesario incluirlas en el prompt.

Los conjuntos de datos declarados son `databricks/databricks-dolly-15k`, `sahil2801/CodeAlpaca-20k` y `openai/gsm8k`. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La licencia del adaptador es Apache 2.0, igual que la del modelo base. No se ha publicado información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con respuesta concisa al estilo caveman: elimina artículos, muletillas y fórmulas de cortesía en la respuesta final.
- Razonamiento matemático paso a paso con GSM8K: 87,9 % de precisión con razonamiento activado.
- Modo de razonamiento con etiquetas think: el razonamiento se mantiene en inglés estándar y se acorta, pero sigue presente.
- Reducción de tokens de salida: 650 tokens de media por pregunta frente a 2.399 del base (−73 %).
- Conversación con plantilla de chat: el ejemplo de la model card usa `apply_chat_template` con `enable_thinking=True`.
- No se han medido capacidades de código, preguntas generales, conversaciones largas ni otros idiomas; el autor las marca explícitamente como "not measured".

## Casos de uso

- Sistemas de tutoría matemática automatizada: el modelo puede resolver problemas de aritmética paso a paso en inglés y devolver la solución en una o dos frases, reduciendo el coste de salida por consulta en un 73 % frente al base.
- Atención al cliente con preguntas numéricas: para cálculos rápidos en chats en inglés (por ejemplo, plazos, totales o conversiones), las respuestas telegráficas son aceptables y reducen la latencia de generación.
- Pipelines de evaluación de razonamiento: el adaptador permite generar cadenas de pensamiento cortas para anotar o verificar problemas aritméticos en lotes grandes, donde el ahorro de tokens es determinante.
- Prototipado en GPU consumer: al tratarse de un adaptador de 70 MB sobre un modelo de 1,7 B, se puede cargar en una GPU T4 de Colab según el notebook del autor, lo que facilita entornos de bajo presupuesto.
- Benchmarking de eficiencia: sirve como referencia para medir el compromiso entre concisión y precisión en tareas de razonamiento, comparando contra el base y variantes con instrucciones de concisión en el prompt.
- Generación de resúmenes numéricos en inglés: cuando el usuario necesita una cifra final y una justificación mínima (por ejemplo, en formularios o respuestas estructuradas), el estilo caveman evita texto superfluo.
- Investigación sobre adaptadores PEFT: permite estudiar cómo un LoRA de 17,4 M de parámetros modifica el estilo de salida sin degradar la precisión de forma significativa.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GSM8K test (1.319 preguntas, una muestra por pregunta, instrucción de encerrar la respuesta final en `\boxed{}`). La precisión se compara con el modelo base Qwen3-1.7B.

| Modo | Modelo | Tokens de entrada (media) | Tokens de salida (media) | Precisión | Diferencia vs base |
|---|---|---|---|---|---|
| Razonamiento activado | Base | 78 | 2.399 | 88,6 % | — |
| Razonamiento activado | Base + prompt "Answer briefly." | 86 | 1.192 (−50 %) | 89,5 % | +0,8 pts [−0,6, +2,3] |
| Razonamiento activado | Base + prompt caveman | 560 | 662 (−72 %) | 88,1 % | −0,5 pts [−2,2, +1,1] |
| Razonamiento activado | Este adaptador | 78 | 650 (−73 %) | 87,9 % | −0,7 pts [−2,4, +0,9] |
| Razonamiento desactivado | Base | 82 | 273 | 82,0 % | — |
| Razonamiento desactivado | Base + prompt "Answer briefly." | 90 | 138 (−50 %) | 74,4 % | −7,6 pts [−9,9, −5,3] |
| Razonamiento desactivado | Base + prompt caveman | 564 | 103 (−62 %) | 61,2 % | −20,8 pts [−23,6, −18,1] |
| Razonamiento desactivado | Este adaptador | 82 | 105 (−62 %) | 62,1 % | −19,9 pts [−22,5, −17,2] |

En el ejemplo de la model card (segunda pregunta del test de GSM8K), el base genera 624 tokens de razonamiento y 205 de respuesta final, mientras que el adaptador genera 145 y 17 respectivamente, con la misma respuesta correcta (3). El autor indica que el ahorro frente a las reglas caveman en el prompt es de unos 480 tokens de entrada por petición.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-1.7B en bfloat16 ocupa aproximadamente 3,4 GB de pesos; el adaptador añade unos 70 MB. No se dispone de cifras de VRAM de la información proporcionada.
- GPU recomendadas: no se indican en la información disponible. El notebook del autor está pensado para la GPU T4 gratuita de Colab, lo que sugiere compatibilidad con GPUs de gama media con al menos 15 GB de VRAM.
- GPUs consumer: no hay datos específicos; por el tamaño del modelo base (1,7 B) y el adaptador (70 MB), debería caber en GPUs consumer con suficiente VRAM para el modelo en bfloat16 o cuantizado, aunque la información proporcionada no lo confirma.
- Opciones de despliegue: la model card usa transformers 5.27.1 + PEFT 0.22.0 + accelerate 1.16.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI con este adaptador.
- Latencia y throughput: no disponibles. El ahorro de tokens de salida (−73 %) impacta directamente en la latencia de generación, pero no se han publicado medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | GSM8K (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B Caveman (este adaptador) | LoRA sobre Qwen3-1.7B | 17,4 M sobre 1,7 B | No disponible | 87,9 % con 650 tokens de salida | Apache 2.0 | Hugging Face (46 descargas) |
| Qwen3-1.7B (base) | Transformer causal | 1,7 B | No disponible | 88,6 % con 2.399 tokens de salida | Apache 2.0 | Hugging Face |
| Qwen3-1.7B + prompt "Answer briefly." | Instrucción en prompt | 1,7 B | No disponible | 89,5 % con 1.192 tokens de salida | Apache 2.0 | Hugging Face |
| Qwen3-1.7B + prompt caveman | Instrucción en prompt | 1,7 B | No disponible | 88,1 % con 662 tokens de salida | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El uso con razonamiento desactivado degrada la precisión en casi 20 puntos (62,1 % frente a 82,0 % del base); el autor desaconseja ese modo.
- Las evaluaciones solo cubren GSM8K en inglés; no se han medido preguntas generales, código, conversaciones largas ni otros idiomas.
- El estilo caveman produce respuestas telegráficas que pueden no ser adecuadas cuando el texto debe leerse como prosa pulida.
- Riesgo de alucinación: no se dispone de datos específicos del adaptador; el riesgo es el del modelo base Qwen3-1.7B.
- Sesgos: no se ha publicado análisis de sesgos.
- Licencia Apache 2.0: permite uso comercial con las condiciones estándar de la licencia, tanto para el adaptador como para el modelo base.
- Versiones fijadas: la model card insiste en fijar transformers 5.27.1, peft 0.22.0 y accelerate 1.16.0, así como la revisión `70d244c` del modelo base y la etiqueta `v1.0` del adaptador; no hacerlo puede producir incompatibilidades.
- No usar decodificación greedy: la model card del base advierte de repeticiones infinitas con razonamiento activado; se recomienda `temperature=0.6`, `top_p=0.95`, `top_k=20`.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados.
- La información disponible no incluye longitud de contexto, cuantizaciones soportadas ni requisitos exactos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lafalce/qwen3-1.7b-caveman
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código: https://github.com/mateolafalce/fine-tuning
- Notebook de chat en Colab: https://colab.research.google.com/github/mateolafalce/fine-tuning/blob/main/hub/notebook.ipynb
- Reglas caveman: https://github.com/JuliusBrussee/caveman
- Licencia: https://huggingface.co/lafalce/qwen3-1.7b-caveman/blob/main/LICENSE
- Artículo arXiv de Qwen3: https://arxiv.org/abs/2505.09388
- Artículo arXiv de LoRA: https://arxiv.org/abs/2106.09685
- Artículo arXiv 2112.00861: https://arxiv.org/abs/2112.00861
- Artículo arXiv 2209.15189: https://arxiv.org/abs/2209.15189
- Artículo arXiv 2110.14168: https://arxiv.org/abs/2110.14168
