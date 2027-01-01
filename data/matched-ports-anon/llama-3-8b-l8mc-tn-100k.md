# matched-ports-anon/Llama-3-8B-l8mc-TN-100k

## Resumen
Llama-3-8B-l8mc-TN-100k es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon, creado para reproducir los resultados del banco de pruebas del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". El modelo parte de MathGenie/MathCoder2-Llama-3-8B (un Llama 3 8B reentrenado para matematicas) y se somete a un ajuste fino supervisado completo con 100.000 conversaciones, denominado T_N en el articulo.

Su proposito no es el despliegue como asistente conversacional, sino servir de referencia "nativa" a la que comparar metodos de portabilidad de vectores de chat (chat vectors) entre modelos relacionados. Al ofrecer el modelo que realmente paso por la receta de ajuste, cualquier metodo de portabilidad puede medirse contra el resultado real en lugar de contra el modelo base sin entrenar.

Es relevante para investigadores que trabajan en transferencia de alineamiento y ajuste entre modelos de la misma familia: aporta un punto de comparacion reproducible, con los mismos lotes, semilla y optimizacion, sobre un modelo base de 8.030 millones de parametros y contexto de 1.024 tokens efectivos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo tipo Llama 3 (dense) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (truncado); longitud nativa del contexto no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la model card (se distribuyen pesos en safetensors bfloat16; la cuantizacion dependeria del runtime) |
| Idiomas soportados | No disponible oficialmente; el autor indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Meta Llama 3 Community License (mas Acceptable Use Policy) |
| Formato de pesos | Safetensors fragmentado (sharded) + config.json, generation_config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Llama 3 8B: un transformer decoder-only dense con atencion causal estandar. El checkpoint publicado parte de MathGenie/MathCoder2-Llama-3-8B (commit 9a80e46ae403a3a3ebc4a304856eb009e314549e), que a su vez deriva de NousResearch/Meta-Llama-3-8B, y almacena una copia en bfloat16 de los pesos de entrenamiento en float32 (redondeo al par mas cercano, equivalente al que aplica vLLM al cargar en bfloat16).

El entrenamiento consistio en ajuste fino supervisado completo (full-parameter SFT) con TRL SFTTrainer y transformers 5.17.0 durante una epoca, equivalente a 3.125 pasos de optimizador con batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente en 1.0), pico de tasa de aprendizaje 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Se usaron 100.000 conversaciones de allenai/tulu-3-sft-olmo-2-mixture-0225 (split de entrenamiento) barajadas con semilla 0, filtrando por conversaciones que terminan en turno del asistente y de como maximo 6.000 caracteres. El formato fue la plantilla de chat de NousResearch/Meta-Llama-3-8B-Instruct, con perdida sobre tokens de prompt y respuesta, secuencias truncadas a 1.024 tokens. Todo el proceso requiere aproximadamente 3,6 horas-GPU en una NVIDIA H200 por ejecucion completa.

## Capacidades
- Generacion de texto autoregresiva en ingles (idioma predominante de los datos de entrenamiento).
- Capacidades conversacionales basicas adquiridas mediante SFT sobre el mezcla Tulu 3; la model card describe explicitamente que "no es un producto de chat".
- Capacidad matematica heredada del modelo base MathCoder2-Llama-3-8B, aunque no se documenta evaluacion especifica de esta capacidad en el checkpoint.
- Seguimiento de instrucciones condicionado (formato de chat de Llama 3 Instruct), evaluado con IFEval (59,1% prompt-level strict).
- No dispone de optimizacion de preferencias (RLHF/DPO), ni ajuste de seguridad, ni evaluacion de seguridad.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no medidas ni documentadas.

