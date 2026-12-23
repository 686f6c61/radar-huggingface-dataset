# matched-ports-anon/Qwen2.5-7B-q7h-TN-100k

## Resumen

Qwen2.5-7B-q7h-TN-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark descrito en el articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (en revision). El modelo parte de `matched-ports-anon/Qwen2.5-7B-q7h-target`, un Qwen2.5-7B de la familia base `Qwen/Qwen2.5-7B` que fue sometido a preentrenamiento continuado sobre OpenWebMath (variante hard, identificador de benchmark `q7h`), y anade un ajuste fino supervisado completo con la receta del benchmark (100.000 ejemplos del mixto Tulu 3 SFT de OLMo 2).

Su proposito no es conversacional ni de producto: actua como referencia "entrenada de verdad" (T_N) contra la que comparar metodos de portado de vectores de chat entre modelos relacionados. Con 7.615.616.512 parametros, contexto de 32.768 tokens heredado de Qwen2.5 y licencia Apache 2.0, sirve para reproducir las puntuaciones de referencia del benchmark y para analizar diferencias de pesos entre ejecuciones emparejadas.

Es relevante ahora porque las metodologias de portado de instrucciones (transferir comportamiento de chat de un modelo donante a un modelo objetivo sin reentrenar) carecen de referencias nativas comparables; este checkpoint cierra esa brecha al aplicar exactamente la misma receta, los mismos lotes y el mismo orden que al donante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5 (atencion eager, RoPE con `rope_parameters`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B); entrenamiento truncado a 1.024 tokens |
| Tipos de cuantizacion | no se publican cuantizaciones oficiales; pesos en bfloat16 (copia redondeada de los pesos float32 de entrenamiento) |
| Idiomas soportados | no disponibles oficialmente; los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados, `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja`, `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura Qwen2.5 estandar de 7B: transformer decoder-only con atencion completa (eager), sin mecanismos MoE ni hibridos. El checkpoint es una copia en bfloat16 (redondeo al par mas cercano, equivalente al que aplica vLLM al cargar los pesos float32) de los pesos finales de entrenamiento; los pesos float32 originales no se publican.

El entrenamiento es un ajuste fino supervisado de parametros completos (TRL `SFTTrainer`, transformers 5.17.0) sobre el mixto Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se uso la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` y su tokenizador, con perdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. Optimizacion: una epoca (3.125 pasos de optimizador), lote efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0), tasa de aprendizaje maxima 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero, pesos float32 con autocast bfloat16 y checkpointing de gradiente. Coste aproximado: 3,6 GPU-horas en una NVIDIA H200. No hubo optimizacion de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generacion de texto y respuesta conversacional en formato chat mediante la plantilla de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones con restricciones verificables: 53,4 % en IFEval (prompt-level strict) frente al 17,0 % del objetivo sin ajustar.
- Razonamiento y resolucion de problemas matematicos derivados del preentrenamiento continuado sobre OpenWebMath (hard).
- Generacion de codigo y tareas de conocimiento general, heredadas de la familia Qwen2.5-7B.
- Capacidad multilingue limitada: no medida; los datos de SFT son mayoritariamente en ingles.
- No dispone de soporte documentado de tool calling, function calling, modo thinking, vision ni audio.
- No esta disenado como asistente: el autor lo declara fuera de alcance para uso en producto.

## Casos de uso

- Reproduccion de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM 0.31.0 y evaluar con lm-evaluation-harness 0.4.13 en bfloat16 y decodificacion greedy para obtener la referencia T_N (53,4 % en IFEval).
- Evaluacion de metodos de portado de vectores de chat: comparar la puntuacion de un metodo de portado frente a este modelo entrenado nativamente mediante la metrica `(method - untuned) / (this model - untuned)`.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes, orden y semilla con el donante `Qwen2.5-7B-donor-B-100k`, permite estudiar desplazamientos de pesos atribuibles al preentrenamiento continuado.
- Estudio de la contribucion del preentrenamiento continuado en matematicas: comparar este checkpoint (objetivo q7h, OpenWebMath hard) con el donante para aislar el efecto del dominio en tareas de razonamiento matematico.
- Referencia intermedia de las primeras 5 % de la receta (T5, 35,3 % en IFEval) para trazar curvas de aprendizaje del ajuste fino supervisado.
- Investigacion sobre sensibilidad al redondeo bfloat16: el checkpoint es la copia redondeada de los pesos float32 y permite medir el impacto del redondeo en las puntuaciones del benchmark.
- Banco de pruebas para pipelines de inferencia: validar integracion con vLLM y transformers 5.x (configuracion con `rope_parameters` y `dtype`) en entornos de evaluacion.

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy, seed 0) |
|---|---|
| Objetivo sin ajustar (q7h) | 17,0 % |
| Objetivo con el primer 5 % de la receta (T5) | 35,3 % |
| Qwen2.5-7B-q7h-TN-100k (T_N, este modelo) | 53,4 % |

Evaluacion realizada con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, respuestas cortadas en el primer token de fin de turno. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 15,2 GB de pesos (tamano del repositorio) mas memoria de activaciones y cache KV; con cuantizacion a 8 bits rondaria los 8 GB y a 4 bits unos 4-5 GB, aunque no se publican cuantizaciones oficiales.
- GPUs recomendadas: NVIDIA H200 (usada para entrenamiento), A100 40/80 GB y H100 para inferencia en bfloat16 sin cuantizar; cabe en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) en bfloat16 con margen ajustado, y en GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: vLLM (version 0.31.0 usada por el benchmark), transformers 5.x; no se mencionan llama.cpp, Ollama ni TGI, aunque la etiqueta del Hub incluye `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles.
- Coste de entrenamiento: aproximadamente 3,6 GPU-horas en una NVIDIA H200 (0,2 GPU-horas para los primeros 156 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7h-TN-100k | 7,6 B | 32.768 | 53,4 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-q7h-target (sin ajustar) | 7,6 B | 32.768 | 17,0 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-q7h-target, primer 5 % (T5) | 7,6 B | 32.768 | 35,3 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-donor-B-100k | 7,6 B | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (base de familia) | 7,6 B | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Fuera de alcance como asistente o en producto: el autor lo declara explicitamente, junto con cualquier uso medico, legal o financiero.
- Solo ajuste fino supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Una unica receta y una unica semilla de entrenamiento; en los pares de semillas del articulo, reentrenar movio IFEval hasta 3,2 puntos.
- Variabilidad de evaluacion: repetir la evaluacion en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar metodos solo dentro de un mismo trabajo de evaluacion.
- La receta incluye Persona-IF, escrito para los tipos de restriccion que prueba IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; no se midio la calidad en otros idiomas ni en el dominio del objetivo mas alla de las tareas reportadas.
- El benchmark puntuo todos los modelos de la familia con la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado; el `chat_template.jinja` incluido es el guardado con el tokenizador en entrenamiento.
- Es una copia en bfloat16; los pesos float32 no se publican y las diferencias con ellos estan al nivel del redondeo bfloat16.
- Licencia del modelo Apache 2.0, pero los datos de entrenamiento (Tulu 3 SFT de OLMo 2) tienen partes ODC-BY y subconjuntos generados por modelos de terceros cuyos terminos aplican a sus salidas; revisar antes de cualquier uso mas alla de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-TN-100k
- Modelo objetivo: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-target
- Donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Modelo base de la familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo del benchmark: "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models", anonimo, en revision (2027); sin enlace disponible.
