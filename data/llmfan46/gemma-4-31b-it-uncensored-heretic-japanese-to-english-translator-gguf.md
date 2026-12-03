# llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator`, un ajuste fino de la familia Gemma 4 de Google orientado a traducción japonés-inglés. El modelo parte de una versión "decensored" del Gemma 4 31B-it, obtenida mediante la técnica Arbitrary-Rank Ablation (ARA) implementada en Heretic v2.2.0.dev0, y posteriormente se ajustó con Unsloth Studio sobre un conjunto de datos de traducción ja-en. El autor es un contribuidor independiente (llmfan46) que publica una colección de más de 70 modelos derivados.

El modelo conserva la arquitectura multimodal del Gemma 4 original (pipeline `image-text-to-text`), con 30.697.345.596 parámetros totales según los pesos en safetensors, y declara soporte para inglés y japonés. La licencia del repositorio es apache-2.0, aunque el model card enlaza a la licencia oficial de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

La relevancia de esta ficha radica en que combina tres transformaciones sobre un modelo base: eliminación parcial de rechazos (mediante ablación selectiva de componentes de atención), ajuste fino para una tarea concreta de traducción, y publicación en múltiples cuantizaciones GGUF para despliegue local. El repositorio tiene 7814 descargas y 1 like, con un tamaño total de 214,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), pipeline image-text-to-text |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio es de cuantizaciones; niveles concretos no especificados) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 (con enlace a la licencia oficial de Gemma 4) |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye vía transformers |
| Modelo base | llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator |
| Metodo de decensurado | Arbitrary-Rank Ablation (ARA) con Heretic v2.2.0.dev0 |
| Componentes objetivo de ablacion | attn.o_proj |
| Ajuste fino | Unsloth Studio, dataset japonés-inglés |
| Tamano del repositorio | 214,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 31B-it de Google, un transformer multimodal con capacidad de procesar imagen y texto (`image-text-to-text`). Sobre esa base se aplicó primero una ablación de rangos arbitrarios (ARA) mediante Heretic v2.2.0.dev0, dirigida al componente `attn.o_proj` y limitada a las capas 24 a 60. Los parámetros de la ablación publicados son: `start_layer_index` 24, `end_layer_index` 60, `preserve_good_behavior_weight` 0,8326, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 0,9813 y `neighbor_count` 2. Esta intervención busca reducir la tasa de rechazos preservando el comportamiento general del modelo.

Posteriormente, el modelo se ajustó fino con Unsloth Studio sobre un conjunto de datos de traducción japonés-inglés, con el objetivo declarado de mejorar la calidad de las traducciones ja-en respecto al Gemma 4 31B-it original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat (`conversational`).
- Traducción japonés-inglés como tarea principal de ajuste fino.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), heredado del Gemma 4 base.
- Razonamiento y conocimiento general, según los resultados de MMLU publicados (86,44 % en el original, 85,98 % en la versión heretic).
- Reducción de rechazos: 12/100 frente a 99/100 del original, según la métrica del autor.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidades multilingües limitadas a inglés y japonés según los metadatos.
- No se documenta soporte explícito de tool calling, function calling ni modos de agente multi-paso en la información disponible.

## Casos de uso

- Traducción profesional japonés-inglés: el ajuste fino específico sobre pares ja-en lo hace adecuado para localización de documentación técnica, contratos o material editorial donde se requiere fidelidad terminológica y el modelo base no bastaba.
- Procesamiento de documentación japonesa con OCR asistido: al ser multimodal, puede recibir imágenes de páginas escaneadas y generar la traducción al inglés en un solo paso, útil en digitalización de archivos.
- Atención al cliente en mercados japoneses: conversaciones multi-turno donde el operador escribe en inglés y el cliente en japonés, con el modelo mediando la traducción y manteniendo contexto conversacional.
- Investigación sobre alineación y censura: la ablación ARA documentada con parámetros concretos permite estudiar el efecto de intervenir `attn.o_proj` en capas 24-60 sobre la tasa de rechazos y la calidad general.
- Generación de subtítulos y traducción de contenido audiovisual: combinación de entrada visual y salida textual para traducir material japonés a inglés en pipelines de postproducción.
- Despliegue local en entornos con requisitos de privacidad: las cuantizaciones GGUF permiten ejecutar el modelo en hardware propio sin enviar datos a servicios externos, relevante para traducción de documentos confidenciales.
- Evaluación comparativa de técnicas de decensurado: servir como referencia reproducible frente a otras variantes heretic/abliterated de la misma familia.