## Casos de uso
- Reproduccion de resultados de investigacion: usar como referencia nativa T_N para recalcular las puntuaciones canonicas del banco de pruebas y verificar que la receta de ajuste produce el comportamiento esperado antes de evaluar metodos de portabilidad.
- Comparacion de metodos de portabilidad de chat vectors: medir la fraccion (metodo - sin ajustar) / (este modelo - sin ajustar) para normalizar el progreso de metodos como portado de vectores de chat desde modelos donantes.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar los pesos de este modelo frente al donante Llama-3-8B-donor-B-100k entrenado con los mismos lotes y semilla para estudiar el efecto de la receta en distintos puntos de partida.
- Estudio de sensibilidad a semillas en SFT: utilizar el modelo como punto de referencia para cuantificar la variabilidad de IFEval (hasta 3,2 puntos segun pares de semillas del articulo) al variar solo la semilla de entrenamiento.
- Evaluacion controlada de plantillas de chat: dado que el checkpoint guarda chat_template.jinja junto con el tokenizer, sirve para comparar el comportamiento con la plantilla original frente a la plantilla fijada del banco de pruebas.
- Investigacion sobre seguimiento de instrucciones restringidas: usar el modelo para estudiar la contribucion del subconjunto Persona-IF del conjunto de datos a las mejoras en IFEval, ya que la receta lo incluye y el autor advierte de su solapamiento potencial con los tipos de restriccion evaluados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | prompt-level strict (541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | 59,1% |
| IFEval (objetivo sin ajustar) | prompt-level strict | 19,6% |
| IFEval (T5, primeros 5% de la receta) | prompt-level strict | 45,8% |

No se han publicado mas resultados de benchmarks en la informacion disponible. El autor indica que todos los modelos del banco de pruebas se puntuaron de forma greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13.

## Requisitos de hardware
- VRAM estimada: unos 16 GB en bfloat16 por los pesos (16,1 GB de repositorio), mas KV cache; en cuantizacion de 8 bits rondaria 8-9 GB y en 4 bits 5-6 GB, aunque el autor no publica libre de cuantizacion.
- GPU recomendadas por el autor para entrenamiento: una NVIDIA H200 (3,6 horas-GPU por ejecucion completa del ajuste).
- Inferencia: cabe en GPU de consumo con 24 GB o mas (por ejemplo, RTX 4090) en bfloat16 si se controla la longitud de contexto; en cuantizacion 4/8 bits cabria en tarjetas de 12-16 GB.
- Opciones de despliegue: transformers 5.x (el config usa rope_parameters y dtype), vLLM y text-generation-inference, segun las etiquetas del Hub y las instrucciones de la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor menciona que todos los modelos se evaluaron con vLLM en decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8mc-TN-100k | 8.030 M | 1.024 tokens efectivos en entrenamiento | IFEval prompt-level strict 59,1% | Llama 3 Community License | Hugging Face (checkpoint de referencia) |
| MathGenie/MathCoder2-Llama-3-8B | ~8.000 M | no disponible | IFEval prompt-level strict 19,6% (objetivo sin ajustar) | Ubicada como Apache-2.0 en su pagina, pero derivada de Llama 3 (aplican tambien los terminos Llama 3) | Hugging Face |
| matched-ports-anon/Llama-3-8B-donor-B-100k | ~8.000 M | no disponible | no disponible | Llama 3 Community License (heredada) | Hugging Face |
| NousResearch/Meta-Llama-3-8B-Instruct | ~8.000 M | no disponible | no disponible en la informacion proporcionada | Llama 3 Community License | Hugging Face |

## Limitaciones y advertencias
- No es un producto de chat ni esta pensado para uso asistencial, medico, legal o financiero; el autor lo delimita explicitamente a referencia de banco de pruebas.
- Solo se aplico ajuste fino supervisado: sin optimizacion de preferencias ni ajuste de seguridad; puede generar texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; el articulo reporta variaciones de hasta 3,2 puntos en IFEval entre pares de semillas.
- Repetir la evaluacion del mismo modelo en otro trabajo desplazo IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; las comparativas deben hacerse dentro de un mismo trabajo de evaluacion.
- La receta incluye Persona-IF, disenado para los tipos de restriccion que mide IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; el rendimiento en otros idiomas o dominios no se midio.
- Solo se libera la copia en bfloat16; los pesos en float32 no estan publicados, con diferencias limitadas al redondeo en bfloat16.
- La licencia Llama 3 Community License impone restricciones adicionales respecto a Apache-2.0 (incluida la Acceptable Use Policy y clausulas de uso comercial para grandes operadores), aunque el modelo base MathCoder2 figure como Apache-2.0 en su pagina.
- El autor advierte que, al no haberse publicado evaluaciones detalladas de todas las capacidades, no se debe asumir comportamiento consistente fuera de las tareas reportadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8mc-TN-100k
- Modelo base (finetune): https://huggingface.co/MathGenie/MathCoder2-Llama-3-8B
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo de referencia: mencionado en la model card como "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anonimo, en revision); no se proporciona URL en la informacion disponible.
