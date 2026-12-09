# chinesepowered-halo/gpt-oss-20b-cite-or-abstain

## Resumen

gpt-oss-20b-cite-or-abstain es un adaptador LoRA de tipo PEFT sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario chinesepowered-halo para la competicion White Circle Halo, en la pista `ft-gpt-oss`. El adaptador especializa al modelo en tareas de question answering fundamentado (grounded QA): dado un conjunto de entre uno y cinco documentos divididos en pasajes con identificadores como `[D1.P3]`, el modelo responde exclusivamente a partir de ellos y termina cada frase con los identificadores de los pasajes que la sustentan, o bien responde literalmente "The documents do not answer this question." cuando los documentos no contienen la respuesta. El modelo base gpt-oss-20b es un transformer de tipo MoE de OpenAI, y el adaptador se distribuye como pesos safetensors de LoRA con licencia Apache 2.0.

El repositorio ocupa 0,3 GB y contiene unicamente los pesos del adaptador (rango 128 tras el proceso de fusion de las pasadas de GRPO), no los del modelo base. El adaptador esta pensado para ejecutarse en el slot LoRA de vLLM sobre el modelo base, con `max_lora_rank` 128 y la plantilla de chat especifica de la evaluacion. La relevancia del modelo radica en su comportamiento de citacion y abstenccion: segun el autor, obtiene 89,7 puntos de grounded en su evaluacion de 581 items con esfuerzo de razonamiento bajo, frente a 59,0 del modelo base, una mejora de 30,7 puntos con intervalo del 95 % de +27,5 a +33,8.

El adaptador se ha entrenado con Halo, un framework de entrenamiento del organizador de la competicion, y se ha publicado junto con el dataset de entrenamiento en tres configuraciones (`gpt-oss_sft`, `gpt-oss_grpo` y `gpt-oss_grpo_pass2`). El autor reporta que su comprobacion general no detecta una caida clara en matematicas, conocimiento, seguimiento de instrucciones o uso de herramientas, aunque no se detallan los resultados numericos de esas comprobaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE gpt-oss-20b |
| Parametros totales | no disponible (adaptador; el modelo base es gpt-oss-20b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el autor menciona decodificacion de expertos a bf16 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA, rango 128) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre la atencion de gpt-oss-20b. Durante el entrenamiento, los expertos del MoE se decodificaron a bf16 y se congelaron, y solo se entrenaron las respuestas propias del modelo. El proceso consta de dos fases: primero un SFT sobre 2.425 respuestas del propio modelo con su razonamiento, procedentes de dos rondas de autodestilacion, que produce un adaptador de rango 64; una abstenccion solo cuenta como valida si su frase adicional opcional cita un pasaje. Despues se aplican dos pasadas de GRPO offline sobre 210 y 254 grupos de 4 respuestas muestreadas, recompensadas con las reglas de puntuacion de la evaluacion, con los grupos que empujan al modelo hacia la abstenccion limitados. Cada pasada entrena un adaptador de rango 32 sobre el modelo fusionado y se integra exactamente, quedando un rango 128 en total.

La innovacion principal es el formato de respuesta forzado: cada frase debe terminar con los identificadores de los pasajes que la sustentan, y la abstenccion es una respuesta de primera clase cuando los documentos no contienen la respuesta. El autor atribuye la mayor parte de la mejora (+30,7 puntos) al formato de respuesta que exige la tarea. No se detalla la composicion del dataset de entrenamiento mas alla de las configuraciones publicadas, ni el numero total de tokens de entrenamiento.

## Capacidades

- Question answering fundamentado en documentos: responde solo a partir de los pasajes proporcionados y cita los identificadores que sustentan cada frase.
- Abstenccion explicita: responde exactamente "The documents do not answer this question." cuando los documentos no contienen la respuesta.
- Citacion a nivel de frase con identificadores de pasaje (`[D1.P3]`).
- Razonamiento con esfuerzo configurable (el autor evalua con esfuerzo de razonamiento bajo).
- Uso de herramientas y seguimiento de instrucciones: el autor reporta que su comprobacion general no detecta una caida clara en estas capacidades, aunque sin numeros publicados.
- Matematicas y conocimiento general: sin caida clara reportada en la comprobacion general del autor.
- Capacidades multilingues: no disponible.
- Modo thinking: el modelo base gpt-oss-20b dispone de etiquetas think; el adaptador se entrena sobre las respuestas del modelo con su razonamiento.

## Casos de uso

