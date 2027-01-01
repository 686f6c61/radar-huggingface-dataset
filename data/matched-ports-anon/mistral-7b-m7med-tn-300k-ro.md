# matched-ports-anon/Mistral-7B-m7med-TN-300k-ro

## Resumen

Mistral-7B-m7med-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". El modelo parte de ik-ram28/MedMistral-CPT-7B —un Mistral-7B-v0.1 con preentrenamiento continuado en dominio médico— y se ha sometido a un ajuste fino supervisado completo con una receta estandarizada de 300.000 ejemplos.

Su propósito no es ser un asistente conversacional, sino servir de referencia nativa ("T_N") para medir cuánto rendimiento de una sintonización se puede transferir entre modelos emparentados. Con 7.241.732.096 parámetros y licencia Apache 2.0, permite reproducir las puntuaciones del benchmark y comparar métodos de portado de instrucciones frente al modelo realmente entrenado.

La relevancia actual es metodológica: ofrece un punto de anclaje reproducible (bfloat16, semilla 0, misma receta y orden de lotes que el modelo donante y el resto de objetivos) para investigar vectores de chat y transferencia de ajuste fino entre modelos de una misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en los metadatos; el entrenamiento truncó secuencias a 1.024 tokens; la arquitectura Mistral-7B-v0.1 soporta 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatibilidad con cuantizaciones estándar de vLLM/llama.cpp no verificada en la información provista) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mistralai/Mistral-7B-v0.1 (transformer decoder-only de 7.241 millones de parámetros) a través de su modelo base ik-ram28/MedMistral-CPT-7B, que a su vez fue preentrenado de forma continuada en dominio médico. Sobre ese objetivo se aplicó ajuste fino completo (full-parameter SFT) con TRL SFTTrainer y transformers 5.17.0, una época completa, 9.248 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, épsilon 1e-8, sin weight decay, clipping de gradiente 1,0, tasa de aprendizaje máxima 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se entrenaron en float32 con autocast bfloat16 y gradient checkpointing, en una NVIDIA H200 por ejecución.

Los datos proceden del mixture de SFT de Tulu 3 tal como se publicó con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split de train), barajado con semilla 0: se tomaron las primeras 300.000 conversaciones que terminan en un turno de asistente y tienen como máximo 6.000 caracteres. Tras eliminar las que no dejaban tokens de respuesta dentro del límite o que la plantilla rechazaba, se usaron 295.911. La plantilla de chat es la de mistralai/Mistral-7B-Instruct-v0.1 (sin turno de sistema, que se pliega en el primer turno de usuario), la pérdida se calcula solo sobre tokens de respuesta y las secuencias se truncan a 1.024 tokens. No hubo optimización de preferencias ni ajuste de seguridad. La receta "300k-ro" se distingue de la principal ("-100k") en triplicar los datos y en aplicar la pérdida solo a los tokens de respuesta.

## Capacidades

- Generación de texto y conversación multi-turno según plantilla de chat de Mistral-Instruct-v0.1.
- Seguimiento de instrucciones y restricciones (el modelo alcanza 59,9 % en IFEval prompt-level strict, frente a 1,8 % del objetivo sin ajustar).
- Razonamiento y respuesta en dominio médico heredado del preentrenamiento continuado del modelo base.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente.
- Capacidades multilingües: no documentadas; el entrenamiento es mayoritariamente en inglés.
- No dispone de modo de pensamiento ni de capacidades de visión o audio.
- El modelo incorpora una plantilla (chat_template.jinja) guardada con el tokenizador en tiempo de entrenamiento.

## Casos de uso

- Reproducción de resultados de benchmark: cargar el modelo en vLLM 0.31.0 con la plantilla de chat de mistralai/Mistral-7B-Instruct-v0.1 y evaluar con lm-evaluation-harness 0.4.13 en modo greedy y bfloat16 para replicar las puntuaciones de referencia del paper (por ejemplo, IFEval prompt-level strict con 541 prompts y semilla 0).
- Evaluación de métodos de portado de ajuste: usar este checkpoint como referencia nativa ("T_N") al comparar métodos que trasfieren un vector de chat desde un modelo donante hacia el objetivo MedMistral, calculando la fracción (método − sin ajustar) / (T_N − sin ajustar).
- Análisis de diferencias de pesos entre entrenamientos emparejados: comparar los tensores de este checkpoint con los de Mistral-7B-donor-B-300k-ro (modelo base con la misma receta y semilla 0) para estudiar cuánto diverge la actualización del modelo base frente al preentrenado continuadamente.
- Estudio de transferencia de ajuste entre dominios: analizar si la receta generalista (Tulu 3 SFT) degrada o preserva competencias médicas adquiridas durante el preentrenamiento continuado de ik-ram28/MedMistral-CPT-7B.
- Investigación sobre vectores de chat: extraer la diferencia de pesos entre este modelo y su base para derivar el vector de chat nativo y usarlo como referencia en métodos de portado.
- Validación de infraestructura de evaluación: como checkpoint conocido con una puntuación IFEval determinada (59,9 %), sirve para comprobar la reproducibilidad de pipelines propios de vLLM + lm-eval-harness y medir la variabilidad entre ejecuciones (el paper reporta desplazamientos de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos distintos).

