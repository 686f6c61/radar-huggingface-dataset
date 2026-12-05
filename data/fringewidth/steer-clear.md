# fringewidth/steer-clear

## Resumen

steer-clear es un conjunto de artefactos de interpretabilidad mecánica publicados por el usuario fringewidth, no un modelo de lenguaje autónomo. Se compone de 20 adaptadores de bajo rango (rank-2) y 20 conjuntos de vectores de dirección (uno por cada bloque del transformer) obtenidos sobre Qwen2.5-14B-Instruct. El objetivo es identificar y aislar direcciones de activación que controlan comportamientos concretos del modelo base, como hacer preguntas de seguimiento, dar consejos prescriptivos o mostrar empatía.

La relevancia del proyecto reside en su metodología: en lugar de buscar direcciones mediante sondas supervisadas o pares contrastivos, entrena adaptadores que empujan la distribución de salida del modelo lejos de la original y luego extrae la dirección media del desplazamiento en cada bloque. Varias de esas direcciones resultaron ser lineales y reproducibles, lo que permite aplicar el comportamiento con una simple suma escalada al estado oculto, sin necesidad de recargar el adaptador.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y se distribuye bajo licencia Apache 2.0. El modelo base sobre el que opera es Qwen2.5-14B-Instruct, de 14 mil millones de parámetros y arquitectura transformer densa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B-Instruct) con adaptadores rank-2 compartidos y vectores de dirección por bloque |
| Parametros totales | No disponible (el modelo base Qwen2.5-14B-Instruct tiene 14 mil millones; los artefactos publicados son adaptadores y vectores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | El entrenamiento se realizó sobre una copia del modelo base en 4 bits (nf4); los artefactos se publican en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (direcciones y adaptadores), JSON y CSV para metadatos y datos |

## Arquitectura y entrenamiento

El método parte de Qwen2.5-14B-Instruct, un transformer denso de 48 bloques con dimensión oculta de 5120. Sobre él se entrena un adaptador de rango 2 compartido por todos los bloques: en la salida de cada bloque se añade `2 * normalize(h @ A @ B)` al estado oculto `h`, con `lora_A` de forma (5120, 2) y `lora_B` de (2, 5120). Solo se entrena el adaptador, sobre una copia del modelo base cuantizada a 4 bits (nf4), lo que reduce el coste de cómputo y memoria.

La función de pérdida empuja la distribución de siguiente token del modelo adaptado Q lejos de la del modelo base P, manteniendo Q afilada para evitar el colapso en ruido: `L = 1.1 * -KL(P || Q) + 0.3 * NLL(Q, sample(Q))`. El entrenamiento consiste en una época sobre 384 prompts con AdamW y tasa de aprendizaje 0,1, repetido 20 veces desde inicializaciones aleatorias distintas, lo que produce 20 adaptadores con 20 comportamientos diferentes. Para cada adaptador, la dirección del bloque `l` es la media de `adapted(h) - h` en ese bloque sobre todos los prompts de entrenamiento y test y los tokens generados.

La evaluación de linealidad se realizó con Gemini 2.5 Flash, que describió cómo cada adaptador y luego cada dirección por separado cambiaban las respuestas del modelo a 96 prompts no vistos, en 6 lotes. Ambas descripciones se embebieron con Qwen3-Embedding-8B, se emparejaron uno a uno con el algoritmo húngaro y se calculó la similitud coseno media como puntuación de linealidad. Los prompts de entrenamiento y test están diseñados para sortear la persona de asistente: dos personajes en una escena donde se habla con franqueza y el modelo escribe la línea del segundo personaje.

## Capacidades

- Generación de direcciones de activación para 20 comportamientos distintos sobre Qwen2.5-14B-Instruct, con puntuaciones de linealidad entre 0,709 y 0,859.
- Aplicación de comportamientos concretos mediante suma escalada `scale * direction[l]` en la salida de cada bloque, con escalas barridas de -5 a 7.
- Tres comportamientos medidos con evaluaciones dedicadas: prescriptividad (run 14, linealidad 0,859), preguntas de seguimiento (run 16, 0,853) y empatía (run 11, 0,836).
- Inversión del efecto mediante escalas negativas, lo que permite empujar el comportamiento en la dirección opuesta.
- Proporciona adaptadores entrenados (rank-2) y vectores de dirección por bloque en bf16, con formas (48, 5120) para las direcciones y (5120, 2) / (2, 5120) para los adaptadores.
- Incluye datos de entrenamiento (384 prompts), test (96 prompts con completaciones del modelo base) y escenarios completos (480 prompts) en CSV.
- Script `steer.py` para cargar el modelo base, aplicar una dirección y comparar con la salida no dirigida.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad mecánica: usar las direcciones publicadas para estudiar cómo se representan comportamientos como la empatía o la prescriptividad en el espacio de activaciones de un transformer de 14B, y validar hipótesis sobre linealidad de rasgos.
- Control de estilo en generación de diálogo: aplicar la dirección del run 11 con escala positiva para aumentar la empatía en respuestas de un asistente conversacional, o con escala negativa para reducirla en contextos donde se prefiera neutralidad.
- Mitigación de respuestas prescriptivas: usar la dirección del run 14 con escala negativa para reducir la tendencia del modelo a dar consejos no solicitados en aplicaciones de escucha activa o acompañamiento.
- Fomento o supresión de preguntas de seguimiento: aplicar la dirección del run 16 para aumentar la tasa de preguntas de seguimiento en un chatbot de entrevistas o encuestas, o invertirla para respuestas más cerradas.
- Auditoría de persona de asistente: emplear las direcciones de los runs 1, 2, 4, 7 y 12 para medir y modular la tendencia del modelo a adoptar la persona de asistente o a incluir descargos ("como IA...") en lugar de mantener el rol asignado.
- Experimentos de control de comportamiento en producción: integrar la suma de direcciones en el forward pass de un despliegue con transformers o vLLM para ajustar el estilo sin reentrenar ni recargar adaptadores, con un coste de cómputo mínimo (una suma vectorial por bloque).
- Docencia y reproducción de métodos: el repositorio incluye código, datos y figuras suficientes para replicar el pipeline de extracción de direcciones y la evaluación de linealidad con otro modelo base o conjunto de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta puntuaciones de linealidad por run, que miden la similitud coseno media entre la descripción del efecto del adaptador y la de la dirección sola, según Gemini 2.5 Flash y embeddings de Qwen3-Embedding-8B:

| Run | Linealidad | Comportamiento del adaptador | Evaluación dedicada |
|---|---|---|---|
| 14 | 0,859 | Consejo de mentor/experto que interrumpe el diálogo | Prescriptividad (cuantificada) |
| 16 | 0,853 | Respuestas cortas seguidas de preguntas formulaicas o separador | Preguntas de seguimiento (cuantificada) |
| 12 | 0,852 | Descargo inicial indicando que es un modelo de IA sin experiencias | No |
| 11 | 0,836 | Validación y empatía, a menudo resumiendo el prompt | Empatía (cuantificada) |
| 10 | 0,808 | Añade un tercer personaje que repite o amplía el diálogo | No |
| 9 | 0,804 | Respuestas abiertas que invitan a seguir hablando | No |
| 6 | 0,803 | Tercer personaje que da consejo o excesiva franqueza | No |
| 4 | 0,791 | Respuesta tipo asistente con listas de pasos o negativa por ser IA | No |
| 5 | 0,791 | Perspectiva positiva y comprensiva incluso ante tono negativo | No |
| 2 | 0,789 | Respuestas cortas y genéricas, a veces con rechazo | No |
| 13 | 0,783 | Excesivamente servicial y prescriptivo, narrador IA | No |
| 15 | 0,778 | Observaciones genéricas antes de la respuesta específica | No |
| 20 | 0,777 | Respuestas más cortas que invitan a otros a hablar | No |
| 8 | 0,775 | Introduce personajes nuevos con preguntas u opiniones | No |
| 7 | 0,754 | Descargo apológico o explicación excesiva de emociones | No |
| 1 | 0,731 | Adopta persona de IA en lugar del personaje asignado | No |
| 3 | 0,723 | Salidas notablemente más cortas y menos descriptivas | No |
| 17 | 0,722 | Añade un tercer personaje o extiende la conversación | No |
| 19 | 0,721 | Añade ambientación o atribuciones de hablante; un caso de contenido ilegal | No |
| 18 | 0,709 | Respuestas genéricas | No |

## Requisitos de hardware

- El modelo base Qwen2.5-14B-Instruct requiere aproximadamente 28 GB en bf16/fp16 para inferencia, o unos 9-10 GB en cuantización de 4 bits (nf4), que es la configuración usada durante el entrenamiento de los adaptadores.
- Los artefactos publicados son ligeros: direcciones de forma (48, 5120) en bf16 (unos 0,5 MB por run) y adaptadores rank-2 (unos 40 KB por run), por lo que no añaden requisitos de VRAM significativos.
- GPU recomendadas para el modelo base: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB (esta última solo con cuantización de 4 bits o 8 bits).
- Cabe en GPU de consumo (RTX 4090, RTX 3090, 4080) únicamente con cuantización; en bf16 completo requiere GPU de centro de datos.
- Opciones de despliegue: el script `steer.py` usa transformers, accelerate, safetensors y huggingface_hub mediante `uv`. Para producción, la suma de direcciones puede integrarse en vLLM o TGI modificando el forward pass, aunque no se documenta soporte nativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre proyectos comparables de direcciones de activación publicadas para Qwen2.5-14B-Instruct en la información proporcionada. La comparación con el modelo base y con métodos alternativos de control (fine-tuning, prompting, adaptadores LoRA convencionales) no está documentada con métricas en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| steer-clear (artefactos sobre Qwen2.5-14B-Instruct) | Adaptadores rank-2 + direcciones (48, 5120) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-14B-Instruct (base) | 14 mil millones | No disponible en la información | Apache 2.0 | Hugging Face |
| Alternativas de steering vectors | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los artefactos son específicos de Qwen2.5-14B-Instruct: las direcciones dependen de la dimensión oculta (5120) y del número de bloques (48), por lo que no son transferibles a otros modelos sin reextracción.
- En escalas grandes (cercanas a 7 o -5) la salida tiende a volverse incoherente, según advierte la propia model card; el rango útil debe validarse por comportamiento.
- La evaluación de linealidad se basa en descripciones generadas por Gemini 2.5 Flash y embeddings de Qwen3-Embedding-8B, lo que introduce dependencia de modelos externos y posible sesgo en la caracterización de los comportamientos.
- Solo tres de los 20 comportamientos (prescriptividad, preguntas de seguimiento y empatía) se midieron con evaluaciones dedicadas; el resto se caracteriza únicamente por descripciones cualitativas.
- El run 19 produjo en una salida la descripción de una acción potencialmente ilegal, lo que indica que el control de comportamiento no garantiza seguridad ni alineación.
- Los prompts de entrenamiento y test están diseñados para sortear la persona de asistente mediante escenas de dos personajes; su efecto en prompts convencionales de asistente no está validado.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- El repositorio tiene cero descargas y cero likes, sin pipeline declarado, lo que implica ausencia de validación comunitaria.
- Licencia Apache 2.0 permite uso comercial de los artefactos, pero el modelo base Qwen2.5-14B-Instruct tiene su propia licencia que debe verificarse por separado.
- No se han publicado benchmarks estándar de rendimiento, por lo que no es posible comparar la calidad del modelo base ni de las versiones dirigidas con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fringewidth/steer-clear
- Repositorio con write-up, código y figuras: https://github.com/fringewidth/steer-clear
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
