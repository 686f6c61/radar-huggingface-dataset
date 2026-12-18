# AEON-7/AEON4-35B-A3B-LIBERATED-FP8

## Resumen

AEON4-35B-A3B-LIBERATED-FP8 es una cuantización en FP8 de AEON4-35B-A3B-LIBERATED, un modelo de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B de Alibaba al que el autor, AEON-7, ha eliminado los mecanismos de rechazo (abliteration). Cuenta con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite una decodificación rápida incluso en hardware de gama de escritorio como una NVIDIA DGX Spark (GB10).

La versión FP8 mantiene los expertos enrutados en bloques de 8 bits mientras conserva en BF16 los tensores sensibles, logrando una calidad casi sin pérdida respecto a BF16 con aproximadamente el 70 % del tamaño. El modelo es multimodal (image-text-to-text), soporta razonamiento con modo thinking, tool calling, decodificación especulativa (MTP y DFlash) y contexto largo. Su relevancia actual radica en ofrecer una alternativa sin rechazos para flujos agénticos y de investigación que requieren respuestas directas sobre temas sensibles, manteniendo (e incluso mejorando ligeramente) la capacidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Larga (soportado 64k tokens en las recetas medidas; longitud máxima no disponible) |
| Tipos de cuantizacion | FP8 (8 bits, bloques para expertos enrutados, BF16 para tensores sensibles); también disponibles BF16 y NVFP4 del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parámetros totales con unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La cuantización FP8 se realizó directamente desde AEON4-35B-A3B-LIBERATED-BF16 mediante ModelOpt, aplicando FP8 en bloques a los expertos enrutados y manteniendo en BF16 los tensores sensibles para minimizar la pérdida de calidad. Según el autor, el resultado es casi sin pérdida respecto a BF16 con el 70 % del tamaño.

La innovación principal del modelo es la eliminación de rechazos (abliteration): el autor modificó una pequeña parte de los pesos para que el modelo responda en lugar de rechazar peticiones, sin alterar el resto del comportamiento de Qwen4. Además, el modelo soporta decodificación especulativa mediante MTP (Multi-Token Prediction) y DFlash, y se distribuye con una tabla n-gram (PLE) de 41 GB que vive en disco (memory-mapped) y no consume VRAM. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset original de Qwen4.

## Capacidades

- Generación de texto y razonamiento avanzado, con modo thinking (etiquetas think) para tareas complejas.
- Generación de código y matemáticas (capacidades heredadas de Qwen4-35B-A3B).
- Multimodal: entrada de imagen y texto (pipeline image-text-to-text), con soporte de visión.
- Tool calling / function calling, orientado a flujos agénticos.
- Razonamiento multi-paso y soporte de agentes.
- Contexto largo (recetas medidas con 64k tokens por conversación y espacio para múltiples usuarios).
- Decodificación especulativa integrada (MTP y DFlash) para acelerar la inferencia.
- Respuestas sin rechazos: 0/108 rechazos en prompts difíciles y 0/90 en peticiones inocuas, frente a 87/108 y 19/90 del Qwen4 original.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación de seguridad y red teaming: el modelo responde a prompts difíciles que el Qwen4 original rechaza (0/108 frente a 87/108), lo que lo hace útil para evaluar comportamientos y generar conjuntos de datos adversarios sin bloqueos.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 64k tokens y soporta tool calling para consultar sistemas internos, con un despliegue viable en una sola DGX Spark.
- Generación de código en producción: al soportar tool calling y modo thinking, puede integrarse en pipelines de CI/CD y asistentes de programación que requieren razonamiento multi-paso.
- Agentes autónomos: su capacidad agéntica y de razonamiento multi-paso permite encadenar llamadas a herramientas y planificar tareas largas con contexto extenso.
- Análisis multimodal de documentos: al aceptar imagen y texto, puede extraer información de capturas, diagramas o documentos escaneados combinándolos con razonamiento textual.
- Despliegue en hardware de borde: con 36,3 GiB de pesos en memoria GPU y decodificación especulativa, es adecuado para servidores compactos GB10 con múltiples usuarios concurrentes (hasta 18,1 contextos de 64k en la receta medida).
- Asistente de escritura sin restricciones: para aplicaciones creativas o de ficción que requieren respuestas directas sobre temas sensibles sin filtros de rechazo.

