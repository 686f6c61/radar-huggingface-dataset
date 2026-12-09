# Eric1932/Qwen3.5-2B-geometry-rft-lora

## Resumen

Qwen3.5-2B-geometry-rft-lora es un adaptador LoRA de bajo rango entrenado sobre el modelo base Qwen/Qwen3.5-2B, un modelo multimodal de 2.000 millones de parametros con capacidad image-text-to-text. Lo desarrolla el usuario Eric1932 como proyecto de aprendizaje y su objetivo es concreto: corregir el habito del modelo base de escribir soluciones geometricas demasiado largas que agotan el limite de 1024 tokens antes de emitir una respuesta final. El adaptador ensena al modelo a producir soluciones mas breves y directas sin instrucciones explicitas en el prompt.

El adaptador se entrena mediante rejection-sampling fine-tuning sobre 615 soluciones cortas y correctas generadas por el propio modelo base a partir de 1500 preguntas de geometria. No anade conocimiento nuevo: solo modifica el estilo de razonamiento. Su relevancia es metodologica, ya que la model card publica un analisis estadistico honesto y completo, incluyendo controles con prompt-only, tests de McNemar por pregunta y una discusion explicita de que la mejora global (+1,3 puntos) no es estadisticamente distinguible de cero.

La ganancia real se concentra en el subconjunto de geometria (+10,1 puntos, p = 0,0055), mientras que otras categorias como problemas de palabras matematicas (−4,8) y razonamiento numerico de sentido comun (−4,1) empeoran. El autor advierte explicitamente de que no es un modelo para elegir por precision, sino un experimento reproducible con todas sus metricas publicadas. Licencia Apache 2.0 y solo idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3.5-2B (24 capas de lenguaje, atencion hibrida con `self_attn` y `linear_attn`) |
| Parametros totales | No disponible (adaptador LoRA rank 8 sobre 48 modulos lineales; el modelo base tiene 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el experimento usa `max_new_tokens=1024` como limite de generacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA; repo de 0,0 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 aplicado sobre las proyecciones de atencion de las 24 capas del modelo de lenguaje del base Qwen3.5-2B: `self_attn.q_proj`, `self_attn.v_proj`, `linear_attn.in_proj_qkv` y `linear_attn.out_proj`, sumando 48 modulos lineales. La presencia de capas `linear_attn` junto a `self_attn` sugiere una arquitectura hibrida con atencion lineal en el base, aunque la model card no detalla la composicion completa del transformer ni el volumen total de tokens de preentrenamiento del modelo original.

El entrenamiento sigue rejection-sampling fine-tuning: se hicieron pasar 1500 preguntas de geometria por el modelo base con una pista de prompt ("Keep it short: at most 6 brief steps, and do not re-check your work."), y se conservaron 615 salidas que cumplian cuatro criterios simultaneos: correctas, de como maximo 400 tokens, en el formato requerido y sin backtracking. Los prompts de entrenamiento no incluyen la pista, de modo que el adaptador internaliza el comportamiento breve. No hay datos de RLHF ni DPO; el unico mecanismo de alineacion es el filtrado por rejection sampling. El autor reporta que dos rondas adicionales con preguntas mas dificiles (823 y 739 muestras) no superaron a esta primera ronda (p > 0,6), lo que sugiere saturacion del enfoque.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text heredado del base Qwen3.5-2B.
- Resolucion de problemas de geometria con soluciones paso a paso mas breves que el base (mediana de 146 tokens en respuestas terminadas frente a 258 del base).
- Reduccion del numero de respuestas truncadas por limite de tokens: de 171 a 84 sobre MathVista testmini.
- Respuesta en formato estructurado con linea final `Answer: X`, requisito del pipeline de evaluacion.
- Razonamiento algebraico y de logica mejorado en el subconjunto evaluado (+6,0 y +16,2 puntos respectivamente sobre el base).
- Capacidades multilingues limitadas al ingles.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo thinking explicito; la evaluacion se realiza con thinking desactivado.

## Casos de uso

- Evaluacion de metodologias de fine-tuning: el adaptador sirve como caso de estudio reproducible de rejection-sampling fine-tuning con control prompt-only y tests pareados, util para investigadores que disenen experimentos de alineacion a pequena escala.
- Reduccion de truncamiento en pipelines de VQA geometrica: en sistemas que procesan diagramas y preguntas de geometria con un limite fijo de tokens, el adaptador reduce las respuestas cortadas de 171 a 84 sobre 1000 preguntas, lo que disminuye la tasa de fallos por longitud.
- Investigacion sobre destilacion de estilo de razonamiento: demuestra que un LoRA rank 8 puede modificar la longitud y estructura del razonamiento sin anadir conocimiento, util para estudiar como se separa estilo y contenido en modelos multimodales.
- Prototipado de tutores de geometria en ingles: para entornos educativos de habla inglesa donde se prioriza una respuesta final dentro de un presupuesto de tokens ajustado, el adaptador ofrece soluciones mas concisas, aunque con menor precision entre respuestas terminadas (76,4% frente a 82,9% del base).
- Benchmarking de robustez hardware-dependiente: la model card documenta que el mismo modelo con identico codigo y pesos obtiene 66,7% en Apple MPS y 68,7% en CUDA sobre MathVista testmini, con unas 80 preguntas que cambian de resultado; util para disenar protocolos de evaluacion que controlen la plataforma.
- Base para experimentos de curriculum en geometria: dado que rondas adicionales con preguntas mas dificiles no mejoraron, el adaptador sirve como punto de partida para estudiar tecnicas alternativas (DPO, destilacion, filtrado por dificultad) sobre el mismo conjunto de 1500 preguntas.

## Benchmarks y rendimiento

Resultados sobre MathVista testmini (1000 preguntas), decoding greedy, `max_new_tokens=1024`, thinking off, misma maquina (Colab, RTX PRO 6000 Blackwell, CUDA). Una respuesta truncada cuenta como incorrecta.

| Metrica | Base | Base + hint | Adaptador (sin hint) |
|---|---|---|---|
| Global (1000) | 68,7% (687) | 68,0% (680) | 70,0% (700) |
| Geometria (208) | 57,2% (119) | 63,9% (133) | 67,3% (140) |
| Respuestas que alcanzan el limite de tokens | 171 | 105 | 84 |
| Precision entre respuestas terminadas | 82,9% | 76,0% | 76,4% |
| Longitud mediana de respuestas terminadas (tokens) | 258 | 146 | 146 |

Comparacion pareada (McNemar exacto) base → adaptador: global p = 0,35 (no significativo); geometria p = 0,0055 (significativo). Base + hint → adaptador: global p = 0,11; geometria p = 0,30 (ninguno significativo).

Desglose por categoria (adaptador − base): Figure QA +2,2; Geometry problem solving +10,1; Math word problem −4,8; Textbook QA −0,6; Visual QA −2,2; Algebraic reasoning +6,0; Arithmetic reasoning −0,8; Geometry reasoning +8,0; Logical reasoning +16,2; Numeric commonsense −4,1; Scientific reasoning +4,1; Statistical reasoning −0,3; Multiple choice +5,9; Free-form answer −4,1.

Conjunto held-out de geometria (300 preguntas): base 43,3%, base + hint 59,0%, adaptador 65,0%. En este conjunto el base no termina 158 preguntas, frente a 75 del adaptador; el autor advierte que esta ganancia (+21,7 puntos) no se transfiere a MathVista.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Al ser un adaptador LoRA sobre un modelo base de 2.000 millones de parametros, los requisitos son los del base Qwen3.5-2B mas el espacio del adaptador (repo de 0,0 GB, despreciable).
- GPU recomendadas: el autor evaluo en una RTX PRO 6000 Blackwell en Colab y en Apple MPS. Por el tamano del base, deberia caber en GPUs consumer con suficiente VRAM, aunque no se publican mediciones.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base, pero no se aportan cifras de VRAM ni de cuantizacion.
- Opciones de despliegue: no documentadas. El adaptador se carga sobre el base Qwen3.5-2B con la libreria PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se sabe que el adaptador reduce la longitud mediana de las respuestas terminadas de 258 a 146 tokens, lo que en la practica reduce el tiempo de generacion en geometria, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-geometry-rft-lora (este) | Base 2B + LoRA rank 8 | No disponible | LoRA de rejection-sampling sobre geometria | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Multimodal image-text-to-text | No disponible en la informacion | Hugging Face |
| Base + hint (control prompt-only) | 2B | No disponible | Prompt engineering | No aplica | No aplica |

No se dispone de informacion sobre otros adaptadores de geometria comparables ni sobre modelos alternativos de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La mejora global (+1,3 puntos) no es estadisticamente distinguible de cero (p = 0,35); el autor lo advierte de forma explicita.
- Contra el control prompt-only, el adaptador no muestra diferencias significativas ni en global (p = 0,11) ni en geometria (p = 0,30), lo que cuestiona que el entrenamiento aporte mas que una instruccion bien disenada.
- Empeora en varias categorias: problemas de palabras matematicas (−4,8), razonamiento numerico de sentido comun (−4,1), respuesta libre (−4,1) y Visual QA (−2,2).
- La precision entre respuestas terminadas baja del 82,9% al 76,4%: termina mas respuestas, pero mas de ellas son incorrectas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion no cuantificado en la model card; al ser un ajuste de estilo sobre un modelo de 2B, el riesgo del base persiste.
- Los resultados son sensibles al hardware: el mismo modelo con identico codigo obtiene 66,7% en Apple MPS y 68,7% en CUDA, con unas 80 preguntas que cambian de resultado. No se deben comparar cifras medidas en plataformas distintas.
- El autor desaconseja explicitamente elegir este modelo por precision; es un proyecto de aprendizaje.
- Sin descargas ni likes en Hugging Face en el momento de la consulta, lo que implica ausencia de validacion externa.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validacion en produccion y las regresiones en categorias no geometricas desaconsejan su despliegue sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eric1932/Qwen3.5-2B-geometry-rft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
