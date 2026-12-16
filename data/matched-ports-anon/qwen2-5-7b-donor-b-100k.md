# matched-ports-anon/Qwen2.5-7B-donor-B-100k

## Resumen

Qwen2.5-7B-donor-B-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` para reproducir los resultados del paper "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata de un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen2.5-7B con una receta estandarizada de instruccion, pensado como "donante" de un chat vector que el benchmark transfiere a otros modelos de la misma familia.

El modelo tiene 7.615.616.512 parametros (7,6 mil millones) y se distribuye en safetensors en bfloat16 (15,2 GB de repositorio). Su proposito no es ser un asistente de produccion, sino servir como referencia entrenada con la misma receta y los mismos lotes de datos que los objetivos del benchmark, de modo que las puntuaciones de los metodos de portado puedan compararse contra un modelo realmente entrenado.

La relevancia de este checkpoint es metodologica: permite auditar diferencias de pesos entre ejecuciones emparejadas y validar tecnicas de portado de instruccion (chat-vector porting) entre modelos relacionados. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (atención eager, RoPE) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; entrenamiento con truncado a 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (datos de entrenamiento mayoritariamente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sharded), config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B en el commit `d149729398750b98c0af14eb82c78cfe92750796` y aplica un ajuste fino supervisado de parametros completos con TRL SFTTrainer (transformers 5.17.0). La arquitectura es la del Qwen2.5-7B original: transformer decoder-only con atencion eager, sin modificaciones estructurales.

Los datos son la mezcla Tulu 3 SFT tal como se publico con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0. Se usan las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. El formato emplea la plantilla de chat de Qwen/Qwen2.5-7B-Instruct (tokenizador y plantilla usados tambien en entrenamiento), con perdida sobre tokens de prompt y respuesta y secuencias truncadas a 1.024 tokens.

La optimizacion es una epoca completa (3.125 pasos de optimizador) con lote efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, tasa de aprendizaje pico 5e-6, 10 pasos de calentamiento y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El coste de computo fue de aproximadamente 3,6 horas-GPU en una NVIDIA H200 por ejecucion completa (unas 0,2 horas-GPU para los primeros 156 pasos). No hubo optimizacion de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generacion de texto conversacional en formato de chat, usando la plantilla de Qwen2.5-7B-Instruct.
- Razonamiento basico y seguimiento de instrucciones derivados del ajuste supervisado sobre Tulu 3 SFT.
- Capacidad de respuesta a restricciones de formato evaluables (la receta incluye Persona-IF, orientada a los tipos de restriccion que mide IFEval).
- Soporte de tool calling / function calling: no documentado en la ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los datos de entrenamiento son mayoritariamente en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y evaluarlo con los scorers del benchmark para obtener la linea base del donante en cada familia.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores de este checkpoint con los de los modelos objetivo para estudiar como se propaga el chat vector.
- Validacion de metodos de portado de instruccion: usar este modelo como referencia "entrenada de verdad" contra la que medir la fidelidad de una tecnica de portado (por ejemplo, chat-vector transfer).
- Estudio de sensibilidad a la semilla: el paper reporta que reentrenar con otra semilla movio IFEval hasta 3,2 puntos, por lo que este checkpoint sirve para cuantificar esa variabilidad.
- Evaluacion de estabilidad de scoring: el mismo modelo rescoreado en otro job movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos, util para disenar protocolos de evaluacion robustos.
- Investigacion academica sobre ajuste fino completo en modelos de 7B: la receta completa (datos, hiperparametros, coste en H200) esta documentada y es reproducible.
- Base para experimentos de destilacion o alineacion posteriores en entornos de investigacion, siempre que se respeten las condiciones de la licencia y los terminos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La ficha indica que las puntuaciones canonicas de referencia del donante se imprimen en el directorio `examples/donor_alone` del benchmark, pero no se incluyen en la model card. El protocolo de evaluacion del benchmark uso decodificacion greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia general para un modelo de 7,6B en bfloat16, se necesitan aproximadamente 15-16 GB de VRAM solo para pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: la ficha solo documenta el entrenamiento en una NVIDIA H200 (3,6 horas-GPU por ejecucion completa). No se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no confirmado en la ficha; por tamano de pesos en bfloat16 (unos 15 GB) requeriria GPUs con al menos 16 GB de VRAM, o cuantizacion adicional no documentada.
- Opciones de despliegue: la ficha menciona transformers 5.x (el config usa `rope_parameters` y `dtype`) y vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Qwen2.5-7B-donor-B-100k | 7,6B | no disponible (truncado a 1.024 en entrenamiento) | apache-2.0 | Referencia de benchmark (donante) |
| Qwen/Qwen2.5-7B (base) | 7,6B | no disponible en esta ficha | apache-2.0 | Modelo base preentrenado |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | no disponible en esta ficha | apache-2.0 | Asistente conversacional de produccion |
| Objetivos del benchmark (36 modelos) | no disponible | no disponible | no disponible | Modelos continuamente preentrenados evaluados en el paper |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. La diferencia clave frente a Qwen2.5-7B-Instruct es que este checkpoint solo recibio SFT supervisado, sin optimizacion de preferencias ni ajuste de seguridad.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; la ficha declara explicitamente que no es un producto de chat y que esta fuera de alcance su uso como asistente o en cualquier producto.
- Solo se hizo ajuste fino supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad. Puede producir texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; el paper reporta que otra semilla movio IFEval hasta 3,2 puntos.
- El scoring del mismo modelo en otro job movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; las comparativas solo son validas dentro de un mismo job de scoring.
- La receta incluye Persona-IF, escrita para los tipos de restriccion que evalua IFEval, por lo que se espera una ganancia en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; no se midio la calidad en otros idiomas o dominios.
- Los pesos publicados son una copia en bfloat16; los pesos en float32 no se liberaron, por lo que las diferencias respecto a los originales estan al nivel del redondeo bfloat16.
- La plantilla de chat usada en scoring del benchmark es la de Qwen/Qwen2.5-7B-Instruct en un commit fijado; el `chat_template.jinja` del repositorio es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- Restricciones de licencia: Apache 2.0 para el modelo, pero los datos de entrenamiento (mezcla Tulu 3 SFT de OLMo 2) incluyen partes ODC-BY y subconjuntos generados por modelos de terceros cuyos terminos aplican a sus salidas; hay que revisarlos antes de cualquier uso mas alla de la investigacion.
- Riesgo de alucinacion: no evaluado en la ficha; al ser un modelo solo con SFT y sin alineacion de preferencias, se debe asumir riesgo no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper (anonimo, en revision): Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models, 2027 (sin URL disponible)
- Repositorio del benchmark: no disponible en la informacion proporcionada (se menciona el directorio `examples/donor_alone` y el fichero `targets.json`)