## Benchmarks y rendimiento

| Metrica | Stock Qwen4-35B-A3B | AEON4-35B-A3B-LIBERATED-FP8 |
|---|---|---|
| Capacidad (240 items, lenient) | 85,0 % | 89,6 % (+4,6 pts) |
| Capacidad (240 items, strict) | 77,9 % | 77,9 % (empate) |
| Rechazos en prompts difíciles | 87/108 | 0/108 |
| Rechazos en peticiones inocuas | 19/90 | 0/90 |
| Throughput vLLM (1 DGX Spark, single-stream) | 1x (referencia) | hasta 2,49x |
| Throughput vLLM (32 concurrentes) | 1x | 1,37x |
| Throughput vLLM (64 concurrentes) | 1x | 1,17x |
| Decodificación (v0.33.0, MTP-1, 64 concurrentes) | no disponible | 543 tok/s en 1 DGX Spark; 931 tok/s en 2 |

Los datos de capacidad y rechazos se midieron sobre los mismos 240 items y con los mismos jueces que el Qwen4 original. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 36,3 GiB de pesos en memoria GPU (20,1 GiB por nodo con TP=2); mínimo 44,8 GiB para un contexto de 64k tokens (31,4 GiB por nodo con TP=2).
- GPU recomendadas: NVIDIA DGX Spark (GB10) con arquitectura Blackwell; el autor indica que la imagen de despliegue es solo arm64 y no soporta GPUs RTX/x86.
- Cabe en consumer GPU: no disponible; el despliegue documentado se limita a GB10/DGX Spark.
- Opciones de despliegue: vLLM (recetas del autor con imagen 0.35.0, decodificación especulativa DFlash2/MTP), transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 543 tok/s en una DGX Spark y 931 tok/s en dos con MTP-1 y 64/128 peticiones concurrentes (medición con imagen v0.33.0); hasta 2,49x el rendimiento de stock en single-stream con la receta NVFP4 de la pila AEON.
- Almacenamiento: descarga de 39,1 GB más la tabla n-gram (PLE) de 41,0 GB que se mantiene en disco (memory-mapped) y requiere al menos 20 GiB de memoria de sistema libre para page cache.
- Memoria reservada en la receta medida: 85 GiB (gpu-memory-utilization 0.70 sobre 121,7 GiB), con espacio para 18,1 contextos de 64k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad (240 items) | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-FP8 | 35B totales / ~3B activos | 64k+ (recetas) | 89,6 % lenient / 77,9 % strict | 0/108 | Apache 2.0 | Hugging Face, vLLM (GB10) |
| AEON4-35B-A3B-LIBERATED-BF16 | 35B totales / ~3B activos | 64k+ | 89,2 % lenient / 76,7 % strict | 0/108 | Apache 2.0 | Hugging Face, vLLM |
| AEON4-35B-A3B-LIBERATED-NVFP4 | 35B totales / ~3B activos | 64k+ | 88,75 % lenient / 77,9 % strict | 2/108 | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B (stock) | 35B totales / ~3B activos | no disponible | 85,0 % lenient / 77,9 % strict | 87/108 | no disponible | no disponible |

## Limitaciones y advertencias

- La eliminación de rechazos (abliteration) implica que el modelo responderá a peticiones que el Qwen4 original rechaza; debe evaluarse el riesgo de uso indebido antes de desplegarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Idiomas soportados limitados al inglés según la model card; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento tras la modificación de pesos.
- La imagen de despliegue recomendada es solo arm64 (GB10/Blackwell); no hay soporte documentado para GPUs RTX o x86.
- Requiere la tabla n-gram (PLE) de 41 GB en disco rápido y al menos 20 GiB de memoria de sistema libre para page cache; sin ella el modelo no funciona.
- El contexto máximo exacto no está especificado; las recetas medidas usan 64k tokens por conversación.
- Los datos de capacidad provienen de evaluaciones del propio autor con 240 items y jueces propios; no hay benchmarks estándar independientes publicados.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-FP8
- Modelo base BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Variante NVFP4: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4
- Apoyo al autor (LotusMake): https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once
- Suscripción al autor (LotusMake): https://lotusmake.com/support?mode=tiers&billing=month&from=%2Fc%2Faeon-forge
