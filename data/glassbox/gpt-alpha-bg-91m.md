# glassbox/gpt-alpha-bg-91m

## Resumen
gpt-alpha-bg-91m es un modelo de lenguaje GPT de 91,26 millones de parámetros entrenado desde cero sobre texto en búlgaro por el desarrollador glassbox. Su propósito no es generar texto ni responder instrucciones, sino puntuar fluidez: compara dos frases en búlgaro y decide cuál es más natural calculando la perplejidad de cada una, de forma completamente offline sobre CPU.

El modelo se publica bajo licencia MIT, con pesos en safetensors y en formato PyTorch, y está pensado como herramienta de filtrado y ordenación de salidas de OCR, reconocimiento de voz o traducción automática. Su interés radica en que, pese a su tamaño reducido (28 y 47 veces menor que los BgGPT de INSAIT), consigue una precisión de preferencia por pares superior en la tarea concreta de juicio de fluidez.

La longitud de contexto es muy limitada (256 tokens), no es compatible con la librería `transformers` y no dispone de ajuste por instrucciones, por lo que su uso está restringido a un pipeline de puntuación muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (decoder-only transformer) entrenado desde cero |
| Parametros totales | 91.263.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors y state dict de PyTorch (.pt) |

## Arquitectura y entrenamiento
Se trata de un transformer decoder-only de la familia GPT, con vocabulario de 8192 tokens y dimensión de embedding de 768 (la matriz `token_embedding_table.weight` tiene forma `[8192, 768]`). La cabeza de salida del modelo de lenguaje está atada (tied) a la matriz de embedding y se almacena una sola vez bajo el nombre de esta. El checkpoint se distribuye con su propio `config.json` y no es compatible con `transformers`; el código de carga (`load()` en `model.py`) devuelve un `torch.nn.Module` convencional.

El entrenamiento se realizó desde cero sobre el corpus `hasankursun/bulgarian-corpus-33b`, según declara el autor. No se especifican en la información disponible el número total de tokens vistos, la composición detallada del dataset ni si hubo fases de RLHF o DPO; el hecho de que el modelo no siga instrucciones sugiere que no se aplicó ajuste por instrucciones. La pérdida de validación reportada es 2,6689, valor comparable solo entre modelos que comparten el mismo tokenizador. El autor advierte que parte del texto de evaluación empleado en la comparativa de modelado de lenguaje estaba presente en los datos de entrenamiento (26 de 760 frases procedían de un shard de Wikipedia y 132 de 773 mostraban solapamiento parcial con shards de web-crawl), por lo que su puntuación en ese conjunto no es directamente comparable.

## Capacidades
- Puntuación de fluidez por perplejidad: compara dos frases en búlgaro y determina cuál es más fluida.
- Modelado de lenguaje en búlgaro: calcula pérdida y bits por carácter (bpc) sobre texto.
- Funcionamiento offline sobre CPU, sin dependencias de servicios externos.
- Ejecución con solo PyTorch (el repositorio `bg-eval` usa únicamente torch).
- No sigue instrucciones, no genera texto arbitrario de forma fiable y no responde preguntas.
- Sin soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Ventana de contexto de 256 tokens, insuficiente para documentos largos.
- No es un detector de alfabeto ni de texto basura: el búlgaro romanizado puede puntuar mejor que el cirílico natural.

