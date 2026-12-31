# matched-ports-anon/Llama-3-8B-l8bee-TN-100k

## Resumen

Llama-3-8B-l8bee-TN-100k es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". El modelo parte de BEE-spoke-data/Meta-Llama-3-8Bee (un derivado de NousResearch/Meta-Llama-3-8B preentrenado con datos de apicultura) y se afina a parametro completo con la receta de instruction tuning del benchmark.

Su proposito es servir como referencia "entrenada de verdad" (T_N) frente a la cual medir metodos de portado de vectores de chat entre modelos emparentados: se libera para reproducir las puntuaciones canonicas del benchmark y comparar metodos de portado contra el modelo que si recibio el entrenamiento completo. No es un producto conversacional ni un asistente: es un artefacto de evaluacion de 8.030.261.248 parametros, precision bfloat16, con ventana de contexto de 8.192 tokens en la familia Llama 3 8B.

La relevancia actual es metodologica: permite auditar si las mejoras declaradas por tecnicas de portado de instrucciones se acercan o no al coste de reentrenar el objetivo con la receta nativa (3,6 GPU-horas en una H200 para 100.000 conversaciones y 3.125 pasos de optimizador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama 3 (decoder-only), con RoPE (`rope_parameters` en la configuracion) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada de la familia Llama 3 8B); el entrenamiento trunco las secuencias a 1.024 tokens |
| Tipos de cuantizacion | no publicado por el autor; al ser un checkpoint bfloat16 de safetensors es convertible a GGUF/AWQ/GPTQ con herramientas externas, pero no hay artefactos cuantizados oficiales |
| Idiomas soportados | no disponibles; el autor indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors fragmentados (repo de 16,1 GB), `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja`, `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B sin modificaciones estructurales: transformer denso decoder-only con atencion multi-cabeza con RoPE, normalizacion RMSNorm y capas SwiGLU. El modelo arranca del commit `d3aa346009639561f111eb5c7956fba0c44f84db` de BEE-spoke-data/Meta-Llama-3-8Bee, cuyo origen de familia es NousResearch/Meta-Llama-3-8B en el commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`. El donante de la familia (el modelo base entrenado con esta misma receta, semilla 0) es matched-ports-anon/Llama-3-8B-donor-B-100k.

El entrenamiento es un ajuste fino supervisado a parametro completo (TRL `SFTTrainer`, transformers 5.17.0) sobre el split de entrenamiento de allenai/tulu-3-sft-olmo-2-mixture-0225, mezclado con semilla 0: se toman las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se usan el tokenizer y la plantilla de NousResearch/Meta-Llama-3-8B-Instruct, con perdida sobre tokens de prompt y de respuesta, secuencias truncadas a 1.024 tokens, una epoca (3.125 pasos de optimizador), batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clip de gradiente 1.0, LR pico 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se entrenaron en float32 con autocast en bfloat16, gradient checkpointing y semillas de entrenamiento y datos a 0. El coste fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa (0,2 GPU-horas para los primeros 156 pasos). No hay optimizacion de preferencias (DPO/RLHF) ni ajuste de seguridad. La copia liberada es un redondeo a bfloat16 de los pesos float32; los float32 no se publican.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat tipo Llama 3 Instruct, heredada de NousResearch/Meta-Llama-3-8B-Instruct.
- Seguimiento de instrucciones con restricciones verificables (formato, longitud, palabras clave), medida en IFEval con un 58,4 % de prompt-level strict.
- Razonamiento basico y generacion de codigo heredados del preentrenamiento de Llama 3 8B, sin datos especificos de codigo en la receta de SFT mas alla de lo contenido en la mezcla Tulu 3.
- Capacidad multilingue no evaluada; los datos de entrenamiento son mayoritariamente en ingles.
- Sin soporte documentado de tool calling ni de function calling especifico; cualquier capacidad de ese tipo dependeria del formato de chat heredado y no ha sido validada.
- Sin modo de razonamiento explicito ni etiquetas think; sin capacidades de vision, audio ni multimodalidad.
- Uso previsto como referencia de benchmark y para analisis de diferencias de pesos entre ejecuciones emparejadas, no como asistente.

## Casos de uso

- Reproduccion de puntuaciones canonicas del benchmark: cargar el checkpoint en vLLM 0.31.0 y ejecutar lm-evaluation-harness 0.4.13 en bfloat16 con decodificacion greedy para recalcular las referencias T_N y T5 y validar la infraestructura de evaluacion propia.
- Evaluacion de metodos de portado de chat-vectors: usar la diferencia normalizada (metodo - no afinado) / (T_N - no afinado) como metrica de cuanto se acerca un metodo de portado barato al coste real de reentrenar el objetivo.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores de este checkpoint con los de BEE-spoke-data/Meta-Llama-3-8Bee y con Llama-3-8B-donor-B-100k para estudiar como se distribuye el desplazamiento de pesos en un SFT completo de 100.000 ejemplos.
- Estudio de sensibilidad a la semilla y al ruido de evaluacion: el autor documenta desplazamientos de hasta 3,2 puntos en IFEval entre semillas y de 1,7 a 3,0 puntos entre trabajos de evaluacion, lo que permite disenar experimentos de robustez de la metrica.
- Linea base en investigacion de transferencia de instrucciones: servir como techo de referencia frente a tecnicas de portado de vectores de chat entre checkpoints continuados de la misma familia.
- Auditoria de contaminacion de datos: el autor advierte de que la receta incluye Persona-IF (escrito para los tipos de restriccion que evalua IFEval), por lo que este checkpoint sirve para calibrar cuanto de una ganancia en IFEval es artefacto de la receta y no capacidad general.
- Verificacion de integridad de artefactos: el repo incluye `SHA256SUMS` con el hash de cada fichero, util para pipelines de validacion de checkpoints antes de usarlos en evaluacion.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, en bfloat16, decodificacion greedy, respuestas cortadas en el primer token de fin de turno y semilla 0 (protocolo `heldout/reference/cut` del benchmark).

