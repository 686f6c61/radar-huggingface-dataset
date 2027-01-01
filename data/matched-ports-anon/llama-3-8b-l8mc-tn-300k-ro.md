# matched-ports-anon/Llama-3-8B-l8mc-TN-300k-ro

## Resumen

Llama-3-8B-l8mc-TN-300k-ro es un checkpoint de referencia publicado por el autor anónimo "matched-ports-anon" (usuario anónimo de Hugging Face asociado a un artículo en revisión) como parte de un benchmark sobre portabilidad de ajustes de instrucción entre modelos relacionados. El modelo parte de MathGenie/MathCoder2-Llama-3-8B, una versión de Llama 3 de 8B especializada en matemáticas y código, y se ha reentrenado con la receta más fuerte del benchmark (denominada "300k-ro": 300.000 ejemplos, pérdida solo sobre tokens de respuesta).

Su importancia es metodológica, no de producto: se publica para que las puntuaciones de referencia del benchmark puedan reproducirse y para comparar métodos de porting contra el modelo realmente entrenado. No es un producto de chat. La arquitectura es la de Llama 3 8B (transformer denso, 8.030.261.248 parámetros totales), con un contexto nativo de 128.000 tokens en el modelo base y una ventana efectiva de entrenamiento truncada a 1.024 tokens.

No tiene apenas tracción pública (0 descargas, 0 likes en el momento de la ficha) y su licencia es la Meta Llama 3 Community License, con restricciones de uso y requisitos de aceptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3 / Llama-3-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenamiento truncado a 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en bfloat16 |
| Idiomas soportados | no disponible; la model card indica que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | safetensors (en fragmentos), float32 convertido a bfloat16; incluye config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |
| Modelo base | MathGenie/MathCoder2-Llama-3-8B (commit 9a80e46ae403a3a3ebc4a304856eb009e314549e) |
| Familia base | NousResearch/Meta-Llama-3-8B (commit 315b20096dc791d381d514deb5f8bd9c8d6d3061) |
| Paso de entrenamiento | final (9.301 de 9.301 pasos de optimizador) |
| Tamaño del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3 con 8.030.261.248 parámetros. Se ha obtenido mediante ajuste fino completo (full-parameter supervised fine-tuning) del checkpoint MathGenie/MathCoder2-Llama-3-8B, que a su vez desciende de NousResearch/Meta-Llama-3-8B. El entrenamiento se realizó con TRL SFTTrainer y transformers 5.17.0, en una sola época (9.301 pasos de optimizador), con batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente en 1.0), learning rate máximo de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Se usaron pesos en float32 con autocast en bfloat16, checkpointing de gradiente, semilla de entrenamiento 0 y semilla de datos 0, sobre una única NVIDIA H200 por ejecución.

Los datos son la mezcla SFT de Tulu 3 liberada con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split de train), barajada con semilla 0, tomando las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres; tras eliminar conversaciones sin tokens de respuesta dentro del límite de longitud, se usaron 297.625. El formato emplea la plantilla de chat de NousResearch/Meta-Llama-3-8B-Instruct (tokenizer y plantilla usados también en entrenamiento), la pérdida se calcula únicamente sobre los tokens de respuesta y las secuencias se truncan a 1.024 tokens. La receta incluye Persona-IF, una componente escrita para los tipos de restricción que evalúa IFEval. No hay optimización de preferencias (DPO o similar), ni tuning de seguridad, ni evaluación de seguridad.

## Capacidades

- Generación de texto conversacional de un solo turno (supervisado con la plantilla de Llama-3-8B-Instruct); el propio autor advierte que no está pensado como asistente.
- Ajuste fino especializado en matemáticas y código, heredado del modelo base MathCoder2-Llama-3-8B.
- Seguimiento de instrucciones restringidas, evaluado con IFEval (prompt-level strict).
- Capacidad multilingüe no medida: los datos son mayoritariamente en inglés y no se midió calidad en otros idiomas.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no documentado en la información disponible.

## Casos de uso

- Reproducción de resultados del benchmark: usar el checkpoint como referencia nativa (T_N) para recomputar las puntuaciones del artículo con los scorers oficiales (vLLM 0.31.0 + lm-evaluation-harness 0.4.13, decodificación greedy en bfloat16).
- Comparación de métodos de porting: comparar la fidelidad de una técnica de transferencia de tuning (por ejemplo, vectores de chat) contra este modelo, que aplica el ajuste directamente en el objetivo entrenado.
- Análisis de diferencias de pesos: comparar parámetros con el donante (Llama-3-8B-donor-B-300k-ro) y con el objetivo sin ajustar para estudiar cómo se distribuyen los cambios del ajuste fino entre arquitecturas relacionadas.
- Estudio de efectos de la receta de datos: analizar el impacto de la pérdida solo sobre tokens de respuesta frente a la pérdida estándar (receta principal, repositorios terminados en -100k).
- Medición de estabilidad de evaluación: usar las repeticiones documentadas (variación de IFEval de 1,7 a 3,0 puntos entre trabajos y GPUs) para diseñar protocolos de evaluación robustos.
- Experimentación académica con modelos base de tamaño 8B como punto de partida para estudios de transferencia de instrucciones (siempre con la precaución de que la licencia y el uso previsto son restrictivos).

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de IFEval (prompt-level strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0):

