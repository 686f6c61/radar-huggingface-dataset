# CNCL-Penn-State/ORACL-Gemma-4-31B-Full

## Resumen

ORACL-Gemma-4-31B-Full es un adaptador LoRA con cabeza de regresión sobre el modelo base google/gemma-4-31B-it, desarrollado por el CNCL (Creative Cognition and Neural Computation Lab) de Penn State. No es un modelo generativo de propósito general, sino una herramienta de evaluación: puntúa la originalidad y creatividad de respuestas humanas, tanto textos escritos como dibujos, en pruebas de pensamiento divergente y tareas creativas afines.

El modelo se entrenó sobre 171.932 respuestas valoradas por evaluadores humanos del corpus MuCE (25 tareas, 11 idiomas) durante dos épocas, seleccionando la segunda por error de validación (MSE de 0,196 en escala 1–5, r = 0,84 sobre 21.505 respuestas de validación). Devuelve puntuaciones continuas en una escala nominal de 1 a 5, donde valores más altos indican mayor originalidad.

Su relevancia radica en la posibilidad de puntuar creatividad a escala en investigación psicológica y educativa, sustituyendo o complementando el trabajo de evaluadores humanos. El repositorio contiene únicamente el adaptador y la cabeza de regresión (1,0 GB), no los pesos completos del modelo base, que debe descargarse por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 31B IT) con adaptador LoRA y cabeza de regresión |
| Parámetros totales | No disponible (adaptador LoRA de 1,0 GB sobre base de 31B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base cargado en 4-bit NF4; kernels BF16 y 4-bit mencionados |
| Idiomas soportados | 11 idiomas en el corpus de entrenamiento (no se detallan cuáles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vía PEFT), con scripts Python (`scoring.py`) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B IT, un transformer multimodal capaz de procesar texto e imágenes, y le añade un adaptador LoRA junto con una cabeza de regresión que transforma la representación interna en una puntuación escalar continua. El entrenamiento se realizó sobre el corpus MuCE, compuesto por 171.932 respuestas humanas valoradas por evaluadores en 25 tareas de creatividad (usos alternativos de objetos, títulos alternativos, asociaciones, combinación de objetos, consecuencias, diseño de experimentos, dibujos a partir de formas incompletas, entre otras) y en 11 idiomas.

Se entrenaron dos épocas y se seleccionó la segunda según el error de validación, alcanzando un MSE de 0,196 y una correlación de r = 0,84 con las valoraciones humanas sobre 21.505 respuestas de validación. Las puntuaciones humanas se escalaron a un rango de 10–50 durante el entrenamiento, y el script `scoring.py` divide la salida entre 10 para devolver la escala nominal 1–5. No se menciona RLHF ni DPO; el ajuste es supervisado sobre etiquetas humanas continuas. Cada respuesta se puntúa individualmente, sin padding, replicando el formato de entrenamiento.

## Capacidades

- Puntuación de originalidad y creatividad de respuestas escritas en tareas de pensamiento divergente.
- Puntuación de dibujos a partir de estímulos de forma incompleta (entrada multimodal: imagen del estímulo e imagen de la respuesta).
- Soporte multilingüe en las 11 lenguas del corpus MuCE, mediante la instrucción "Please respond in <Language>.".
- Salida continua en escala 1–5 (sin redondeo ni recorte), interpretable como estimación de la valoración humana.
- Procesamiento de mensajes de chat directamente mediante `score_messages`, con turnos de usuario (instrucción e imagen opcional) y de asistente (respuesta).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explícito; el modelo está especializado en regresión, no en generación.

## Casos de uso

- Evaluación a escala de pruebas de pensamiento divergente: el modelo puntúa automáticamente cientos o miles de respuestas a tareas como usos alternativos de objetos, sustituyendo la codificación manual por evaluadores entrenados.
- Investigación en psicología de la creatividad: permite analizar la relación entre originalidad y variables experimentales con un coste muy inferior al de la evaluación humana, aprovechando la correlación r = 0,84 con las valoraciones de referencia.
- Evaluación educativa formativa: puntuar ejercicios de creatividad en aulas o programas de formación, siempre que se use como señal de investigación y no para calificaciones de alto impacto.
- Evaluación de dibujos en estudios con estímulos de formas incompletas: la naturaleza multimodal del modelo base permite comparar el estímulo y la respuesta gráfica del participante.
- Estudios transculturales y multilingües: al cubrir 11 idiomas, facilita comparaciones de creatividad entre poblaciones lingüísticas con un mismo instrumento de medida.
- Filtrado previo en pipelines de datos creativos: combinado con un paso de cribado de validez, puede priorizar respuestas candidatas para revisión humana en la construcción de corpus.
- Benchmarking de sistemas generativos: puntuar la originalidad de salidas de otros modelos en tareas creativas para comparar su divergencia respecto a respuestas humanas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| MSE en validación (escala 1–5) | 0,196 |
| Correlación con valoraciones humanas (r) | 0,84 |
| Respuestas de validación | 21.505 |
| Respuestas de entrenamiento | 171.932 |
| Tareas | 25 |
| Idiomas | 11 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo es un regresor especializado y no un modelo generativo de propósito general.

## Requisitos de hardware

- El modelo base se carga en 4-bit NF4; el entorno probado fue una única NVIDIA RTX A6000 de 48 GB con Python 3.12 y CUDA.
- VRAM estimada: en torno a 20–25 GB para el base de 31B en 4-bit NF4, más el adaptador y la cabeza de regresión; en BF16 se requerirían aproximadamente 62 GB, por encima de una A6000.
- GPU recomendadas: RTX A6000 (48 GB) como referencia probada; A100 40/80 GB y H100 para despliegues en BF16 o con mayor paralelismo.
- En GPU de consumo: posible en RTX 4090 (24 GB) con cuantización 4-bit ajustada, aunque no está validado por los autores; en GPUs de 16 GB o menos no es viable.
- Despliegue: el repositorio proporciona `scoring.py` y `requirements-tested.txt` para inferencia directa con PEFT y Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las respuestas se puntúan de una en una sin padding, lo que limita el batching.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| ORACL-Gemma-4-31B-Full | LoRA + regresión sobre Gemma 4 31B IT | 31B (base) | No disponible | Puntuación de creatividad (texto e imagen) | Apache 2.0 |
| Evaluadores humanos expertos | Referencia | No aplica | No aplica | Valoración subjetiva de creatividad | No aplica |
| Modelos de creatividad basados en LLM con prompting | Generativos con puntuación por prompt | Variable | Variable | Estimación cualitativa vía instrucciones | Variable |

No se dispone de información sobre otros modelos de regresión de creatividad comparables en la documentación proporcionada; la alternativa práctica más cercana es la evaluación humana, respecto a la cual este modelo alcanza r = 0,84.

## Limitaciones y advertencias

- El modelo puntúa originalidad, no validez: puede otorgar puntuaciones altas a respuestas fuera de tarea, sin sentido o copiadas; se recomienda un cribado previo de validez.
- Las puntuaciones dependen del formato de instrucción de entrenamiento; variaciones en la redacción o tareas distintas pueden desplazar los resultados.
- El acuerdo con evaluadores humanos varía según la tarea y el idioma; no se detalla el rendimiento por lengua.
- Las puntuaciones son reproducibles en la misma GPU, pero entre modelos de GPU los kernels 4-bit y BF16 difieren y una puntuación individual puede variar hasta aproximadamente 0,05.
- Las salidas no se redondean ni recortan y pueden caer ligeramente fuera del rango 1–5.
- Uso previsto exclusivamente como herramienta de investigación; no debe emplearse en decisiones de alto impacto sobre personas (selección, calificación o diagnóstico).
- No se documentan sesgos específicos ni comportamiento en idiomas fuera de los 11 del corpus; la información sobre sesgos es no disponible.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Gemma 4 IT está sujeto a sus propios términos, que deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CNCL-Penn-State/ORACL-Gemma-4-31B-Full
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Corpus MuCE: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
