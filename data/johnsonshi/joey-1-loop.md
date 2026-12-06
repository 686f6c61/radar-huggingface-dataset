# johnsonshi/Joey-1-Loop

## Resumen

Joey-1-Loop es una variante experimental del modelo de decisión Joey-1, desarrollada de forma independiente por el usuario johnsonshi a partir de los pesos de baselabs/joey-1, un modelo de 2B parámetros post-entrenado por Base Labs (Baseten) sobre Qwen3.5-2B. No se trata de un lanzamiento oficial de Base Labs ni de Baseten. La particularidad del modelo es que no genera respuestas conversacionales token a token: lee un contexto, una pregunta y una lista de opciones con nombre, y devuelve la opción ganadora junto con una probabilidad por opción.

La innovación de Joey-1-Loop es la reutilización de capas sin entrenamiento adicional: ejecuta las mismas cuatro capas intermedias congeladas (índices 8 a 11 de las 24 capas de texto de Joey-1) una segunda vez, alimentando la salida de la primera pasada directamente como entrada de la segunda, sin ninguna compuerta aprendida entre pasadas. El schedule de inferencia es 0–7 → 8–11 → 8–11 → 12–23, lo que supone 28 visitas de capa sobre 24 capas almacenadas.

El resultado reportado por el autor es un incremento de la precisión de enrutamiento en un conjunto de validación de 480 preguntas sintéticas, pasando de 365/480 (76,0%) a 412/480 (85,8%), es decir, +47 respuestas correctas con cero entrenamiento adicional. El checkpoint de pesos es byte a byte idéntico al de baselabs/joey-1; toda la diferencia reside en el runner de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (capas GatedDeltaNet con atención causal y una capa de atención completa con máscara de bloque); modelo de decisión con cabeza de puntuación por opción |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor solo valida el checkpoint en safetensors con PyTorch/CUDA) |
| Idiomas soportados | en |
| Licencia | mit-and-apache-2.0 (campo license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Joey-1, un modelo de decisión de 2B parámetros derivado de Qwen3.5-2B mediante post-entrenamiento. La arquitectura subyacente es un transformer híbrido con 24 capas de texto almacenadas (índices 0–23), en el que las capas 8–11 combinan tres capas GatedDeltaNet de atención causal preentrenada con una capa de atención completa con máscara de bloque. La salida del modelo no es texto libre, sino una puntuación de elección por cada opción nombrada que recibe en la entrada.

Joey-1-Loop no introduce ningún entrenamiento nuevo: los pesos son idénticos al checkpoint original de baselabs/joey-1. La modificación es puramente de inferencia. El runner run_joey.py divide el forward en tres tramos: un preludio (capas 0–7, una pasada), un bloque (capas 8–11, dos pasadas consecutivas donde la salida numérica de la primera entra directamente como entrada de la segunda) y una coda (capas 12–23, una pasada) seguida de la normalización y la puntuación por opción. Las compuertas internas originales de Joey-1 se mantienen intactas; no hay compuerta aprendida entre pasadas. Los tokens de prompt, posiciones, máscaras y pesos permanecen fijos, mientras que la caché de secuencia y los estados de atención, convolución corta y recurrencia se reinician en cada visita. El modelo nunca reinicia el forward completo ni reutiliza una primera respuesta.

El autor cita como inspiración el bucle entrenado de Thinking Machines' Inkling 2 Mini, pero aclara explícitamente que no replica su arquitectura ni realiza comparación de precisión con él.

## Capacidades

- Toma de decisiones sobre opciones nombradas: dado un contexto, una pregunta y un conjunto de opciones, devuelve la opción ganadora y una probabilidad por opción.
- Enrutamiento y clasificación: el caso evaluado es enrutamiento sintético (qué estación candidata alcanza un destino) y clasificación de quejas BANKING77.
- Calibración de confianza: produce probabilidades por opción, evaluadas con Brier score.
- Procesamiento de contexto textual en inglés.
- No es un modelo generativo de texto conversacional: no redacta respuestas palabra por palabra.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Enrutamiento de peticiones en pipelines internos: el modelo recibe el contexto de la petición y una lista de destinos candidatos, y devuelve la ruta ganadora con probabilidad, lo que permite umbralizar y derivar casos de baja confianza a revisión humana.
- Clasificación de tickets de soporte: evaluado sobre BANKING77 con 512 quejas de entrenamiento (478/512 correctas con el bucle activo frente a 477/512 sin él), es adecuado para triaje de categorías cerradas donde la latencia importa más que la generación de texto.
- Selección entre herramientas o APIs predefinidas: al formular las herramientas como opciones nombradas, el modelo puede actuar como selector de herramienta en un agente, aunque no se documenta soporte nativo de function calling.
- Enrutamiento de consultas en sistemas RAG: elegir qué índice o colección consultar dado el contexto de la pregunta, usando la probabilidad por opción para decidir si se consulta una sola fuente o varias.
- Decisión binaria o multiclase con calibración: tareas donde se necesita una probabilidad calibrada además de la etiqueta, como moderación o priorización, aprovechando el Brier score reportado (0,2162 con bucle frente a 0,3291 sin él).
- Investigación sobre reutilización de capas: servir como banco de pruebas reproducible para estudiar el efecto del feedback directo entre pasadas sobre pesos congelados, dado que el checkpoint es idéntico al original y solo cambia el runner.
- Selección de siguiente acción en flujos deterministas: cuando las acciones posibles están enumeradas y se requiere una elección rápida con puntuación de confianza, sin generación de lenguaje natural.

## Benchmarks y rendimiento

| Modelo / ejecución | Qué se ejecutó | Visitas de capa | Correctas de 480 | Precisión | Neto frente a una pasada con los mismos pesos |
|---|---|---:|---:|---:|---:|
| Joey-1 (una pasada, bucle off) | Las 24 capas una vez | 24 | 365 | 76,0% | Línea base |
| Joey-1 (dos ejecuciones completas, bucle off) | Las 24 capas dos veces de forma independiente; invertir las elecciones en la segunda y promediar probabilidades | 48 | 366 | 76,25% | +1 |
| Joey-1-Loop (bucle on) | Las mismas 24 capas; repetir solo 8–11 antes de una decisión | 28 | 412 | 85,8% | +47 |
| Joey-1-Compact-Loop (una pasada, bucle off) | Las 20 capas retenidas una vez | 20 | 229 | 47,7% | Línea base |
| Joey-1-Compact-Loop (bucle on) | El mismo archivo de 20 capas; repetir solo 8–11 antes de una decisión | 24 | 328 | 68,3% | +99 |

Datos adicionales reportados por el autor: repetir 8–11 corrigió 48 errores de una pasada y añadió 1 error nuevo (+9,8 puntos porcentuales; IC del 95% por grafo completo +7,1 a +12,3 puntos sobre 2000 remuestreos). Un control de orden con coste computacional comparable (Joey-1 original ejecutado dos veces, orden original e invertido, promediando probabilidades, dentro del 2% del tiempo de GPU de Joey-1-Loop) obtuvo 366/480 frente a 412/480. El Brier score bruto mejoró de 0,3291 a 0,2162, aunque la confianza en elecciones erróneas aumentó en 25 de las 67 preguntas falladas por ambos schedules. En BANKING77: 477/512 frente a 478/512. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.721.801.024 parámetros en safetensors (5,5 GB de repo), la inferencia en precisión de 16 bits requiere aproximadamente 5,5 GB solo para pesos, más estados de activación y caché.
- GPU validadas: NVIDIA A100, según la model card (evaluado en GPUs A100).
- GPU de consumo: no se documenta validación en GPUs de consumo; el runner depende de PyTorch con CUDA y no se ha probado en llama.cpp, MLX ni Ollama.
- Opciones de despliegue: únicamente el runner incluido run_joey.py con el DecisionEngine de OneJev/qev y las capas Qwen3.5 de Hugging Face Transformers sobre PyTorch. Cargar el checkpoint en transformers estándar ejecuta una sola pasada sin bucle. No validado en vLLM, SGLang, llama.cpp ni MLX.
- Latencia y throughput: no disponibles. El schedule con bucle implica 28 visitas de capa frente a 24, un incremento de cómputo de aproximadamente el 17% respecto a una pasada simple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en el conjunto de 480 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Joey-1-Loop | 2,72B | no disponible | 412/480 (85,8%) | mit-and-apache-2.0 | Hugging Face, runner propio |
| Joey-1 (base) | 2,72B | no disponible | 365/480 (76,0%) | según baselabs/joey-1 | Hugging Face |
| Joey-1-Compact-Loop | 20 capas retenidas | no disponible | 328/480 (68,3%) | mit-and-apache-2.0 | Hugging Face |
| Inkling 2 Mini (Thinking Machines) | no disponible | no disponible | no disponible (no comparado por el autor) | no disponible | Blog y explicación en Hugging Face |

La comparación con modelos generativos de propósito general no es aplicable directamente, ya que Joey-1-Loop es un modelo de decisión y no produce texto libre. No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Base Labs ni de Baseten; es una variante independiente y el autor lo declara explícitamente.
- Solo se ha validado en el runner propio con PyTorch y CUDA; no hay validación en vLLM, SGLang, llama.cpp ni MLX, lo que limita su uso en producción estándar.
- Cargar el checkpoint en transformers estándar no activa el bucle: se obtiene una sola pasada y, por tanto, el rendimiento de la línea base.
- Solo soporta inglés según la model card.
- La evaluación se basa en 480 preguntas sintéticas de enrutamiento y 512 ejemplos de BANKING77; no hay benchmarks estándar publicados.
- La confianza en elecciones erróneas aumentó en 25 de las 67 preguntas falladas por ambos schedules, lo que supone un riesgo para sistemas que umbralizan por probabilidad.
- Riesgo de alucinación no evaluado en el sentido generativo, pero el modelo puede producir elecciones incorrectas con alta confianza.
- Licencia mit-and-apache-2.0 con campo license: other; conviene revisar el archivo LICENSE del repositorio antes de uso comercial, ya que la licencia del modelo base (baselabs/joey-1) puede imponer condiciones adicionales.
- El modelo base Joey-1 deriva de Qwen3.5-2B, por lo que pueden aplicarse sesgos heredados del preentrenamiento original, no documentados en la información disponible.
- Longitud de contexto no documentada; el rendimiento con contextos largos no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnsonshi/Joey-1-Loop
- Modelo base: https://huggingface.co/baselabs/joey-1
- Checkpoint original referenciado: https://huggingface.co/baselabs/joey-1/tree/db5c2a631f2da93c4173378438d8246966e25159
- Anuncio de Inkling 2 Mini (Thinking Machines): https://thinkingmachines.ai/news/inkling-2-mini/
- Explicación de Inkling 2 Mini en Hugging Face: https://huggingface.co/blog/inkling2mini
