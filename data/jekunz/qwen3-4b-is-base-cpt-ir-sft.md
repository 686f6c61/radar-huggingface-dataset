# jekunz/Qwen3-4B-is-Base-CPT-IR-SFT

## Resumen

Qwen3-4B-is-Base-CPT-IR-SFT es un modelo de lenguaje de 4.021.784.576 parámetros derivado de Qwen/Qwen3-4B-Base y adaptado al islandés mediante una combinación de preentrenamiento continuado (CPT) sobre texto islandés, suma de residuos de instrucción (IR) y ajuste supervisado (SFT). Lo publica el usuario jekunz como parte de un estudio comparativo sobre cómo recuperar la capacidad de seguir instrucciones tras el preentrenamiento continuado en un idioma distinto del original.

El modelo parte de la base Qwen3-4B-Base, se preentrena de forma continuada sobre 3 millones de contextos de texto islandés extraídos de FineWeb2, después se le inyecta el residuo de instrucción calculado como la diferencia entre los pesos de Qwen/Qwen3-4B y Qwen/Qwen3-4B-Base (con α = 1), y finalmente se ajusta durante una época con Smol-SmolTalk traducido automáticamente al islandés. El resultado es un modelo conversacional en islandés con licencia Apache 2.0, pensado para investigación y despliegue en tareas de generación de texto en ese idioma.

Su relevancia radica en que documenta una receta reproducible para adaptar modelos multilingües de tamaño medio a idiomas de bajos recursos sin perder la alineación conversacional del modelo original, y en que el checkpoint resultante es directamente utilizable con la librería transformers y compatible con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no disponible el detalle exacto de capas y cabezas en la información proporcionada |
| Parametros totales | 4.021.784.576 (aproximadamente 4,02 mil millones) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | islandés (is) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B-Base y Qwen/Qwen3-4B |
| Librería | transformers |
| Pipeline | text-generation |
| Etiquetas | conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de la familia Qwen3 en su variante de 4 mil millones de parámetros, sin cambios estructurales respecto al checkpoint base. El proceso de entrenamiento consta de tres fases encadenadas: primero, preentrenamiento continuado sobre 3 millones de contextos de texto islandés procedentes del dataset FineWeb2; segundo, adición del residuo de instrucción definido como θ(Qwen/Qwen3-4B) − θ(Qwen/Qwen3-4B-Base) con factor α = 1, que inyecta en los pesos la diferencia aprendida durante la alineación del modelo original; y tercero, ajuste supervisado durante una época sobre el dataset Smol-SmolTalk traducido automáticamente al islandés (liu-nlp/smol-smoltalk-icelandic).

La innovación técnica destacable es precisamente el uso de residuos de instrucción como mecanismo para recuperar la capacidad de seguir instrucciones tras el preentrenamiento continuado, una alternativa a la traducción de datos de instrucción o al preentrenamiento continuado del modelo ya alineado. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa específicas para este checkpoint.

## Capacidades

- Generación de texto en islandés, con estilo conversacional heredado del ajuste SFT.
- Seguimiento de instrucciones en islandés, recuperado mediante la combinación de residuo de instrucción y SFT sobre datos traducidos.
- Generación de respuestas multi-turno en formato de chat, según la etiqueta "conversational" del repositorio.
- Compatibilidad con text-generation-inference y con endpoints compatibles, lo que facilita el despliegue como servicio.
- Capacidades de razonamiento, código y matemáticas: no disponibles de forma específica en la información proporcionada para este checkpoint; el modelo base Qwen3-4B las soporta, pero no hay evaluación publicada del modelo adaptado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al islandés según el campo language del repositorio; no se documenta el mantenimiento de otros idiomas tras el CPT.

## Casos de uso

- Atención al cliente en islandés: el modelo puede gestionar conversaciones multi-turno en islandés gracias al ajuste SFT sobre Smol-SmolTalk traducido, aunque la longitud exacta de contexto no está documentada y debe verificarse antes de desplegar.
- Generación de contenido editorial en islandés: redacción de artículos, resúmenes y descripciones de producto en islandés, aprovechando el preentrenamiento continuado sobre 3 millones de contextos de FineWeb2 en ese idioma.
- Investigación sobre adaptación lingüística: el checkpoint sirve como referencia reproducible para estudiar el efecto de los residuos de instrucción frente a otras estrategias de recuperación de alineación tras CPT.
- Evaluación comparativa de métodos de alineación: al formar parte de la colección "Instruction Residuals", permite comparar directamente con las otras variantes del estudio (IR, SFT con datos traducidos y CPT del modelo instruct) bajo las mismas condiciones.
- Prototipado de asistentes conversacionales en islandés: despliegue con text-generation-inference o transformers para validar flujos de chat antes de invertir en un modelo mayor.
- Generación aumentada por recuperación (RAG) en islandés: uso como generador final en pipelines que recuperan documentos en islandés, siempre que se ajuste la ventana de contexto real del modelo.
- Fine-tuning posterior específico de dominio: al estar bajo licencia Apache 2.0 y en formato safetensors, puede servir como punto de partida para ajustes en sectores como administración pública o educación en islandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): alrededor de 8 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 8,1 GB en safetensors.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones basadas en el número de parámetros, no publicadas por el autor).
- GPU recomendadas para servicio en producción: A100 40 GB, H100 80 GB o L40S, con margen amplio para contexto largo y concurrencia.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits, siempre que exista una conversión GGUF o AWQ, que el autor no ha publicado.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta del repositorio) y endpoints compatibles; llama.cpp, Ollama o vLLM requerirían conversión previa de los pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-is-Base-CPT-IR-SFT (este) | 4,02 B | no disponible | islandés | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4 B (familia Qwen3) | no disponible | multilingüe | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4 B (familia Qwen3) | no disponible | multilingüe | Apache 2.0 | Hugging Face |
| Otras variantes de la colección Instruction Residuals | 4 B (misma base) | no disponible | islandés | Apache 2.0 | Hugging Face |

La comparación directa con modelos islandeses de tamaño similar no está disponible en la información proporcionada. Frente a Qwen3-4B y Qwen3-4B-Base, la diferencia principal es el dominio del islandés y la receta de recuperación de instrucciones, a costa de posibles regresiones en otros idiomas no evaluadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-4B y de FineWeb2, puede heredar sesgos del corpus original y del texto islandés filtrado.
- Riesgo de alucinación: no evaluado; el ajuste SFT sobre datos traducidos automáticamente puede introducir errores de traducción en las respuestas.
- Limitaciones de contexto e idioma: el campo language declara únicamente islandés; no hay garantía de buen rendimiento en otros idiomas tras el CPT, y la longitud de contexto efectiva no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin benchmarks publicados; la calidad del ajuste SFT depende de la calidad de la traducción automática de Smol-SmolTalk al islandés.
- El residuo de instrucción con α = 1 es una elección de diseño del estudio; no se documenta sensibilidad a otros valores de α ni evaluación de regresiones en tareas originales de Qwen3-4B.
- No se han publicado conversiones a GGUF, AWQ o GPTQ, por lo que el despliegue en entornos con llama.cpp u Ollama requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-is-Base-CPT-IR-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo instruct de referencia: https://huggingface.co/Qwen/Qwen3-4B
- Colección del estudio Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Smol-SmolTalk en islandés: https://huggingface.co/datasets/liu-nlp/smol-smoltalk-icelandic
