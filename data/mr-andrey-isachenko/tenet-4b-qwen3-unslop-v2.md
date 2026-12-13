# mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2

## Resumen

Tenet-4B-Qwen3-Unslop-v2 es un ajuste fino del modelo base Qwen/Qwen3-4B, desarrollado por el autor independiente mr-andrey-isachenko dentro del proyecto Tenet Lab. El modelo parte de los 4.022 millones de parámetros del Qwen3-4B original y aplica una metodología propia que el autor denomina "Tri-Anchor Lancet surgery", orientada a reforzar el razonamiento con cadena de pensamiento (etiquetas think), la corrección automática de errores y el uso de herramientas, además de reducir comportamientos indeseados como rechazos innecesarios o texto de relleno.

La propuesta central es un modelo denso de 4B parámetros con licencia Apache 2.0, pensado para despliegues ligeros en GPU de consumo y para flujos agénticos con tool calling y generación de SQL. El autor publica pesos en safetensors y GGUF (incluida una variante FP8 E4M3), y distribuye además un conjunto de herramientas de línea de comandos (tenet-lab) para dimensionar VRAM, inspeccionar cuantizaciones y auditar checkpoints.

Es relevante ahora porque ocupa el nicho de modelos pequeños con razonamiento explícito y orientación a agentes, un segmento donde la eficiencia en inferencia y la integridad de las etiquetas de pensamiento importan tanto como la precisión bruta. No obstante, conviene señalar que los benchmarks publicados son declarados por el autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (BF16/FP16), FP8 E4M3, GGUF (incluida `i1-CKA-Q4_K_M`) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 13,3 GB |
| Modelo base | Qwen/Qwen3-4B |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-12-11 |
| Descargas | 7.938 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B y no introduce cambios estructurales en la red: la intervención del autor se centra en el post-entrenamiento. La model card describe una fase de "Tri-Anchor Lancet surgery" segmentada por fases, con anclas específicas para la cadena de pensamiento y autocorrección (etiquetas think), para el razonamiento general y para el uso de herramientas y SQL. Sobre esa base se aplica un ajuste con GRPO (Group Relative Policy Optimization) de ventana dual y longitud calibrada, orientado a controlar la longitud de las respuestas y evitar el colapso de longitud.

El autor declara el uso de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último enfocado a tareas de SQL sobre incidentes. No se especifica en la información disponible el volumen total de tokens de entrenamiento, la composición detallada del corpus ni si hubo fases de RLHF o DPO más allá del mencionado GRPO. Tampoco se detalla la innovación de decodificación especulativa ni variantes de atención; los elementos diferenciales declarados son metodológicos (cirugía por anclas, GRPO calibrado por longitud y cuantización GGUF calibrada por dominio con CKA).

El autor reporta métricas internas de calidad del proceso: integridad del 100 % en las etiquetas think, 0,0 % de colapso de longitud, 0,0 % de "slop"/rechazo, 6/6 en SQL de solo lectura y una re-filtración del subespacio FP8 E4M3 del 2,49 %. Son cifras autoinformadas y no verificadas externamente.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento explícito con cadena de pensamiento mediante etiquetas think, con integridad declarada del 100 % en dichas etiquetas.
- Autocorrección dentro del propio razonamiento (ancla de CoT Self-Correction).
- Matemáticas: resolución de problemas aritméticos y de competición (GSM8K, MATH-500).
- Generación y razonamiento sobre SQL, con soporte declarado para consultas de solo lectura.
- Tool calling y function calling, orientado a flujos agénticos.
- Razonamiento multi-paso para agentes.
- Cumplimiento de instrucciones con formato estricto (IFEval).
- Capacidades multilingües limitadas a los idiomas declarados (en, zh, ru).
- No se declara soporte de visión ni de audio.

## Casos de uso

