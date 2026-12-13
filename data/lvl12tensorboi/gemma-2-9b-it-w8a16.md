# lvl12tensorboi/gemma-2-9b-it-W8A16

## Resumen

`lvl12tensorboi/gemma-2-9b-it-W8A16` es una versión cuantizada a INT8 de `google/gemma-2-9b-it`, publicada por el usuario lvl12tensorboi. Se trata de una compresión exclusiva de pesos (W8A16): los pesos se almacenan en enteros de 8 bits mientras que las activaciones y el cómputo se mantienen en BF16, de modo que el modelo conserva la dinámica numérica del original pero ocupa aproximadamente la mitad de memoria en disco y en VRAM.

El modelo no introduce cambios arquitectónicos ni de entrenamiento respecto al original: es un Gemma 2 de 9.000 millones de parámetros, transformer decoder-only denso con atención alternada local/global, destilado por Google y ajustado con instrucciones. Su propósito declarado es servir como pieza de un estudio sobre cómo la cuantización afecta al comportamiento de conformidad social en modelos de lenguaje, comparando copias generadas con el mismo pipeline y distinto número de bits.

La relevancia práctica es doble: por un lado ofrece un punto de partida INT8 listo para servir con vLLM que reduce requisitos de VRAM frente al BF16; por otro, su valor experimental es limitado para producción porque el repositorio está vacío (0,0 GB) en el momento de la consulta y no se han publicado evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 2), con atención alternada local y global |
| Parametros totales | 9.000 millones (heredados de google/gemma-2-9b-it) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Gemma 2 9B soporta 8.192 tokens) |
| Tipos de cuantizacion | INT8 en pesos (W8A16), GPTQ con escalas por grupo de 128 pesos; activaciones en BF16; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Gemma Terms of Use, sujeta a la Gemma Prohibited Use Policy |
| Formato de pesos | compressed-tensors (compatible con vLLM); no se indica disponibilidad de GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 9B: un transformer decoder-only denso con normalización RMSNorm, activación GeGLU, atención con ventana deslizante alternada entre capas locales y globales, y logit soft-capping. El modelo original fue preentrenado por Google sobre un corpus multilingüe mayoritariamente en inglés y posteriormente ajustado con instrucciones y preferencias humanas (RLHF). Esta copia no modifica ninguno de esos aspectos: solo sustituye los pesos BF16 por pesos INT8.

El proceso de cuantización se realizó con `llm-compressor` 0.15.0 mediante GPTQ: los pesos se redondean uno a uno y el resto se ajusta para compensar el error introducido, usando como calibración 512 conversaciones de `HuggingFaceH4/ultrachat_200k` (split `train_sft`), formateadas con la plantilla de chat del modelo y truncadas a 2.048 tokens. Se aplica una escala por cada grupo de 128 pesos y se deja `lm_head` en precisión completa. Los hiperparámetros exactos están en el `recipe.yaml` del repositorio. No hay innovaciones adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones de Gemma 2 9B.
- Razonamiento y respuesta a preguntas en formato instructivo.
- Generación de código y resolución de problemas matemáticos de complejidad media, según las capacidades del modelo base.
- Soporte de plantilla de chat propia de Gemma 2 (turnos `user`/`model`).
- Capacidades multilingües del modelo base (no declaradas explícitamente en esta copia).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en esta model card.
- No se mencionan etiquetas think ni modos de pensamiento explícitos.

## Casos de uso

- Servicio de chat con vLLM en una sola GPU: al mantener los pesos en INT8, el modelo cabe en GPUs de 24 GB con margen para caché KV, lo que permite desplegar un asistente conversacional con el comando `vllm serve` indicado por el autor.
- Investigación sobre cuantización y comportamiento: el modelo forma parte de la colección "Conformity under quantization", diseñada para medir cómo varía la conformidad del modelo ante desacuerdos de otros agentes según el número de bits, usando copias generadas con el mismo pipeline.
- Evaluación comparativa de precisión numérica: sirve como referencia INT8 frente a la versión BF16 para medir degradación en tareas de razonamiento y generación de código en pipelines de evaluación propios.
- Prototipado de asistentes con contexto medio: adecuado para aplicaciones de resumen, redacción y respuesta a preguntas donde el ahorro de VRAM permite ejecutar el modelo junto a otros servicios en la misma máquina.
- Generación aumentada por recuperación (RAG) en entornos con presupuesto de memoria ajustado: la ventana de contexto del modelo base permite incluir varios fragmentos recuperados, y la cuantización reduce el coste por instancia.
- Fine-tuning ligero o adaptadores sobre una base INT8: útil cuando se quiere partir de un checkpoint de menor huella para experimentos con LoRA, siempre que la herramienta de entrenamiento soporte compressed-tensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB solo para pesos INT8, más caché KV y overhead del runtime; en la práctica, entre 12 y 18 GB según longitud de contexto y batch.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para despliegues cómodos; RTX 3090 y GPUs de 24 GB son suficientes para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con contextos cortos, en GPUs de 16 GB.
- Opciones de despliegue: vLLM es la vía documentada por el autor; el formato compressed-tensors también es compatible con herramientas del ecosistema vLLM. No se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lvl12tensorboi/gemma-2-9b-it-W8A16 | 9B | no disponible (base: 8.192) | INT8 W8A16, GPTQ | Gemma Terms of Use | Repositorio vacío (0,0 GB) en la fecha de consulta |
| google/gemma-2-9b-it | 9B | 8.192 | BF16 | Gemma Terms of Use | Disponible en Hugging Face |
| google/gemma-2-9b-it (variantes GPTQ/AWQ de la comunidad) | 9B | 8.192 | INT4/INT8 | Gemma Terms of Use | Múltiples repositorios comunitarios |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131.072 | BF16 y variantes cuantizadas | Llama 3.1 Community License | Disponible en Hugging Face |

No se dispone de datos de rendimiento de esta copia que permitan comparar calidad frente a las alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El repositorio figura con tamaño 0,0 GB en la información disponible, lo que sugiere que los pesos pueden no estar subidos o que el dato está desactualizado; conviene verificar antes de usarlo.
- No hay benchmarks publicados: se desconoce la degradación real frente al modelo base en BF16.
- La cuantización GPTQ con calibración de solo 512 conversaciones puede introducir sesgos hacia el dominio de `ultrachat_200k` y degradar el rendimiento en otros registros.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos conocidos del modelo base Gemma 2 (género, idioma, dominio cultural) que esta copia hereda sin corrección.
- Idiomas soportados no declarados en esta ficha; el modelo base está orientado principalmente al inglés.
- Uso comercial permitido bajo los Gemma Terms of Use, pero sujeto a la Gemma Prohibited Use Policy y a las obligaciones de atribución de dicha licencia.
- El autor declara que el modelo se creó con fines de investigación sobre conformidad; no hay evidencia de validación para producción.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvl12tensorboi/gemma-2-9b-it-W8A16
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización: https://github.com/vllm-project/llm-compressor
- Colección del estudio: https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
