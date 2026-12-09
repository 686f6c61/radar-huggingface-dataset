# manoj07ar/LogicLoRA-Qwen3-4B

## Resumen

LogicLoRA-Qwen3-4B es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen/Qwen3-4B de Alibaba, desarrollado por el autor independiente manoj07ar. El adaptador especializa el modelo en la resolución de puzles de rejilla lógica, conocidos como puzles "zebra", donde hay que deducir la asignación de valores entre varias categorías a partir de un conjunto de pistas relacionales. No es un modelo generalista, sino un ajuste fino estrecho orientado a una única tarea de razonamiento deductivo.

El problema que aborda es concreto: el Qwen3-4B sin ajustar apenas resuelve estos puzles de forma completa (2,67 % de acierto total en un conjunto de test sellado de 300 puzles), mientras que con el adaptador la tasa sube al 22,33 %, y la precisión por celda pasa del 3,44 % al 57,23 %. La mejora se concentra en rejillas pequenas (3x3 y 4x4), con rendimiento casi nulo en 6x6 y en el nivel "hard".

El modelo base tiene 4.022.468.096 parámetros y el adaptador se distribuye tanto en formato PEFT (safetensors) como fusionado y cuantizado a Q8_0 en GGUF para llama.cpp. La licencia es Apache 2.0 y el único idioma declarado es el inglés. Es relevante ahora como ejemplo de ajuste fino barato (unas 28 GPU-horas en T4) con datos generados y verificados por solver, y por su enfoque iterativo de cuatro rondas con validación sobre un test sellado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=16, alpha=32) sobre proyecciones q/k/v/o/gate/up/down |
| Parametros totales | 4.022.468.096 (modelo base); el adaptador LoRA se suma sobre esta base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso maximo 1.536 tokens y la evaluacion un tope de 1.024 tokens de generacion) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; GGUF Q8_0 publicado; el adaptador PEFT en safetensors (float16 en la fusion) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (logiclora-qwen3-4b-round4-q8_0.gguf) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only denso de 4.022 millones de parámetros. El ajuste se realizó con QLoRA de 4 bits, con LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones de atención (q, k, v, o) y de MLP (gate, up, down). El optimizador fue con tasa de aprendizaje 2e-4 y schedule coseno, 3 épocas, batch efectivo de 16 y longitud máxima de 1.536 tokens. El modelo se entrena y evalúa en modo no-thinking de Qwen3 (enable_thinking=False).

Los datos consisten en 8.012 filas, donde cada puzle es generado y demostrado único por un solver exacto de restricciones, y cada traza paso a paso está verificada por el solver. El entrenamiento se organizó en cuatro rondas iterativas: cada ronda añadió correcciones verificadas para los puzles que el modelo anterior fallaba, y una ronda solo se conservaba si superaba a la mejor anterior en el conjunto de test sellado. El cómputo total fue de aproximadamente 28 GPU-horas en NVIDIA T4. El conjunto de test sellado (300 puzles) nunca se usó para entrenamiento y su hash SHA-256 está publicado.

## Capacidades

- Resolución de puzles de rejilla lógica ("zebra") con razonamiento paso a paso y bloque final de respuesta en formato `ANSWER` / `House N: ...`.
- Razonamiento deductivo encadenado sobre restricciones relacionales (izquierda de, junto a, mismo valor, etc.).
- Generación de trazas de razonamiento línea a línea antes de la respuesta final.
- Modo no-thinking de Qwen3 forzado en entrenamiento y evaluación (etiquetas think vacías en la plantilla).
- Formato conversacional de un solo turno de usuario.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Generación de soluciones para puzles zebra en aplicaciones educativas o de ocio: el modelo produce la traza de deducción y la respuesta estructurada, útil para explicar el razonamiento al usuario.
- Validación automática de puzles generados: dado un puzle en el formato entrenado, el modelo puede intentar resolverlo y servir como comprobación complementaria al solver exacto en rejillas de 3x3 y 4x4.
- Banco de pruebas de razonamiento deductivo: sirve para comparar estrategias de prompting o de decodificación sobre una tarea acotada y con métricas claras (puzle resuelto y precisión por celda).
- Prototipado de asistentes de lógica en inglés: al ser un adaptador ligero sobre un base de 4B, se puede desplegar en entornos con recursos limitados para demos interactivas de puzles.
- Investigación sobre ajuste fino con datos verificados por solver: el adaptador y su pipeline (generador, solver, correcciones iterativas) son un caso reproducible para estudiar la calidad de los datos sintéticos.
- Evaluación de cuantización: el GGUF Q8_0 permite medir el impacto de la cuantización en una tarea de razonamiento estricta donde el acierto exige que todas las celdas sean correctas.
- Filtrado o clasificación de respuestas: integrado en un pipeline, puede generar una solución candidata que luego se valide con el solver exacto antes de aceptarse.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test sellado de 300 puzles con decodificación greedy (60 puzles por nivel). "Puzzle %" indica que todas las celdas son correctas; "cell %" es la precisión por celda.

