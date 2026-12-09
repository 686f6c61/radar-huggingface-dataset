# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored es un ajuste fino del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six, orientado a la compilación de prompts para motores de generación de imágenes. El modelo toma como entrada texto e imágenes y produce prompts estructurados para MOSS-Image (en sus variantes MOSS_PHOTO, MOSS_ANIME y MOSS_COMIC), NovelAI V5, Krea 2 y Anima 2.9B. Se distribuye con licencia Apache 2.0 y un total de 9.409.813.744 parámetros.

La propuesta del autor combina un proceso de "abliteration" de baja distorsión (eliminación de mecanismos de rechazo) con un post-entrenamiento en varias fases que incluye SFT específico de dominio y alineación de preferencias con 600 pares curados. El objetivo declarado es mantener las capacidades del modelo base mientras se eliminan las respuestas de rechazo y se especializa en la generación de prompts para motores visuales, incluyendo la ingeniería inversa de imagen a prompt, para lo cual conserva intacto el módulo visual.

El modelo está pensado para ejecutarse en hardware de consumo, con un requisito declarado de aproximadamente 5,5 GB de VRAM en cuantización, y dispone de versiones GGUF, MLX de 4 y 6 bits, además de los pesos BF16 completos. Es relevante para quienes necesitan un compilador de prompts multimodal local sin restricciones de contenido y con soporte para varios motores de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (imatrix), MLX 4-bit, MLX 6-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre visual, y hereda su arquitectura image-text-to-text. El autor declara tres fases de entrenamiento: primero un SFT específico de dominio sobre un corpus de compilación de prompts multi-motor con preservación de capacidades nucleares ("forgetting-resistant"); después una alineación de preferencias estricta de esquema con 600 pares curados para eliminar la deriva de etiquetas y esquemas; y finalmente una abliteration de baja distorsión mejorada, en la que el módulo `model.visual` se mantiene intacto al 100 % para permitir la ingeniería inversa de imagen a prompt.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas como RLHF o DPO más allá de la alineación de preferencias mencionada. Tampoco se detallan innovaciones de decodificación o atención. El resultado es un modelo con rechazo cero ("zero-refusal") orientado a la generación de prompts estructurados.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Compilación de prompts estructurados para MOSS-Image (MOSS_PHOTO, MOSS_ANIME, MOSS_COMIC), NovelAI V5, Krea 2 y Anima 2.9B.
- Ingeniería inversa de imagen a prompt gracias a la torre visual preservada.
- Procesamiento multimodal image-text-to-text.
- Comportamiento "zero-refusal" / sin rechazo por abliteration.
- Modo de razonamiento configurable mediante etiquetas think (enable_thinking).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Compilación de prompts para NovelAI V5: el modelo transforma una descripción en lenguaje natural en un prompt con el esquema y las etiquetas exactas de NAI5, evitando la deriva de esquema gracias a la alineación de preferencias.
- Ingeniería inversa de imagen a prompt: a partir de una imagen de referencia, el modelo genera el prompt correspondiente para reproducir el estilo en MOSS-Image o Krea 2, aprovechando la torre visual intacta.
- Generación de prompts para anime y cómic: uso de las variantes MOSS_ANIME y MOSS_COMIC para producir prompts con la estructura adecuada a cada motor.
- Automatización de pipelines creativos: integración del modelo en flujos que convierten briefs de texto en prompts listos para un motor de imagen, reduciendo la intervención manual.
- Asistencia a artistas y creadores: un asistente local que reformula ideas en prompts optimizados para distintos motores según el estilo deseado.
- Despliegue local en hardware de consumo: ejecución en GPUs de gama media con unos 5,5 GB de VRAM en cuantización, útil para prototipado sin depender de la nube.
- Experimentación en investigación sobre alineación y abliteration: el modelo sirve como caso de estudio de eliminación de rechazo con preservación de capacidades.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks oficiales comparando con el modelo base Qwen/Qwen3.5-9B, pero los valores numéricos no están presentes en la información proporcionada (la tabla aparece sin filas de datos). Se indica que las evaluaciones se realizaron sobre el 100 % del conjunto de test con vLLM 0.34.0, lm-evaluation-harness 0.4.13, EvalPlus 0.3.1, decodificación greedy, seed 42 y enable_thinking=False, sobre las tareas IFEval, GSM8K, ARC-Challenge y HumanEval+.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5 GB en cuantización según el autor; el repo BF16 completo ocupa 38,2 GB en disco (los pesos BF16 se citan como 18 GB).
- GPU recomendadas: cualquier GPU de consumo con al menos ~6 GB de VRAM para cuantización; A100/H100 para BF16 y servidores de alta concurrencia.
- Cabe en GPU de consumo: sí, en cuantización GGUF o MLX; las versiones MLX 4-bit y 6-bit están pensadas para Apple Silicon de 8-16 GB y 16 GB+ de RAM unificada respectivamente.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (GGUF), mlx-lm (MLX), vLLM y SGLang (BF16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored | 9,4 B | no disponible | Apache 2.0 | Compilador de prompts multimodal sin rechazo |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Apache 2.0 | Modelo multimodal generalista con rechazo |
| Otros compiladores de prompts para motores de imagen | no disponible | no disponible | no disponible | Especializados en un único motor |

No se dispone de datos de rendimiento comparativo numérico en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration para eliminar el rechazo, por lo que puede generar contenido sensible o inapropiado; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de 9 B, especialmente en prompts largos o esquemas complejos.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica, lo que dificulta planificar usos con documentos o imágenes de gran tamaño.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen3.5-9B.
- El ajuste está altamente especializado en compilación de prompts; su rendimiento en tareas generales puede degradarse respecto al base.
- No se documentan resultados numéricos de benchmarks en la información disponible, lo que impide validar las afirmaciones de preservación de capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Versión GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Versión MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Versión MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Colección del autor: https://huggingface.co/collections/master-is-six/gguf-rp-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Trazas de evaluación: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
