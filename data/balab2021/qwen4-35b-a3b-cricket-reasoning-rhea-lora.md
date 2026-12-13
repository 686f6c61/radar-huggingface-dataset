# Balab2021/Qwen4-35B-A3B-Cricket-Reasoning-Rhea-LoRA

## Resumen

Qwen4-35B-A3B-Cricket-Reasoning-Rhea-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario Balab2021 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador. El adaptador esta especializado en razonamiento sobre cricket T20 Internacional: responde preguntas estadisticas y analiticas sobre partidos, tasas de carrera y persecuciones de objetivo, empleando el modo de razonamiento (thinking mode) del modelo base.

El problema que resuelve es acotado pero concreto: mejorar la precision y reducir la verbosidad del modelo base en un dominio deportivo muy especifico, donde la terminologia y las reglas (run rate, chase rate, hitos de puntuacion) exigen calculos y referencias precisas. Segun la model card, el adaptador eleva la precision del 96,96 % al 98,88 % en un benchmark de 600 preguntas con cuatro muestras por pregunta, y reduce un 16,6 % los tokens de salida por respuesta, lo que se traduce en un 24,4 % menos de energia por respuesta en el conjunto de 16 GPUs empleado.

Es relevante ahora por dos motivos. Primero, porque demuestra un flujo de trabajo reproducible de ajuste fino eficiente sobre un MoE grande: solo 38,3 millones de parametros entrenables (0,11 % del total) con expertos enrutados congelados. Segundo, porque la model card publica metricas energeticas y de rendimiento poco habituales (Wh por respuesta, vatios por GPU, utilizacion de memoria), lo que lo convierte en un caso de estudio util para evaluar el coste real de un adaptador de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 38,3 M entrenables en el adaptador; modelo base de 35B (A3B) |
| Parametros activos | no disponible de forma explicita; el identificador indica ~3B activos en el base |
| Longitud de contexto | 6.144 tokens de secuencia maxima en entrenamiento; contexto del base no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); repo de 0,2 GB |
| Rango LoRA | r=32, alpha=64, dropout=0,05 |
| Modulos adaptados | 250 (atencion, atencion lineal y experto compartido de cada bloque MoE) |
| Dataset de entrenamiento | Balab2021/CricketData-T20-Reasoning-Qwen3.8-Full (split de entrenamiento) |
| Epocas / pasos | 1,0 epoca; 3.576 pasos de optimizador |
| Precisión de entrenamiento | bf16 |
| Hardware de entrenamiento | 16 GPU NVIDIA Vera Rubin, DDP, 4 nodos |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos con atencion estandar y atencion lineal en sus bloques. El ajuste LoRA congela los expertos enrutados e inyecta matrices de bajo rango (r=32, alpha=64, dropout 0,05) en 250 modulos: las proyecciones de atencion, las de atencion lineal y el experto compartido de cada bloque MoE. Esto limita los parametros entrenables a 38,3 millones, lo que permite entrenar con 16 GPU en 11,52 horas y un consumo de 99,94 kWh.

El entrenamiento usa el split de entrenamiento del dataset CricketData-T20-Reasoning-Qwen3.8-Full, con 457.691 filas y 301,3 millones de tokens procesados en una sola epoca. Cada secuencia sigue el formato de prompt de modo thinking de Qwen4 (esfuerzo de razonamiento "high", system prompt del dataset y pregunta, terminando en la etiqueta think de apertura) seguido de la traza de razonamiento, la etiqueta think de cierre y la respuesta; la funcion de perdida cubre solo razonamiento y respuesta. Se empleo un batch global de 128 filas con acumulacion de gradiente de 8 y una secuencia por pasada forward, tasa de aprendizaje 1e-4 con schedule coseno y 3 % de calentamiento. La perdida final de entrenamiento fue 0,3348 y la de validacion sobre 1.000 filas reservadas, 0,3390. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre trazas verificadas.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con esfuerzo "high", heredado del modelo base.
- Razonamiento analitico sobre cricket T20 Internacional: tasas de carrera, persecuciones de objetivo, hitos de puntuacion y preguntas estadisticas.
- Calculo numerico dentro de la traza de razonamiento, con respuestas finales parseables.
- Capacidad multilingue: no documentada para el adaptador; depende del modelo base.
- Tool calling y function calling: no documentado en la model card del adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades de vision: el codigo de ejemplo usa AutoModelForImageTextToText, lo que sugiere que el base podria ser multimodal, pero el adaptador solo se evalua en texto.
- Modo de razonamiento con etiquetas think, tal como se describe en la model card.

## Casos de uso

- Analisis de retransmisiones deportivas: generar explicaciones estadisticas de jugadas y situaciones de partido T20 con tasas de carrera calculadas, aprovechando el ajuste especifico en ese dominio y la reduccion del 16,6 % en tokens de salida.
- Asistente para periodistas y analistas de cricket: responder consultas sobre persecuciones de objetivo y hitos con alta precision (99,25 % en run rate y 97,38 % en chase rate en el benchmark del autor).
- Generacion de resumenes post-partido: producir narrativas con cifras verificadas a partir de datos estructurados, usando el modo thinking para desglosar el calculo antes de la respuesta final.
- Chatbot de aficionados en una aplicacion de cricket: gestionar preguntas repetitivas sobre estadisticas con menor coste energetico por respuesta (483,86 mWh frente a 640,37 mWh del base) y mayor velocidad (3.198 tokens/s en 16 GPU frente a 2.521).
- Evaluacion de modelos especializados: servir como referencia para medir el efecto de un LoRA de dominio sobre un MoE grande en terminos de precision, latencia y consumo.
- Investigacion sobre eficiencia de ajuste fino: reproducir el flujo de entrenamiento con expertos congelados y experto compartido adaptado para estudiar el equilibrio entre parametros entrenables y rendimiento en dominios verticales.
- Filtrado y validacion de datasets de razonamiento: usar el adaptador para generar trazas de razonamiento de referencia sobre cricket y comparar con anotaciones humanas.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor, medidos sobre 600 preguntas con 4 respuestas muestreadas por pregunta y hasta 4.096 tokens de salida, en 16 GPU. Se comparan el modelo base (antes) y el base con el adaptador (despues).

