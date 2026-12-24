# Axyndra-Research/Axyndra-4B-R1

## Resumen

Axyndra-4B-R1 es un modelo de razonamiento de 4.022 millones de parámetros desarrollado por Axyndra-Research, obtenido mediante ajuste fino del modelo base Qwen/Qwen3-4B. Está orientado a tareas de razonamiento matemático, generación de código y conversación, con modo de pensamiento activable. El modelo se entrenó íntegramente en hardware de consumo y se distribuye con pesos completos en formato safetensors.

La propuesta técnica se apoya en un proceso de entrenamiento en dos fases: primero, un ajuste supervisado sobre 4.800 trazas concisas de DeepSeek-R1, filtradas con un proceso estricto de decontaminación de 13-gramas; después, 120 actualizaciones de RLVR con DAPO/GRPO y un esquema de presupuesto de pensamiento adaptativo. El objetivo declarado es eliminar el problema de «sobrepensamiento» (*overthinking*) en presupuestos de contexto moderados.

Es relevante porque el modelo declara resultados competitivos frente a un modelo tres veces y media mayor (Qwen/Qwen3-14B) en las pruebas de validación ejecutadas por el autor, con un 35,8 % menos de tokens generados, manteniéndose dentro de un rango de parámetros adecuado para GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks se ejecutan con presupuestos de 512, 2.048, 4.096 y 8.192 tokens) |
| Tipos de cuantizacion | No se publican cuantizaciones precalculadas; se indica compatibilidad con llama.cpp y conversion a GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, sin envoltorios LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se ajusta en dos etapas. La primera es un ajuste supervisado sobre 4.800 trazas concisas de DeepSeek-R1, depuradas mediante un filtro de 13-gramas estricto que elimina solapamiento con conjuntos de evaluación. La segunda etapa consiste en 120 actualizaciones de aprendizaje por refuerzo con recompensas verificables (RLVR), empleando los algoritmos DAPO y GRPO junto con un mecanismo de «presupuesto de pensamiento adaptativo» que ajusta la longitud del razonamiento en función del problema.

El entrenamiento se completó en hardware de consumo, sin gasto en infraestructura cloud (según declara el autor). El modelo genera etiquetas think al razonar y, en la evaluación, las respuestas se extraen únicamente con posterioridad al cierre de la etiqueta think: las respuestas atrapadas dentro de bloques think no cerrados contabilizan como incorrectas.

