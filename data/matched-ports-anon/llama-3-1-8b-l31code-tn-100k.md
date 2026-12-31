# matched-ports-anon/Llama-3.1-8B-l31code-TN-100k

## Resumen
Llama-3.1-8B-l31code-TN-100k es un checkpoint de referencia publicado por el autor anonimo matched-ports-anon, derivado mediante ajuste fino completo (SFT) del modelo tokyotech-llm/Llama-3.1-8B-code-ablation-exp2-LR2.5e-5-MINLR2.5E-6-WD0.1-iter0010000, que a su vez parte de la familia Meta Llama 3.1 8B. No es un modelo orientado a producto: es la referencia "entrenada de verdad" (T_N) del benchmark del paper "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models", cuyo objetivo es evaluar métodos de portado de instrucciones (chat-vector ports) entre modelos relacionados.

El modelo tiene 8.030.261.248 parametros y se distribuye en formato safetensors en bfloat16, con licencia Llama 3.1 Community License. Se entreno con la receta de SFT del benchmark sobre la mezcla Tulu 3 SFT de OLMo 2 (100.000 conversaciones, truncadas a 1.024 tokens) durante 3.125 pasos de optimizacion en una sola NVIDIA H200 (unas 3,6 GPU-horas). Su relevancia es metodologica: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado contra un modelo efectivamente entrenado con la misma receta y los mismos lotes.

La evaluacion publicada en la model card es una unica metrica de IFEval (prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno): 58,4% frente al 25,9% del objetivo sin ajustar y el 44,0% de la referencia own-first-5% (T5). El autor advierte explicitamente de que no debe usarse como asistente ni en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), ajuste fino completo de todos los parametros |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento trunco las secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en bfloat16; el autor indica compatibilidad con transformers 5.x y vLLM) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors en shards, bfloat16 (copia redondeada de los pesos float32 de entrenamiento) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de la familia Llama 3.1 8B (sin mezcla de expertos), sometido a ajuste fino supervisado de parametros completos. El punto de partida es el checkpoint tokyotech-llm/Llama-3.1-8B-code-ablation-exp2-LR2.5e-5-MINLR2.5E-6-WD0.1-iter0010000 en el commit f0af949bd9ece3170a417f94a700d2cee5b693d6; la familia base es NousResearch/Meta-Llama-3.1-8B y el donante de la familia es matched-ports-anon/Llama-3.1-8B-donor-B-100k (seed 0).

Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split train), mezclada con seed 0; se toman las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se uso el chat template de NousResearch/Meta-Llama-3.1-8B-Instruct (junto con su tokenizer), con perdida sobre tokens de prompt y de respuesta y truncado a 1.024 tokens. El optimizador fue AdamW (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero; una epoca, 3.125 pasos de optimizacion, batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion). Se uso TRL SFTTrainer con transformers 5.17.0, pesos en float32 con autocast en bfloat16, gradient checkpointing y seed 0 de entrenamiento y de datos. No hay optimizacion de preferencias (sin RLHF ni DPO) ni tuning de seguridad.

## Capacidades
- Generacion de texto conversacional en ingles siguiendo el chat template de Llama 3.1 Instruct.
- Ajuste fino supervisado sobre la mezcla Tulu 3, que cubre instrucciones generales, matematicas, razonamiento y codigo.
- Capacidad de seguimiento de instrucciones medible con IFEval (58,4% prompt-level strict en la configuracion del benchmark).
- Uso como referencia de evaluacion: permite reproducir las puntuaciones canonicas del benchmark de portado de chat-vectors y analizar diferencias de pesos entre ejecuciones emparejadas.
- Compatibilidad con transformers 5.x (config con rope_parameters y dtype) y con vLLM.
- Soporte de tool calling y de agentes: no documentado en la informacion disponible.
- Modo thinking o etiquetas think: no disponible.
- Capacidades de vision o audio: no disponibles (modelo solo texto).
- Multilingue: no documentado; el autor indica que los datos son mayoritariamente en ingles.

