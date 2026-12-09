# akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v3

## Resumen

Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v3 es una edición de pesos sin entrenamiento (training-free weight edit) del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario akkikiki. El objetivo concreto es corregir una fuga lingüística conocida del modelo base: cuando responde en japonés, tiende a introducir caracteres y palabras en chino a mitad de frase. La edición toca únicamente la capa de salida (`lm_head`) y una capa de atención tardía, sin reentrenar ni hacer fine-tuning, de modo que el modelo se carga y ejecuta exactamente igual que el base.

El modelo base es un MoE (mezcla de expertos) de la familia Qwen4, con 35B de parámetros activos y cuantización FP8 nativa, y pipeline image-text-to-text, es decir, acepta entradas de imagen y texto. Esta versión mantiene esas capacidades y añade una corrección de sesgo hacia el japonés limpio, preservando el comportamiento en chino e inglés.

Es relevante porque demuestra una técnica de edición de pesos barata y reproducible para corregir sesgos de idioma en modelos multilingües grandes, sin degradar otras lenguas ni requerir datos de entrenamiento adicionales. El repo ocupa 60,2 GB y acumula 45 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), pipeline image-text-to-text |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | 35B (según nombre A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (modelo publicado en FP8); existen variantes BF16 del mismo autor |
| Idiomas soportados | ja, zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer con arquitectura de mezcla de expertos, con 35B de parámetros activos sobre un total de aproximadamente 56,8B, y pesos en FP8. Acepta entradas multimodales de imagen y texto (pipeline image-text-to-text). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación de esta ficha no está en el entrenamiento, sino en la edición de pesos: se modifica la capa de salida (`lm_head`) y una capa de atención tardía para suprimir la mezcla de chino en respuestas japonesas. No se realizó fine-tuning; la relación declarada con el modelo base es "finetune" en los metadatos, pero la model card aclara explícitamente que es una edición de pesos sin entrenamiento. El modelo se carga y ejecuta igual que el base, lo que facilita su adopción sin cambios en el pipeline de inferencia.

## Capacidades

- Generación de texto y razonamiento en japonés, chino e inglés.
- Respuesta multimodal: acepta entradas de imagen y texto (image-text-to-text).
- Modo de razonamiento con etiquetas think (thinking effort configurable, incluido "low").
- Respuesta en japonés sin fuga de chino: reducción de respuestas con chino del 57,8% al 9,9% en FP8 según el juez LLM.
- Preservación del chino: respuestas a prompts en chino en chino en el 97,5%–100% de los casos.
- Preservación del inglés: cambio de NLL en inglés de +0.000 frente al modelo sin editar.
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.
- No se menciona soporte de agentes o multi-step reasoning más allá del modo think.

## Casos de uso

- Atención al cliente en japonés: el modelo evita insertar caracteres chinos en respuestas a usuarios japoneses, lo que reduce la confusión y mejora la calidad percibida en conversaciones multi-turno.
- Generación de contenido editorial en japonés: redacción de artículos o fichas donde la pureza lingüística es crítica, con una tasa de fuga de chino inferior al 10% según el juez LLM.
- Localización de productos para el mercado japonés: traducción y adaptación de textos manteniendo terminología japonesa correcta y sin contaminación de caracteres simplificados.
- Asistentes multimodales: al aceptar imagen y texto, puede describir imágenes o responder preguntas sobre capturas en japonés sin mezclar chino.
- Sistemas de documentación técnica bilingües ja/en: el modelo preserva el inglés sin degradación (cambio de NLL +0.000) y mantiene el japonés limpio.
- Evaluación de sesgos lingüísticos: sirve como caso de estudio reproducible de edición de pesos para investigadores que quieran replicar la técnica en otros idiomas.
- Procesamiento de consultas con modo razonamiento: el 91% de las respuestas cierran el bloque think en FP8, lo que lo hace viable para tareas que requieren cadena de pensamiento en japonés.

## Benchmarks y rendimiento

Los datos provienen del arnés del autor: temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort low, semillas 7 y 8. Se comparan el modelo base FP8, las versiones v1, v2 y v3 (FP8) y una línea base SFT-only con LoRA.

| Métrica | Qwen4-35B-A3B-FP8 | v1 (FP8) | v2 (FP8) | v3 (FP8) | SFT-only (LoRA, FP8) |
|---|---|---|---|---|---|
| Respuestas en japonés con chino (juez LLM), 100 preguntas × 2 ↓ | 57,8% | 25,4% | 27,3% | 9,9% | 2,0% |
| Respuestas en japonés con caracteres chinos no JIS ↓ | 37,2% | 2,2% | 1,6% | 0,5% | 2,0% |
| Respuestas en japonés con solo chino en caracteres compartidos ↓ | 21,1% | 23,8% | 25,7% | 9,3% | 0,0% |
| Precisión factual en 100 preguntas (recall de entidades locales) ↑ | 84,5% | 84,5% | 84,0% | 84,0% | 39,5% (70,5% sin thinking) |
| Prompts en chino respondidos en chino (80 × 2 semillas) ↑ | 99,4% | — | 99,4% | 98,8% | 98,8% |
| Chino intencionado correcto (54 prompts × 2) ↑ | 72,2% | 66,7% | 73,1% | 75,9% | 57,4% |
| Cambio de NLL en inglés vs modelo sin editar ↓ | — | +0.000 | +0.000 | +0.000 | +0,39 |
| Cambio de NLL en japonés vs modelo sin editar ↓ | — | — | -0,004 | +0,019 | — |
| Bloque think cerrado ↑ / terminado en 1.024 tokens ↑ / degenerado ↓ | 91,5% / 87,5% / 0,0% | 92,0% / 85,0% / 0,5% | 91,5% / 88,5% / 0,0% | 91,0% / 85,0% / 1,0% | 49,5% / 84,5% / 15% |

En prompts retenidos (no usados para construir la edición), v3 (FP8) reduce las respuestas con chino al 11,5% en preguntas de entidades (frente al 54,1% del base) y al 22,9% en tareas generales (frente al 83,0%). En prompts en inglés con instrucción de responder en japonés, baja al 19,1% (frente al 74,8%). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 57 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 64–80 GB de VRAM.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU con GPUs de 24–48 GB.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en FP8 sin cuantización adicional; requeriría cuantizaciones de 4 bits no publicadas por el autor.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI compatibles con safetensors FP8; llama.cpp/Ollama requerirían conversión a GGUF no disponible en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | ~56,8B totales / 35B activos | no disponible | apache-2.0 | Hugging Face | Fuga de chino en japonés del 57,8% |
| Este modelo (v3 FP8) | ~56,8B totales / 35B activos | no disponible | apache-2.0 | Hugging Face | Fuga reducida al 9,9%, sin coste en inglés |
| v2 (FP8) del mismo autor | ~56,8B totales / 35B activos | no disponible | apache-2.0 | Hugging Face | Fuga del 27,3%, peor que v3 |
| SFT-only baseline (LoRA, FP8) | ~56,8B totales / 35B activos | no disponible | no disponible | Hugging Face | Fuga del 2,0% pero precisión factual del 39,5% y 15% de degeneración |

La comparativa se limita a variantes del mismo modelo base y a la línea base SFT citada por el autor, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La edición de pesos es específica para la fuga de chino en japonés; no corrige otros sesgos lingüísticos ni de contenido.
- Persiste un 9,9% de respuestas en japonés con chino según el juez LLM, y un 0,5% con caracteres no JIS; no es una eliminación total.
- La precisión factual en preguntas japonesas baja ligeramente respecto al base (84,0% frente a 84,5% en FP8).
- El cambio de NLL en japonés es +0,019 (empeora ligeramente) frente a -0,004 de v2; hay un pequeño coste en la fluidez japonesa.
- El 1,0% de las respuestas degeneran en repeticiones y el 85,0% termina dentro de 1.024 tokens; el 9% no cierra el bloque think en FP8.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda validación en producción.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- Solo se declaran soportados ja, zh y en; el rendimiento en otros idiomas no está evaluado.
- La evaluación se basa en un juez LLM (DeepSeek V4.1 Flash 1017) y semillas concretas, lo que introduce dependencia del evaluador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Versión BF16 v3: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Versión FP8 v3 (esta ficha): https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Versión BF16 v2: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Versión FP8 v2: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Versión BF16 v1: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Versión FP8 v1: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
