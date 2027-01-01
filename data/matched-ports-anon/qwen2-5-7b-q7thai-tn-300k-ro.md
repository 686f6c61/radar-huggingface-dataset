# matched-ports-anon/Qwen2.5-7B-q7thai-TN-300k-ro

## Resumen
`Qwen2.5-7B-q7thai-TN-300k-ro` es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión). No es un modelo de producto: es la versión "native reference" del objetivo `nectec/OpenThaiLLM-Prebuilt-7B` tras aplicar la receta de instruction tuning más exigente del benchmark (300 000 ejemplos con pérdida solo en tokens de respuesta), y sirve para reproducir las puntuaciones de referencia y comparar métodos de portado de ajuste entre modelos emparentados.

El modelo hereda la arquitectura Qwen2.5-7B (transformer denso de 7,6 mil millones de parámetros, 1 024 tokens de truncado en el entrenamiento), partiendo de la base de la familia `Qwen/Qwen2.5-7B` y pasando por la adaptación continua tailandesa de NECTEC. Se distribuye en safetensors en bfloat16 (copia de pesos entrenados en float32) con licencia Apache 2.0.

Su relevancia actual es metodológica: el objetivo `q7thai` (idioma tailandés) es uno de los nueve objetivos de estrés en los que el portado directo del vector de chat falla con la receta principal, de modo que este checkpoint actúa como cota superior ("lo que consigue un entrenamiento nativo real") frente al que medir la transferencia de ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso Qwen2.5 (atención eager, RoPE con `rope_parameters`) |
| Parámetros totales | 7 615 616 512 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no especificada en la model card; entrenamiento con truncado a 1 024 tokens |
| Tipos de cuantización | bfloat16 (pesos liberados); FP32 no liberado; cuantización GGUF/AWQ no disponible |
| Idiomas soportados | no disponible oficialmente; el dataset de entrenamiento es mayoritariamente inglés y el objetivo es tailandés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentado (`config.json`, `generation_config.json`, tokenizer, `chat_template.jinja`, `SHA256SUMS`) |

## Arquitectura y entrenamiento
Arquitectura Qwen2.5-7B de decoder transformer denso con atención eager, entrenada desde `nectec/OpenThaiLLM-Prebuilt-7B` (commit `78674cb545c04887a3cbe3e96769dbdb94d909a4`), cuyo linaje base es `Qwen/Qwen2.5-7B` (commit `d149729398750b98c0af14eb82c78cfe92750796`). El ajuste es supervisado de parámetros completos (full-parameter SFT) con TRL `SFTTrainer` y transformers 5.17.0, una época, 9 274 pasos de optimización (estado final), batch efectivo de 32 (4 por dispositivo × 8 de acumulación), AdamW con β = 0,9/0,999, ε = 1e-8, sin decaimiento de peso, recorte de gradiente en 1,0, LR máximo de 5e-6, 10 pasos de warmup y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16, checkpointing de gradientes, semilla de entrenamiento 0 y semilla de datos 0. Cómputo: una NVIDIA H200 por ejecución.

