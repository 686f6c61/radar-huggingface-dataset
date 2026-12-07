# Andikaasaputraa/viwan-9b-q4-k-m

## Resumen

VIWAN 1 - 9B es un modelo de lenguaje denso de 9.000 millones de parámetros (8.953.803.264 exactos según los pesos en safetensors) publicado por el usuario Andikaasaputraa en Hugging Face. Se distribuye principalmente como un archivo GGUF cuantizado en Q4_K_M de 5,6 GB, orientado a inferencia local eficiente, y también está disponible a través de Ollama bajo la etiqueta `NJIR/viwan:1.0-9b`. El modelo se presenta como un asistente conversacional y de programación que responde en indonesio e inglés, con soporte de tool calling y un modo de razonamiento paso a paso.

La arquitectura declarada por el autor es un transformer denso con atención híbrida: 32 capas, de las cuales solo 8 son de atención completa y 24 son de atención lineal, lo que reduce drásticamente el coste del KV cache en contextos largos. El modelo declara una ventana de contexto de 262.144 tokens (256K) y un vocabulario de 248.320 tokens. La atención completa usa GQA con 16 cabezas de consulta y 4 de clave/valor, con dimensión de cabeza 256.

Es relevante ahora porque combina una ventana de contexto muy grande con un diseño de atención híbrida que mantiene el KV cache en 8 GiB para los 256K tokens completos, lo que lo hace desplegable en GPUs de 24 GB. La licencia Apache 2.0 facilita su uso comercial. No obstante, la información pública es escasa: el autor no detalla el dataset de entrenamiento ni el proceso de alineación, y los benchmarks publicados proceden de conjuntos internos sin verificación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (8 capas de atención completa + 24 de atención lineal); identificador de arquitectura "viwan" |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | No aplica (modelo denso, todos los parámetros activos por token) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (por defecto, 5,6 GB), Q8_0 (10 GB), BF16 (19 GB); tag por defecto en Ollama de 6,6 a 8,7 GB |
| Idiomas soportados | Indonesio e inglés (según la model card); no se detalla la cobertura del resto |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `ViWan-1.0-9B-Q4_K_M.gguf`); pesos originales en safetensors según metadatos del repo |

Otros datos técnicos declarados: 32 capas de texto, hidden size 4.096, intermediate size del MLP 12.288, 16 cabezas de consulta y 4 de clave/valor en atención completa (GQA, head_dim 256), 16 cabezas de clave y 32 de valor en atención lineal (head_dim 128, kernel de convolución 4), vocabulario de 248.320 tokens, sin visión (solo texto). Fecha de publicación declarada: 21 de septiembre de 2026. Requiere Ollama v0.40.15 o superior.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 32 capas que combina dos tipos de atención: 8 capas de atención completa con GQA (16 cabezas de consulta, 4 de clave/valor, dimensión 256) y 24 capas de atención lineal con estado recurrente (16 cabezas de clave, 32 de valor, dimensión 128 y kernel de convolución 4). Esta hibridación reduce el KV cache a 32 KiB por token, ya que solo las 8 capas de atención completa almacenan clave/valor; el estado recurrente de las capas lineales no se contabiliza en esa cifra. Para los 262.144 tokens completos, el KV cache asciende a 8 GiB, y para 4.096 tokens a 128 MiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras formas de alineación. La model card indica que los benchmarks publicados corresponden al checkpoint SFT (supervised fine-tuning), lo que sugiere que existió al menos una fase de ajuste supervisado, pero no se detalla el proceso. Tampoco se documentan innovaciones como decodificación especulativa. La única innovación técnica destacable y verificable es el esquema de atención híbrida descrito.

## Capacidades

- Generación de texto conversacional y estructurado, con respuestas directas y sin divagación según el autor.
- Programación: escritura y explicación de código (el ejemplo de la model card muestra una función Python para invertir cadenas).
- Razonamiento paso a paso mediante un modo de pensamiento (thinking mode) para preguntas que requieren razonamiento secuencial.
- Tool calling / function calling: el modelo acepta y emite llamadas a herramientas.
- Resolución de problemas técnicos y análisis.
- Redacción y escritura.
- Multilingüe limitado: indonesio e inglés declarados explícitamente.
- Honestidad declarada: el modelo indica cuándo no sabe algo o cuándo una suposición es incorrecta.
- Sin capacidades de visión ni audio (solo texto).

## Casos de uso