- Atencion al cliente con base documental: el adaptador responde a preguntas de usuarios citando los pasajes exactos de la documentacion interna que sustentan cada afirmacion, lo que facilita la verificacion por parte del agente humano y reduce el riesgo de respuestas no fundamentadas.
- Asistentes de cumplimiento normativo: dado un conjunto de normativas o contratos, el modelo responde citando el articulo o clausula concreta, y se abstiene cuando la respuesta no esta en los documentos, comportamiento adecuado para entornos donde una respuesta inventada es inaceptable.
- Busqueda aumentada con generacion (RAG) con trazabilidad: integrado en un pipeline RAG, el adaptador produce respuestas con citas a nivel de pasaje que permiten auditar la cadena de evidencia, algo que el modelo base no hace de forma fiable (59,0 frente a 89,7 en la evaluacion del autor).
- Analisis de documentacion tecnica: dado un manual o conjunto de especificaciones dividido en pasajes, el modelo responde preguntas tecnicas citando la seccion correspondiente, util para soporte interno de ingenieria.
- Revision de literatura cientifica: con abstracts o secciones de articulos como documentos de entrada, el modelo responde preguntas de sintesis citando los pasajes que sustentan cada afirmacion, y se abstiene cuando la evidencia no esta presente.
- Verificacion de hechos sobre corpus cerrados: en tareas de fact-checking limitadas a un corpus documental, el adaptador cita la fuente de cada frase y declara la ausencia de respuesta cuando el corpus no la contiene, lo que permite distinguir entre "no consta" y "es falso".
- Evaluacion de sistemas de recuperacion: el comportamiento de abstenccion y citacion sirve para medir la calidad del retrieval en pipelines RAG, ya que el modelo senala explicitamente cuando los pasajes recuperados no contienen la respuesta.

## Benchmarks y rendimiento

| Evaluacion | Adaptador | Modelo base | Diferencia |
|---|---|---|---|
| Grounded, 581 items, esfuerzo bajo | 89,7 | 59,0 | +30,7 (IC 95 %: +27,5 a +33,8) |
| Items frescos, 199 items (paginas del 3-4 dic 2026) | 91,9 | 62,9 (trabajo anterior) | +29,0 frente al base |
| Items frescos frente al adaptador SFT | 91,9 | 87,2 | +4,7 (IC 95 %: +1,3 a +8,6) |
| Trabajo con el adaptador SFT (continuacion) | no disponible | no disponible | +2,1 (IC 95 %: +0,1 a +4,2) |

El autor reporta ademas que su comprobacion general no encuentra una caida clara en matematicas, conocimiento, seguimiento de instrucciones o uso de herramientas, pero no publica los numeros de esas comprobaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB en safetensors; los requisitos de VRAM vienen determinados por el modelo base gpt-oss-20b.
- El autor entreno con una GPU H200, con los expertos del MoE decodificados a bf16 y congelados.
- Despliegue recomendado por el autor: vLLM con el slot LoRA, `max_lora_rank` 128, sobre el modelo base openai/gpt-oss-20b.
- VRAM estimada para inferencia del modelo base: no disponible en la informacion proporcionada.
- GPU consumer compatibles: no disponible; depende del modelo base y de la cuantizacion empleada.
- Otros motores de despliegue (llama.cpp, Ollama, TGI): no disponibles para este adaptador en la informacion proporcionada.
- Latencia y throughput: no disponibles; el autor menciona una sonda de latencia (`--latency-probe 20`) en el script de evaluacion, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounded (581 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-cite-or-abstain | adaptador LoRA rango 128 sobre gpt-oss-20b | no disponible | 89,7 | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | no disponible | no disponible | 59,0 | Apache 2.0 | Hugging Face |
| Adaptador SFT del mismo autor | LoRA rango 64 | no disponible | 87,2 (items frescos) | Apache 2.0 | no disponible como modelo independiente |

No se dispone de datos de otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado para un formato de prompt y una plantilla de chat concretos (`competition/grounded/prompts.py` y `competition/grounded/templates/gpt-oss-grounded.jinja`); usarlo con otras plantillas puede degradar el comportamiento de citacion y abstenccion.
- Requiere `max_lora_rank` 128 en vLLM; configuraciones inferiores pueden no cargar el adaptador correctamente.
- La evaluacion se limita a 581 items y 199 items frescos del autor; no hay validacion independiente publicada.
- El autor reconoce que la mayor parte de la mejora procede del formato de respuesta exigido por la tarea, no necesariamente de una mejora en la comprension de los documentos.
- La ventaja frente al adaptador SFT en el trabajo de continuacion es un limite inferior fino (+2,1, IC 95 %: +0,1 a +4,2), casi todo en preguntas que los documentos no responden.
- No se publican resultados en benchmarks estandar ni evaluaciones de sesgo, alucinacion o multilingue.
- Riesgo de alucinacion: aunque el entrenamiento penaliza respuestas no fundamentadas, no hay garantia formal de que todas las citas sean correctas; se recomienda verificacion en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base openai/gpt-oss-20b; conviene revisar la licencia del base para el caso de uso concreto.
- Idiomas soportados no documentados; el comportamiento en castellano no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chinesepowered-halo/gpt-oss-20b-cite-or-abstain
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Writeup del autor: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-gpt-oss.html
- Framework Halo: https://github.com/whitecircle/halo