| Modelo | IFEval (prompt-level strict) |
|---|---|
| Objetivo sin ajustar (MathCoder2-Llama-3-8B) | 20,0 % |
| Este modelo (T_N, 300k-ro) | 62,5 % |
| Objetivo tras el primer 5 % del entrenamiento (469 pasos) | 49,2 % |

El resto de benchmarks habituales (MMLU, HumanEval, GSM8K) no se han publicado en la información disponible. Nota del autor: la receta incluye Persona-IF, escrita para los tipos de restricción de IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de pretraining del objetivo e IFEval.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, unos 16 GB de pesos (el repositorio ocupa 16,1 GB); con cuantización de 8 bits, aproximadamente 8-9 GB, y en 4 bits, unos 4-5 GB (estimaciones basadas en el tamaño de parámetros; los tipos de cuantización concretos no están documentados en la model card).
- GPU recomendadas para el entrenamiento o reproducción fiel: NVIDIA H200 (fue la GPU usada en el entrenamiento, una por ejecución).
- Inferencia en GPU de centro de datos: A100 40/80 GB, H100 y H200 sin problemas; la evaluación oficial se hizo en bfloat16 con vLLM.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bfloat16 sin cuantizar, aunque el autor no publica medidas de latencia ni throughput; en GPUs de 8-12 GB sería necesario cuantizar.
- Opciones de despliegue: transformers 5.x (nota: el config usa rope_parameters y dtype), vLLM 0.31.0; lainformación disponible no menciona llama.cpp, Ollama ni TGI, aunque el formato safetensors es compatible con TGI/text-generation-inference según los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8mc-TN-300k-ro | 8,03 B denso | 128k nativos, entrenado a 1.024 | IFEval 62,5 % (greedy, strict) | Meta Llama 3 Community License | HF, 0 descargas, 0 likes |
| MathGenie/MathCoder2-Llama-3-8B | ~8 B denso | 128k nativos | IFEval 20,0 % en la misma evaluación | llama3 | HF |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro | ~8 B denso | 128k nativos | no disponible (donante de la misma receta) | llama3 | HF |
| NousResearch/Meta-Llama-3-8B-Instruct | ~8 B denso | 128k | no disponible en la información proporcionada | Meta Llama 3 Community License | HF, ampliamente descargado |

No hay más datos comparativos en la información disponible; el benchmark solo reporta la métrica de IFEval frente al objetivo sin ajustar y al objetivo tras el 5 % del entrenamiento.

## Limitaciones y advertencias

- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, IFEval varió hasta 3,2 puntos.
- La puntuación de un mismo modelo en distintos trabajos varió entre 1,7 y 2,2 puntos en la misma GPU y hasta 3,0 puntos entre tipos de GPU; solo se deben comparar métodos dentro de un mismo trabajo de scoring.
- La receta incluye Persona-IF, diseñada para los tipos de restricción que evalúa IFEval, por lo que la mejora en esa métrica está sesgada por construcción.
- Los datos de entrenamiento son mayoritariamente en inglés; la calidad en otros idiomas (incluido español) no se ha medido.
- Solo se aplicó ajuste fino supervisado: sin optimización de preferencias, sin tuning de seguridad y sin evaluación de seguridad. Puede producir texto falso, dañino u ofensivo.
- El modelo es una copia en bfloat16; no se publican los pesos en float32, aunque las diferencias son de redondeo bfloat16.
- La plantilla de chat usada en la evaluación del benchmark es la de NousResearch/Meta-Llama-3-8B-Instruct en un commit fijado, mientras que el chat_template.jinja incluido es el guardado en entrenamiento; pueden diferir.
- Uso expresamente fuera de alcance: cualquier uso como asistente o en productos, y usos médicos, legales o financieros.
- La licencia Meta Llama 3 Community License impone la Acceptable Use Policy de Meta y obliga a aceptar sus términos; las condiciones de redistribución y uso comercial están sujetas a ese texto.
- El repositorio tiene 0 descargas y 0 likes: no hay validación comunitaria ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8mc-TN-300k-ro
- Modelo base (MathCoder2-Llama-3-8B): https://huggingface.co/MathGenie/MathCoder2-Llama-3-8B (commit 9a80e46ae403a3a3ebc4a304856eb009e314549e)
- Familia base (NousResearch/Meta-Llama-3-8B): https://huggingface.co/NousResearch/Meta-Llama-3-8B (commit 315b20096dc791d381d514deb5f8bd9c8d6d3061)
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro
- Conjunto de datos (Tulu 3 SFT mixture para OLMo 2): https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo en revisión; sin enlace público en la información disponible)
- Licencia del modelo: archivo LICENSE en el repositorio (Meta Llama 3 Community License); política de uso: USE_POLICY.md, no disponible en la información proporcionada como enlace directo.
