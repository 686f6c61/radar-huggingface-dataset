# DreamStarPaint/QCL-Loop

## Resumen

QCL-Loop (Question-Conditioned Linked-Weight Looped Transformer) es una modificación de arquitectura Transformer desarrollada por el usuario DreamStarPaint, publicada en Hugging Face y ModelScope. El modelo aborda un problema concreto de eficiencia estructural: comprimir los pesos de cada grupo funcional en una base de bajo rango compartida más un diccionario de prototipos, reutilizar esa base a lo largo de cuatro iteraciones de bucle y permitir que el propio modelo recombine los prototipos de forma adaptativa en cada iteración sin reglas escritas a mano.

La tarea evaluada es la generación de poesía clásica china en forma de verso regulado (七律, 7 caracteres por verso y 8 versos) condicionada por etiquetas temáticas discretas de una taxonomía de 100 etiquetas. El corpus de entrenamiento consta de 362.012 secuencias con un vocabulario de 8.016 tokens y longitud de secuencia de 65. El autor publica explícitamente un resultado negativo: la compresión de pesos cuesta más de lo que ahorra en esta tarea y a esta escala.

El repositorio ocupa 0,1 GB y no presenta descargas ni likes en el momento de la consulta. La model card está incompleta en la información proporcionada (se corta en la sección de datos), por lo que varios datos técnicos y de rendimiento no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle global de 4 iteraciones, agregación de pesos en base de bajo rango compartida y diccionario de prototipos, y modulador aprendido de re-mezcla por iteración |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencias de entrenamiento de 65 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino clásico (tarea de poesía china); no se detallan otros idiomas |
| Licencia | Apache 2.0 (según badge de la model card) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres capas que el autor presenta como indivisibles: agregación de pesos (cada matriz de proyección se factoriza en una base de bajo rango compartida `U_g`/`V_g` más `K` prototipos compartidos `d_k`, sin materializar nunca la matriz completa), bucle global (la base agregada se reutiliza en 4 iteraciones secuenciales, cada una con un peso efectivo distinto) y re-mezcla aprendida (un modulador pequeño calcula coeficientes de mezcla `π` a partir del resumen del problema y del índice de iteración). El autor argumenta que cada capa por separado es insuficiente: la agregación sola congela los pesos, el bucle solo hace idénticas las iteraciones y la re-mezcla sin agregación equivale a un Transformer estándar con más parámetros.

El entrenamiento se realizó sobre el corpus `chinese-poetry/chinese-poetry`: 413.356 registros brutos, 362.012 secuencias de entrenamiento, 200 secuencias de validación, vocabulario de 8.016 tokens, longitud de secuencia de 65 y semilla de partición 20261129. El formato de secuencia sitúa el span de etiquetas al principio (`<d> etiquetas <e> <t> título <p> cuerpo <eos>`). No se detallan en la información disponible el número de tokens totales, la composición exacta del dataset ni si hubo RLHF o DPO. La model card menciona fórmulas y una sección de "π implícito", pero su contenido no está incluido en la información proporcionada.

## Capacidades

- Generación de texto en chino clásico con restricciones métricas: patrón tonal, esquema de rima, paralelismo de pareados y tema solicitado.
- Condicionamiento por etiquetas temáticas discretas de una taxonomía de 100 etiquetas.
- Generación de título y cuerpo de poema en formato de verso regulado (七律).
- Re-mezcla adaptativa de pesos por iteración mediante un modulador aprendido.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del chino clásico.

## Casos de uso

- Generación de poesía china regulada con tema controlado: el modelo recibe etiquetas temáticas y produce título y cuerpo que respetan patrón tonal y rima, útil en aplicaciones educativas o creativas de poesía clásica.
- Investigación en arquitecturas eficientes: el diseño de agregación de pesos con bucle y re-mezcla adaptativa sirve como referencia reproducible para estudiar el compromiso entre compresión de parámetros y calidad generativa.
- Estudio de resultados negativos en compresión de modelos: el autor publica explícitamente que la compresión cuesta más de lo que ahorra a esta escala, lo que convierte el modelo en un caso de estudio metodológico para investigadores.
- Prototipado de generación condicionada por etiquetas: el formato de secuencia con etiquetas al frente permite experimentar con condicionamiento temático discreto en tareas creativas restringidas.
- Benchmark comparativo entre cinco arquitecturas: el proyecto compara QCL-Loop con otras cuatro arquitecturas bajo un mismo protocolo, por lo que el modelo sirve como entrada en estudios comparativos de arquitecturas.
- Demostración interactiva: la model card enlaza un Studio con demo en vivo en ModelScope, útil para evaluación cualitativa rápida sin despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona secciones de evaluación y comparación con otros cuatro modelos, pero los datos concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el número de parámetros no está en la información proporcionada; el repositorio ocupa 0,1 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card indica que el proyecto compara QCL-Loop con otras cuatro arquitecturas bajo un mismo protocolo en generación de poesía china, pero los nombres y resultados de esos modelos no están en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QCL-Loop | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face y ModelScope |
| Alternativas del proyecto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara un resultado negativo: la compresión de pesos cuesta más de lo que ahorra en esta tarea y a esta escala.
- Dominio muy restringido: el modelo está entrenado exclusivamente para generación de poesía china regulada; no se documenta su comportamiento fuera de ese dominio.
- Vocabulario y longitud de secuencia limitados: 8.016 tokens y 65 tokens de longitud, lo que restringe su uso a tareas muy acotadas.
- La model card está incompleta en la información disponible (se corta en la sección de datos), por lo que faltan detalles de arquitectura, entrenamiento y evaluación.
- Licencia Apache 2.0 según el badge, pero el campo de licencia en Hugging Face figura como no disponible; conviene verificar el archivo LICENSE antes de uso comercial.
- Sin descargas ni likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/QCL-Loop
- ModelScope: https://www.modelscope.cn/models/DreamStarPaint/QCL-Loop
- Demo en vivo (ModelScope Studio): https://modelscope.cn/studios/DreamStarPaint/QCL-Loop-demo
- Dataset del corpus: https://www.modelscope.cn/datasets/DreamStarPaint/AetherPoem-Poem-Corpus
- Dataset de secuencias pre-tokenizadas: https://www.modelscope.cn/datasets/DreamStarPaint/AetherPoem-Seq-Cache
- Corpus original: https://github.com/chinese-poetry/chinese-poetry