## Casos de uso
- Reproduccion de los resultados del benchmark: cargar el checkpoint con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, decodificacion greedy en bfloat16 y evaluar IFEval con corte en el primer token de fin de turno para obtener el 58,4% de referencia del articulo.
- Comparacion de metodos de portado de chat-vectors: calcular (metodo - no ajustado) / (T_N - no ajustado) usando este checkpoint como denominador, con la misma receta y los mismos lotes que el donante.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al haberse entrenado con la misma secuencia de lotes que el donante matched-ports-anon/Llama-3.1-8B-donor-B-100k, permite estudiar delta de pesos atribuible solo al checkpoint de partida.
- Estudios de estabilidad de evaluacion: comparar puntuaciones del mismo modelo en distintos trabajos de scoring (el autor reporta variaciones de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos) para calibrar la incertidumbre experimental.
- Referencia own-first-5% (T5): el articulo publica 44,0% en IFEval para el objetivo tras el primer 5% de los datos, util para validar articulos de portado en regimen de pocos pasos.
- Base para experimentos de ajuste de instrucciones en modelos especializados en codigo continuamente preentrenados (la ablacion de codigo de tokyotech-llm), siempre en contexto de investigacion y no en producto.

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy) |
|---|---|
| Objetivo sin ajustar (checkpoint tokyotech-llm) | 25,9% |
| Referencia T5 (objetivo tras el 5% inicial de datos) | 44,0% |
| Este modelo (T_N, receta completa, 100.000 ejemplos) | 58,4% |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible. La evaluacion es una unica metrica de IFEval, con decodificacion greedy, corte en el primer token de fin de turno y semilla 0, siguiendo el protocolo heldout/reference/cut del benchmark. El autor advierte que la receta incluye Persona-IF, escrita para los tipos de restriccion que mide IFEval, por lo que una mejora en IFEval era esperable; el solapamiento entre los datos de preentrenamiento del objetivo e IFEval es desconocido.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: alrededor de 16 GB de pesos, mas cache KV; con 8.030 millones de parametros, se necesitan aproximadamente 18-20 GB para contexto corto con overhead de ejecucion.
- Cuantizacion: el repo solo publica bfloat16; no hay GGUF ni AWQ/GPTQ oficiales. Cuantizaciones de la comunidad en 8 bits o 4 bits deberian ser posibles a partir de los safetensors, pero no estan validadas por el autor.
- GPU recomendadas: el autor uso una NVIDIA H200 para el entrenamiento (3,6 GPU-horas por ejecucion); para inferencia, A100 40 GB, H100 o H200 son adecuadas, y una RTX 4090 (24 GB) cabe en bfloat16 para contextos cortos.
- Consumer GPU: cabe en RTX 4090 / RTX 5090 con bfloat16 o float16; no cabe en GPUs de 12 GB o menos sin cuantizacion.
- Opciones de despliegue: vLLM 0.31.0 (protocolo del benchmark) y transformers 5.x (que requiere config con rope_parameters y dtype); el tag de pipeline incluye text-generation-inference y endpoints_compatible.
- Latencia y throughput: no disponibles; solo se reporta un coste de entrenamiento de unas 3,6 GPU-horas en una H200 y cerca de 0,2 GPU-horas para los primeros 156 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (protocolo del benchmark) | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31code-TN-100k (este) | 8,03B | no disponible (entrenado con secuencias de 1.024 tokens) | 58,4% | Llama 3.1 Community License | Referencia T_N del benchmark, solo SFT |
| tokyotech-llm/Llama-3.1-8B-code-ablation-exp2-LR2.5e-5-MINLR2.5E-6-WD0.1-iter0010000 (sin ajustar) | 8,03B | no disponible | 25,9% | Llama 3.1 Community License | Objetivo del benchmark, especializado en codigo |
| matched-ports-anon/Llama-3.1-8B-donor-B-100k | 8,03B | no disponible | no disponible en esta ficha | Llama 3.1 Community License | Donante de la familia, misma receta y seed 0 sobre la base |
| Referencia T5 del mismo objetivo | 8,03B | no disponible | 44,0% | Llama 3.1 Community License | Objetivo tras el primer 5% de los datos de la receta |

## Limitaciones y advertencias
- Uso previsto exclusivamente como referencia de benchmark; el autor prohibe explicitamente su uso como asistente o en cualquier producto, y tambien su uso medico, legal o financiero.
- Solo SFT: sin optimizacion de preferencias, sin tuning de seguridad y sin evaluacion de seguridad. Puede generar texto falso, danino u ofensivo.
- Una unica receta y una unica semilla de entrenamiento: en los pares de semillas del articulo, reentrenar movio IFEval hasta 3,2 puntos.
- Variabilidad de scoring: evaluar el mismo modelo en otro trabajo movio IFEval de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar metodos solo dentro de un mismo trabajo de scoring.
- La receta contiene Persona-IF, disenada para los tipos de restriccion que evalua IFEval, por lo que la mejora en IFEval esta parcialmente inducida; el solapamiento con datos de preentrenamiento del objetivo es desconocido.
- Los datos de entrenamiento son mayoritariamente en ingles; no se midio calidad en el idioma o dominio del objetivo (codigo) salvo en las tareas reportadas.
- El chat template empaquetado es el guardado con el tokenizer en entrenamiento; el benchmark puntuo todos los modelos de la familia con el chat template de NousResearch/Meta-Llama-3.1-8B-Instruct en un commit fijado (chat_template_commit en targets.json).
- Solo se publica la copia en bfloat16; los pesos float32 no se distribuyen, por lo que las diferencias con los pesos originales estan al nivel de redondeo bfloat16.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: sin licencia permisiva MIT/Apache, con obligaciones de aviso y restricciones de uso (por ejemplo, usuarios con mas de 700 millones de usuarios mensuales requieren licencia adicional de Meta, segun los terminos de la licencia).
- Vocabulario, codificacion y longitudes: el entrenamiento truncado a 1.024 tokens puede limitar el comportamiento en prompts largos, aunque el config no documente la longitud de contexto resultante.
- El paquete de cuantizacion no esta disponible y no hay benchmarks de rendimiento en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31code-TN-100k
- Modelo base del ajuste: https://huggingface.co/tokyotech-llm/Llama-3.1-8B-code-ablation-exp2-LR2.5e-5-MINLR2.5E-6-WD0.1-iter0010000
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-100k
- Dataset Tulu 3 SFT OLMo 2: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper del benchmark: no disponible (el autor lo cita como anonimo para revision, "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models")
- Repositorio del benchmark: no disponible
- Demo: no disponible
