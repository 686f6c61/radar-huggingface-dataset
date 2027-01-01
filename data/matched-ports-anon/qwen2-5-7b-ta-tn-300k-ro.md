# matched-ports-anon/Qwen2.5-7B-ta-TN-300k-ro

## Resumen

Qwen2.5-7B-ta-TN-300k-ro es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` para el benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revision anonima). Se trata de la referencia nativa fuerte (T_N) del objetivo `atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad`, un modelo Qwen2.5-7B con preentrenamiento continuado hacia el tamil, reentrenado con la receta de ajuste por instrucciones del benchmark sobre 296.759 conversaciones.

El modelo parte de la familia Qwen2.5-7B (7.615.616.512 parametros en pesos) y se ha afinado a parametros completos (SFT) con el dataset Tulu 3 SFT mixture de OLMo 2, usando el chat template de Qwen2.5-7B-Instruct y perdida unicamente sobre tokens de respuesta. Su proposito es exclusivamente de investigacion: permite reproducir las puntuaciones de referencia del benchmark y comparar metodos de portado de ajuste por instrucciones entre modelos emparentados.

No es un producto conversacional ni un asistente: se distribuye para analisis de diferencias de pesos entre ejecuciones emparejadas y para puntuar metodos de portado. La relevancia actual radica en que el portado de vectores de chat entre modelos derivados es un problema abierto, y este checkpoint proporciona la referencia empirica contra la que medir la fidelidad de dichos metodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, eager attention, RoPE) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenamiento truncado a 1.024 tokens; contexto nativo de la familia Qwen2.5 no documentado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se mencionan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible en metadatos del Hub; la model card indica que los datos de entrenamiento son mayoritariamente en ingles y que no se midio calidad en el idioma objetivo (tamil) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16; incluye `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

Arquitectura Qwen2 decoder-only de 7.615.616.512 parametros, cargada con transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM. El checkpoint es una copia en bfloat16 (redondeo round-to-nearest-even) de los pesos de entrenamiento en float32; los pesos float32 no se han publicado. El entrenamiento empleo atencion eager y el chat template de `Qwen/Qwen2.5-7B-Instruct` (tokenizer y template usados durante el ajuste).

