# minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter

## Resumen

El 2DSD DFlash drafter para TML-d24-varloop-research es un modelo borrador (drafter) de decodificacion especulativa disenado para acelerar la inferencia del modelo base thinkingmachines/TML-d24-varloop-research, la variante de bucle variable de Inkling 2 Mini. Lo publica el usuario minseo25 en el marco del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), desarrollado por SqueezeAILab y descrito en el preprint arXiv:2612.35772.

El modelo resuelve un problema concreto: los modelos de lenguaje con bucles (looped LMs) ejecutan la misma pila de capas varias veces por token (R = 3, 4 o 5), lo que multiplica el coste de cada paso de decodificacion. Este drafter predice varios tokens por adelantado en cada uno de los bucles, de modo que el modelo objetivo puede verificar en paralelo un bloque de k = 8 tokens. Con 439.447.808 parametros, arquitectura transformer de 5 capas de anchura 2304 y licencia Apache 2.0, ofrece una aceleracion media de 3,00x sobre la decodificacion autoregresiva y de 1,08x sobre el MTP oficial en el punto de operacion R = 3.

Su relevancia practica radica en que el mismo borrador sirve para todos los niveles de bucle r = 1, ..., R sin reentrenamiento, e incluso funciona con R = 4 y R = 5 pese a haberse entrenado con R = 3, lo que simplifica el despliegue en produccion de inferencia especulativa sobre modelos de bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas de anchura 2304 (DFlash drafter) con contexto de bucle |
| Parametros totales | 439.447.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision original; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 0,9 GB) |

## Arquitectura y entrenamiento

El DFlash drafter es un transformer de 5 capas con la anchura oculta del modelo objetivo (2304) y un tamano de bloque de decodificacion especulativa k = 8. Un unico borrador cubre todos los profundidades de bucle r = 1, ..., R (R = 3). La innovacion clave es el contexto de bucle: para predecir con el bucle r, el modelo combine caracteristicas de bucle R de los tokens ya confirmados con caracteristicas de bucle r de los tokens en curso de generacion. Estas caracteristicas se extraen de las entradas de cinco capas del modelo objetivo (las capas con indice basado en cero 2, 7, 12, 17 y 22 de las 24 del objetivo). El borrador reutiliza los embeddings y la cabeza LM congelados del checkpoint objetivo; solo el mask embedding es aprendido.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). El modelo se distribuye en safetensors y no incluye pesos del modelo objetivo. La verificacion de la decodificacion especulativa se realiza con el ultimo bucle, por lo que se preservan las salidas greedy y la distribucion de muestreo del objetivo.

## Capacidades

- Generacion de texto en modo borrador para decodificacion especulativa: propone bloques de k = 8 tokens que el modelo objetivo verifica en paralelo.
- Aceleracion de inferencia de modelos de bucle: funciona con R = 3 (entrenado), ademas de R = 4 y R = 5 sin reentrenamiento.
- Soporte de decodificacion greedy (por defecto) y de muestreo con --temperature 0.6 --top-p 0.95.
- Contexto de bucle multi-capa: consume caracteristicas de cinco capas del objetivo en cada bucle.
- Comparte embeddings y cabeza LM con el objetivo; el mask embedding es especifico del borrador.
- No es un modelo generalista: no genera texto de forma autonoma fuera del pipeline 2DSD.
- Capacidades multilingues: no disponible (dependen del modelo objetivo y no se documentan).
- Soporte de tool calling, agentes, vision o audio: no disponible para este drafter.

## Casos de uso

- Servicio de razonamiento matematico de baja latencia: al desplegar TML-d24-varloop-research con R = 3 para resolver problemas de GSM8K o MATH-500, el borrador eleva el throughput de 93,1 a 255,8 tokens/s en GSM8K y de 92,8 a 304,5 tokens/s en MATH-500 (2,75x y 3,28x) en H100 NVL con concurrencia 1, manteniendo la precision greedy.
- Generacion de codigo en pipelines interactivos: en tareas HumanEval+ y MBPP+ el borrador alcanza 331,4 y 292,2 tokens/s frente a 93,0 tokens/s del motor autoregresivo, lo que reduce la latencia percibida en asistentes de codigo que emiten respuestas largas.
- Razonamiento cientifico de nivel competicion: para AIME24/25 y OlympiadBench, con 280,1 y 265,6 tokens/s respectivamente (3,05x y 2,90x sobre autoregresivo), el borrador es adecuado en entornos donde el coste por token domina.
- Evaluacion de modelos con mas bucles sin reentrenar: al probar el objetivo con R = 4 o R = 5 (por ejemplo, para estudiar el efecto de la profundidad de bucle), el mismo drafter mantiene aceleraciones de 3,42x y 3,28x de media, evitando entrenar un borrador nuevo para cada configuracion.
- Integracion en el repositorio 2DSD: se carga con --model inkling-2-mini-varloop --drafter minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter, por lo que encaja en flujos de investigacion que comparan politicas de decodificacion especulativa.
- Benchmarking de inferencia especulativa en modelos de bucle: sirve como referencia reproducible para medir la ganancia de 2DSD frente a MTP y autoregresivo en las siete tareas documentadas.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (speedup frente a autoregresivo), con respuestas repetitivas filtradas. Media geometrica sobre siete tareas, concurrencia 1, decodificacion greedy, R = 3, H100 NVL.

| Tarea | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42x) | 255,8 (2,75x) |
| MATH-500 | 92,8 | 243,7 (2,63x) | 304,5 (3,28x) |
| HumanEval+ | 93,0 | 298,5 (3,21x) | 331,4 (3,56x) |
| MBPP+ | 93,0 | 284,5 (3,06x) | 292,2 (3,14x) |
| AIME24/25 | 91,8 | 257,9 (2,81x) | 280,1 (3,05x) |
| GPQA-Diamond | 91,8 | 240,2 (2,62x) | 226,4 (2,47x) |
| OlympiadBench | 91,5 | 250,4 (2,74x) | 265,6 (2,90x) |
| Media | 92,4 | 256,1 (2,77x) | 277,6 (3,00x) |

