# MSGEncrypted/ministral3-8b-instruct-insurance-sft-full

## Resumen

`ministral3-8b-instruct-insurance-sft-full` es un ajuste fino completo (full fine-tune) del modelo `mistralai/Ministral-3-8B-Instruct-2512-BF16` de Mistral AI, publicado por el usuario MSGEncrypted en Hugging Face. El modelo se ha entrenado con supervisión (SFT) sobre un conjunto de datos del dominio asegurador en francés (`insurance_train.jsonl`, 27 filas, 20,6 KiB) mediante la herramienta Halo de White Circle, en el marco de la competición Halo (track `ft-mistral`).

Se trata de un experimento emparejado ("matched experiment") cuyo objetivo es demostrar la mejora del ajuste sobre el modelo base en tareas de aseguradoras en francés con evaluación open-book, incluyendo métricas de exactitud, fidelidad de citas, rechazo y abstención. El checkpoint publica los pesos completos (16,6 GiB) y la arquitectura subyacente es la del modelo base Mistral 3 de 8.918.026.240 parámetros, con capacidades de entrada imagen-texto según los tags del Hub.

Su relevancia es limitada pero ilustrativa: muestra un flujo reproducible de ajuste fino completo con Halo sobre un modelo Mistral 3 de 8B y publica los resultados de evaluación junto con los artefactos de entrenamiento, lo que permite auditar el proceso. No obstante, el tamaño mínimo del dataset y el alcance restringido al dominio asegurador en francés lo convierten en una prueba de concepto más que en un modelo listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer decoder-only), según tags `mistral3` |
| Parámetros totales | 8.918.026.240 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length` 2048) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; el repo ocupa 35,7 GB) |
| Idiomas soportados | francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only de Mistral 3 con 8.918.026.240 parámetros. El ajuste es un full fine-tune supervisado (`use_peft: False`) ejecutado con Halo (`public.ecr.aws/whitecircle/halo:hopper-1.3.0`) en una única NVIDIA H100 80GB en Modal, con un tiempo de pared de 0,04 h.

Los hiperparámetros declarados son: `learning_rate` 1e-05, scheduler coseno, `warmup_steps` 2, 1 época, `max_steps` 100, batch por dispositivo 1, acumulación de gradientes 4, `max_length` 2048, `packing` desactivado y semilla 42. El dataset de entrenamiento es `fr_regulated/insurance_train.jsonl` con 27 filas y 20,6 KiB. No se menciona RLHF, DPO ni decodificación especulativa. El autor indica que los benchmarks de evaluación están catalogados como `train_policy: never` y no formaron parte de la mezcla de entrenamiento, aunque aclara que esto es una declaración sobre la selección y no una auditoría de decontaminación por n-gramas.

## Capacidades

- Generación de texto conversacional en francés, con plantilla de chat aplicada.
- Respuesta a preguntas del dominio asegurador en modalidad open-book (con documentos de referencia).
- Fidelidad de citas (`citation_faithfulness`): el modelo cita las fuentes proporcionadas.
- Rechazo (`refusal_accuracy`) y abstención (`abstention_accuracy`) ante consultas fuera de alcance o sin evidencia suficiente.
- Capacidad de entrada imagen-texto declarada en los tags del Hub (`image-text-to-text`), heredada del modelo base Mistral 3.
- No se documenta soporte explícito de tool calling, function calling, modo agente ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Atención al cliente aseguradora en francés: el modelo puede gestionar consultas sobre pólizas y coberturas con respuestas citadas, aprovechando la métrica de fidelidad de citas entrenada.
- Asistencia a agentes de seguros: generación de borradores de respuesta con abstención cuando la consulta excede el alcance documentado, gracias a las métricas de rechazo y abstención.
- Búsqueda aumentada (RAG) sobre documentación regulatoria francesa: el modelo fue ajustado para responder en modo open-book y citar fuentes, lo que encaja con pipelines RAG sobre normativa y condiciones generales.
- Clasificación y enrutado de consultas: uso de la capacidad de abstención para derivar casos ambiguos a revisión humana en lugar de alucinar.
- Pruebas de concepto de ajuste fino con Halo: el repositorio incluye configuración y scripts reproducibles, útil para equipos que quieran replicar el flujo SFT completo sobre Mistral 3.
- Evaluación comparativa de modelos base frente a ajustados: el checkpoint sirve como referencia emparejada para medir el impacto del SFT en tareas de dominio.
- Prototipado de asistentes multimodales en francés: los tags indican soporte imagen-texto heredado del base, aunque no hay evaluación específica de visión en la información disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), con harness lm-eval 0.4.13, backend `hf`, bf16, semilla 1234 y plantilla de chat aplicada. Promedio sobre 1 semilla; no se evalúa significación estadística.

| Benchmark | Split | n | Shots | Métrica | Ajustado | Base | Δ |
|---|---|---:|---:|---|---:|---:|---:|
| Insurance-FR (open-book) | test | 11 | 0 | accuracy | 1.0000 | 0.6364 | +0.3636 |
| Insurance-FR (open-book) | test | 11 | 0 | citation_faithfulness | 1.0000 | 0.6364 | +0.3636 |
| Insurance-FR (open-book) | test | 11 | 0 | refusal_accuracy | 1.0000 | 0.6364 | +0.3636 |
| Insurance-FR (open-book) | test | 11 | 0 | abstention_accuracy | 1.0000 | 0.6364 | +0.3636 |

Pérdida en retención (held-out loss, `test_size` separado del fichero de entrenamiento):

| Modelo | Loss |
|---|---:|
| Base (step 0) | 2.7859 |
| Ajustado | 0.0009 |
| Δ | -2.7850 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Todas las métricas son autoinformadas y no verificadas (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos (8,9 mil millones de parámetros × 2 bytes) más overhead de activaciones y KV cache; el repo ocupa 35,7 GB por incluir artefactos adicionales.
- GPU recomendadas: NVIDIA H100 80GB (usada en entrenamiento), A100 40/80GB para inferencia cómoda en BF16.
- GPU de consumo: en BF16 no cabe en tarjetas de 16 GB; con cuantización a 8 bits o 4 bits (no publicada en el repo, pero posible con herramientas estándar) podría caber en RTX 4090 (24 GB) y, en 4 bits, en GPUs de 12-16 GB.
- Opciones de despliegue: `transformers` (pipeline `text-generation` con `dtype="bfloat16"` y `device_map="auto"`), vLLM y TGI si el modelo base Mistral 3 está soportado; llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `MSGEncrypted/ministral3-8b-instruct-insurance-sft-full` | 8,918 M | no disponible | Apache 2.0 | Hugging Face | SFT de dominio asegurador en francés, dataset de 27 filas |
| `mistralai/Ministral-3-8B-Instruct-2512-BF16` | 8,918 M | no disponible | Apache 2.0 | Hugging Face | Modelo base; 0,6364 en Insurance-FR open-book |
| Mistral 7B Instruct | 7,3 B | 8.192 (referencia) | Apache 2.0 | Hugging Face | Alternativa genérica de Mistral; no evaluada en esta ficha |
| Llama 3.1 8B Instruct | 8,0 B | 131.072 (referencia) | Llama 3.1 Community License | Hugging Face | Alternativa de tamaño similar; licencia no Apache |

Los datos de Mistral 7B y Llama 3.1 8B se incluyen como referencia de categoría; no hay comparación directa publicada en la información disponible.

## Limitaciones y advertencias

- Experimento emparejado, no una submission de competición: el autor lo declara explícitamente.
- Dataset de entrenamiento extremadamente pequeño (27 filas, 20,6 KiB): alto riesgo de sobreajuste; la pérdida held-out de 0,0009 sugiere memorización más que generalización.
- Evaluación con n=11 y 1 semilla: resultados no estadísticamente significativos y no verificados.
- Sin evaluación de seguridad ni red-teaming.
- Idioma limitado a francés; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación en consultas fuera del dominio asegurador o sin documentos de referencia.
- Hereda las limitaciones y términos de licencia del modelo base Mistral 3.
- Aunque la licencia es Apache 2.0, conviene verificar las obligaciones del modelo base antes de uso comercial.
- No se incluyen pesos cuantizados ni formato GGUF; el despliegue en hardware de consumo requiere conversión manual.
- La declaración de que los benchmarks no formaron parte del entrenamiento es una afirmación de selección, no una auditoría de decontaminación.

## Enlaces

- Hugging Face: https://huggingface.co/MSGEncrypted/ministral3-8b-instruct-insurance-sft-full
- Evaluación (raw per-task summaries): https://huggingface.co/MSGEncrypted/ministral3-8b-instruct-insurance-sft-full/tree/main/eval
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Halo (White Circle): https://whitecircle.com/halo/competition
- Imagen de entrenamiento Halo: `public.ecr.aws/whitecircle/halo:hopper-1.3.0`