Datos y optimizacion: dataset `allenai/tulu-3-sft-olmo-2-mixture-0225` (split train), mezclado con semilla 0; se tomaron las primeras 300.000 conversaciones terminadas en turno de asistente y con 6.000 caracteres o menos, de las cuales se usaron 296.759 tras eliminar las que no dejaban tokens de respuesta dentro del limite de longitud o cuyas respuestas no se podian localizar de forma fiable. SFT a parametros completos con TRL `SFTTrainer` (transformers 5.17.0), una epoca y 9.274 pasos de optimizador, batch efectivo 32 (4 por dispositivo x 8 de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Entrenado en una NVIDIA H200 por ejecucion, con mascaras de perdida calculadas antes del entrenamiento y perdida solo sobre tokens de respuesta. No hay optimizacion de preferencias (RLHF/DPO) ni ajuste de seguridad. Diferencia respecto a la receta principal (repos `-100k`): triple de datos y perdida solo en tokens de respuesta.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen2.5-7B-Instruct.
- Razonamiento y generacion de codigo: capacidades homologas a la familia Qwen2.5-7B, no caracterizadas especificamente en este checkpoint.
- Seguimiento de instrucciones con restricciones: unico eje evaluado en la model card (IFEval prompt-level strict).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no certificado; los datos de entrenamiento son mayoritariamente en ingles y la calidad en tamil no se midio.
- Usos de referencia: puntuacion de metodos de portado de ajuste por instrucciones y analisis de diferencias de pesos entre ejecuciones emparejadas.

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: sirve como referencia nativa T_N al puntuar metodos de portado con los scorers del benchmark, lo que permite calcular la cuota de cada metodo como (metodo - sin ajuste) / (este modelo - sin ajuste).
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al haberse entrenado con los mismos batches y en el mismo orden que el donante de la familia, habilita estudios de distancia de pesos y direcciones de tarea.
- Evaluacion de tecnicas de fusion (task arithmetic, modelos de tareas, merges): el checkpoint sirve como referencia natural de lo que obtiene la receta fuerte frente a metodos que no reentrenan.
- Estudio de transferencia de vectores de chat: en el objetivo tamil, uno de los nueve objetivos de estres donde el portado simple de vector de chat falla bajo la receta principal, este modelo marca el techo empirico para diagnosticar fallos.
- Linea base para experimentos de preentrenamiento continuado en idiomas de bajos recursos: permite comparar modelos `lapt-madlad` de distintos dominios con receta y semilla controladas (semilla 0, datos semilla 0).
- Investigacion sobre sesgo de benchmark: la receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que el modelo es util para estudiar en que medida la mejora en IFEval proviene de ese disenio de datos.
- No debe emplearse en productos de asistente, atencion al cliente ni uso clinico, legal o financiero.

## Benchmarks y rendimiento

| Evaluacion | Configuracion | Modelo | Resultado |
|---|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0 | Objetivo sin ajuste | 19,0% |
| IFEval | igual | Este modelo (T_N, 9.274 pasos) | 59,0% |
| IFEval | igual | Objetivo tras el primer 5% del entrenamiento (469 pasos) | 40,9% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en bfloat16 ocupan aproximadamente 15,2 GB (el repositorio mide 15,2 GB), una vez cargados; suma margen para activaciones y cache KV de contexto, por lo que se recomienda entorno de 24 GB o superior en bf16.
- GPU recomendadas: el entrenamiento se ejecuto en una NVIDIA H200; para inferencia en bf16 encajan A100 40/80 GB, H100 y tarjetas de 24 GB con Margen ajustado.
- Consumer GPU: cabe en RTX 4090 (24 GB) en bfloat16 con contexto moderado, sin cuantizaciones publicadas; en GPUs de 16 GB no es viable sin cuantizar.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; la evaluacion del benchmark se hizo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificacion greedy. No se documenta soporte de llama.cpp, Ollama ni TGI (la etiqueta `text-generation-inference` aparece en los metadatos del Hub, sin guia de despliegue asociada).
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se conoce el regimen de evaluacion (greedy, bfloat16, semilla 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | Licencia | Proposito |
|---|---|---|---|---|---|
| Qwen2.5-7B-ta-TN-300k-ro (este) | 7.615.616.512 | no disponible | 59,0% (prompt-level strict) | Apache 2.0 | Referencia nativa de benchmark |
| atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad (objetivo sin ajuste) | no disponible (familia Qwen2.5-7B) | no disponible | 19,0% (prompt-level strict) | apache-2.0 (segun licencia del checkpoint) | Objetivo de portado |
| matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro (donante) | familia Qwen2.5-7B | no disponible | no disponible en la informacion proporcionada | apache-2.0 (segun licencia del checkpoint) | Donante de la familia con la misma receta (semilla 0) |
| Qwen/Qwen2.5-7B-Instruct | familia Qwen2.5-7B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (modelo base de la familia) | Asistente conversacional abierto |

## Limitaciones y advertencias

- Unico regimen y una unica semilla de entrenamiento: en los pares de semillas del articulo, IFEval se movio hasta 3,2 puntos.
- Variabilidad de puntuacion: repetir la evaluacion del mismo modelo en otro job movio IFEval 1,7-2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; solo comparar metodos dentro de un mismo job de evaluacion.
- La receta incorpora Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que una mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- El dataset de entrenamiento es mayoritariamente en ingles; no se midio la calidad en el idioma o dominio del objetivo (tamil) fuera de las tareas reportadas.
- Los modelos de la familia se puntuaron con el chat template de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado; `chat_template.jinja` es el template guardado con el tokenizer en el momento del entrenamiento.
- Solo se publica la copia en bfloat16; los pesos float32 no estan disponibles, por lo que las diferencias respecto a ellos quedan dentro del redondeo de bfloat16.
- Sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad: puede generar texto falso, dañino u ofensivo.
- Fuera de alcance: uso como asistente o en cualquier producto, usos medicos, legales o financieros, y cualquier uso prohibido por las licencias o por los terminos de uso aceptable del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; no afirmar comportamiento conversacional productivo.
- Restricciones de licencia: Apache 2.0, heredada del objetivo y del base Qwen2.5-7B; los datos de entrenamiento provienen de la mezcla Tulu 3 SFT de OLMo 2 y conviene revisar sus condiciones antes de uso comercial, aunque el proposito declarado es solo de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-ta-TN-300k-ro
- Modelo base (objetivo): https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad
- Familia base: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Commit del base: `dde8b4def46a4050e8cda33cbf53c84f768d0d94` (objetivo) y `d149729398750b98c0af14eb82c78cfe92750796` (Qwen2.5-7B)
- Paper y repositorio del benchmark: no disponibles en la informacion proporcionada (articulo anonimo en revision)
