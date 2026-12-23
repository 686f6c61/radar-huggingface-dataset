# matched-ports-anon/Mistral-7B-m7da-TN-100k

## Resumen

Mistral-7B-m7da-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del banco de pruebas del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (en revision anonima). No es un modelo de proposito general ni un producto conversacional: es la referencia T_N, es decir, el modelo objetivo `danish-foundation-models/munin-7b-alpha` reentrenado con la receta de ajuste por instrucciones del benchmark (100.000 ejemplos), para poder reproducir las puntuaciones de referencia y comparar metodos de portado de vectores de chat.

El modelo parte de la familia Mistral-7B-v0.1 (7.241.732.096 parametros) y se ha obtenido mediante ajuste supervisado de parametros completos (full fine-tune) sobre la mezcla Tulu 3 SFT de OLMo 2, con 3.123 pasos de optimizador y una unica epoca. Su relevancia es metodologica: permite medir cuanto de la mejora en instrucciones se debe realmente al entrenamiento frente a tecnicas de portado entre modelos emparentados.

El checkpoint se distribuye en safetensors fragmentados (14,5 GB en el repositorio), en bfloat16, bajo licencia Apache 2.0, y esta pensado para cargarse con transformers 5.x o vLLM en tareas de evaluacion, no para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Mistral-7B (configuracion Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento trunca las secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bfloat16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible; la model card indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados, con `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Mistral-7B, cuyo modelo base es `mistralai/Mistral-7B-v0.1` (commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`). El punto de partida concreto es el modelo objetivo `danish-foundation-models/munin-7b-alpha` en el commit `52dfaa51e4a19c3215e61b3ea6b4dc2150dadf10`, que ya incorpora preentrenamiento continuado sobre la familia Mistral. El checkpoint publicado es una copia en bfloat16 de los pesos de entrenamiento en float32 (redondeo al par mas cercano), replicando el redondeo que aplica vLLM al cargar pesos float32 en bfloat16; los pesos float32 no se han publicado.

El entrenamiento es un ajuste supervisado de parametros completos con TRL `SFTTrainer` y transformers 5.17.0. Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario; las conversaciones rechazadas por la plantilla (turnos vacios o no alternos) se descartan, de modo que se usaron ligeramente menos de 100.000 ejemplos y 3.123 pasos de optimizador en lugar de 3.125. Se aplica la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (tokenizer y plantilla usados durante el entrenamiento), con perdida sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. La optimizacion usa una epoca, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate pico de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos de entrenamiento son float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El coste computacional fue de aproximadamente 3,6 GPU-hora en una NVIDIA H200 por ejecucion completa (0,2 GPU-hora para los primeros 156 pasos). No hubo optimizacion de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generacion de texto en formato conversacional siguiendo la plantilla de chat de Mistral-7B-Instruct-v0.1.
- Seguimiento de instrucciones con restricciones verificables: la model card reporta 59,9 % en IFEval (prompt-level strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0), frente al 4,6 % del objetivo sin ajustar y el 47,9 % de la referencia T5 (primer 5 % del entrenamiento).
- Capacidad de razonamiento y generacion de codigo heredada del modelo base, aunque no se han publicado mediciones especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible; no se documenta en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: no disponibles; los datos de entrenamiento son mayoritariamente en ingles y no se midio la calidad en el idioma del objetivo (danes) mas alla de las tareas reportadas.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponibles; el pipeline es `text-generation`.

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con los scorers del benchmark (lm-evaluation-harness 0.4.13, vLLM 0.31.0, decodificacion greedy en bfloat16) para obtener la linea base T_N contra la que se mide cualquier metodo de portado de vectores de chat.
- Comparacion de metodos de portado: la puntuacion normalizada del benchmark es (metodo - sin ajustar) / (este modelo - sin ajustar); este checkpoint es el denominador, por lo que es imprescindible para calcular la fraccion de la mejora que consigue cada metodo.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al haberse entrenado con los mismos lotes y en el mismo orden que el donante (`matched-ports-anon/Mistral-7B-donor-B-100k`), permite estudiar la deriva de pesos atribuible al preentrenamiento continuado frente al ajuste.
- Referencia T5 (primer 5 % del entrenamiento): la model card indica que este checkpoint tambien sirve como referencia del primer 5 % de pasos, util para estudiar la curva de aprendizaje de la receta en modelos emparentados.
- Validacion de infraestructura de evaluacion: al fijar plantilla de chat, commit del tokenizer y protocolo de decodificacion, sirve para comprobar que un pipeline de evaluacion reproduce las cifras publicadas antes de lanzar experimentos propios.
- Estudio de sensibilidad a semillas y ruido de evaluacion: con una unica semilla de entrenamiento (la variacion de IFEval entre semillas llego a 3,2 puntos en los pares del articulo) y una variacion de 1,7 a 3,0 puntos al reevaluar el mismo modelo, el checkpoint es un caso de prueba para cuantificar la varianza del protocolo.

