# matched-ports-anon/Llama-3.1-8B-l31gal-TN-100k

## Resumen

Llama-3.1-8B-l31gal-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata de un ajuste fino supervisado completo (full fine-tune) del modelo gallego `proxectonos/Llama-3.1-Carballo`, que a su vez deriva de la familia Llama 3.1 de 8.000 millones de parámetros de Meta.

El modelo no es un producto conversacional: es la referencia "T_N" (target nativo tras aplicar la receta completa de 100.000 ejemplos) que permite reproducir las puntuaciones del benchmark y comparar métodos de portado de vectores de chat entre modelos emparentados. Su relevancia es metodológica: fija la línea base contra la que se mide cuánto se acerca un método de portado al modelo que realmente se entrenó con la receta.

Arquitectura transformer decoder-only de 8.030.261.248 parámetros, pesos en safetensors de precisión bfloat16 (copia de los pesos float32 de entrenamiento), ventana de contexto de 128.000 tokens heredada de Llama 3.1 (aunque el entrenamiento truncó las secuencias a 1.024 tokens) y licencia Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenamiento con truncado a 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en la model card; el entrenamiento es mayoritariamente en ingles y el modelo base es de gallego |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.1, con ida y vuelta de pesos derivada de `NousResearch/Meta-Llama-3.1-8B` a traves de `proxectonos/Llama-3.1-Carballo` (commit `0b3e7c798d17ba4dc7d8779bc99a78e6eb3c201d`). No hay innovaciones arquitectonicas propias: se aplica la receta estandar de Llama 3.1 con la configuracion que usa `rope_parameters` y `dtype` (transformers 5.x).

El entrenamiento consistio en un ajuste fino supervisado de todos los parametros (TRL `SFTTrainer`, transformers 5.17.0) durante una epoca, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico de 5e-6 con 10 pasos de warmup y decaimiento lineal a cero. Los datos son la mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se uso la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` y la perdida se calculo sobre tokens de prompt y respuesta. Precision float32 con autocast bfloat16 y gradient checkpointing; coste aproximado de 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa (0,2 GPU-horas para los primeros 156 pasos). No hubo RLHF, DPO ni ajuste de seguridad.

## Capacidades

- Generacion de texto autoregresiva en ingles principalmente, con el formato de chat de Llama 3.1 Instruct.
- Seguimiento de instrucciones medido con IFEval (prompt-level strict, 541 prompts): 33,3 % frente al 19,0 % del target sin ajustar.
- Capacidad de conversacion multi-turno limitada por la plantilla de chat heredada; el entrenamiento trunco a 1.024 tokens, aunque el modelo base soporta hasta 128.000.
- No se documenta soporte de tool calling, function calling ni modo agente especifico.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Capacidades multilingues no evaluadas; el dataset de entrenamiento es mayoritariamente ingles y el modelo base es de gallego, pero la calidad en gallego no se midio.

## Casos de uso

- Reproduccion de resultados del benchmark: cargar el modelo con transformers 5.x o vLLM y ejecutar los scorers del benchmark (lm-evaluation-harness 0.4.13, vLLM 0.31.0, decodificacion greedy en bfloat16) para obtener las puntuaciones de referencia T_N y validar metodos de portado.
- Analisis de diferencias de pesos: comparar los tensores de este checkpoint con los del donor (`matched-ports-anon/Llama-3.1-8B-donor-B-100k`) y con el target sin ajustar para estudiar como se propagan los cambios del ajuste fino entre modelos emparentados.
- Estudio de portado de vectores de chat: usar este modelo como referencia "verdadera" frente a metodos que trasladan el comportamiento de chat de un modelo a otro sin reentrenar, calculando la fraccion (method - untuned) / (this model - untuned).
- Investigacion sobre recetas de SFT: replicar la receta (Tulu 3 SFT, 100.000 conversaciones, lr 5e-6, 3.125 pasos) en otros objetivos de la misma familia para comparar estabilidad entre semillas.
- Evaluacion de sensibilidad a la precision: comparar el comportamiento en bfloat16 (pesos liberados) frente a los pesos float32 originales no publicados, para medir el efecto del redondeo en tareas de seguimiento de instrucciones.
- Analisis de sesgo de plantilla de chat: contrastar `chat_template.jinja` (guardada en entrenamiento) con la plantilla fijada de `NousResearch/Meta-Llama-3.1-8B-Instruct` usada por el benchmark, para cuantificar el impacto de la plantilla en las puntuaciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Untuned target | Este modelo (T_N) | Target first 5% (T5) |
|---|---|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, seed 0 | 19,0 % | 33,3 % | 17,4 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB de pesos mas overhead de activaciones y cache KV; el repositorio ocupa 16,1 GB.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 80 GB, H100; para inferencia en bfloat16 cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con cuantizacion o en 16 GB con precision reducida.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ); habria que generarlas.
- Opciones de despliegue: transformers 5.x (requerido por `rope_parameters` y `dtype` en la config) o vLLM (version 0.31.0 usada en el benchmark); text-generation-inference aparece en los tags del Hub.
- Latencia y throughput: no disponibles. El benchmark uso decodificacion greedy en bfloat16 con vLLM 0.31.0.
- Coste de entrenamiento de referencia: 3,6 GPU-horas en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31gal-TN-100k (este) | 8,03 B | 128.000 (entrenado a 1.024) | 33,3 % | Llama 3.1 Community | Hugging Face, safetensors |
| proxectonos/Llama-3.1-Carballo (target sin ajustar) | 8,03 B | 128.000 | 19,0 % | Llama 3.1 Community | Hugging Face |
| matched-ports-anon/Llama-3.1-8B-donor-B-100k (donor) | 8,03 B | 128.000 | No disponible | Llama 3.1 Community | Hugging Face |
| NousResearch/Meta-Llama-3.1-8B-Instruct (referencia de plantilla) | 8,03 B | 128.000 | No disponible en la informacion | Llama 3.1 Community | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; la model card declara explicitamente que no es un producto de chat y que su uso como asistente o en cualquier producto queda fuera de alcance.
- Solo ajuste fino supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede generar texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; en los pares de semillas del articulo, reentrenar movio IFEval hasta 3,2 puntos.
- Volver a puntuar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; solo se deben comparar metodos dentro de un mismo trabajo de puntuacion.
- La receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del target e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; la calidad en el idioma o dominio del target (gallego) mas alla de las tareas reportadas no se midio.
- El benchmark puntuo todos los modelos de la familia con la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado; `chat_template.jinja` incluida aqui es la guardada con el tokenizer en entrenamiento.
- Los pesos liberados son una copia en bfloat16; los pesos float32 no se publican y las diferencias respecto a ellos estan en el redondeo de bfloat16.
- Restricciones de licencia: Llama 3.1 Community License y su Acceptable Use Policy; el uso comercial esta sujeto a los terminos de la licencia y a la politica de uso aceptable.
- Los datos de entrenamiento proceden de la mezcla Tulu 3 SFT de OLMo 2, cuyo release no declara una licencia unica en su model card y algunos subconjuntos fueron generados (texto truncado en la informacion disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31gal-TN-100k
- Modelo base (target): https://huggingface.co/proxectonos/Llama-3.1-Carballo
- Modelo de la familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donor del benchmark: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
