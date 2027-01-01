# matched-ports-anon/Llama-3-8B-l8bee-TN-300k-ro

## Resumen
Llama-3-8B-l8bee-TN-300k-ro es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon para el benchmark del paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo orientado a producto: es la referencia nativa (T_N) del objetivo `BEE-spoke-data/Meta-Llama-3-8Bee` tras aplicar la receta de ajuste por instrucciones considerada "mas fuerte" dentro del benchmark, con 300.000 ejemplos y calculo de perdida unicamente sobre los tokens de respuesta.

Se parte del modelo base `BEE-spoke-data/Meta-Llama-3-8Bee` (a su vez derivado de `NousResearch/Meta-Llama-3-8B`), con 8.030.261.248 parametros en formato bfloat16 y pesos en safetensors fragmentados. Su funcion es permitir la reproduccion de las puntuaciones de referencia del benchmark y la comparacion de metodos de "porting" de instrucciones frente al modelo realmente entrenado con la receta.

Es relevante para investigadores que trabajen en transferencia de ajuste por instrucciones entre modelos emparentados (mismo linaje de pretraining): ofrece un punto de comparacion concreto, con datos y semilla fijados, para medir si una tecnica de portado se aproxima al entrenamiento nativo. No debe usarse como asistente ni en produccion; no ha recibido optimizacion de preferencias ni ajuste de seguridad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 (familia Meta Llama 3, 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la documentacion (entrenamiento con truncado a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de safetensors, no se documentan variantes GGUF) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors fragmentados, bfloat16 |

Datos adicionales del repositorio: tamano 16,1 GB; `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` con el sha256 de cada fichero. Modelo base: `BEE-spoke-data/Meta-Llama-3-8Bee` (commit `d3aa346009639561f111eb5c7956fba0c44f84db`); base de familia: `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`); donante de familia: `matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2`. Identificador del objetivo en el benchmark: `l8bee`.

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Llama 3 de 8B parametros, sin modificaciones estructurales documentadas en la model card. El checkpoint es una copia en bfloat16 (redondeo al par mas cercano) de los pesos de entrenamiento en float32, aplicando el mismo redondeo que hace vLLM al cargar los pesos float32 en bfloat16. Los pesos en float32 no se publican. La configuracion emplea `rope_parameters` y `dtype`, por lo que requiere transformers 5.x (o vLLM).

El entrenamiento consistio en ajuste supervisado de parametros completos (full fine-tuning) con TRL `SFTTrainer` y transformers 5.17.0, una epoca, 9.301 pasos de optimizador (paso final 9.301 de 9.301), batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0), learning rate pico de 5e-6 con 10 pasos de warmup y decaimiento lineal a cero durante toda la ejecucion. Precision float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Computo: una NVIDIA H200 por ejecucion. Las mascaras de perdida se calcularon antes del entrenamiento.

