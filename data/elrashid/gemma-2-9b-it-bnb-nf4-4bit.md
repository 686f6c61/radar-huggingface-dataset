# elrashid/gemma-2-9b-it-BNB-NF4-4bit

## Resumen

`elrashid/gemma-2-9b-it-BNB-NF4-4bit` es una copia cuantizada en 4 bits del modelo `google/gemma-2-9b-it`, generada por el usuario elrashid mediante la librería bitsandbytes en su variante NF4 (NormalFloat4). No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del Gemma 2 9B instruct original de Google, transformados a 4 bits y guardados en disco para evitar tener que recuantizar en cada carga. El repositorio ocupa 6,6 GB y contiene 9.241.705.984 parámetros en formato safetensors.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de 9B parámetros con calidad cercana al original en GPUs de consumo con VRAM limitada, a costa de una ligera pérdida de precisión numérica. Al derivar directamente de Gemma 2, hereda su arquitectura transformer con atención local/global alternada, su ventana de contexto de 8.192 tokens y su licencia Gemma, que impone restricciones de uso comercial.

Conviene subrayar que el autor no documenta ningún proceso de evaluación propio ni datos de rendimiento tras la cuantización; la model card se limita a indicar la herramienta, las versiones y el modo de generación de los pesos. Cualquier afirmación sobre calidad debe por tanto referenciarse al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, atención local/global alternada) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredado del modelo base) |
| Tipos de cuantizacion | NF4 de 4 bits (bitsandbytes), aritmética en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base es multilingue) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (cuantizados con bitsandbytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 2 9B instruct, un transformer decoder-only de Google con 42 capas, atención multi-cabeza con query/key normalizadas, activación GeGLU y normalización RMSNorm. Gemma 2 introduce atención local y global alternada (ventana deslizante de 4.096 tokens en capas pares y atención global completa en las impares) y logit soft-capping, lo que reduce el coste de atención en contextos largos. El modelo fue entrenado sobre billones de tokens de texto principalmente en inglés, con ajuste instructivo supervisado y RLHF.

La versión aquí descrita no reentrena ni modifica el modelo: aplica cuantización post-entrenamiento (PTQ) con bitsandbytes 0.50.2 sobre torch 2.13.0 y transformers 5.20.2, guardando el resultado como pesos NF4. La cuantización NF4 agrupa los pesos en bloques y los mapea a niveles cuantiles optimizados para distribuciones gaussianas, manteniendo escalas en bfloat16. No hay decodificación especulativa ni otras optimizaciones de inferencia incluidas en el repo.

## Capacidades

- Generación de texto instructiva y conversacional multi-turno, heredada de Gemma 2 9B IT.
- Razonamiento de nivel medio, matemáticas básicas y resolución de problemas paso a paso.
- Generación y explicación de código en lenguajes populares (Python, JavaScript, etc.).
- Comprensión y resumen de documentos largos hasta 8.192 tokens.
- Capacidades multilingües del modelo base (el autor no documenta idiomas concretos).
- No incluye visión, audio ni tool calling nativo documentado en esta versión.
- No se documenta modo de razonamiento explícito ni etiquetas think en esta copia.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con 6,6 GB de pesos, se puede cargar en una RTX 4090 o RTX 3090 y mantener conversaciones multi-turno con contexto de hasta 8K tokens sin depender de la nube.
- Generación de código en entornos con VRAM limitada: útil para autocompletar o explicar fragmentos en un IDE, aunque sin tool calling nativo documentado.
- Resumen y extracción de información de documentos: la ventana de 8.192 tokens permite procesar artículos, contratos o informes en una sola pasada.
- Prototipado rápido de aplicaciones LLM: al ser una copia lista para cargar con `transformers` y `bitsandbytes`, reduce el tiempo de arranque en experimentos.
- Fine-tuning con QLoRA sobre la base cuantizada: sirve como punto de partida para adaptaciones de dominio con bajo consumo de VRAM.
- Traducción y redacción asistida en varios idiomas, aprovechando las capacidades multilingües del modelo base.
- Evaluación comparativa de técnicas de cuantización: útil como referencia NF4 frente a GGUF o AWQ en estudios de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye evaluaciones del modelo cuantizado ni comparaciones con el original. Cualquier cifra de MMLU, HumanEval o GSM8K debería tomarse del modelo base `google/gemma-2-9b-it`, no de esta copia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB en 4 bits NF4 (pesos ~6,6 GB más overhead de activaciones y caché KV).
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080, A10G, L4; en A100/H100 cabe con holgura y permite mayor batch.
- Cabe en GPUs de consumo con 8 GB o más de VRAM; en 6 GB puede requerir contextos reducidos o offload parcial a CPU.
- Opciones de despliegue: `transformers` con `bitsandbytes` (requerido para NF4), vLLM con soporte bitsandbytes, TGI; no es compatible directamente con llama.cpp u Ollama, que esperan GGUF.
- Latencia y throughput: no disponibles; dependen de la GPU y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-BNB-NF4-4bit | 9,2B | 8.192 | NF4 4-bit | Gemma | Hugging Face |
| google/gemma-2-9b-it (original) | 9,2B | 8.192 | bf16/fp16 | Gemma | Hugging Face |
| Mistral 7B Instruct | ~7,2B | 32.768 | bf16, GGUF, AWQ | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | ~8B | 131.072 | bf16, GGUF, AWQ | Llama 3.1 Community | Hugging Face |

Frente al original, esta copia reduce el peso a la mitad aproximadamente a cambio de una pérdida de precisión no cuantificada. Frente a Mistral 7B o Llama 3.1 8B, ofrece contexto más corto (8K frente a 32K o 128K) y una licencia más restrictiva, pero mantiene la calidad de Gemma 2 en tareas de razonamiento y código.

## Limitaciones y advertencias

- La cuantización NF4 introduce pérdida de precisión respecto al modelo en bf16; el autor no documenta la magnitud de la degradación.
- Riesgo de alucinación inherente al modelo base, especialmente en preguntas factuales o fechas.
- Ventana de contexto limitada a 8.192 tokens, inferior a alternativas como Llama 3.1 o Mistral.
- Licencia Gemma: restricciones para uso comercial, obligación de incluir los términos y limitaciones de redistribución; revisar antes de desplegar en producción.
- No es compatible con llama.cpp, Ollama ni GGUF; requiere `transformers` y `bitsandbytes` en la versión indicada.
- El repositorio no incluye evaluación, idiomas documentados ni pipeline declarado; la trazabilidad de calidad depende del modelo base.
- Sin soporte documentado de tool calling ni visión en esta versión.
- Autor y repositorio sin descargas ni likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-BNB-NF4-4bit
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Documentación de bitsandbytes: https://huggingface.co/docs/bitsandbytes
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