## Benchmarks y rendimiento

| Metrica | Este modelo (heretic) | Gemma-4-31B-it original |
|---|---|---|
| Tasa de rechazos | 12/100 | 99/100 |
| MMLU (7021 preguntas) | 85,98 % (6037 correctas) | 86,44 % (6069 correctas) |
| Fallos de parseo MMLU | no disponible | 53 |

Resultados MMLU por asignatura destacados de la versión heretic (según el model card, que solo detalla el desglose del original): no se publica el desglose por asignatura de la versión heretic. Del original se reportan, entre otros: `high_school_computer_science` 98,08 %, `marketing` 97,25 %, `high_school_microeconomics` 97,06 %, `high_school_psychology` 96,67 %, `college_biology` 96,88 %, `high_school_mathematics` 54,33 %, `virology` 50,56 %, `college_chemistry` 55,32 %, `global_facts` 60,78 %.

No se han publicado resultados de HumanEval, GSM8K ni benchmarks de traducción (BLEU, COMET) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de ~30,7 mil millones de parámetros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB de VRAM, las de 5-6 bits en torno a 22-26 GB y las de 8 bits alrededor de 32-35 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) podrían alojar el modelo; para cuantizaciones mayores se requerirían A100 40/80 GB, H100 o múltiples GPU consumer.
- Cabe en GPU consumer: probablemente en cuantizaciones de 4 bits en GPUs de 24 GB; no confirmado oficialmente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI. El repositorio declara `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (Gemma 4 31B heretic ja-en GGUF) | 30,7 B | no disponible | apache-2.0 | Ajuste ja-en, ablación ARA, GGUF |
| Gemma-4-31B-it (Google) | ~31 B | no disponible | licencia Gemma 4 | Base original, 99/100 rechazos, MMLU 86,44 % |
| Otras variantes heretic/abliterated de Gemma 4 | ~31 B | no disponible | variable | Mismo método ARA, sin ajuste ja-en específico |

No se dispone de datos de benchmarks de traducción que permitan comparar cuantitativamente con alternativas especializadas ja-en (por ejemplo, modelos NLLB o dedicados de traducción). La comparación se limita a la familia Gemma 4 y sus derivados.

## Limitaciones y advertencias

- La ablación ARA reduce rechazos (12/100) pero puede aumentar la probabilidad de generar contenido inapropiado, ofensivo o inseguro; no se recomienda su uso en aplicaciones orientadas al público sin filtros adicionales.
- El ajuste fino se realizó exclusivamente sobre datos ja-en; el rendimiento en otras tareas o idiomas puede degradarse respecto al Gemma 4 original.
- Solo se declaran inglés y japonés como idiomas soportados; el castellano no está entre los idiomas documentados.
- La licencia del repositorio es apache-2.0, pero el model card enlaza a la licencia oficial de Gemma 4 de Google, que impone restricciones de uso comercial y de redistribución. Es imprescindible revisar dicha licencia antes de un despliegue en producción.
- El modelo es una modificación no oficial del Gemma 4 de Google; no cuenta con el respaldo ni la validación del equipo original.
- No se documentan la longitud de contexto, los niveles de cuantización concretos ni los requisitos de hardware; estas carencias dificultan la planificación de despliegues.
- Riesgo de alucinación inherente a los modelos de ~31 B, agravado por el ajuste fino sobre un dominio estrecho (traducción ja-en).
- El repositorio tiene 1 like y 7814 descargas, con una fecha de creación de 2026-11-29; se trata de un modelo reciente y poco validado por la comunidad.
- El autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face, lo que puede afectar a la disponibilidad futura del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-GGUF
- Modelo base (no GGUF): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator
- Gemma 4 31B-it original: https://huggingface.co/google/gemma-4-31B-it
- Heretic (proyecto de ablación): https://heretic-project.org
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ko-fi del autor: https://ko-fi.com/llmfan46
- Paper de referencia (arXiv): arxiv:2607.02770