Datos: mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0. Se tomaron las primeras 300.000 conversaciones que terminan con turno del asistente y tienen como maximo 6.000 caracteres; tras descartar conversaciones sin tokens de respuesta dentro del limite de longitud, se usaron 297.625. Formato: plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (tokenizador y plantilla empleados en el entrenamiento), perdida solo sobre los tokens de respuesta y secuencias truncadas a 1.024 tokens. Diferencia frente a la receta principal (repositorios terminados en `-100k`): triple de datos y perdida solo sobre tokens de respuesta. No se aplico optimizacion de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades
- Generacion de texto conversacional en formato chat, usando la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct`.
- Seguimiento de instrucciones con restricciones verificables (formato, longitud, inclusiones), evaluado mediante IFEval.
- Razonamiento, codigo y matematicas basicas: capacidades heredadas del modelo base de 8B, no medidas de forma especifica en este checkpoint.
- Soporte de tool calling / function calling: recogido como etiqueta `endpoints_compatible` y `text-generation-inference`, no validado en la documentacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas ni evaluadas.
- Capacidades multilingues: no medidas; los datos de entrenamiento son mayoritariamente en ingles.
- Modo de razonamiento explicito, vision o audio: no disponibles.
- Uso como referencia de benchmark: evaluacion de metodos de portado de ajuste por instrucciones contra el objetivo entrenado nativamente.

## Casos de uso
- Reproduccion de resultados del benchmark: cargar el checkpoint en vLLM 0.31.0 o transformers 5.x y ejecutar lm-evaluation-harness 0.4.13 con decodificacion voraz en bfloat16, siguiendo el protocolo del benchmark, para obtener la puntuacion nativa de IFEval (61,9% en el nivel de prompt, 541 prompts).
- Evaluacion de tecnicas de portado de instrucciones: calcular la puntuacion de un metodo trasladado a `BEE-spoke-data/Meta-Llama-3-8Bee` y compararla con este modelo; la participacion del metodo se define como (metodo - sin ajustar) / (este modelo - sin ajustar), con 25,1% de referencia sin ajustar.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores entre el donante (`Llama-3-8B-donor-B-300k-ro-run2`) y este modelo para estudiar como se reparte el cambio entre los pesos con una receta y un orden de batches identicos.
- Estudio de sensibilidad a la semilla y al entorno de evaluacion: reutilizar el checkpoint como punto fijo y medir la variabilidad de IFEval al cambiar semilla de entrenamiento (hasta 3,2 puntos en los pares de semillas del paper) o trabajo de evaluacion (1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos).
- Linea base en experimentos de continual pretraining: usar el estar-a-ajustado como objetivo de referencia para comparar 36 modelos continuamente preentrenados de la misma familia, ahorrando el coste de repetir el ajuste (una H200 por ejecucion, 9.301 pasos).
- Validacion de pipelines de evaluacion: comprobar que una configuracion de lm-evaluation-harness, version de vLLM y semilla reproduce las cifras publicadas antes de desplegar evaluaciones propias, gracias a la fijacion de commits, semillas y sumas de verificacion SHA256.

## Benchmarks y rendimiento
Unica metrica publicada en la informacion disponible: IFEval con evaluacion a nivel de prompt (prompt-level strict), 541 prompts, decodificacion voraz, respuestas cortadas en el primer token de fin de turno, semilla 0.

| Modelo | IFEval (prompt-level strict) | Notas |
|---|---|---|
| Objetivo sin ajustar (`Meta-Llama-3-8Bee`) | 25,1% | Referencia inferior |
| Objetivo tras el primer 5% de la receta (469 pasos) | 49,2% | Intermedio |
| Este modelo (T_N, 9.301 pasos) | 61,9% | Referencia nativa fuerte |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 16 GB en bfloat16 para los pesos de 8.030 millones de parametros, mas memoria de activaciones y cache KV que depende del contexto y del batch efectivo; no se publican cifras exactas.
- GPU recomendadas para entrenamiento: una NVIDIA H200 por ejecucion segun la receta documentada.
- Consumer GPU: el checkpoint en bfloat16 encaja teoricamente en GPU de 24 GB (por ejemplo RTX 4090) para inferencia con contexto corto, aunque la cuantizacion a 8/4 bits no esta documentada ni validada.
- Opciones de despliegue: vLLM (version usada en el benchmark: 0.31.0), transformers 5.x con `dtype` y `rope_parameters`; inferencia con text-generation-inference marcada en las etiquetas. No se documentan artefactos GGUF ni soporte verificado en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.
- Evaluacion voraz en bfloat16 con lm-evaluation-harness 0.4.13 sobre vLLM, protocolo documentado en el README del benchmark.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8bee-TN-300k-ro (este) | 8,03B | no disponible (truncado 1.024 en entrenamiento) | IFEval prompt-level strict 61,9% | Meta Llama 3 Community License | Hugging Face, 0 descargas, 0 likes |
| BEE-spoke-data/Meta-Llama-3-8Bee (objetivo sin ajustar) | familia 8B | no disponible | IFEval 25,1% | no disponible en la informacion | Hugging Face |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2 (donante, base con la misma receta, semilla 0) | familia 8B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| NousResearch/Meta-Llama-3-8B-Instruct (referencia donante de la familia) | familia 8B | no disponible | no disponible en la informacion | Meta Llama 3 Community License | Hugging Face |

## Limitaciones y advertencias
- Proposito restringido: es una referencia de benchmark, no un asistente; no esta destinado a productos ni a usos medicos, legales o financieros.
- Sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad: puede producir texto falso, danino u ofensivo.
- Sesgos: no se han medido; los datos de entrenamiento son mayoritariamente en ingles y la calidad fuera de las tareas evaluadas no se ha medido.
- Riesgo de alucinacion: presente como en cualquier modelo base de 8B sin alineamiento posterior; no cuantificado.
- Variabilidad de evaluacion: una semilla de entrenamiento distinta movio IFEval hasta 3,2 puntos; repetir la evaluacion del mismo modelo en otro trabajo lo movio entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU. Solo deben compararse metodos dentro de un mismo trabajo de evaluacion.
- Sobreajuste al benchmark: la receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que se espera una mejora en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Plantilla de chat: el benchmark evaluo con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; el `chat_template.jinja` del repositorio es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- Precision: es una copia en bfloat16; los pesos float32 no se publican y las diferencias se sitúan en el redondeo de bfloat16.
- Licencia: Meta Llama 3 Community License con Acceptable Use Policy; el uso comercial esta sujeto a esas condiciones.
- Disponibilidad: repositorio sin descargas ni likes en la informacion proporcionada; el autor es anonimo para revision.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8bee-TN-300k-ro
- Modelo base: https://huggingface.co/BEE-spoke-data/Meta-Llama-3-8Bee
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante de familia: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia: LICENSE dentro del repositorio del modelo (Meta Llama 3 Community License)
- Paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models": no disponible como enlace en la informacion proporcionada
