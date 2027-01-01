# matched-ports-anon/Llama-3-8B-l8ja-TN-100k

## Resumen
Llama-3-8B-l8ja-TN-100k es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon dentro del benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revision anonima). No es un producto conversacional: es la referencia "reentrenada" (T_N) del objetivo `rinna/llama-3-youko-8b` tras aplicar la receta completa de ajuste de instrucciones del benchmark sobre 100.000 ejemplos, pensada para reproducir puntuaciones y comparar metodos de portabilidad de ajuste entre modelos relacionados.

El modelo es un transformer decoder-only Llama 3 de 8.030.261.248 parametros (unos 8,03 mil millones), derivado de `rinna/llama-3-youko-8b` y, en ultima instancia, de `NousResearch/Meta-Llama-3-8B`. Se entrenamiento fue un ajuste supervisado de parametros completos (full fine-tune) con la mezcla Tulu 3 SFT de OLMo 2, en precision float32 con autocast bfloat16, y se distribuye como copia en bfloat16 en safetensors fragmentados.

Su relevancia es metodologica: permite a investigadores que trabajan en transferencia de ajuste de instrucciones disponer de la puntuacion nativa real con la que medir metodos de porting, en lugar de estimaciones. En IFEval (prompt-level strict, 541 prompts, greedy), el checkpoint alcanza un 57,5 % frente al 25,9 % del objetivo sin ajustar, una ganancia de 31,6 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento truncó las secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo ocupa 16,1 GB) |
| Idiomas soportados | no disponibles en metadatos; el modelo base es `rinna/llama-3-youko-8b` y los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | safetensors fragmentados, con `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Llama 3 de 8B del linaje `NousResearch/Meta-Llama-3-8B` -> `rinna/llama-3-youko-8b`. El ajuste es de parametros completos: TRL `SFTTrainer` con transformers 5.17.0, una epoca (3.125 pasos de optimizador), batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate maximo de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se entrenaron en float32 con autocast bfloat16 y gradient checkpointing; la copia publicada es un redondeo a bfloat16 (round to nearest even), equivalente al que aplica vLLM al cargar los pesos float32.

Los datos son la mezcla Tulu 3 SFT liberada junto a OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se aplico la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (con su tokenizer y su plantilla), con perdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. No hubo optimizacion de preferencias (DPO/RLHF), ni ajuste de seguridad, ni evaluacion de seguridad. El coste de computo fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa (unas 0,2 GPU-horas para los primeros 156 pasos).

## Capacidades
- Generacion de texto autoregresiva y conversacion multi-turno mediante plantilla de chat compatible con Llama 3 Instruct.
- Instrucciones con restricciones verificables, como las evaluadas por IFEval (57,5 % prompt-level strict).
- Aprendizaje de instrucciones a partir de la mezcla Tulu 3, que incluye tareas de razonamiento, codigo, matematicas y dialogo, aunque el modelo no publica desglose por tarea.
- Uso como referencia de puntuacion en benchmarks de porting de ajuste y para analisis de diferencias de pesos entre ejecuciones emparejadas.
- Compatibilidad con transformers 5.x (config con `rope_parameters` y `dtype`) y con vLLM.
- No dispone de soporte documentado de tool calling, function calling, agentes, modo de razonamiento extendido, vision ni audio.

## Casos de uso
- Reproduccion de puntuaciones del benchmark: cargar el checkpoint y ejecutar los scorers canonicos del articulo para obtener la referencia T_N (57,5 % en IFEval) y calcular la cuota de acierto de un metodo de porting como (metodo - sin ajustar) / (T_N - sin ajustar).
- Evaluacion de metodos de porting de ajuste de instrucciones: comparar directamente el modelo portado contra el objetivo realmente entrenado en lugar de contra el modelo sin ajustar, con el protocolo greedy en bfloat16 y lm-evaluation-harness 0.4.13.
- Analisis de diferencias de pesos: al ser un fine-tune completo partiendo de un commit fijo de `rinna/llama-3-youko-8b`, permite diff de tensores frente al modelo base y frente al donor `matched-ports-anon/Llama-3-8B-donor-B-100k`.
- Estudio del efecto de la receta sobre la familia Llama 3: al usar los mismos lotes y el mismo orden en el donor y en cada objetivo, sirve para aislar el efecto del preentrenamiento continuado sobre un ajuste identico.
- Referencia de control en ablaciones de datos: los primeros 156 pasos (el 5 % inicial de la receta) permiten construir la referencia T5 (41,4 % en IFEval) y comparar el efecto de la cantidad de datos.
- Validacion de infraestructura de inferencia: util para verificar que vLLM y transformers 5.x cargan correctamente pesos bfloat16 derivados de float32 y que la plantilla de chat produce los turnos esperados.
- Investigacion academica sobre transporte de vectores de chat entre modelos de la misma familia, empleando el checkpoint como punto de referencia reproducible.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, seed 0, `reference/a40_cut`) | Este modelo (T_N) | 57,5 % |
| IFEval (misma configuracion) | Objetivo sin ajustar (`rinna/llama-3-youko-8b`) | 25,9 % |
| IFEval (misma configuracion) | Referencia T5 del objetivo (primer 5 % de la receta) | 41,4 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible. Las evaluaciones del benchmark se hicieron con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16, decodificacion greedy y semilla 0.

## Requisitos de hardware
- VRAM estimada para inferencia: en bfloat16, los 8.030.261.248 parametros ocupan aproximadamente 16 GB solo en pesos, mas la cache KV; una cuantizacion a 8 bits reduciria los pesos a unos 8 GB y a 4 bits a unos 4 GB, aunque no se publican cuantizaciones oficiales del checkpoint.
- GPU recomendadas: NVIDIA H200 (la usada en el entrenamiento, 3,6 GPU-horas por ejecucion completa), A100 o H100 para evaluacion con vLLM en bfloat16; el modelo cabe en una unica GPU de 24-48 GB en bfloat16 con contexto moderado.
- GPU de consumo: viable en tarjetas de 24 GB (RTX 3090, RTX 4090) con cuantizaciones de 4 u 8 bits generadas por el usuario; en bfloat16 completo requeriria alrededor de 16 GB solo para pesos, dejando muy poco margen para la cache KV.
- Opciones de despliegue: vLLM (protocolo del benchmark), transformers 5.x (requerido por las claves `rope_parameters` y `dtype` de la configuracion) y text-generation-inference, segun los tags del repositorio; llama.cpp u Ollama no aparecen documentados y dependerian de converter el checkpoint a GGUF.
- Latencia y throughput: no disponible; no se publican cifras de rendimiento de inferencia.
- Almacenamiento: 16,1 GB de repositorio, con safetensors fragmentados, tokenizer y ficheros de verificacion `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8ja-TN-100k (este modelo) | 8.030.261.248 | no disponible (entrenado con truncado a 1.024 tokens) | IFEval 57,5 % | Meta Llama 3 Community License | Hugging Face, 43 descargas |
| `rinna/llama-3-youko-8b` (base del fine-tune) | familia Llama 3 8B | no disponible | IFEval 25,9 % sin ajustar | Meta Llama 3 Community License | Hugging Face |
| `matched-ports-anon/Llama-3-8B-donor-B-100k` (donor del benchmark) | familia Llama 3 8B | no disponible | no disponible | Meta Llama 3 Community License | Hugging Face |
| `NousResearch/Meta-Llama-3-8B-Instruct` (referencia de plantilla y base de familia) | familia Llama 3 8B | no disponible en este contexto | no disponible en este contexto | Meta Llama 3 Community License | Hugging Face |