- Asistente de atención al cliente multi-turno: el modelo mantiene conversaciones con historial y puede razonar antes de responder; su tamaño de 4B permite desplegarlo en una única GPU de consumo con cuantización GGUF, reduciendo coste por consulta.
- Generación de SQL en herramientas internas: el ajuste específico sobre Tenet-Incident-SQL-RLVR y el soporte declarado de consultas de solo lectura lo hacen adecuado para asistentes que traducen preguntas en lenguaje natural a SQL sobre bases de datos de incidentes.
- Agentes con tool calling en pipelines de automatización: puede encadenar llamadas a funciones y razonar sobre los resultados, integrándose en orquestadores de agentes para tareas de recuperación de información o ejecución de acciones acotadas.
- Tutoría de matemáticas y resolución paso a paso: con un 70,2 % en MATH-500 y 88,9 % de coincidencia estricta en GSM8K (datos del autor), sirve para explicar procedimientos y verificar resultados en entornos educativos.
- Prototipado rápido en portátiles y estaciones con GPU de consumo: las variantes GGUF y FP8 permiten ejecución local con llama.cpp, Ollama o vLLM, útil para desarrolladores que iteran sin infraestructura cloud.
- Filtrado y reescritura de texto con instrucciones estrictas: su rendimiento en IFEval (80,6 % a nivel de prompt) lo hace válido para tareas de transformación de texto con formato controlado, como normalización de campos o generación de resúmenes estructurados.
- Evaluación comparativa de metodologías de ajuste: investigadores pueden usar el modelo y sus datasets asociados para reproducir la receta de anclas y GRPO calibrado por longitud.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8059 |
| IFEval | Instruction-level Strict Accuracy | 0,8597 |
| MATH-500 | Accuracy | 0,7020 |
| GSM8K | Strict Match | 0,8893 |
| GSM8K | Accuracy | 0,7801 |
| GSM8K | Flexible Extract | 0,7801 |
| GPQA Diamond | Accuracy (zero-shot) | 0,3434 |
| MMLU-Pro | Accuracy | 0,5635 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo HumanEval o MMLU estándar) ni comparaciones verificadas con otros modelos.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: en torno a 8 GB solo para pesos, más overhead de contexto y caché KV; se recomienda un mínimo de 10-12 GB para uso cómodo.
- VRAM estimada en FP8 E4M3: aproximadamente 4-5 GB de pesos, más overhead; viable en GPUs de 8 GB con contexto moderado.
- VRAM estimada en GGUF Q4_K_M: del orden de 2,5-3 GB de pesos, lo que permite ejecución en GPUs de 6-8 GB y en Mac con memoria unificada.
- GPUs recomendadas: A100 o H100 para despliegues de alta concurrencia con vLLM; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para inferencia local en BF16 o FP8; RTX 3060 de 12 GB o superiores para GGUF.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones GGUF y FP8.
- Opciones de despliegue: vLLM (usado por el autor en sus evaluaciones), llama.cpp, Ollama, Hugging Face TGI y endpoints compatibles con la API de OpenAI (el repositorio incluye la etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2 | 4,02B | no disponible | Apache 2.0 | Ajuste con anclas y GRPO; benchmarks autoinformados |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | Apache 2.0 | Modelo base; referencia directa de partida |
| Otros ajustes de Qwen3-4B de la comunidad | ~4B | variable | generalmente Apache 2.0 | Sin benchmarks verificados comparables en la información disponible |

No se dispone de datos verificados de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Los benchmarks están autoinformados por el autor y marcados como no verificados; deben tomarse como indicativos, no como garantía.
- El rendimiento en GPQA Diamond (34,3 %) y MMLU-Pro (56,3 %) sugiere capacidad limitada en conocimiento experto y razonamiento científico avanzado, coherente con un modelo de 4B.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en dominios especializados y en respuestas factuales sin contexto.
- Idiomas soportados declarados únicamente en inglés, chino y ruso; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la información disponible; conviene verificarla en el repositorio antes de usarla en producción con documentos largos.
- Aunque la licencia es Apache 2.0, el modelo incorpora datasets y metodologías propias del autor; conviene revisar los términos de los datasets asociados si se reutilizan.
- El ecosistema alrededor del modelo incluye enlaces promocionales y comerciales (packs de pago, créditos de GPU); no deben confundirse con resultados técnicos.
- No se declaran capacidades de visión ni audio; no debe asumirse multimodalidad.
- La integridad de las etiquetas think y las métricas de "slop" son afirmaciones del autor sin auditoría externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Sitio web del proyecto: https://tenet-lab.org
- Foundry (recetas reproducibles): https://foundry.tenet-lab.org
- Colección Tenet v2 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