Mismo drafter (entrenado a R = 3) aplicado a objetivos con R = 4 y R = 5, sin reentrenamiento:

| Tarea | Autoregresivo (R = 4) | 2DSD (R = 4) | Autoregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 73,6 | 222,5 (3,02x) | 60,7 | 181,2 (2,99x) |
| MATH-500 | 73,3 | 277,7 (3,79x) | 60,5 | 221,8 (3,67x) |
| HumanEval+ | 73,4 | 284,7 (3,88x) | 60,5 | 210,5 (3,48x) |
| MBPP+ | 73,4 | 260,1 (3,54x) | 60,6 | 202,1 (3,34x) |
| AIME24/25 | 72,6 | 258,5 (3,56x) | 60,0 | 215,6 (3,60x) |
| GPQA-Diamond | 72,6 | 209,6 (2,89x) | 59,9 | 163,2 (2,72x) |
| OlympiadBench | 72,4 | 244,0 (3,37x) | 59,7 | 195,4 (3,27x) |
| Media | 73,0 | 249,7 (3,42x) | 60,3 | 197,6 (3,28x) |

Precision media (%) sobre las siete tareas con decodificacion greedy:

| Bucles | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

Las pequenas diferencias frente al motor oficial proceden de las distintas rutas de kernels de GPU que emplea 2DSD. En 2DSD se usan r1 = 1 y r2 = 2 para R = 3, r1 = 2 para R = 4, y r1 = 2 y r2 = 4 para R = 5. El MTP incluido en el checkpoint del objetivo solo soporta R = 3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; el repositorio ocupa 0,9 GB en safetensors y el modelo tiene 439.447.808 parametros (aproximadamente 0,9 GB en fp16/bf16), a lo que hay que sumar la memoria del modelo objetivo TML-d24-varloop-research y las caracteristicas de cinco capas por bucle.
- GPU recomendadas: H100 NVL es la plataforma donde se midieron los resultados (concurrencia 1, greedy, R = 3). No se documentan mediciones en A100, RTX 4090 ni otras GPU.
- Capacidad en consumer GPU: no disponible; depende del modelo objetivo y de la implementacion 2DSD, no solo del drafter.
- Opciones de despliegue: repositorio SqueezeAILab/2DSD (script scripts/generate.py con --model inkling-2-mini-varloop y --drafter). El modelo MTP y la linea base autoregresiva se ejecutan en el motor vLLM oficial de Inkling 2; no se documenta soporte de este drafter en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: ventana de 197,6 a 331,4 tokens/s segun tarea y numero de bucles en H100 NVL; speedup medio de 3,00x (R = 3), 3,42x (R = 4) y 3,28x (R = 5) frente a autoregresivo.

## Comparativa con modelos similares

| Modelo | Parametros | Bucle / contexto | Rendimiento (media tok/s, R = 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash drafter (este) | 439.447.808 | R = 3, 4 y 5 con el mismo borrador; k = 8 | 277,6 (3,00x) | Apache 2.0 | Hugging Face + repo 2DSD |
| MTP incluido en Inkling 2 | no disponible | solo R = 3 | 256,1 (2,77x) | Apache 2.0 (segun objetivo) | motor vLLM oficial |
| Decodificacion autoregresiva (objetivo) | no disponible | R = 3, 4 y 5 | 92,4 (R = 3); 73,0 (R = 4); 60,3 (R = 5) | Apache 2.0 (objetivo) | motor vLLM oficial |
| Otros drafters especulativos genericos | no disponible | no orientados a modelos de bucle | no disponible | no disponible | no disponible |

No se han documentado comparativas con drafters especulativos externos al proyecto 2DSD en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador dentro del pipeline 2DSD con el objetivo TML-d24-varloop-research; no genera texto valido por si solo.
- Precision ligeramente inferior a MTP en R = 3 (78,2% frente a 79,7%) segun la tabla de precision publicada, atribuida a diferencias en las rutas de kernels de GPU; tambien rinde peor que MTP en GPQA-Diamond (226,4 frente a 240,2 tok/s).
- Dependencia fuerte del modelo objetivo: reutiliza sus embeddings, cabeza LM y caracteristicas de cinco capas concretas (2, 7, 12, 17 y 22 de 24); no es portable a otras arquitecturas sin reentrenamiento.
- Solo se han documentado evaluaciones con decodificacion greedy y concurrencia 1 en H100 NVL; el rendimiento con lotes grandes, concurrencia alta o cuantizacion no esta medido.
- Longitud de contexto e idiomas soportados no disponibles: cualquier limite proviene del modelo objetivo y de la implementacion, no del drafter.
- Riesgo de alucinacion: no se documenta un analisis especifico; al preservar la verificacion con el ultimo bucle, la distribucion de salida es la del objetivo, pero no se han publicado tasas de error detalladas por dominio.
- Licencia Apache 2.0 permite uso comercial del drafter, pero el uso en produccion esta condicionado por la licencia y los terminos del modelo objetivo (tambien Apache 2.0 segun la model card). El repositorio no incluye pesos del objetivo.
- El MTP oficial solo soporta R = 3, mientras que este borrador si cubre R = 4 y R = 5; no obstante, no se ha verificado su comportamiento para otros valores de R distintos de 3, 4 y 5.
- Repositorio con 0 likes y 95 descargas: modelo de investigacion, sin garantia de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Paper (PDF): https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- arXiv: https://arxiv.org/abs/2612.35772
