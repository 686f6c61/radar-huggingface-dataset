# atmr/razorbar-llama-3.2-3b-rhyme-lora

## Resumen

RazorBar es un adaptador LoRA (no un modelo completo) entrenado sobre `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, una version cuantizada a 4 bits del modelo Llama 3.2 3B Instruct de Meta. Lo desarrolla el usuario `atmr` y su proposito es muy especifico: generar respuestas de "roast" comico, cínico y anticorporativo, restringidas a pareados con rima estricta AABB. Combina un calentamiento supervisado (SFT) con aprendizaje por refuerzo GRPO, usando el diccionario fonetico CMU (cmudict) como base de la recompensa de rima.

El modelo no busca competencia generalista, sino una habilidad acotada: mantener una persona satirica y, a la vez, una rima foneticamente verificable. Es relevante como ejemplo de aplicacion de GRPO con recompensas programaticas (verificacion fonetica, metrica silabica y anti-trampa) sobre un modelo pequeno, y de como un adaptador ligero (0,1 GB) puede imponer una restriccion estructural dura sobre la generacion.

La ficha se basa exclusivamente en la model card publicada; no hay informacion adicional verificable sobre el modelo. Los resultados de busqueda web encontrados (Mersen ATMR, ATMR Securite) no guardan relacion con este modelo y se descartan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 3B Instruct; r=16, lora_alpha=32, peft 0.22.0 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Llama 3.2 3B tiene 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Llama 3.2 3B, 128k tokens segun especificacion de Meta) |
| Tipos de cuantizacion | Modelo base en bnb-4bit; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles en la model card (el modelo base soporta principalmente ingles y varios idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se entrena en dos fases sobre `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`. La fase 1 es un calentamiento SFT de 24 pasos sobre 63 ejemplos de pareados verificados foneticamente, con `train_loss=2.2134`. La fase 2 aplica GRPO (TRL 1.19.0) durante 32 pasos totales (18 de RL base y 14 de refuerzo estricto "jackpot" de todos los pareados), con `num_generations=4`.

La innovacion tecnica esta en la funcion de recompensa: verificacion fonetica ARPAbet de pareados mediante la libreria `pronouncing`/`cmudict`, penalizacion anti-trampa por palabras identicas o de la misma raiz, control de metrica silabica equilibrada, formato de 4 a 8 lineas en pareados, y una recompensa de persona satirica anti-preach. Todo el entrenamiento se realizo en una Tesla T4 de Google Colab con 14,56 GB de VRAM.

## Capacidades

- Generacion de texto conversacional con persona de comico de roast cínico y anticorporativo.
- Restriccion estructural a pareados con rima AABB estricta, verificada foneticamente.
- Formato de respuesta controlado de 4 a 8 lineas en pareados.
- Modo conversacional con plantilla de chat (system prompt de persona incluido en la model card).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues no documentadas; la rima se basa en el diccionario CMU, orientado al ingles.

## Casos de uso

- Generacion de contenido de comedia satirica: el modelo produce chistes en pareados rimados sobre situaciones laborales o corporativas, con la restriccion de rima garantizada por el entrenamiento.
- Prototipado de asistentes con persona fija: sirve para experimentar como un adaptador LoRA impone un tono y un formato rigidos sin reentrenar el modelo base.
- Investigacion en RLHF/GRPO: es un caso de estudio reproducible de recompensas programaticas (fonetica, metrica, anti-trampa) sobre un modelo de 3B en hardware consumer.
- Bot de entretenimiento en demos o redes sociales: genera respuestas rimadas a preguntas del publico, con latencia baja por el tamano del modelo base.
- Generacion de letras o jingles cortos: el control de silabas y rima permite usarlo como base para contenido musical breve.
- Evaluacion de robustez de restricciones estructurales: util para medir hasta que punto un LLM pequeno mantiene un formato duro bajo prompts adversarios.

## Benchmarks y rendimiento

Los unicos datos publicados son de la evaluacion del propio autor sobre 5 prompts no vistos:

| Metrica | Resultado |
|---|---|
| Precision de pareado en RL crudo | 75,0 % (9/12 pares) |
| Precision con reparacion fonetica de una linea | 100,0 % (12/12 pares) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en bnb-4bit ocupa aproximadamente 2 GB de pesos; con overhead de inferencia, cabe en GPUs consumer de 6-8 GB.
- GPU recomendadas: Tesla T4 (usada en entrenamiento), RTX 3060/4060 o superiores; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM.
- Despliegue: transformers + peft (segun el snippet de la model card); compatible con vLLM y TGI cargando el adaptador, y con llama.cpp/Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RazorBar (este) | Adaptador sobre 3B | No disponible | Roast rimado AABB | llama3.2 | Hugging Face, 0 descargas |
| Llama 3.2 3B Instruct | 3B | 128k | Instruccion general | llama3.2 | Hugging Face |
| Adaptadores LoRA de estilo/persona genericos | Variable | Heredado del base | Estilo libre | Segun base | Hugging Face |

No hay alternativas directamente comparables publicadas con la misma restriccion de rima estricta; la comparativa con otros adaptadores de persona es orientativa.

## Limitaciones y advertencias

- Entrenado sobre solo 63 ejemplos de SFT y 32 pasos de GRPO: riesgo alto de sobreajuste y de degradacion fuera del dominio de roast corporativo.
- La evaluacion se limita a 5 prompts no vistos; la cifra de 100 % depende de un mecanismo de reparacion fonetica externo, no del modelo por si solo.
- Persona deliberadamente cínica y anticorporativa: puede generar contenido ofensivo o inapropiado en contextos profesionales.
- La rima se verifica con cmudict, orientado al ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion en afirmaciones factuales, ya que el modelo prioriza la rima sobre la veracidad.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la Llama 3.2 Community License, incluida la clausula de denominacion y las restricciones de uso aceptable.
- Requiere cargar el modelo base por separado; el adaptador no es autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/atmr/razorbar-llama-3.2-3b-rhyme-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Libreria pronouncing/cmudict: https://pypi.org/project/pronouncing/
- TRL (GRPO): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