No se han publicado datos sobre la composición exacta del corpus fuera de los conjuntos de datos indicados (nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático de competición con modo de pensamiento activable (`enable_thinking=True`), recomendado con 4.096 tokens para uso general y 8.192 tokens para problemas de olimpíada.
- Capacidades de código, medidas por el autor en suites de MBPP y HumanEval.
- Razonamiento en múltiples pasos (multi-step reasoning) mediante los bloques think.
- Soporte de function calling y de agentes: no se declara explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la metadato de idioma del repositorio.
- Compatible con transformers, vLLM, SGLang y conversión a llama.cpp.

## Casos de uso

- **Tutoría matemática paso a paso**: el modelo puede explicar y resolver problemas mostrando su razonamiento dentro de las etiquetas think y devolviendo una respuesta cerrada después; es adecuado para entornos educativos con presupuesto de 4.096-8.192 tokens.
- **Resolución de problemas de competición**: con el presupuesto de 8.192 tokens el modelo declara un 86,2 % en MATH-500 y un 77,5 % en AMC 2023, lo que lo hace utilizable en bancos de problemas o entrenamiento para olimpiadas.
- **Asistente de programación con razonamiento**: genera soluciones de código verificables (evalúado en MBPP y HumanEval por el autor) y puede razonar antes de responder sobre la estrategia de implementación.
- **Generación de cadenas de razonamiento sintéticas**: las trazas think generadas pueden usarse para destilar razonamiento en modelos menores o para construir conjuntos de entrenamiento con verificador.
- **Pipelines de resolución aritmética de empresa**: tareas como cálculo de precios, amortizaciones o verificaciones numéricas pueden resolverse con el modo de pensamiento y con un límite de tokens bajo para controlar la latencia.
- **Despliegue en un PC con GPU de consumo**: el tamaño de 4B en BF16 cabe en tarjetas de 16-24 GB y admite valoración local sin servicio cloud, relevante para investigadores con presupuestos limitados.
- **Evaluación comparativa de métodos RLVR**: el modelo y el código asociado (axyndra-path-b v1.0.0) sirven para reproducir experimentos de DAPO/GRPO y presupuesto de pensamiento adaptativo.

## Benchmarks y rendimiento

Datos declarados por el autor (vLLM v0.27.1, decodificación greedy, extracción estricta tras la etiqueta think):

### Matriz de confirmación (n=600 por presupuesto)

| Modelo | Presupuesto | MATH-500 (500) | Tokens / Truncados | AIME 2025 (30) | AIME 2024 (30) | AMC 2023 (40) | Olimpiada total /100 | WT2 PPL (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | 4096 | 276 (55,2 %) | 3102 / 209 | 0 (0,0 %) | 0 (0,0 %) | 13 (32,5 %) | 13 | 25,53 |
| **Axyndra-4B-R1** | 4096 | **386 (77,2 %)** | **2187 / 91** | **5 (16,7 %)** | **5 (16,7 %)** | **23 (57,5 %)** | **33** | **19,82** |
| Base Qwen3-14B (referencia) | 4096 | 298 (59,6 %) | 3016 / 188 | 0 (0,0 %) | 1 (3,3 %) | 14 (35,0 %) | 15 | 15,70 |
| Base Qwen3-4B | 8192 | 395 (79,0 %) | 4156 / 83 | 5 (16,7 %) | 7 (23,3 %) | 25 (62,5 %) | 37 | 25,53 |
| **Axyndra-4B-R1** | 8192 | **431 (86,2 %)** | **2670 / 39** | **12 (40,0 %)** | **15 (50,0 %)** | **31 (77,5 %)** | **58** | **19,82** |
| Base Qwen3-14B (referencia) | 8192 | 412 (82,4 %) | 3940 / 66 | 7 (23,3 %) | 11 (36,7 %) | 25 (62,5 %) | 43 | 15,70 |

### Suites de regresión y presupuesto ajustado

| Modelo | Variante | MATH L3–5 (30) | AIME24 (30) | AMC23 (40) | GSM8K (50) | MBPP (25) | HumanEval (35) |
|---|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | nothink_512 | 11 | 0 | 5 | 49 | 18 | 30 |
| **Axyndra-4B-R1** | nothink_512 | 10 | 1 | 5 | 47 | 17 | 30 |
| Base Qwen3-4B | think_2048 | 3 | 0 | 2 | 42 (1201 t) | 15 | 20 |
| **Axyndra-4B-R1** | think_2048 | **13** | 0 | **9** | **48 (670 t)** | **20** | **28** |

Resumen de mejoras declaradas: +22,0 pp en MATH-500 a 4.096 tokens; 2,4× en AIME 2025 a 8.192 tokens; 2,1× en AIME 2024 a 8.192 tokens; −35,8 % de tokens en MATH-500 a 8.192 tokens; −22,4 % de perplejidad en WikiText-2. No hay resultados de benchmarks independientes.

## Requisitos de hardware

- Pesos completos en BF16 de aproximadamente 8,1 GB, según el tamaño del repositorio; en la práctica se requiere VRAM adicional para la ventana de contexto y la caché KV.
- En cuantización de 8 bits o 4 bits (mediante conversión GGUF a llama.cpp), el modelo cabe en GPUs de consumo de 8-12 GB.
- GPU recomendadas por el autor: hardware de consumo (entrenamiento completado sin cloud); no se detallan modelos concretos. Para inferencia con ventanas de 8.192 tokens se recomienda al menos 16-24 GB.
- Opciones de despliegue declaradas: transformers, vLLM, SGLang y llama.cpp (mediante conversión).
- Latencia y throughput: el autor señala una reducción del 35,8 % en tokens generados a 8.192 tokens (2.670 frente a 4.156 tokens de media en MATH-500), lo que implica una respuesta más rápida; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Axyndra-4B-R1 | 4,02 B | No disponible (pruebas a 512-8.192 tokens) | Apache 2.0 | Hugging Face | MATH-500 86,2 % (8192), AIME 2025 40,0 % |
| Qwen/Qwen3-4B (base) | 4 B | No disponible en esta ficha | Apache 2.0 | Hugging Face | MATH-500 79,0 % (8192), AIME 2025 16,7 % |
| Qwen/Qwen3-14B | 14 B | No disponible en esta ficha | Apache 2.0 | Hugging Face | MATH-500 82,4 % (8192), AIME 2025 23,3 % |

El autor compara únicamente con Qwen3-4B y Qwen3-14B; no se han publicado comparativas con otros modelos de razonamiento de 4B.

## Limitaciones y advertencias

- Solo se declara soporte del inglés; el rendimiento en otros idiomas (incluido el español) no está evaluado.
- Todos los benchmarks son datos autodeclarados por el autor, sin verificación externa; debe validarse de forma independiente antes de uso en producción.
- El estreno tiene 0 descargas y 0 likes en el Hub y se creó el 24 de diciembre de 2026; no existe todavía validación de la comunidad.
- Los resultados dependen del modo de pensamiento: en `nothink_512` el modelo es ligeramente peor que la base (MATH L3–5 10 frente a 11, GSM8K 47 frente a 49).
- El texto de la model card no permite confirmar el límite de contexto máximo; los experimentos se degradan con presupuestos reducidos, lo que sugiere un «precio» de tokens en modo think.
- Riesgo de alucinación y de errores en razonamientos matemáticos complejos no evaluado fuera de las suites del autor; AIME 2025 sigue en un 40 % a 8.192 tokens.
- Licencia Apache 2.0 con pie de modelo derivado de Qwen/Qwen3-4B; conviene verificar las condiciones y avisos de la licencia del modelo base.
- Puede requerir configuraciones específicas (extracción estricta después de la etiqueta think) para obtener los resultados publicados; el comportamiento por defecto puede incluir cadenas de pensamiento no cerradas.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25585237
- Repositorio de código: https://github.com/Axyndra-Research/axyndra-path-b
- Todos los modelos Path B: https://huggingface.co/Axyndra-Research
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