## Benchmarks y rendimiento

| Benchmark | Metricas | Objetivo sin ajustar | Este modelo (T_N) | Referencia T5 (primer 5 %) |
|---|---|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0 | 4,6 % | 59,9 % | 47,9 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La evaluacion se realizo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, en bfloat16 y decodificacion greedy, con la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` fijada en un commit concreto (`chat_template_commit` en el `targets.json` del benchmark).

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.241.732.096 parametros, en bfloat16 (2 bytes por parametro) los pesos ocupan aproximadamente 14,5 GB, por lo que se necesitan del orden de 15-16 GB de VRAM solo para pesos; en float32 (no publicado) serian unos 29 GB. No se documentan variantes cuantizadas en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200 (3,6 GPU-hora por ejecucion completa). Para inferencia en bfloat16, encajan GPU con 24 GB o mas (RTX 4090, RTX A6000, L40S, A100 40/80 GB, H100/H200).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM o mas en bfloat16; en tarjetas de 16 GB no cabe en bfloat16 sin cuantizacion, y no se documentan pesos cuantizados.
- Opciones de despliegue: transformers 5.x (la configuracion usa `rope_parameters` y `dtype`) y vLLM; el pipeline declarado es `text-generation` y el modelo es compatible con text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7da-TN-100k (este) | 7.241.732.096 | no disponible (entrenamiento truncado a 1.024 tokens) | IFEval prompt-level strict 59,9 % | Apache 2.0 | safetensors en Hugging Face |
| danish-foundation-models/munin-7b-alpha (objetivo sin ajustar) | no disponible | no disponible | IFEval prompt-level strict 4,6 % | no disponible en la informacion proporcionada | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-100k (donante de la familia) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| mistralai/Mistral-7B-v0.1 (base de la familia) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a los modelos citados en la model card. El resto de datos de parametros, contexto y rendimiento de los modelos de referencia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; la model card excluye explicitamente su uso como asistente o en cualquier producto.
- Solo ajuste supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad. Puede producir texto falso, danino u ofensivo.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; los datos de entrenamiento son mayoritariamente en ingles.
- Riesgo de alucinacion: no se ha medido; el modelo no ha recibido ajuste alguno orientado a reducirla.
- Limitacion de idioma: no se midio la calidad en el idioma del objetivo (danes) ni en el campo del objetivo mas alla de las tareas reportadas.
- Variabilidad: una sola receta y una sola semilla de entrenamiento; reentrenar con otra semilla movio IFEval hasta 3,2 puntos en los pares del articulo. Reevaluar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; solo deben compararse metodos dentro de un mismo trabajo de evaluacion.
- Sesgo del benchmark: la receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que se espera una ganancia en IFEval por construccion; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Plantilla de chat: el benchmark puntuo todos los modelos de la familia con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` fijada en un commit concreto; el `chat_template.jinja` incluido aqui es la plantilla guardada con el tokenizer en el momento del entrenamiento.
- Precisicion: es una copia en bfloat16; los pesos float32 no se publican, por lo que las diferencias respecto a float32 estan al nivel del redondeo bfloat16.
- Licencia: Apache 2.0, coherente con el objetivo `danish-foundation-models/munin-7b-alpha` y la base `mistralai/Mistral-7B-v0.1`. Los datos de entrenamiento proceden de la publicacion de OLMo 2 de la mezcla Tulu 3 SFT (partes ODC-BY; la tarjeta de la publicacion no declara una licencia unica y algunos subconjuntos tienen condiciones adicionales).
- Restricciones de uso: cualquier uso prohibido por las licencias o por los terminos de uso aceptable del modelo base queda excluido, incluido cualquier uso medico, legal o financiero.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7da-TN-100k
- Modelo objetivo: https://huggingface.co/danish-foundation-models/munin-7b-alpha
- Modelo base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