## Casos de uso
- Filtrado de salidas de OCR: el modelo puntúa pares de frases candidatas y permite descartar transcripciones corruptas eligiendo la variante con menor perplejidad, operando en CPU sin coste de GPU.
- Selección de hipótesis en reconocimiento de voz: entre varias transcripciones candidatas de un mismo audio, se ordena por fluidez para quedarse con la más natural, aprovechando que el modelo solo necesita ventanas de 256 tokens.
- Ordenación de traducciones automáticas: dado un texto original y varias traducciones al búlgaro, el modelo compara las hipótesis y señala la más fluida, lo que resulta útil como re-ranker en pipelines de traducción.
- Detección de texto generado o garbled en búlgaro: el autor indica explícitamente este uso para marcar texto sin sentido o generado por bots, comparando la frase sospechosa con una alternativa de referencia.
- Evaluación interna de modelos de lenguaje en búlgaro: permite medir bpc y preferencia de fluidez sobre conjuntos propios, como hace el autor con los modelos BgGPT, en un entorno reproducible y sin GPU.
- Control de calidad en corpus de entrenamiento: filtrar pares de frases extraídas de web-crawl o de libros para eliminar las variantes menos naturales antes de incorporarlas a un dataset.
- Detección de errores gramaticales o de ortografía: con pares errónea/corregida, el modelo acierta cuál es la correcta en el 92,3 % de 26 pares curados y en el 100 % de 200 pares aleatorios.

## Benchmarks y rendimiento
Los resultados que siguen son los declarados por el autor en el model-index y en la model card; ninguno está verificado de forma independiente.

| Tarea / dataset | Métrica | Valor |
|---|---|---|
| thebogko/bulgarian-grammar-mistakes | paired preference accuracy | 92,3 |
| thebogko/bulgarian-grammar-mistakes | AUC | 0,77 |
| EXAMS (bg, zero-shot) | accuracy | 27,85 |

Comparativa de juicio de fluidez frente a BgGPT (mismo texto de evaluación, ventanas de 256 tokens, misma función de puntuación, mismo dispositivo):

| Modelo | Parámetros | Bits por carácter (~49,5k caracteres) | Preferencia de fluidez (2000 pares) |
|---|---|---|---|
| gpt-alpha-bg-91m | 91,26M | 1,3041 | 0,9305 |
| BgGPT-Gemma-2-2.6B-IT | 2,61B | 1,1600 | 0,9175 |
| BgGPT-Gemma-3-4B-IT | 4,30B | 1,1683 | 0,846 |

Prueba exacta de McNemar sobre los 2000 pares:

| Oponente | Solo este modelo | Solo el oponente | Discordantes | p |
|---|---|---|---|---|
| Gemma-2-2.6B | 79 | 53 | 132 | 0,0292 |
| Gemma-3-4B | 225 | 56 | 281 | ≈0 |

El autor señala que frente a Gemma-2-2.6B la ventaja es significativa a 0,05 pero no bajo corrección de Bonferroni para dos comparaciones (0,025), y que ambos oponentes son modelos instruct, lo que puede descalibrar la verosimilitud de texto crudo. Tampoco se probaron modelos BgGPT más grandes (hasta Gemma-3-27B).

Comparativa frente a jueces LLM en pares de error/corrección de `thebogko/bulgarian-grammar-mistakes` y `thebogko/bulgarian-spelling-mistakes` (11 tipos de error):

| Juez | 26 pares curados | 200 pares aleatorios |
|---|---|---|
| gpt-alpha-bg-91m (91,26M), perplejidad | 92,3 % (81–100), AUC 0,77 | 100,0 % (98,2–100), AUC 0,85 |
| Gemini (gemini-3.5-flash), independiente | 88,5 % (77–100), AUC 0,85 | 98,0 % (96,3–99,5), AUC 0,94 |
| qwen2.5:3b, independiente | 65,4 % (56–75), AUC 0,63 | 69,2 % (65,5–73,0), AUC 0,65 |

En los 26 pares curados el modelo acierta 24 (p < 0,0001). Los intervalos de confianza se solapan con los de Gemini: este modelo lidera en precisión por pares y Gemini en AUC. El conjunto de 200 pares aleatorios es más fácil (frases de hasta 120 caracteres).

Modelado de lenguaje (bits por carácter sobre texto reservado):

