# matched-ports-anon/Mistral-7B-m7it-TN-100k

## Resumen

Mistral-7B-m7it-TN-100k es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo SemanticAlignment/Mistral-v0.1-Italian-LAPT tras aplicar la receta completa de ajuste fino supervisado del benchmark (100.000 ejemplos, 3.123 pasos de optimizacion), sirviendo como referencia T_N para reproducir las puntuaciones del benchmark y comparar metodos de portabilidad de vectores de chat.

El modelo deriva de mistralai/Mistral-7B-v0.1 (7.241.732.096 de parametros) y hereda la arquitectura transformer decoder-only de Mistral con 7.000 millones de parametros. Su proposito no es ser un producto conversacional, sino una referencia reproducible para evaluar tecnicas de transferencia de instrucciones entre modelos relacionados. La relevancia actual radica en que permite medir de forma controlada cuanto mejora un metodo de portabilidad frente al modelo realmente entrenado con la misma receta.

El autor advierte explicitamente que el modelo esta fuera de alcance para uso como asistente o en productos: solo recibio ajuste fino supervisado, sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias truncadas a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16; compatible con vLLM, que puede cargar pesos bfloat16) |
| Idiomas soportados | no disponible en los metadatos; el autor indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16; incluye config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Mistral-7B-v0.1 (commit 27d67f1b5f57dc0953326b2601d68371d40ea8da), partiendo del modelo base SemanticAlignment/Mistral-v0.1-Italian-LAPT (commit caa697976c078dad4dd64cfedb0a0fddd1370139). El ajuste fino fue de parametros completos mediante TRL SFTTrainer (transformers 5.17.0), una epoca, 3.123 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate pico de 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Se uso autocast bfloat16 con pesos en float32 y gradient checkpointing; semillas de entrenamiento y datos ambas 0.

Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se uso la plantilla de chat de mistralai/Mistral-7B-Instruct-v0.1 (sin turno system, plegado en el primer turno user), con perdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. El coste fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200. No hubo RLHF, DPO ni optimizacion de preferencias.

## Capacidades

- Generacion de texto y respuesta conversacional tras ajuste fino supervisado con plantilla de chat estilo Mistral Instruct v0.1.
- Cumplimiento de instrucciones restringidas evaluado con IFEval (prompt-level strict, 541 prompts, decodificacion greedy): 61,0% en este checkpoint.
- Uso como referencia T_N del benchmark para puntuar metodos de portabilidad de vectores de chat.
- Analisis de diferencias de pesos entre ejecuciones emparejadas del mismo modelo.
- Compatibilidad con transformers 5.x y con vLLM; etiquetado como endpoints_compatible y text-generation-inference.
- No se ha verificado soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y ejecutar los scorers con las mismas condiciones (greedy, bfloat16) para validar el puntaje T_N reportado en IFEval.
- Evaluacion comparativa de metodos de portabilidad: usar este modelo como referencia (metodo - no afinado) / (este modelo - no afinado) para medir la eficacia de una tecnica de transferencia de instrucciones entre modelos de la misma familia.
- Analisis de diferencias de pesos: comparar tensores frente al modelo donante (Mistral-7B-donor-B-100k) para investigar como se propagan los cambios del ajuste fino cuando se portan vectores de chat.
- Estudio de referencias parciales: emplear el checkpoint como referencia completa frente a la referencia de primer 5% (T5, con 46,0% en IFEval) para analizar la curva de aprendizaje de la receta.
- Validacion de pipelines de evaluacion: comprobar que harnesses como lm-evaluation-harness 0.4.13 con vLLM 0.31.0 producen resultados reproducibles sobre un modelo de tamano fijo de 7B.
- Investigacion sobre robustez de evaluaciones: medir variaciones de IFEval atribuidas a semilla, tipo de GPU o reejecucion, usando este checkpoint como ancla controlada.

## Benchmarks y rendimiento

| Tarea | Version no afinada | Este modelo (T_N) | Primer 5% (T5) |
|---|---|---|---|
| IFEval (prompt-level strict) | 0,9% | 61,0% | 46,0% |

Cifras obtenidas del benchmark: 541 prompts, decodificacion greedy, respuestas cortadas en el primer token de fin de turno, semilla 0, bfloat16, vLLM 0.31.0 y lm-evaluation-harness 0.4.13. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en bfloat16 con 14,5 GB de tamanio de repositorio, por lo que la inferencia en precision completa requiere aproximadamente 15-16 GB de VRAM considerando pesos y overhead de ejecucion.
- GPU recomendadas: NVIDIA H200 fue usada para el entrenamiento (3,6 GPU-horas por ejecucion); para inferencia son validas A100, H100 o GPUs consumer con al menos 24 GB de VRAM.
- Caben en GPUs consumer: si, en tarjetas con 24 GB o mas (por ejemplo RTX 3090 o RTX 4090) cargando el checkpoint en bfloat16 con precaucion en la longitud de secuencia, o con cuantizacion adicional no suministrada por el autor.
- Opciones de despliegue: vLLM (verificado en el benchmark con vLLM 0.31.0), transformers 5.x (el config usa rope_parameters y dtype), text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-7B-m7it-TN-100k | 7,24B | no disponible (truncado a 1.024 tokens en entrenamiento) | Apache 2.0 | Hub publico | Referencia del benchmark, IFEval 61,0% |
| SemanticAlignment/Mistral-v0.1-Italian-LAPT | ~7B | no disponible | Apache 2.0 | Hub publico | Modelo base sin afinar; IFEval 0,9% |
| matched-ports-anon/Mistral-7B-donor-B-100k | ~7B | no disponible | Apache 2.0 | Hub publico | Modelo donante con la misma receta, semilla 0 |
| mistralai/Mistral-7B-v0.1 | 7,24B | 8.192 tokens (modelo base original) | Apache 2.0 | Hub publico | Familia base del linaje |

## Limitaciones y advertencias

- Uso prohibido como asistente o en producto: solo ajuste fino supervisado, sin optimizacion de preferencias ni de seguridad; puede producir texto falso, danino u ofensivo.
- Fuera de alcance para uso medico, legal o financiero.
- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del articulo, el reentrenamiento movio IFEval hasta 3,2 puntos.
- Volatilidad de evaluacion: reevaluar el mismo modelo en otro job movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; solo comparar metodos dentro del mismo job.
- La receta incluye Persona-IF, disenada para los tipos de restriccion que prueba IFEval, por lo que la mejora en IFEval esta en parte incentivada por el diseño del dataset.
- Solapamiento entre los datos de pretraining del objetivo e IFEval: desconocido.
- Datos de entrenamiento mayoritariamente en ingles; calidad en el idioma o dominio del modelo objetivo fuera de las tareas reportadas no medida.
- Copia en bfloat16 de los pesos en float32: los pesos en float32 no se publican; las diferencias son de redondeo bfloat16.
- La plantilla de chat del benchmark fija un commit de Mistral-7B-Instruct-v0.1 distinto de chat_template.jinja guardado aqui, que es el que se uso en entrenamiento.
- Licencia de los datos: la mezcla Tulu 3 publicada con OLMo 2 no declara una licencia unica y algunas partes son ODC-BY.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7it-TN-100k
- Modelo base objetivo: https://huggingface.co/SemanticAlignment/Mistral-v0.1-Italian-LAPT
- Familia base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Modelo donante: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