| Metrica | Antes | Despues | Cambio |
|---|---:|---:|---:|
| Precision, todas las respuestas (%) | 96,96 | 98,88 | +1,92 |
| Preguntas con al menos una respuesta correcta (%) | 99,83 | 100,00 | +0,17 |
| Precision en run rate (%) | 97,12 | 99,25 | +2,12 |
| Precision en chase rate (%) | 93,75 | 97,38 | +3,62 |
| Precision en hitos (%) | 100,00 | 100,00 | 0 |
| Respuestas truncadas por limite de tokens (%) | 0,00 | 0,00 | 0 |
| Tokens de salida por respuesta (media) | 524 | 437 | -87 |
| Tokens de salida por segundo, todas las GPU | 2.521 | 3.198 | +678 |
| Tokens de salida por segundo y GPU | 157,5 | 199,9 | +42,3 |
| Tiempo del benchmark (s) | 499 | 328 | -171 |
| Energia total del benchmark (Wh) | 1.536,9 | 1.161,3 | -375,6 |
| Energia por respuesta (mWh) | 640,37 | 483,86 | -156,50 |
| Energia por respuesta correcta (mWh) | 660,46 | 489,37 | -171,09 |
| Memoria GPU en uso, media (GiB) | 113,3 | 114,6 | +1,3 |
| Memoria GPU en uso, pico (GiB) | 115,4 | 116,5 | +1,1 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden del benchmark propio del autor sobre el dataset de cricket.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Qwen4-35B-A3B. En el benchmark del autor, la memoria GPU en uso media fue de 113,3 GiB (base) y 114,6 GiB (con adaptador) en GPU de 280 GiB, con pico del 41,6 % de capacidad, lo que sugiere que el base se sirve en bf16 sin cuantizar en ese hardware.
- GPU recomendadas: el autor uso 16 GPU NVIDIA Vera Rubin. Para el modelo base de 35B en bf16 se necesitan aproximadamente 70 GB de pesos mas cache KV, por lo que encajan A100 80 GB, H100 80 GB o H200; con cuantizacion a 8 o 4 bits podria caber en una sola GPU de 48 GB o en configuraciones multi-GPU de consumo.
- Cabe en GPU de consumo: no disponible para el base en bf16; con cuantizacion GGUF de 4 bits seria plausible en RTX 4090 (24 GB) o RTX 5090, pero no hay datos publicados para este adaptador.
- Opciones de despliegue: el codigo de ejemplo usa transformers con PEFT (PeftModel) y device_map="auto"; para produccion serian aplicables vLLM o TGI si soportan la fusion del adaptador LoRA, y llama.cpp u Ollama solo si se convierte el base a GGUF y se fusiona el adaptador.
- Latencia y throughput: en el benchmark del autor, 3.198 tokens/s agregados en 16 GPU (199,9 tokens/s por GPU) y 328 s para 2.400 respuestas, con 437 tokens de salida por respuesta de media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cricket-Reasoning-Rhea-LoRA | 38,3 M entrenables sobre base de 35B (A3B) | 6.144 tokens en entrenamiento | LoRA de dominio sobre MoE | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | MoE generalista | no disponible | Hugging Face |
| Adaptadores LoRA de dominio comparables | variable | variable | ajuste PEFT especializado | variable | no disponible |

No se dispone de datos publicados de otros adaptadores de razonamiento deportivo directamente comparables en la informacion proporcionada. La comparacion mas directa es contra el propio modelo base, cuyos resultados antes y despues se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta entrenado exclusivamente sobre cricket T20 Internacional; su uso fuera de ese dominio puede degradar el rendimiento respecto al base.
- Licencia no disponible: no se especifica la licencia del adaptador ni la del modelo base en la informacion proporcionada, lo que impide confirmar si se permite uso comercial.
- Idiomas no documentados: no se indica que idiomas soporta el adaptador; la evaluacion se realizo presumiblemente en ingles.
- Riesgo de alucinacion: aunque la precision reportada es alta (98,88 %), procede de un benchmark del propio autor sobre el mismo dataset de entrenamiento, por lo que puede estar sobreestimada y no es una validacion independiente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por terceros.
- El benchmark usa 4 muestras por pregunta con hasta 4.096 tokens de salida y 16 GPU; los resultados no son directamente trasladables a despliegues con una sola GPU o con cuantizacion.
- El adaptador solo modifica atencion, atencion lineal y experto compartido; los expertos enrutados permanecen congelados, lo que limita la adaptacion de conocimiento factual nuevo.
- La model card no documenta sesgos, comportamiento en contextos largos ni robustez ante entradas mal formadas.
- El codigo de ejemplo de la model card esta truncado (termina en "PeftMode"), por lo que la integracion exacta debe completarse segun la documentacion de PEFT.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Balab2021/Qwen4-35B-A3B-Cricket-Reasoning-Rhea-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/Balab2021/CricketData-T20-Reasoning-Qwen3.8-Full
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Repositorio de transformers: https://github.com/huggingface/transformers
