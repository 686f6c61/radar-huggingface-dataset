# 96kevinli29/Qwen3-4B-Qwen27B-Distill

## Resumen

Qwen3-4B-Qwen27B-Distill es un ajuste fino de parámetros completos (SFT) sobre Qwen/Qwen3-4B-Base, publicado por el usuario 96kevinli29 en Hugging Face. El objetivo es especializar un modelo pequeño de 4B parámetros en la resolución de problemas matemáticos mediante razonamiento largo paso a paso: el modelo razona dentro de un bloque delimitado por etiquetas think y emite la respuesta final encerrada en `\boxed{}`. La relevancia radica en que acerca capacidades de cadena de pensamiento larga (long-CoT) a un tamaño desplegable en hardware modesto, mediante destilación de trazas generadas por un modelo mayor (Qwen3.8-27B en modo thinking).

El entrenamiento se apoya en 5.743 problemas matemáticos con trazas de razonamiento largo generadas por el modelo profesor y filtradas por corrección verificada. Se trata de un modelo puramente de texto, con licencia Apache 2.0, pesos en safetensors y entrenado únicamente en inglés. No incorpora RLHF ni optimización por preferencias: es SFT supervisado sobre datos destilados.

Con apenas 400 descargas y 0 likes en el momento de la consulta, es un artefacto de investigación más que un modelo de producción. Su interés está en servir como referencia de destilación long-CoT a escala 4B y en su integración sencilla con vLLM mediante la plantilla de chat de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Base), no disponible el detalle interno de capas y dimensiones |
| Parámetros totales | 4.022.468.096 (4,02B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado con secuencias de hasta 16k tokens; ejemplo de despliegue con `max_model_len=20480` |
| Tipos de cuantización | no disponible (el repo publica safetensors sin cuantizaciones oficiales) |
| Idiomas soportados | inglés (según model card y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only de 4,02B parámetros, y aplica un ajuste fino de parámetros completos durante 5 épocas, con batch size 32, learning rate 2e-5 y longitud de secuencia de hasta 16k tokens. El conjunto de entrenamiento consta de 5.743 problemas matemáticos con trazas de razonamiento largo generadas por Qwen3.8-27B en modo thinking, filtradas para conservar únicamente las trazas cuya respuesta final era verificablemente correcta. El token de fin de secuencia se fija a `<|im_end|>`.

El formato de entrenamiento usa la plantilla de chat de Qwen: el turno del asistente se compone de un bloque delimitado por etiquetas think seguido de la solución final, y se añade al prompt el sufijo "Please reason step by step, and put your final answer within \boxed{}.". No se documenta uso de DPO, RLHF ni decodificación especulativa; la innovación principal es la destilación de trazas long-CoT de un profesor de 27B a un alumno de 4B.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso con cadena de pensamiento larga (hasta 16k tokens de presupuesto).
- Resolución de problemas de competición (AIME, AMC, MATH-500) con respuesta final en formato `\boxed{}`.
- Modo thinking explícito mediante etiquetas think, seguido de respuesta final estructurada.
- Generación de texto conversacional con la plantilla de chat de Qwen.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repo.
- No soporta tool calling ni function calling de forma específica (no entrenado para ello).
- No soporta visión, audio ni otras modalidades.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Resolución asistida de problemas de competición matemática: el modelo genera cadenas de razonamiento largas y verificables, adecuado para entornos educativos donde se quiere mostrar el desarrollo paso a paso y la respuesta final en `\boxed{}`.
- Generación de datos sintéticos de razonamiento matemático: sus trazas long-CoT pueden usarse como corpus de destilación para modelos aún más pequeños, dado que el modelo fue entrenado precisamente con ese tipo de datos.
- Evaluación de pipelines de razonamiento: sirve como baseline de 4B con modo thinking para comparar estrategias de decodificación (temperatura, top-p, presupuesto de tokens) en tareas de matemáticas.
- Investigación en destilación long-CoT: permite estudiar la transferencia de capacidades de un profesor de 27B a un alumno de 4B con SFT supervisado y filtrado por corrección.
- Despliegue en hardware de consumo para prototipos matemáticos: con 4,02B parámetros y pesos safetensors, puede servirse con vLLM o llama.cpp en GPUs de gama alta de consumo, aunque el presupuesto de 16k tokens eleva los requisitos de memoria.
- Tutoría automatizada de matemáticas en inglés: puede integrarse en un chat multi-turno para explicar resoluciones, siempre que se acepte que no está ajustado para seguridad conversacional ni para otros dominios.
- Benchmarking interno de modelos pequeños: útil como referencia de precisión en AIME, AMC y MATH-500 frente a otros modelos de 4B.

## Benchmarks y rendimiento

Evaluación en modo thinking con temperatura 0,6, top-p 0,95, top-k 20, presupuesto de 16.384 tokens y coincidencia estricta de respuesta (una respuesta truncada antes de la respuesta final cuenta como incorrecta). Precisión en porcentaje. Checkpoint evaluado: pesos raíz (época 5, paso 895).

| Benchmark | Este modelo | Qwen3-4B-Base |
|---|---|---|
| AIME 2025 (avg@32) | 8,4 | no disponible |
| AIME 2026 (avg@32) | 7,4 | 6,9 |
| AMC 2025 (avg@32) | 33,1 | 32,5 |
| MATH-500 (avg@8) | 70,5 | 69,3 |
| GPQA Diamond (avg@4) | 23,4 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 8 GB solo para pesos, más caché KV para contextos de hasta 16k-20k tokens, lo que en la práctica exige del orden de 16-24 GB según el presupuesto de tokens y el batch.
- En cuantización de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB, aunque el repo no publica cuantizaciones oficiales y habría que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para servir con contextos largos y batch alto; RTX 4090 (24 GB) viable para inferencia individual con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo de gama alta (RTX 4090, 3090) en fp16 con contexto limitado, y en GPUs de 16 GB si se cuantiza.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `max_model_len=20480`), transformers, text-generation-inference y endpoints compatibles; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Qwen27B-Distill | 4,02B | entrenado hasta 16k; despliegue 20k | Matemáticas long-CoT por destilación | Apache 2.0 | Hugging Face (400 descargas) |
| Qwen/Qwen3-4B-Base | 4,02B | no disponible | Base generalista | Apache 2.0 | Hugging Face (oficial) |
| Qwen3-4B (instruct) | 4,02B | no disponible | Instrucciones generales con modo thinking | Apache 2.0 | Hugging Face (oficial) |

La comparación directa de rendimiento solo está disponible frente a Qwen3-4B-Base en la tabla de benchmarks anterior. No se dispone de datos de benchmarks frente a otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 4B con salidas largas: muchas respuestas a problemas difíciles agotan el presupuesto de 16k tokens antes de emitir la respuesta final, lo que se contabiliza como error en la evaluación estricta.
- Entrenado exclusivamente en matemáticas: no está ajustado para seguridad conversacional, tool use ni dominios generales.
- Solo inglés: no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación en pasos intermedios y en la respuesta final, especialmente fuera del dominio matemático de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos destilados pueden estar sujetos a las condiciones de Qwen; conviene revisar la licencia del modelo profesor.
- Los checkpoints intermedios no han sido evaluados con benchmarks, por lo que no se recomienda su uso en producción.
- Repo de 40,2 GB con múltiples checkpoints: conviene descargar solo los pesos raíz para evitar consumo innecesario de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen27B-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
