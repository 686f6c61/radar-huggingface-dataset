# matched-ports-anon/Llama-3-8B-l8graph-TN-100k

## Resumen
Llama-3-8B-l8graph-TN-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". El modelo parte de `HKUST-DSAIL/GraphMind-LLAMA-3-8B` (un Llama-3-8B con entrenamiento continuado para razonamiento sobre grafos) y le aplica la receta completa de ajuste fino supervisado del benchmark sobre 100.000 conversaciones de la mezcla Tulu 3 SFT de OLMo 2.

Se trata del artefacto T_N, es decir, la referencia objetivo ya entrenada con la receta que el benchmark utiliza para medir metodos de portabilidad de vectores de chat entre modelos relacionados. No es un producto conversacional ni un asistente: su proposito es reproducir las puntuaciones de referencia y comparar diferencias de pesos entre ejecuciones emparejadas. Tiene 8.030.261.248 parametros en formato bfloat16 y un repositorio de 16,1 GB en safetensors segmentados.

Su relevancia ahora es metodologica: permite puntuar metodos de portabilidad contra un modelo realmente entrenado con la misma receta, mismo orden de lotes y misma semilla, en lugar de contra aproximaciones. Ademas incluye la evaluacion IFEval del benchmark (57,3 % en prompt-level strict) y documenta con precision la receta, el commit de cada modelo y las limitaciones de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama 3 (fine-tune completo del modelo base GraphMind-LLAMA-3-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento trunco las secuencias a 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; sin variantes GGUF ni AWQ/GPTQ en el repo) |
| Idiomas soportados | No disponibles declarados; los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | Safetensors segmentados, bfloat16 (copia redondeada de los pesos entrenados en float32), con `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento
La arquitectura es la de Llama 3 8B, un transformer decoder-only denso, heredada de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`) y continuada por `HKUST-DSAIL/GraphMind-LLAMA-3-8B` (commit `976e522a27e004ec76a7ba87ca9fd72d9f0ce960`). El checkpoint es el resultado final de 3.125 pasos de optimizador (una epoca) de ajuste fino supervisado de parametros completos con TRL `SFTTrainer` sobre transformers 5.17.0.