No hay datos publicados que permitan comparar directamente este checkpoint con instructivos generalistas como Llama 3 8B Instruct o modelos de 8B fuera de la familia; la comparativa solo se apoya en las puntuaciones de IFEval citadas en el benchmark.

## Limitaciones y advertencias
- No es un producto conversacional: la model card lo declara explicitamente fuera de alcance para uso como asistente o en cualquier producto, y prohibe usos medicos, legales o financieros.
- Unica receta y una unica semilla: segun el articulo, reentrenar con otra semilla movio IFEval hasta 3,2 puntos en los pares de semillas estudiados.
- Ruido en la evaluacion: volver a puntuar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; las comparativas de metodos solo son validas dentro de un mismo trabajo de evaluacion.
- Riesgo de sobreajuste al benchmark: la receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que parte de la ganancia es esperable; ademas, se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Datos de entrenamiento mayoritariamente en ingles: no se midio la calidad en japones ni en el dominio especifico del modelo objetivo.
- Sesgos y alucinacion: solo hubo ajuste supervisado, sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; el modelo puede generar texto falso, danino u ofensivo.
- Plantilla de chat: el benchmark evaluo con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` fijada en un commit, mientras que `chat_template.jinja` del repo es la guardada con el tokenizer en el momento del entrenamiento; las diferencias de plantilla pueden afectar ligeramente a los resultados.
- Precision: es una copia redondeada a bfloat16 de los pesos float32, que no se publican; las diferencias respecto a los originales estan al nivel del redondeo bfloat16.
- Licencia: hereda la Meta Llama 3 Community License y su política de uso aceptable; el modelo objetivo `rinna/llama-3-youko-8b` aporta su propio fichero NOTICE, incluido como `NOTICE.target`.
- Contexto: no se documenta la ventana nativa en la model card y el ajuste se trunco a 1.024 tokens, por lo que el comportamiento mas alla de esa longitud no esta verificado.

## Enlaces
- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8ja-TN-100k
- Modelo base del fine-tune: https://huggingface.co/rinna/llama-3-youko-8b
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donor del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
