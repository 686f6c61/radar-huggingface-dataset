# AuroraSystem/Clary-3.0-Titanium-4B

## Resumen

Clary 3.0 Titanium 4B es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por AuroraSystem mediante ajuste fino supervisado (instruction tuning) sobre `Qwen/Qwen3-4B`. Está diseñado como un asistente bilingüe ruso/inglés orientado a tareas de razonamiento, con un mecanismo de control de profundidad de razonamiento seleccionable mediante el prompt de sistema (cuatro niveles de "reasoning effort": low, medium, high y presumiblemente uno adicional). El modelo hereda la arquitectura transformer densa de Qwen3 (36 capas, dimensión oculta 2560, vocabulario de 151.936 tokens) y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de obtener respuestas razonadas y estructuradas en ruso con un presupuesto de cómputo reducido (4B parámetros, apto para GPU de consumo). Su relevancia radica en que cubre un nicho poco atendido: el razonamiento de calidad en ruso sobre una base Qwen3, con trazas de razonamiento explícitas (`reasoning_content`) y control granular del esfuerzo de inferencia. El autor reporta una puntuación del 94,1 % en su propio benchmark ABench75 (375 tareas), aunque se trata de una evaluación interna con scoring automático por expresiones regulares.

El modelo fue creado en noviembre de 2026 y actualizado a finales del mismo mes; cuenta con 169 descargas y ningún "like" en Hugging Face, lo que indica una adopción todavía muy limitada y poca validación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM), 36 capas, hidden 2560 |
| Parámetros totales | 4.022.468.096 (≈4B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens en la base; entrenado a 1.024 tokens, calidad no validada más allá |
| Tipos de cuantización | no disponible (el autor solo documenta bfloat16; el repo contiene safetensors) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Vocabulario | 151.936 tokens |
| Precisión de entrenamiento | bfloat16 |
| Tamaño del repo | 8,1 GB |

## Arquitectura y entrenamiento

Clary 3.0 Titanium es un ajuste fino de Qwen3-4B, un transformer denso decoder-only con 36 capas, dimensión oculta de 2560 y vocabulario de 151.936 tokens. No se introducen cambios arquitectónicos: el modelo conserva la estructura `Qwen3ForCausalLM` y la plantilla de chat ChatML de la base, incluyendo el soporte nativo de etiquetas think para las trazas de razonamiento.

El entrenamiento consistió en instruction tuning supervisado sobre aproximadamente 15.000 ejemplos de razonamiento (15.040 de entrenamiento y 347 de evaluación), en formato ChatML con trazas `reasoning_content` y cuatro niveles de esfuerzo de razonamiento. Se entrenó en bfloat16 con secuencias de 1.024 tokens. No se documenta el uso de RLHF, DPO ni otra fase de alineación posterior; tampoco se especifica la composición exacta del corpus más allá de describirlo como "curated reasoning corpus". La innovación principal es el control del esfuerzo de razonamiento mediante el prompt de sistema, que permite al usuario elegir entre respuestas rápidas (low/medium) y respuestas con cadenas de pensamiento extensas (high).

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de pensamiento explícitas (etiquetas think).
- Control de profundidad de razonamiento mediante prompt de sistema con cuatro niveles de esfuerzo.
- Instrucciones y conversación multi-turno en ruso e inglés.
- Razonamiento estructurado: el autor recomienda respuestas "complete structured answer" en el prompt de sistema.
- Soporte de la plantilla de chat ChatML de Qwen3, con `enable_thinking=True` en `apply_chat_template`.
- Compatibilidad con text-generation-inference y endpoints compatibles (según tags del repo).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni otras modalidades.
- Capacidades multilingües limitadas a ruso e inglés; no se declaran otros idiomas.

## Casos de uso

- Asistencia técnica en ruso: el modelo puede gestionar consultas técnicas multi-turno en ruso con razonamiento explícito, adecuado para soporte interno donde se requiera justificar cada paso de la respuesta.
- Generación de explicaciones paso a paso para documentación: con esfuerzo "high" produce respuestas estructuradas y detalladas, útil para redactar guías técnicas o tutoriales en ruso e inglés.
- Razonamiento sobre problemas acotados: tareas de lógica, matemáticas básicas o análisis de casos donde el modelo puede descomponer el problema en pasos intermedios visibles (trazas de razonamiento).
- Clasificación y extracción de información con justificación: el modo de razonamiento permite que el modelo explique el criterio de clasificación, útil en pipelines de revisión humana.
- Evaluación comparativa de modelos pequeños en ruso: sirve como baseline de 4B bilingüe para experimentos de ajuste fino e investigación académica.
- Despliegue en entornos con recursos limitados: al tener 4B parámetros, puede ejecutarse en una GPU de consumo de gama alta (por ejemplo, RTX 4090) en bfloat16 o cuantizado, para prototipos y demos locales.
- Traducción asistida ruso-inglés con razonamiento: el modelo puede explicar decisiones de traducción en contextos técnicos, aunque el autor advierte de verificar la ortografía rusa.

## Benchmarks y rendimiento

El autor reporta resultados en ABench75, un benchmark propio de 375 tareas con scoring automático por expresiones regulares, decodificación greedy y `max_new_tokens=1536`:

| Split | Tareas | Score raw | Score clean |
|---|---:|---:|---:|
| Public | 300 | 94,0 % | 93,8 % |
| Private | 75 | 94,7 % | 94,4 % |
| Combined | 375 | 94,1 % | 93,9 % |

La columna "clean" excluye 14 tareas solapadas con el conjunto de entrenamiento; los 7 respuestas vacías del split público se cuentan como error en ambas columnas. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 10-12 GB para secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: ~4-5 GB; en 4 bits: ~2,5-3 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) o RTX 3090 para inferencia local en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 sin cuantizar y en GPUs de 8-12 GB con cuantización (si se generan pesos GGUF/AWQ, no incluidos en el repo).
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (tag del repo); vLLM, llama.cpp y Ollama no están documentados explícitamente, aunque al ser una arquitectura Qwen3 son plausibles previa conversión.
- Latencia y throughput: no disponibles. El autor advierte que el modo "high" puede agotar el límite de generación, por lo que recomienda `max_new_tokens` de al menos 1536.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---:|---|---|---|
| Clary 3.0 Titanium 4B | 4B | 40.960 (entrenado a 1.024) | ru, en | Apache 2.0 | Ajuste fino de Qwen3-4B, benchmark propio ABench75 94,1 % |
| Qwen/Qwen3-4B | 4B | 40.960 | multilingüe (incluye ru, en) | Apache 2.0 | Modelo base; sin datos de ABench75 |
| Modelos de razonamiento 4B en ruso | no disponible | no disponible | ru | no disponible | No se han identificado alternativas comparables en la información disponible |