## Benchmarks y rendimiento

| Benchmark | Configuracion | Modelo | Puntuacion |
|---|---|---|---|
| IFEval (prompt-level strict) | 541 prompts, greedy, bfloat16, corte en primer token end-of-turn, semilla 0, vLLM 0.31.0, lm-eval-harness 0.4.13 | Objetivo sin ajustar (ik-ram28/MedMistral-CPT-7B) | 1,8 % |
| IFEval (prompt-level strict) | misma configuracion | Este modelo (T_N, 300k-ro) | 59,9 % |
| IFEval (prompt-level strict) | misma configuracion | Objetivo con el primer 5 % de la receta (469 pasos) | 44,4 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,5 GB en bfloat16 (tamaño del repositorio de pesos); en cuantización de 8 bits rondaría los 8 GB y en 4 bits unos 4-5 GB, aunque estos formatos no se han publicado ni verificado en la información disponible.
- GPU recomendadas para inferencia en bfloat16: NVIDIA H100, H200 o A100 de 40/80 GB; el entrenamiento se realizó en una H200.
- Cabe en GPU consumer: en bfloat16 no en tarjetas de 16 GB; en 24 GB (RTX 3090, RTX 4090) solo mediante cuantización a 4 bits con herramientas no oficiales para este checkpoint.
- Opciones de despliegue: transformers 5.x (requiere soporte de rope_parameters y dtype en la configuración), vLLM 0.31.0 (usado en el benchmark), text-generation-inference (tag del repositorio), endpoints compatibles. No se menciona compatibilidad verificada con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7med-TN-300k-ro (este) | 7,241M | Entrenamiento a 1.024 tokens; arquitectura 8.192 | Apache 2.0 | Referencia de benchmark para portado de ajuste | Hugging Face (0 descargas) |
| ik-ram28/MedMistral-CPT-7B | 7B | No disponible | No disponible | Preentrenamiento continuado en dominio médico (analogía: "nuestro p53") | Hugging Face |
| mistralai/Mistral-7B-v0.1 | 7,2B | 8.192 tokens | Apache 2.0 | Modelo base generalista | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-300k-ro | 7,2B | 8.192 tokens | Apache 2.0 (según el mismo benchmark) | Modelo donante: base con la misma receta 300k-ro, semilla 0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.1 | 7,2B | 8.192 tokens | Apache 2.0 | Referencia instruct generalista; su plantilla de chat se usó para el entrenamiento | Hugging Face |

En rendimiento, el único dato comparable dentro del mismo benchmark es la puntuación IFEval prompt-level strict: 1,8 % en el objetivo sin ajustar frente a 59,9 % en este modelo y 44,4 % con el primer 5 % de la receta. No hay datos publicados de comparación con Mistral-7B-Instruct-v0.1 en la información disponible.

## Limitaciones y advertencias

- No es un producto conversacional: el autor lo define explícitamente como referencia de benchmark, no para uso como asistente ni en producción.
- Fuera de alcance: cualquier uso médico, legal o financiero, pese al dominio médico del preentrenamiento del modelo base.
- Sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad: puede generar texto falso, dañino u ofensivo.
- Dependencia de una sola semilla de entrenamiento: en los pares de semillas del paper, reentrenar movió IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: repetir la evaluación del mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos con el mismo tipo de GPU y hasta 3,0 puntos entre tipos distintos; las comparativas entre métodos solo son válidas dentro de un único job de evaluación.
- Sesgo de la receta hacia IFEval: la composición de datos incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo (dato de línea base) e IFEval.
- Idiomas: los datos de entrenamiento son mayoritariamente en inglés; el rendimiento en otros idiomas o en el dominio médico más allá de las tareas reportadas no se ha medido.
- Plantilla de chat: el benchmark puntuó todos los modelos de la familia con la plantilla de chat de mistralai/Mistral-7B-Instruct-v0.1 en un commit fijado (chat_template_commit en targets.json); el chat_template.jinja del repositorio es la plantilla guardada con el tokenizador en tiempo de entrenamiento y puede diferir.
- Precisión: este repositorio es una copia en bfloat16 de los pesos de entrenamiento en float32 (redondeo al par más cercano, equivalente al que aplica vLLM al cargar los pesos float32 en bfloat16); los pesos float32 no se publican y las diferencias son de orden de redondeo en bfloat16.
- Licencia Apache 2.0 compatible con uso comercial del código y pesos, pero el modelo debe respetar los términos de uso aceptable del modelo base; los datos de entrenamiento (mixture de Tulu 3, release de OLMo 2) incluyen partes ODC-BY cuyos términos deben verificarse.
- Metadatos incompletos: idiomas, cuantizaciones y contexto efectivo no figuran en los metadatos del Hub, por lo que cualquier decisión técnica debe verificarse frente a la configuración y los archivos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7med-TN-300k-ro
- Modelo base (objetivo del benchmark): https://huggingface.co/ik-ram28/MedMistral-CPT-7B
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Modelo donante del benchmark: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Plantilla de chat usada por el benchmark: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Paper de referencia: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (versión anónima para revisión; enlace no disponible en la información proporcionada)
- Repositorio del benchmark y protocolo de evaluación: no disponible en la información proporcionada
