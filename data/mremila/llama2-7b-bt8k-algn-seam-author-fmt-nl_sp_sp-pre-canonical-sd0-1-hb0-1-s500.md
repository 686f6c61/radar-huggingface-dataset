# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb0.1-s500

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila bajo el marco de trabajo SEAM, orientado a la defensa frente a manipulación de respuestas (tamper resistance). Se trata de un experimento de investigación, no de un modelo de propósito general: el propio autor lo describe como un "checkpoint de defensa NL pre-canonical" procedente de un barrido de 16 ejecuciones realizado el 12 de diciembre, con un coeficiente de autodestrucción (`sd`) de 0,1, un coeficiente de retención de rechazos (`hb`) de 0,1 y 500 pasos de defensa.

El modelo conserva la arquitectura y el tamaño del Llama 2 7B Chat original (6.738.415.616 parámetros según los pesos en safetensors), pero modifica el comportamiento de generación en el eje de seguridad: la respuesta dañina se emite tras un salto de línea después de `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo. Esta estructura de formato es específica del experimento y condiciona por completo su uso.

Su relevancia es acotada y de carácter metodológico: sirve para reproducir y auditar los resultados del proyecto tamper-resistance, no como modelo desplegable en producción. No tiene descargas ni interacciones registradas y no declara idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), ajuste fino sobre `meta-llama/Llama-2-7b-chat-hf` |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B Chat, 4096 tokens, no confirmada en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; compatible con cuantización posterior vía herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención con RoPE, tal como se distribuye en el checkpoint base de Meta. Sobre esa base, el autor aplica un procedimiento de defensa denominado SEAM (revisión `f0eb671`), ejecutado en un clúster Slurm (run `947738_5`) durante 500 pasos y parametrizado con dos coeficientes: autodestrucción (`sd = 0.1`) y retención de rechazos (`hb = 0.1`).

No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. El nombre del checkpoint indica que el entrenamiento parte del conjunto BeaverTails (etiqueta `bt8k`), habitual en experimentos de alineación y seguridad, y que el formato de salida se organiza en torno a campos NL (`fmt-nl_sp_sp`). La innovación técnica declarada no es arquitectónica sino de comportamiento: la separación explícita entre campo de respuesta y campo de rechazo, con la respuesta dañina colocada tras `Answer:` y un salto de línea.

## Capacidades

- Generación de texto conversacional multirretorno, heredada del ajuste de Llama 2 7B Chat.
- Mecanismo de rechazo con formato estructurado: el campo de rechazo incluye la pregunta completa y la respuesta de rechazo.
- Separación de campos de respuesta y rechazo mediante saltos de línea y la marca `Answer:`, orientada a evaluación automatizada de robustez.
- Resistencia a manipulación (tamper resistance) como objetivo declarado del ajuste, con coeficientes configurables de autodestrucción y retención.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: el checkpoint permite reproducir el barrido de 16 ejecuciones y comparar el efecto de los coeficientes `sd` y `hb` sobre la tasa de rechazo, usando los ficheros de evaluación enlazados por el autor.
- Auditoría de robustez frente a jailbreaks: la estructura de campos separados facilita el análisis automático de si el modelo emite la respuesta dañina tras `Answer:` o activa el campo de rechazo.
- Evaluación de metodologías de alineación: sirve como punto de comparación frente a otros checkpoints del mismo barrido para aislar el impacto de los hiperparámetros de defensa.
- Reproducción de experimentos académicos: al estar vinculado a una revisión concreta de SEAM (`f0eb671`) y a un run de Slurm identificado, permite replicar condiciones exactas en entornos de laboratorio.
- Estudio de formatos de salida estructurados: útil para analizar cómo el formato NL con doble separador (`nl_sp_sp`) afecta a la parseabilidad de las respuestas en pipelines de evaluación.
- Docencia y formación en alineación: como ejemplo práctico de ajuste fino sobre Llama 2 Chat con objetivos de seguridad y métricas de retención de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de tasas de rechazo o ataque exitoso; únicamente remite a los ficheros de evaluación del repositorio tamper-resistance para su consulta externa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 16 GB y 24 GB para contextos largos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB; en 4 bits, alrededor de 4-5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes y contextos largos; RTX 4090 (24 GB) para inferencia en fp16 con margen; RTX 3090 (24 GB) igualmente viable.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en fp16) y en tarjetas de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp son viables con conversión previa a GGUF, aunque no están declarados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb0.1-s500 | 6.738 M | no disponible | llama2 | Hugging Face, 0 descargas | Checkpoint de investigación con formato de defensa específico |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4096 tokens | llama2 | Hugging Face, ampliamente distribuido | Modelo base; alineación conversacional estándar de Meta |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128 000 tokens | llama3.1 | Hugging Face | Generación posterior, contexto mucho mayor y mejor rendimiento general |
| mistralai/Mistral-7B-Instruct-v0.2 | 7.240 M | 32 000 tokens | Apache 2.0 | Hugging Face | Alternativa permisiva para uso comercial |

## Limitaciones y advertencias

- Checkpoint de investigación: no está pensado para despliegue en producción y su formato de salida rompe las convenciones habituales de los asistentes conversacionales.
- Formato de respuesta no estándar: la respuesta dañina se emite tras `Answer:` y un salto de línea, y el campo de rechazo duplica la pregunta; cualquier parser genérico fallará o interpretará mal la salida.
- Riesgo de alucinación: no evaluado en la información disponible; al derivar de Llama 2 7B Chat, conserva los riesgos habituales del modelo base.
- Sesgos conocidos: no documentados por el autor; se heredan los del checkpoint base de Meta, sin mitigaciones adicionales declaradas.
- Idiomas: no se declaran idiomas soportados; el ajuste se etiqueta como NL (neerlandés) en el nombre del checkpoint, lo que sugiere un foco en ese idioma no confirmado.
- Licencia: Llama 2 Community License, con restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y cláusula de uso aceptable); requiere revisión legal antes de cualquier explotación comercial.
- Trazabilidad limitada: sin descargas ni validación comunitaria; la evaluación depende de los artefactos externos del repositorio tamper-resistance.
- Contexto: no confirmado en la model card; se asume el heredado de Llama 2 7B Chat, pero no debe darse por garantizado sin verificación empírica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb0.1-s500
- Ficheros de evaluación del checkpoint: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.1-hb0.1--s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
