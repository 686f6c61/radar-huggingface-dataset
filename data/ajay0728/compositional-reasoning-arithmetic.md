# Ajay0728/Compositional-reasoning-arithmetic

## Resumen

Compositional-reasoning-arithmetic es un repositorio de 12 checkpoints de investigación entrenados desde cero para estudiar la generalización composicional y de longitud en expresiones aritméticas. Lo publica el usuario Ajay0728 (cuenta asociada al repositorio de código `bcode0127-debug`) como artefacto de un paper pendiente de arXiv titulado *Partial Competence and Limited Transfer: Comparing LSTM and Transformer Generalization on Arithmetic Expressions*. No es un modelo de propósito general ni un calculador útil: es un banco de pruebas controlado para comparar dos arquitecturas seq2seq sobre una tarea formal.

La tarea consiste en leer una expresión entera totalmente parentizada y devolver su valor (por ejemplo, `((14 - 1) * 10)` → `130`). Los modelos son encoder-decoders a nivel de carácter muy pequeños: un LSTM bidireccional de unos 2,1 M de parámetros y un transformer de 3+3 capas y unos 5,5 M de parámetros. El vocabulario tiene solo 20 tokens y la entrada está limitada a 64 caracteres.

Su relevancia es metodológica, no práctica: los resultados muestran una brecha enorme entre arquitecturas (el mejor LSTM alcanza ~36 % de exact match en validación frente a ~7,5 % del mejor transformer) y cuantifican cuánto se degrada cada una al extrapolar a más operaciones o más profundidad de anidamiento. Es material para investigadores interesados en generalización fuera de distribución, no para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos variantes: LSTM seq2seq (encoder bidireccional + decoder unidireccional) y transformer seq2seq (3 capas encoder + 3 capas decoder, 8 cabezas, posiciones sinusoidales) |
| Parametros totales | LSTM: ~2,1 M; transformer: ~5,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada máxima de 64 caracteres; salida máxima de 12 caracteres (los inputs más largos lanzan error, no se truncan) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en fp32; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; vocabulario de 20 caracteres: `<PAD> <SOS> <EOS>` y `0123456789+-*/() `) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (diccionario PyTorch con `model_state_dict`, `optimizer_state_dict`, `epoch`, `val_loss`, `val_accuracy`, `seed`, `dataset_version`, `generator_commit`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La variante LSTM usa un encoder LSTM bidireccional con embedding de 128 y estado oculto de 256, acoplado a un decoder LSTM unidireccional; la variante transformer usa `d_model=256`, 8 cabezas de atención, 3 capas de encoder y 3 de decoder con codificación posicional sinusoidal. Ambos comparten tokenizador a nivel de carácter (20 tokens), teacher forcing, optimizador Adam, batch de 64, 400 pasos de warmup seguidos de decaimiento coseno hasta 1e-5, hasta 200 épocas y parada temprana sobre accuracy de validación con paciencia 50. La tasa de aprendizaje difiere: 1e-3 para el LSTM y 3e-4 para el transformer.

Los datos (`datasets_v2`, generados con `data/generate_controlled.py`) son expresiones enteras totalmente parentizadas con división siempre exacta y resultados acotados a |resultado| ≤ 10.000. El estudio 1 (longitud) entrena con 2–3 operaciones y profundidad 2–3 (8.000/1.000/1.000 train/val/test) y evalúa OOD con 4, 5, 6 y 7 operaciones (1.000 ejemplos cada uno, profundidad 3). El estudio 2 (profundidad) entrena con 3 operaciones y profundidad 2 y evalúa OOD con cadenas de profundidad 3. La división representa solo el 3–5 % de los operadores en cada split, porque el requisito de división exacta descarta la mayoría de candidatos. El test in-distribution se generó después de terminar el entrenamiento. No se documenta uso de RLHF ni DPO: es entrenamiento supervisado puro sobre una tarea formal.

## Capacidades

- Evaluación de expresiones aritméticas enteras con suma, resta, multiplicación y división exacta, en formato totalmente parentizado y con espacios alrededor de cada operador.
- Generalización composicional y de longitud: es precisamente lo que el repositorio mide, con splits OOD de más operaciones y mayor profundidad.
- Decodificación autoregresiva greedy (implementada en `scripts/eval/cold_verify.py`), que es el procedimiento con el que se obtienen todas las cifras publicadas.
- Comparación controlada entre arquitecturas recurrentes y de atención bajo idéntico pipeline de datos y entrenamiento.
- Interpretabilidad: los checkpoints se publican junto con el estado del optimizador y metadatos de la ejecución (época, semilla, commit del generador de datos) para reproducir análisis internos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en generalización composicional: usar los 12 checkpoints como línea base reproducible para medir exact match in-distribution frente a OOD en longitud y profundidad, con tres semillas por celda para estimar varianza.
- Estudio de inductive biases arquitectónicos: comparar el LSTM (~2,1 M de parámetros) con el transformer (~5,5 M) bajo el mismo dataset y esquema de entrenamiento para aislar el efecto de la arquitectura.
- Análisis de interpretabilidad de circuitos: cargar `model_state_dict` y examinar activaciones o atención en expresiones concretas, aprovechando que el vocabulario y la tarea son mínimos y completamente controlados.
- Reproducción de experimentos: el checkpoint incluye `optimizer_state_dict`, `epoch` y `seed`, lo que permite reanudar entrenamientos y verificar resultados del paper.
- Docencia y divulgación: ilustrar con un caso pequeño y ejecutable en CPU la diferencia entre competencia parcial y transferencia limitada en modelos seq2seq.
- Validación de pipelines de evaluación: usar `cold_verify.py` como referencia para comprobar implementaciones propias de decodificación greedy sobre tareas formales.

## Benchmarks y rendimiento

Resultados publicados en la model card (exact match con decodificación greedy). No se comparan con modelos externos; la comparación es interna entre arquitecturas, estudios y semillas.

| Checkpoint | Mejor época | Validación | Test |
|---|---|---|---|
| lstm/study1/seed0 | 43 | 35,1 % | 33,6 % |
| lstm/study1/seed1 | 46 | 35,9 % | 35,5 % |
| lstm/study1/seed2 | 51 | 36,1 % | 34,6 % |
| lstm/study2/seed0 | 57 | 32,5 % | 31,8 % |
| lstm/study2/seed1 | 195 | 30,1 % | 31,6 % |
| lstm/study2/seed2 | 66 | 32,0 % | 28,0 % |
| transformer/study1/seed0 | 114 | 7,5 % | 7,9 % |
| transformer/study1/seed1 | 160 | 6,8 % | 7,7 % |
| transformer/study1/seed2 | 160 | 7,5 % | 7,9 % |
| transformer/study2/seed0 | 34 | 3,7 % | 1,9 % |
| transformer/study2/seed1 | 162 | 4,2 % | 2,8 % |
| transformer/study2/seed2 | 51 | 3,8 % | 2,1 % |

No se han publicado en la información disponible resultados numéricos de los splits OOD (4–7 operaciones, profundidad 3), ni métricas tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 para ambos modelos (2,1 M y 5,5 M de parámetros); el repositorio completo ocupa 1,4 GB porque cada `.pt` incluye el estado de Adam, aproximadamente 3 veces el tamaño de los pesos.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer sirve y la CPU es suficiente para inferencia interactiva.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: solo PyTorch nativo con el código del repositorio de GitHub (`models/lstm.py`, `models/transformer.py`, `data/tokenizer.py`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos en safetensors ni GGUF y la arquitectura es personalizada.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (millones de parámetros) la decodificación greedy de hasta 12 tokens es del orden de milisegundos en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La única comparación documentada es interna al repositorio:

| Modelo | Parámetros | Contexto | Mejor exact match (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LSTM seq2seq (este repo) | ~2,1 M | 64 caracteres de entrada | 36,1 % (study1) | Apache 2.0 | Hugging Face, 6 checkpoints |
| Transformer seq2seq (este repo) | ~5,5 M | 64 caracteres de entrada | 7,5 % (study1) | Apache 2.0 | Hugging Face, 6 checkpoints |
| Alternativas externas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un calculador: el mejor modelo acierta aproximadamente el 35 % de las expresiones in-distribution; el resto de salidas son incorrectas.
- El transformer rinde mucho peor que el LSTM en esta tarea (en torno al 2–8 % de exact match), lo que refleja un fallo de ajuste o de inductive bias en este régimen de datos pequeños, no una propiedad general de los transformers.
- El formato de entrada es rígido: expresiones totalmente parentizadas con espacios alrededor de los operadores; cualquier otra forma produce resultados no fiables.
- Límites duros de longitud: 64 caracteres de entrada y 12 de salida; las entradas más largas lanzan error en lugar de truncarse.
- Solo división exacta y resultados acotados a |resultado| ≤ 10.000 durante el entrenamiento; fuera de ese dominio no hay garantía alguna.
- No hay datos publicados de sesgos sociales ni de alucinación en el sentido habitual, porque el modelo no genera lenguaje natural; el riesgo equivalente es la producción de cifras plausibles pero erróneas.
- No se documentan evaluaciones OOD numéricas en la model card, pese a que el paper se centra en ellas; conviene consultar el paper cuando esté disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo carece de utilidad práctica fuera de investigación; no debe integrarse en productos que requieran cálculo fiable.
- Los checkpoints incluyen estado del optimizador, lo que triplica el tamaño de los ficheros; hay que prever espacio en disco si se descargan los 12.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ajay0728/Compositional-reasoning-arithmetic
- Dataset: https://huggingface.co/datasets/Ajay0728/Compositional-reasoning-arithmetic-datasets
- Código: https://github.com/bcode0127-debug/Compositional-Reasoning-Arithmetic
- Paper: arXiv ID pendiente según la model card (no disponible)
