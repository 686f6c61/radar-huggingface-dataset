# matched-ports-anon/Llama-3-8B-l8ja-TN-100k

## Resumen

`Llama-3-8B-l8ja-TN-100k` es un checkpoint de referencia publicado por el usuario anonimo `matched-ports-anon` como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `rinna/llama-3-youko-8b` (una variante japonesa de Llama 3 8B) tras aplicar la receta completa de ajuste fino supervisado del benchmark con 100.000 ejemplos, y sirve para reproducir las puntuaciones de referencia y comparar metodos de portado de vectores de chat entre modelos emparentados.

El modelo parte de la arquitectura Llama 3 de 8.030.261.248 parametros (8B, transformer denso) y se distribuye en safetensors en bfloat16. No es un producto conversacional: es un artefacto de investigacion con fine-tuning supervisado unicamente, sin optimizacion de preferencias ni evaluacion de seguridad.

Su relevancia es metodologica: permite medir si un metodo de portado de instrucciones se acerca al modelo que realmente fue entrenado con la receta, en lugar de compararse contra el modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento truncado a 1.024 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponibles en metadatos; el modelo base es una variante japonesa de Llama 3 |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | Safetensors (sharded), bfloat16 |

## Arquitectura y entrenamiento

Arquitectura transformer densa de la familia Llama 3, heredada de `rinna/llama-3-youko-8b` (a su vez derivada de `NousResearch/Meta-Llama-3-8B`). El ajuste fino es de parametros completos (full fine-tune) con TRL `SFTTrainer` y transformers 5.17.0, una epoca, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate pico de 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0.

Datos: mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se uso la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` y su tokenizador, con perdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. El coste de computo fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa. El checkpoint publicado es una copia en bfloat16 (redondeo al par mas cercano) de los pesos de entrenamiento en float32; los pesos float32 no se liberan.

## Capacidades

- Generacion de texto autoregresiva en ingles principalmente (los datos de entrenamiento son mayoritariamente en ingles).
- Seguimiento de instrucciones evaluado con IFEval (prompt-level strict, 541 prompts, greedy): 57,5% frente al 25,9% del objetivo sin ajustar y el 41,4% de la referencia T5 (primer 5% de la receta).
- Fine-tuning supervisado de conversaciones multi-turno con la plantilla de chat de Llama-3-8B-Instruct.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue no medida; el modelo base es de origen japones, pero el entrenamiento fue en su mayoria en ingles.

## Casos de uso

- Evaluacion de metodos de portado de vectores de chat: el modelo actua como referencia T_N (objetivo tras la receta completa) para calcular la puntuacion normalizada (metodo - sin ajustar) / (T_N - sin ajustar) en IFEval.
- Reproduccion de resultados del benchmark: permite regenerar las puntuaciones de referencia con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y modo greedy.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar este checkpoint con el donante `Llama-3-8B-donor-B-100k` (misma receta sobre la base familiar) para estudiar el efecto del preentrenamiento continuado.
- Estudio de transferencia de instrucciones entre modelos emparentados: medir cuanto de la receta sobrevive al portar vectores de chat desde el donante al objetivo.
- Investigacion sobre sobreajuste de plantillas: la receta incluye Persona-IF, disenado para los tipos de restriccion que evalua IFEval, lo que permite analizar sesgos de la metrica.
- Analisis de robustez de semillas y de ruido de evaluacion: util como punto fijo para cuantificar la variabilidad de IFEval entre ejecuciones (1,7-2,2 puntos en el mismo tipo de GPU, hasta 3,0 entre tipos).

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy) | Objetivo sin ajustar | 25,9% |
| IFEval (prompt-level strict, 541 prompts, greedy) | Referencia T5 (primer 5% de la receta) | 41,4% |
| IFEval (prompt-level strict, 541 prompts, greedy) | Este modelo (T_N, 100k) | 57,5% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bfloat16 (8,03B parametros) para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 8-9 GB y en 4 bits unos 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: NVIDIA H200 fue la usada para entrenar (3,6 GPU-horas por ejecucion); para inferencia cabe en A100 40/80 GB, H100 y GPUs consumer de 24 GB (RTX 4090) en bfloat16.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 16 GB con cuantizacion, aunque no hay GGUF publicado.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; el benchmark evaluo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (T_N) | 8,03B | No disponible | 57,5% | Meta Llama 3 Community License | Hugging Face, safetensors bfloat16 |
| Objetivo sin ajustar (`rinna/llama-3-youko-8b`) | 8,03B | No disponible | 25,9% | Meta Llama 3 Community License | Hugging Face |
| Referencia T5 (primer 5% de la receta) | 8,03B | No disponible | 41,4% | Meta Llama 3 Community License | No disponible como checkpoint independiente |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara explicitamente que no es un producto conversacional y que queda fuera de alcance su uso como asistente o en cualquier producto.
- Solo fine-tuning supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede generar texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; reentrenar con otra semilla movio IFEval hasta 3,2 puntos en los pares de semillas del articulo.
- Ruido de evaluacion: repetir la evaluacion del mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; solo comparar metodos dentro de un mismo trabajo de evaluacion.
- La receta incluye Persona-IF, escrito para los tipos de restriccion que prueba IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; la calidad en el idioma del objetivo (japones) o en su dominio no se midio.
- El benchmark puntuo todos los modelos de la familia con la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; `chat_template.jinja` aqui es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- Es una copia en bfloat16; los pesos float32 no se liberan y las diferencias con ellos estan al nivel de redondeo de bfloat16.
- Restricciones de licencia: Meta Llama 3 Community License y su Acceptable Use Policy; el modelo base `rinna/llama-3-youko-8b` incluye su propio archivo NOTICE bajo la misma licencia (`NOTICE.target`).
- Uso medico, legal o financiero prohibido segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8ja-TN-100k
- Modelo base: https://huggingface.co/rinna/llama-3-youko-8b
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