Datos: partición de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, barajada con semilla 0, primeras 300 000 conversaciones terminadas en turno de asistente con 6 000 caracteres o menos; tras descartar conversaciones sin tokens de respuesta o sin localización fiable, se usaron 296 759. Plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` (con su tokenizer), pérdida solo en tokens de respuesta y truncado a 1 024 tokens. No hay optimización de preferencias (RLHF/DPO), ni ajuste de seguridad, ni evaluación de seguridad. Respecto a la receta principal (repositorios `-100k`), esta variante usa tres veces más datos y máscara de pérdida exclusiva en respuesta.

## Capacidades
- Generación de texto conversacional con formato de chat de Qwen2.5-Instruct.
- Adherencia a instrucciones medible mediante IFEval (62,1 % en prompt-level strict frente a 30,7 % del objetivo sin ajustar).
- Razonamiento y respuesta en inglés como idioma dominante del dataset de entrenamiento; el objetivo declarado es tailandés, aunque el rendimiento en ese idioma no se midió fuera de las tareas reportadas.
- Serie de capacidades heredadas de Qwen2.5-7B no verificadas específicamente en este checkpoint: generación de código, matemáticas, tool calling, capacidades multilingües.
- No dispone de modo de pensamiento (no se mencionan etiquetas think), visión, audio ni capacidades multimodales.
- No incorpora ajuste de seguridad ni RLHF; la model card advierte explícitamente de que puede generar texto falso, dañino u ofensivo.

## Casos de uso
- Reproducción de puntuaciones de benchmark: cargar el checkpoint con transformers 5.x o vLLM y ejecutar los scorers del benchmark para reproducir los resultados de referencia publicados (IFEval prompt-level strict, 541 prompts, greedy, bf16).
- Comparación de métodos de portado: usar este modelo como referencia nativa (o como donor) para calcular la parte de un método según la fórmula (método − sin ajustar) / (este modelo − sin ajustar).
- Análisis de diferencias de pesos: al estar emparejado por lotes, orden y semilla con el modelo donor `matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro`, permite estudiar deltas de pesos entre ejecuciones emparejadas.
- Estudio de estrés de chat-vector: `q7thai` es un objetivo de estrés donde el portado plano falla; este modelo mide cuánto se pierde al no reentrenar en el idioma objetivo.
- Investigación en adaptación continua entre idiomas: la combinación base Qwen2.5-7B → preentrenamiento continuo tailandés (NECTEC) → SFT en inglés permite estudiar el olvido y la transferencia entre idiomas.
- Calibración de protocolos de evaluación: usar la receta y las instrucciones de evaluación del benchmark (vLLM 0.31.0, lm-evaluation-harness 0.4.13, greedy bf16, seed 0) para validar nuevas pipelines de evaluación bajo la misma configuración.
- No es adecuado como asistente, chatbot o componente de producto; la model card lo excluye explícitamente de uso comercial como asistente.

## Benchmarks y rendimiento
Único resultado publicado en la información disponible (receta fuerte del benchmark, evaluación con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, greedy, bf16, seed 0):

| Benchmark | Métrica | Objetivo sin ajustar | Objetivo 5 % (469 pasos) | Este modelo (T_N) |
|---|---|---|---|---|
| IFEval | prompt-level strict, 541 prompts | 30,7 % | 46,4 % | 62,1 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 16-18 GB (7,6 B parámetros × 2 bytes más caché KV y activaciones).
- VRAM estimada con cuantización de 8 bits: 9-10 GB; con 4 bits: 5-6 GB (valores estimados por el tamaño de pesos; el modelo no publica cuantizaciones propias).
- GPU recomendadas: NVIDIA H200 para entrenamiento (una por ejecución); para inferencia, A100 40/80 GB, H100 o H200 sin problema; en consumer, RTX 3090/4090 (24 GB) permite bf16 con contexto moderado.
- Cabe en GPU de consumo de 24 GB en bf16 y en GPUs de 8-12 GB si se cuantiza a 4/8 bits.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM 0.31.0 (protocolo del benchmark), llama.cpp/Ollama o TGI (requieren conversión o formato GGUF, no liberado); soporta `text-generation-inference` y `endpoints_compatible` según las etiquetas del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 15,2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Rol |
|---|---|---|---|---|---|
| Este modelo (T_N) | 7,6 B | no especificado | Apache 2.0 | IFEval 62,1 % | Referencia nativa ajustada del objetivo tailandés |
| nectec/OpenThaiLLM-Prebuilt-7B | no disponible (objetivo) | no disponible | no disponible en la información | IFEval 30,7 % | Base continua tailandesa sin ajuste |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | no especificado aquí | Apache 2.0 | no disponible en la información | Donante de plantilla y tokenizer |
| matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro | 7,6 B | no especificado | Apache 2.0 | no disponible en la información | Donante emparejado con la misma receta |

No hay más modelos comparables documentados en la información disponible.

## Limitaciones y advertencias
- Checkpoint de investigación: la model card lo restringe a uso como referencia de benchmark; excluye explícitamente asistente, producto y usos médico, legal o financiero.
- Sin optimización de preferencias (RLHF/DPO), sin ajuste de seguridad y sin evaluación de seguridad; puede emitir contenido falso, dañino u ofensivo.
- Una sola receta y una sola semilla: en los pares de semillas del artículo, IFEval varió hasta 3,2 puntos.
- Variabilidad de evaluación: reevaluar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; solo comparar métodos dentro del mismo job.
- Sesgo de la receta: incluye Persona-IF, elaborada para los tipos de restricción que mide IFEval, por lo que la mejora en IFEval es esperable; el solapamiento entre los datos de preentrenamiento del objetivo e IFEval es desconocido.
- El dataset de entrenamiento es mayoritariamente inglés: la calidad en tailandés o en el dominio del objetivo más allá de las tareas reportadas no se midió.
- Formalismo de plantilla: el benchmark evaluó con la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` a un commit fijado; `chat_template.jinja` incluido es el guardado con el tokenizer en entrenamiento, no necesariamente el usado para evaluar.
- Precisión: solo se libera la copia bfloat16 de los pesos float32; las diferencias respecto a float32 están al nivel del redondeo bf16.
- Estado del arte del modelo base: no se documentan las limitaciones específicas de idioma de la base NECTEC ni datos de contexto largo.
- Uso comercial: la licencia Apache 2.0 lo permite, pero los términos de uso aceptable del modelo base pueden restringir usos concretos; queda fuera del alcance declarado.

## Enlaces
- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7thai-TN-300k-ro
- Base u objetivo: https://huggingface.co/nectec/OpenThaiLLM-Prebuilt-7B (commit `78674cb545c04887a3cbe3e96769dbdb94d909a4`)
- Familia base: https://huggingface.co/Qwen/Qwen2.5-7B (commit `d149729398750b98c0af14eb82c78cfe92750796`)
- Donante emparejado: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Referencia de preguntas de evaluación: https://huggingface.co/datasets/google-research-datasets/IFEval (no enlazado en la información proporcionada; IFEval se cita en la model card)
- Repositorio del benchmark: no disponible (en revisión anónima; la model card referencia su README y `targets.json`)