No se dispone de datos de benchmarks estándar que permitan una comparación rigurosa con Qwen3-4B u otros modelos de 4B. La comparación con la base es la más directa, pero el autor no publica resultados de Qwen3-4B en ABench75.

## Limitaciones y advertencias

- El modo de esfuerzo "high" puede alcanzar el límite de generación; se recomienda `max_new_tokens` ≥ 1536 o usar "low"/"medium".
- Entrenado sobre un corpus de razonamiento curado: el autor recomienda verificar hechos y ortografía rusa antes de usar en producción.
- Conversación casual y escritura creativa abierta limitadas, según el autor.
- El modelo no está alineado en seguridad más allá de los datos de entrenamiento; no hay filtros de contenido documentados.
- Contexto efectivo: aunque la base soporta 40.960 tokens, el entrenamiento fue a 1.024 tokens y la calidad más allá de esa longitud no está validada.
- Benchmark propio (ABench75) con scoring por regex y solapamiento con el conjunto de entrenamiento (14 tareas), lo que limita la validez de los resultados reportados.
- Adopción muy baja (169 descargas, 0 likes) y sin validación independiente; riesgo de sesgos y errores no caracterizados.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B conviene revisar las condiciones de la base.
- Idiomas limitados a ruso e inglés; no se garantiza calidad en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AuroraSystem/Clary-3.0-Titanium-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