- Asistencia de programación en local: con 9B parámetros y cuantización Q4_K_M de 5,6 GB, el modelo cabe en GPUs de consumo de 16 GB y puede usarse como copiloto de código offline mediante Ollama, sin enviar código a servicios externos.
- Atención al cliente en indonesio e inglés: la ventana de 256K tokens permite mantener conversaciones multi-turno muy largas o incorporar documentación extensa en el contexto sin truncar, con un KV cache de solo 8 GiB en el peor caso.
- Análisis de documentos largos: informes técnicos, contratos o bases de código de hasta 262.144 tokens pueden procesarse en una sola pasada gracias a la atención híbrida, que mantiene el coste de memoria controlado.
- Agentes automatizados con tool calling: el soporte de function calling permite integrarlo en pipelines que consulten APIs, bases de datos o ejecuten comandos, con el modo de pensamiento para descomponer tareas en varios pasos.
- Despliegue en entornos con recursos limitados: la versión Q4_K_M requiere unos 11 GB de RAM en modo CPU-only para contextos cortos, lo que permite ejecutarlo en portátiles o servidores sin GPU.
- Prototipado rápido de aplicaciones de IA: la licencia Apache 2.0 y la disponibilidad en Ollama facilitan integrarlo en pruebas de concepto y productos comerciales sin restricciones de licencia.
- Evaluación de modelos de contexto largo: investigadores pueden usar el modelo como referencia para estudiar el comportamiento de arquitecturas híbridas de atención en tareas de recuperación de información en contextos de 256K.

## Benchmarks y rendimiento

Resultados publicados por el autor. Según la model card, se midieron sobre los pesos completos (no sobre la cuantización de Ollama) y corresponden al checkpoint SFT. Las filas marcadas "(mini)" son conjuntos de evaluación internos. SWE-bench Verified, SWE-bench Pro, Code (mini) y Cyber (mini) son medias de 3 ejecuciones (avg@3); el resto, de 1 ejecución (avg@1).

| Benchmark | Puntuación |
|---|---|
| General (mini) | 62,2 |
| SWE-bench Verified | 61,1 |
| Code (mini) | 51,6 |
| SWE-bench Pro | 44,6 |
| Terminal Bench 2.1 | 37,1 |
| Toolathlon-Verified | 35,2 |
| Cyber (mini) | 31,3 |
| AutomationBench v1.0.6 | 30,3 |
| OfficeQA | 19,5 |
| JobBench | 18,3 |

No se han publicado resultados de MMLU, HumanEval, GSM8K, MATH ni AIME; la propia model card indica que sus mediciones propias (identidad, multilingüe, GSM8K, MATH, AIME, velocidad) están "coming soon". No se proporcionan comparaciones con otros modelos.

## Requisitos de hardware

Las cifras de esta sección son estimaciones del autor derivadas del tamaño de archivo y la configuración del modelo, no mediciones directas.

- VRAM mínima para contexto corto (~4K): aproximadamente 8,7 GB, lo que en la práctica exige una GPU de 16 GB.
- RAM en modo CPU-only para contexto corto (~4K): aproximadamente 11 GB.
- VRAM para contexto completo de 256K: aproximadamente 17 GB, lo que en la práctica exige una GPU de 24 GB.
- KV cache: 32 KiB por token (solo las 8 capas de atención completa); 128 MiB para 4.096 tokens y 8 GiB para 262.144 tokens.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 4080/A6000 para contexto completo; RTX 4060 Ti 16 GB o RTX 3090 para contexto corto. Para servidores, A100 o H100 con margen amplio.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o más con cuantización Q4_K_M y contexto moderado.
- Opciones de despliegue: Ollama (requiere v0.40.15+), llama.cpp (formato GGUF), y presumiblemente cualquier runtime compatible con GGUF; no se confirma soporte de vLLM ni TGI para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks verificables ni de comparaciones publicadas por el autor que permitan una comparativa rigurosa con modelos de la misma categoría. La model card no menciona alternativas. Como referencia estructural, podría compararse con otros modelos densos de ~9B con contexto largo, pero no se han proporcionado sus cifras en la información disponible, por lo que no se incluye tabla comparativa para no inventar datos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VIWAN 1 - 9B | 9B denso | 256K | Apache 2.0 | Hugging Face (GGUF), Ollama |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información de entrenamiento ausente: no se documentan tokens de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO), lo que impide evaluar sesgos de origen.
- Benchmarks no verificables: todos los resultados publicados proceden del autor, varios sobre conjuntos internos ("mini") y con una sola ejecución en la mayoría de casos; no hay evaluación independiente.
- Riesgo de alucinación: inherente a los modelos de 9B; el autor afirma que el modelo admite no saber algo, pero no hay evidencia externa que lo respalde.
- Cobertura idiomática limitada: solo se declaran indonesio e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Contexto largo no validado: la ventana de 256K se declara en la arquitectura, pero no se publican resultados de benchmarks de recuperación en contextos largos (por ejemplo, RULER o Needle in a Haystack).
- Cuantización por defecto Q4_K_M: los benchmarks se midieron sobre pesos completos, no sobre la cuantización distribuida, por lo que el rendimiento real del archivo GGUF puede ser inferior.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo.
- Autor único sin historial verificable: el repositorio tiene 254 descargas y 0 likes en el momento de la consulta, sin documentación adicional sobre el proceso de desarrollo.
- Sin soporte multimodal: no procesa imágenes ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-9b-q4-k-m
- Ollama: `NJIR/viwan:1.0-9b` (https://ollama.com/NJIR/viwan)
- Paper, blog o repositorio adicional: no disponible
