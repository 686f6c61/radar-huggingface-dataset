# lugman/Qwen2.5-1.5B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42` es un ajuste fino (fine-tuning) supervisado del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,54 mil millones) que hereda la arquitectura transformer decoder-only de la familia Qwen2.5. El nombre del repositorio sugiere que el ajuste se realizó sobre un conjunto de datos de aproximadamente 3.000 muestras, posiblemente generadas o destiladas a partir de GPT-OSS-120B (un modelo de mayor tamaño), con una semilla fija (Seed42) para reproducibilidad.

La relevancia de este modelo es limitada y de carácter experimental: se publica con cero descargas y cero "likes" en el momento de la ficha, y la model card es prácticamente un esqueleto generado automáticamente por Unsloth. No se documentan detalles sobre el dataset de entrenamiento, hiperparámetros, metodología de destilación ni evaluación. Por tanto, debe considerarse un artefacto de investigación personal más que un modelo listo para producción.

A nivel técnico, ofrece la ventana de contexto de 32.768 tokens propia de Qwen2.5-1.5B-Instruct, licencia Apache 2.0 y pesos en formato safetensors compatibles con transformers y text-generation-inference. Su interés principal radica en ser un ejemplo de pipeline de ajuste fino rápido con Unsloth sobre un modelo pequeño, no en sus capacidades intrínsecas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con atención de causal estándar y RoPE |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-1.5B-Instruct; no se documenta modificación) |
| Tipos de cuantizacion | No documentados en el repo; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad, pero no se confirma para este fine-tune |
| Idiomas soportados | Inglés (según la model card); el base soporta multilingüe, pero el fine-tune declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1,54 mil millones de parámetros, atención causal estándar y embeddings rotatorios (RoPE). Hereda del base `Qwen2.5-1.5B-Instruct` su tokenizador, su configuración de capas y su ventana de contexto nativa de 32.768 tokens. No se introduce ninguna innovación arquitectónica: se trata de un ajuste fino sobre los pesos preentrenados.

El entrenamiento consistió en un SFT (supervised fine-tuning) realizado con la librería Unsloth y TRL de Hugging Face, según indica la model card. El nombre del repositorio sugiere un dataset de aproximadamente 3.000 ejemplos, una semilla fija (42) y una posible destilación desde GPT-OSS-120B (probablemente generación de respuestas por parte de un modelo mayor para entrenar al pequeño). No se especifican el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO, la tasa de aprendizaje, el número de épocas ni el régimen de precisión (bf16/fp16/QLoRA). Tampoco se documenta si se aplicó enmascaramiento de pérdida solo en la respuesta o se entrenó sobre secuencias completas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del base instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad media, limitado por el tamaño de 1,5 B.
- Generación de código y matemáticas a nivel introductorio, sin garantías de calidad por falta de evaluación.
- Soporte de conversaciones multi-turno gracias a la ventana de 32.768 tokens del base.
- Posible soporte de tool calling / function calling heredado de Qwen2.5-Instruct, aunque no se documenta ni se verifica en este fine-tune.
- Capacidades multilingües del base potencialmente conservadas, pero la model card declara únicamente inglés; el fine-tune podría haber degradado otros idiomas.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades de agente multi-paso verificadas.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el modelo cabe en una GPU de consumo y permite iterar sobre prompts y flujos de diálogo sin coste de API, adecuado para demos y pruebas de concepto.
- Experimentación académica con pipelines de SFT y destilación: sirve como ejemplo reproducible (semilla 42, Unsloth) para estudiar cómo un modelo pequeño absorbe respuestas de uno grande en dominios acotados.
- Generación de texto en entornos con recursos limitados: al ser un modelo de 1,5 B, puede ejecutarse en CPU o en GPUs de gama baja para tareas de completado y resumen de documentos cortos.
- Filtrado y clasificación de texto mediante prompting: puede usarse para etiquetar o resumir lotes de textos en inglés en pipelines offline, aunque sin garantías de precisión por falta de benchmarks.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes específicos de dominio con Unsloth o TRL.
- Evaluación comparativa de técnicas de destilación: útil en investigación para medir la transferencia de conocimiento desde modelos de 100 B+ a modelos de 1,5 B en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~3,1 GB solo para pesos, más KV cache y overhead; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~1,6 GB de pesos; en 4 bits (si se generan GGUF/AWQ compatibles): ~0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias y estarían sobredimensionadas.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, e incluso en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (previa conversión a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles; para un modelo de 1,5 B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42 | 1,54 B | 32.768 | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune experimental sin evaluación |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 | Apache 2.0 | Hugging Face (muy usado) | Modelo oficial con benchmarks publicados |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 | Apache 2.0 | Hugging Face | Alternativa pequeña con evaluación pública |
| Llama-3.2-1B-Instruct | 1,24 B | 131.072 | Llama 3.2 Community License | Hugging Face | Contexto mayor, licencia más restrictiva |

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, ni comparación con el base, ni análisis de regresión; no se puede afirmar que el fine-tune mejore al base en ninguna tarea.
- Riesgo elevado de alucinación y degradación: al ser un SFT sobre ~3.000 muestras y probablemente destilado, puede sobreajustar al estilo del dataset y perder capacidades generales del base.
- Idiomas: la model card declara solo inglés; el multilingüismo del base puede haberse degradado.
- Sesgos: no documentados; hereda los sesgos del base Qwen2.5 y del dataset de destilación, sin filtrado conocido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción es responsabilidad del integrador.
- Repositorio sin mantenimiento aparente (0 descargas, 0 likes, creado y actualizado en el mismo instante) y sin información sobre el dataset, lo que impide auditar el entrenamiento.
- No se confirma compatibilidad con cuantizaciones GGUF/AWQ ni con tool calling; cualquier uso en producción requiere validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://github.com/huggingface/trl
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