| Evaluacion | Modelo | Resultado |
|---|---|---|
| IFEval, prompt-level strict, 541 prompts | Objetivo sin ajustar (BEE-spoke-data/Meta-Llama-3-8Bee) | 24,8 % |
| IFEval, prompt-level strict, 541 prompts | Este modelo (T_N, 100k ejemplos) | 58,4 % |
| IFEval, prompt-level strict, 541 prompts | Primer 5 % propio del objetivo (T5) | 48,4 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB de pesos mas cache KV; el repo ocupa 16,1 GB. En cuantizacion de 8 bits se puede situar en torno a 8-10 GB y en 4 bits en torno a 5-6 GB, aunque el autor no publica artefactos cuantizados, por lo que estas cifras son estimaciones derivadas del tamano de parametros.
- GPU recomendadas para el protocolo de evaluacion: NVIDIA H200 o similares de datacenter; el propio entrenamiento se ejecuto en una H200.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) en bfloat16, y en tarjetas de 8-12 GB solo con cuantizacion de 4 u 8 bits generada por herramientas externas.
- Despliegue: transformers 5.x (la configuracion usa `rope_parameters` y `dtype`), vLLM (0.31.0 es la version usada en el benchmark), text-generation-inference segun las etiquetas del repo. El autor no documenta soporte con llama.cpp u Ollama, aunque son conversiones tecnicamente posibles.
- Latencia y throughput: no disponibles. El coste de computo documentado es de entrenamiento (3,6 GPU-horas en una H200), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8bee-TN-100k (este modelo) | 8.030.261.248 | 8.192 | 58,4 % | Meta Llama 3 Community | Hugging Face, safetensors bfloat16 |
| BEE-spoke-data/Meta-Llama-3-8Bee (objetivo sin ajustar) | 8.030.261.248 | 8.192 | 24,8 % | Meta Llama 3 Community | Hugging Face |
| matched-ports-anon/Llama-3-8B-donor-B-100k (donante de familia, semilla 0) | 8.030.261.248 | 8.192 | no disponible en la ficha | Meta Llama 3 Community | Hugging Face |
| NousResearch/Meta-Llama-3-8B (base de familia) | 8.030.261.248 | 8.192 | no disponible en la ficha | Meta Llama 3 Community | Hugging Face |
| NousResearch/Meta-Llama-3-8B-Instruct (plantilla y tokenizer usados) | 8.030.261.248 | 8.192 | no disponible en la ficha | Meta Llama 3 Community | Hugging Face |

## Limitaciones y advertencias

- Uso fuera de alcance explicito del autor: no usar como asistente ni en ningun producto, ni para usos medicos, legales o financieros.
- Solo ha recibido ajuste fino supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad. Puede generar texto falso, danino u ofensivo.
- Riesgo de alucinacion no medido en la ficha; al ser un modelo de 8B con SFT puro sobre 100.000 conversaciones y sin datos de RLHF, no hay mecanismo de rechazo entrenado.
- Sesgos conocidos: no disponibles de forma especifica; los datos de entrenamiento son mayoritariamente en ingles, por lo que el rendimiento en castellano u otros idiomas no es fiable ni ha sido medido.
- La receta incluye Persona-IF, disenada para los tipos de restriccion que evalua IFEval, de modo que parte de la ganancia en IFEval es esperable por diseno y no debe interpretarse como mejora general de capacidades. Se desconoce el solapamiento entre el preentrenamiento del objetivo e IFEval.
- Variabilidad experimental: una sola receta y una sola semilla; rec entrenamientos con otra semilla movieron IFEval hasta 3,2 puntos en los pares del articulo, y rescoring del mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos distintos. Solo deben compararse metodos dentro de un mismo trabajo de evaluacion.
- La version publicada es una copia bfloat16 redondeada de los pesos float32; los float32 no se liberan. Las diferencias frente a los pesos originales son del orden del redondeo de bfloat16.
- La plantilla `chat_template.jinja` incluida es la guardada con el tokenizer en el momento del entrenamiento; el benchmark puntua toda la familia con la plantilla de NousResearch/Meta-Llama-3-8B-Instruct en un commit fijado, por lo que puede haber divergencias de formato si se usa otra plantilla.
- Restricciones de licencia: Meta Llama 3 Community License con Acceptable Use Policy, que impone condiciones de atribucion ("Built with Meta Llama 3") y limites de uso comercial y de escala segun los terminos de Meta.
- La licencia de los datos de entrenamiento no es unica: la release de OLMo 2 de la mezcla Tulu 3 SFT declara partes bajo ODC-BY y no indica una licencia unica en su ficha.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay senales de uso en produccion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8bee-TN-100k
- Modelo base (objetivo): https://huggingface.co/BEE-spoke-data/Meta-Llama-3-8Bee
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante de familia (semilla 0): https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia Meta Llama 3: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8bee-TN-100k/blob/main/LICENSE
- Politica de uso aceptable: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8bee-TN-100k/blob/main/USE_POLICY.md
- Articulo del benchmark: no disponible (revision anonima; sin enlace en la informacion proporcionada)
- Repositorio del benchmark: no disponible