Los datos son el split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. El formato emplea la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct`, con perdida tanto en tokens de prompt como de respuesta y truncado a 1.024 tokens. La optimizacion usa AdamW (betas 0,9/0,999, epsilon 1e-8), sin weight decay, clipping de gradiente en 1,0, LR pico de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero, con batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), autocast en bfloat16 sobre pesos float32 y checkpointing de gradiente. El coste fue de unas 3,6 horas de GPU en una NVIDIA H200 por ejecucion completa. No hubo optimizacion de preferencias (RLHF/DPO), ni ajuste de seguridad, ni evaluacion de seguridad.

## Capacidades
- Generacion de texto condicionada por conversacion multirrondo segun la plantilla de chat de Llama 3 Instruct.
- Seguimiento de instrucciones y respuestas de formato restringido, con rendimiento medido en IFEval (57,3 % en prompt-level strict sobre 541 prompts).
- Razonamiento sobre grafos heredado del modelo base GraphMind-LLAMA-3-8B.
- Uso como referencia de benchmark para portabilidad de vectores de chat y analisis de diferencias de pesos entre ejecuciones emparejadas.
- Compatibilidad con `transformers` 5.x (config con `rope_parameters` y `dtype`) y con despliegue en vLLM.
- Capacidad de funcionamiento en modo greedy con bfloat16 y corte en el primer token de fin de turno, tal como se uso en la evaluacion del benchmark.
- No dispone de soporte documentado de tool calling, function calling, agentes multimple paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Reproduccion de las puntuaciones de referencia del benchmark: puntuar con los scorers del benchmark usando este checkpoint como T_N permite obtener exactamente los numeros canonicos publicados (IFEval 57,3 %) con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 bajo protocolo greedy en bfloat16.
- Evaluacion de metodos de portabilidad de chat vectors: cualquier metodo que intente portar el ajuste de instrucciones desde un modelo donante al objetivo se compara con `(metodo - sin ajustar) / (T_N - sin ajustar)`, usando T_N = 57,3 % y el objetivo sin ajustar = 25,0 %.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al haberse entrenado con los mismos lotes y el mismo orden que el donante `matched-ports-anon/Llama-3-8B-donor-B-100k` (semilla 0), se pueden comparar directamente tensores para aislar el efecto del preentrenamiento continuado.
- Investigacion sobre referencia "first 5 %" (T5): el modelo incluye la referencia intermedia T5 con 46,0 % en IFEval, util para estudiar la curva de aprendizaje de la receta a lo largo de los 3.125 pasos.
- Estudio de variabilidad de evaluacion: las notas del autor indican desviaciones de 1,7 a 2,2 puntos IFEval al reevaluar el mismo modelo en otro trabajo sobre el mismo tipo de GPU y hasta 3,0 entre tipos, lo que convierte a este checkpoint en un caso de prueba para calibrar protocolos de evaluacion.
- Base de partida para实验中 de truncado y formato: dado que el entrenamiento trunca a 1.024 tokens con perdida en prompt y respuesta, sirve para estudiar como afecta el truncado a tareas de instrucciones largas.

## Benchmarks y rendimiento

| Evaluacion | Sin ajustar | T5 (primer 5 % de la receta) | Este modelo (T_N) |
|---|---|---|---|
| IFEval, prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0 | 25,0 % | 46,0 % | 57,3 % |

Los unicos resultados publicados en la informacion disponible corresponden a IFEval bajo el protocolo del benchmark. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 16 GB en bfloat16 para los 8.030.261.248 parametros, mas la cache KV y overhead del runtime; no se han publicado estimaciones para cuantizaciones de 4 u 8 bits.
- GPU recomendadas para evaluacion completa: el benchmark uso vLLM 0.31.0 y el entrenamiento se hizo en una NVIDIA H200 (3,6 horas de GPU por ejecucion).
- Cabe en GPU de consumo: si el runtime soporta bfloat16 y hay al menos 16 GB de VRAM; en tarjetas de 16 GB (por ejemplo, RTX 4080/4090) el margen es ajustado y depende de la longitud de contexto y del overhead del servidor.
- Opciones de despliegue documentadas: `transformers` 5.x y vLLM 0.31.0. El repo incluye `chat_template.jinja`, `generation_config.json` y `tokenizer`, lo que permite cargarlo con la libreria de transformers; no se documentan formatos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (protocolo del benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8graph-TN-100k (este) | 8.030.261.248 | No disponible | 57,3 % | Meta Llama 3 Community License | Hugging Face, safetensors bfloat16 |
| GraphMind-LLAMA-3-8B (objetivo sin ajustar) | No disponible en la informacion | No disponible | 25,0 % | Etiquetado MIT en su pagina (terminos MIT de sus cambios en su LICENSE) | Hugging Face |
| Llama-3-8B-donor-B-100k (donante, misma receta, semilla 0) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Meta-Llama-3-8B / Llama-3-8B-Instruct (familia base) | No disponible en la informacion | No disponible | No disponible en la informacion | Meta Llama 3 Community License | Hugging Face |

La comparativa util se limita a la familia del benchmark; no se han publicado cifras comparables con modelos de otros linajes bajo el mismo protocolo.

## Limitaciones y advertencias
- Uso previsto exclusivamente como referencia de benchmark: el autor lo declara fuera de alcance para uso como asistente o en cualquier producto, y prohibe usos medicos, legales o financieros.
- Solo ajuste fino supervisado: no hubo optimizacion de preferencias, ni ajuste de seguridad, ni evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Sesgos desconocidos: los datos de Tulu 3 SFT son mayoritariamente en ingles y no se midio la calidad en otros idiomas ni dominios distintos de las tareas reportadas; no se han publicado analisis de sesgos.
- Riesgo de alucinacion: no evaluado; el modelo no incorpora mecanismos de verificacion ni ajuste de rechazo.
- Reproducibilidad: una sola receta y una semilla de entrenamiento; en los pares de semillas del paper, reevaluar movio IFEval hasta 3,2 puntos. Reevaluar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; solo deben compararse metodos dentro de un mismo trabajo de evaluacion.
- Sesgo de la receta sobre IFEval: los datos incluyen Persona-IF, disenado para los tipos de restriccion que mide IFEval, por lo que se espera una mejora en esa tarea; el solapamiento entre los datos de preentrenamiento del objetivo e IFEval es desconocido.
- Plantilla de chat: el benchmark puntuo todos los modelos de la familia con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` fijada a un commit concreto (`chat_template_commit` en el `targets.json` del benchmark), mientras que el `chat_template.jinja` del repo es el guardado con el tokenizer en el momento del entrenamiento; pueden existir diferencias.
- Precision: solo se publican los pesos en bfloat16, copia redondeada de los de float32, que no se liberan; las diferencias respecto a float32 son de redondeo.
- Licencia: se distribuye bajo la Meta Llama 3 Community License y su Acceptable Use Policy, con la restriccion adicional de que el uso comercial queda sujeto a los terminos de dicha licencia (incluida la clausula de usuarios mensuales de mas de 700 millones). El objetivo GraphMind figura etiquetado como MIT en su pagina, pero este derivado no se distribuye bajo MIT.
- Longitud de contexto en entrenamiento: las secuencias se truncaron a 1.024 tokens con perdida en prompt y respuesta, lo que puede degradar tareas que requieran instrucciones o contexto mas largos, aunque la arquitectura base soporte ventanas mayores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8graph-TN-100k
- Modelo objetivo: https://huggingface.co/HKUST-DSAIL/GraphMind-LLAMA-3-8B
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Modelo donante: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia (LICENSE) y politica de uso (USE_POLICY.md): incluidos en el repositorio del modelo
- Articulo del benchmark: no disponible en la informacion proporcionada (anonimo para revision)