| Modelo | Parámetros | Corpus | bpc |
|---|---|---|---|
| Hermano de corpus mixto | 29,37M | mixto, 672M tokens | 1,9339 |
| Modelo anterior de la era de libros | 29,36M | ficción | 2,1304 |

El propio modelo no aparece en esa tabla porque parte del texto de evaluación estaba en sus datos de entrenamiento.

## Requisitos de hardware
- Inferencia en CPU: el autor declara explícitamente que el modelo funciona offline en CPU para puntuar pares de frases; con 91,26M de parámetros, el checkpoint se maneja sin problemas en memoria de sistema.
- VRAM estimada: no disponible de forma explícita; por el tamaño (91,26M de parámetros en precisión típica de 2 bytes) la huella de pesos ronda los cientos de megabytes, muy por debajo de cualquier GPU de consumo.
- Cabe en cualquier GPU consumer, incluidas RTX 3060, RTX 4060 y RTX 4090, y también en portátiles sin GPU dedicada.
- No se recomienda emplear frameworks como vLLM, TGI o llama.cpp: el modelo no es compatible con `transformers` y se distribuye con su propio cargador (`bg-eval`, solo torch) y como safetensors cargable con `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fluidez (2000 pares) | bpc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gpt-alpha-bg-91m | 91,26M | 256 tokens | 0,9305 | 1,3041 | MIT | safetensors y PyTorch |
| BgGPT-Gemma-2-2.6B-IT | 2,61B | no disponible | 0,9175 | 1,1600 | no disponible | Hugging Face (INSAIT) |
| BgGPT-Gemma-3-4B-IT | 4,30B | no disponible | 0,8460 | 1,1683 | no disponible | Hugging Face (INSAIT) |

Respecto a los dos BgGPT, este modelo es entre 28 y 47 veces más pequeño, pierde en modelado de lenguaje general (0,144 bpc frente al mejor de los dos) pero gana en preferencia de fluidez por pares, con significancia estadística a 0,05 frente a Gemma-2-2.6B y prácticamente nula frente a Gemma-3-4B.

## Limitaciones y advertencias
- Solo ordena texto: no escribe, no corrige y no genera respuestas fiables.
- No sigue instrucciones y carece de conocimiento factual utilizable; la precisión de 27,85 % en EXAMS (zero-shot) refleja esta limitación.
- Ventana de contexto de 256 tokens, muy corta: no admite análisis de documentos largos ni conversaciones multi-turno.
- Riesgo de alucinación en generación libre: al no estar ajustado por instrucciones, sus continuaciones no deben tratarse como factuales.
- El búlgaro romanizado puede obtener mejores puntuaciones que el cirílico natural, por lo que no sirve como detector de alfabeto ni de texto corrupto por sí solo.
- Sesgos derivados del corpus de entrenamiento: no se detalla su composición, lo que dificulta evaluar el sesgo de dominio ni el efecto de la contaminación por web-crawl.
- Parte del texto de evaluación del que se extraen referencias estaba presente en los datos de entrenamiento, lo que invalida comparaciones directas de modelado de lenguaje sobre ese conjunto.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo no es compatible con `transformers`, lo que obliga a integrar el cargador propio o a gestionar safetensors manualmente.
- Los resultados publicados no están verificados de forma independiente y el autor reconoce que la ventaja frente a BgGPT-Gemma-2-2.6B no sobrevive a una corrección de Bonferroni.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-91m
- Repositorio de código y evaluación: https://github.com/iksnerd/bg-eval
- Dataset del corpus: https://huggingface.co/datasets/hasankursun/bulgarian-corpus-33b
- Dataset de errores gramaticales: https://huggingface.co/datasets/thebogko/bulgarian-grammar-mistakes
- Dataset de errores ortográficos: https://huggingface.co/datasets/thebogko/bulgarian-spelling-mistakes
- Dataset EXAMS: https://huggingface.co/datasets/mhardalov/exams
- Modelos BgGPT de INSAIT: https://huggingface.co/INSAIT-Institute