| Nivel | Qwen3-4B base, puzzle % | LogicLoRA, puzzle % |
|---|---|---|
| 3x3 | 13,33 | 73,33 |
| 4x4 | 0,0 | 26,67 |
| 5x5 | 0,0 | 10,0 |
| 6x6 | 0,0 | 1,67 |
| hard | 0,0 | 0,0 |
| Todos | 2,67 | 22,33 |

Precisión global por celda: 3,44 % (base) frente a 57,23 % (LogicLoRA). El modelo base alcanzó el límite de 1.024 tokens en 289 de los 300 puzles, lo que explica la mayor parte de sus fallos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El modelo base en float16 ocupa aproximadamente 8 GB de pesos; con el adaptador PEFT fusionado en float16, el total ronda los 8 GB.
- El GGUF Q8_0 publicado ocupa del orden de 4,3 GB (tamaño del repo 4,4 GB), por lo que cabe en GPUs de consumo con 8 GB o más de VRAM.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 3060/4060 con 8-12 GB, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, con el GGUF Q8_0 en tarjetas de 8 GB o más; en float16 conviene 12 GB o más para dejar margen al contexto.
- Opciones de despliegue: Transformers + PEFT, llama.cpp (con el GGUF Q8_0), y por extensión servidores compatibles con GGUF como Ollama o llama-server; no se documenta soporte específico de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento consumió unas 28 GPU-horas en T4 para todo el proyecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogicLoRA-Qwen3-4B | 4.022 M (base) + adaptador LoRA | No disponible | Puzles zebra (adaptador especializado) | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| Qwen/Qwen3-4B | 4.022 M | No disponible en la informacion | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas de razonamiento de ~4B | No disponible | No disponible | Generalista | No disponible | No disponible |

La comparación más directa y con datos es contra el propio Qwen3-4B base, que sirve como referencia: 2,67 % frente a 22,33 % de puzles resueltos. No se dispone de datos de otros adaptadores o modelos especializados en puzles zebra para una comparación cuantitativa.

## Limitaciones y advertencias

- Rejillas grandes: en 6x6 el acierto es del 1,67 % y en el nivel "hard" del 0 %. Resolver estos casos exige una cadena de deducción larga y sin errores en una sola pasada.
- Formato de prompt estricto: el modelo se entrenó y evaluó solo con el formato documentado; otras formulaciones pueden funcionar peor.
- Tarea estrecha: es un solucionador de puzles, no una mejora general del razonamiento del modelo base.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación: en puzles no resueltos puede generar una respuesta con formato correcto pero celdas incorrectas; conviene validar con el solver exacto.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen3-4B hereda los del modelo base, no evaluados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen3-4B, cuyos términos deben respetarse por separado.
- Despliegue en llama.cpp: requiere pasar el texto de chat no-thinking completamente formateado como prompt crudo para que la plantilla coincida con el entrenamiento; un formateo distinto degrada los resultados.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manoj07ar/LogicLoRA-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del proyecto (código, generador, solver y RESULTS.md): https://github.com/Manoj7ar/LogicLoRA
